#!/usr/bin/env python3
"""Create or update the Electric Forest Hue scenes on the Hue Bridge through its local API (CLIP v2).

Each file in scenes/ becomes one Hue scene (its "hue_scene" name) in the room named in the file
("Living room"). Lights are matched by their name in the Hue app: "exact" names, or a "prefix"
("Signe" matches "Signe" and "Signe 2"; "Lantern" matches "Lantern 1" to "Lantern 5").

The bridge address comes from --bridge or from mDNS discovery (_hue._tcp); it is never stored here.
The app key comes from the HUE_KEY environment variable only. Run it through secret.py, which reads
the 1Password reference and never prints the value:

    python3 ~/repos/claude-os/scripts/secret.py run \\
      --env "HUE_KEY=op://Personal AI Access/Hue Bridge local API key (Electric Forest)/credential" \\
      -- python3 scripts/hue_apply.py --dry-run

Flags:
    --scene SLUG     only this scene (repeatable); default every file in scenes/
    --bridge HOST    bridge address; default: discover it with mDNS
    --dry-run        change nothing: with HUE_KEY set it still reads the bridge's lights, rooms and scenes,
                     then prints each write it would make; with no key it prints the plan by light name
    --activate SLUG  after writing, turn this scene on
    --insecure       skip the bridge certificate pin (see below)

TLS: the bridge's certificate is signed by Signify's own CA, which this script doesn't ship. On first
contact it records the certificate's SHA-256 in ~/.config/electric-forest/ (outside the repo) and from
then on refuses a bridge whose certificate differs, so the key only goes to the bridge it met first.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import re
import shutil
import socket
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

log = logging.getLogger("hue_apply")
ROOT = Path(__file__).resolve().parent.parent
SCENES = ROOT / "scenes"
PIN_DIR = Path.home() / ".config" / "electric-forest"


# ---------- colour ----------
def hex_to_xy(hex_colour: str) -> tuple[float, float]:
    """sRGB hex to CIE xy (the Hue conversion: gamma-expand, wide-gamut D65 matrix)."""
    h = hex_colour.lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"not a hex colour: {hex_colour!r}")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in rgb]
    x = r * 0.664511 + g * 0.154324 + b * 0.162028
    y = r * 0.283881 + g * 0.668433 + b * 0.047685
    z = r * 0.000088 + g * 0.072310 + b * 0.986039
    total = x + y + z
    if total == 0:
        return (0.3227, 0.329)  # black: Hue's neutral point; brightness carries the "off-ness"
    return (round(x / total, 4), round(y / total, 4))


# ---------- scene files ----------
def load_scenes(slugs: list[str] | None) -> dict[str, dict]:
    files = sorted(SCENES.glob("*.json"))
    scenes = {f.stem: json.loads(f.read_text()) for f in files}
    if slugs:
        missing = [s for s in slugs if s not in scenes]
        if missing:
            raise SystemExit(f"no scene file for: {', '.join(missing)} (have: {', '.join(scenes)})")
        scenes = {s: scenes[s] for s in slugs}
    return scenes


def light_action(target: dict) -> dict:
    """The CLIP v2 scene action for one target block."""
    if not target.get("on", True):
        return {"on": {"on": False}}
    action: dict = {"on": {"on": True}}
    if "brightness" in target:
        action["dimming"] = {"brightness": float(target["brightness"])}
    if "gradient" in target:
        action["gradient"] = {"points": [{"color": {"xy": dict(zip("xy", hex_to_xy(c)))}} for c in target["gradient"]]}
        action["color"] = {"xy": dict(zip("xy", hex_to_xy(target["gradient"][0])))}
    elif "color" in target:
        action["color"] = {"xy": dict(zip("xy", hex_to_xy(target["color"])))}
    return action


def matches(target: dict, light_name: str) -> bool:
    names = target["names"]
    if target.get("match") == "prefix":
        return any(light_name.startswith(n) for n in names)
    return light_name in names


def fit_action(action: dict, light: dict) -> dict:
    """Drop what a light can't do: colour on a white-only light, gradient on a non-gradient light, all but on/off on a plug."""
    a = dict(action)
    if "color" not in light:
        a.pop("color", None)
    if "gradient" not in light:
        a.pop("gradient", None)
    if "dimming" not in light:
        a.pop("dimming", None)
    return a


# ---------- the bridge ----------
def discover_bridge(timeout: float = 4.0) -> str:
    """Find the bridge with mDNS (_hue._tcp) using macOS dns-sd; returns an address, or exits."""
    if not shutil.which("dns-sd"):
        raise SystemExit("no --bridge given and dns-sd (macOS mDNS) is not available: pass --bridge")
    names = parse_browse(_dns_sd(["dns-sd", "-B", "_hue._tcp", "local."], timeout))
    if not names:
        raise SystemExit("no Hue Bridge answered mDNS (_hue._tcp): pass --bridge")
    hosts = parse_lookup(_dns_sd(["dns-sd", "-L", names[0], "_hue._tcp", "local."], timeout))
    if not hosts:
        raise SystemExit(f"found {names[0]!r} but could not resolve it: pass --bridge")
    return socket.gethostbyname(hosts[0])


def _dns_sd(cmd: list[str], timeout: float) -> str:
    """dns-sd keeps running; run it for `timeout` seconds and return what it printed."""
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired as e:
        out = e.stdout or ""
    return out.decode() if isinstance(out, bytes) else out


def parse_browse(text: str) -> list[str]:
    """Instance names from `dns-sd -B _hue._tcp` output ("... Add ... local. _hue._tcp. Hue Bridge - 1A2B3C")."""
    return [m.group(1).strip() for m in re.finditer(r"\bAdd\b.*?_hue\._tcp\.\s+(.+)$", text, re.M)]


def parse_lookup(text: str) -> list[str]:
    """Host names from `dns-sd -L` output ("... can be reached at ecb5fa1a2b3c.local.:443 ...")."""
    return [m.group(1) for m in re.finditer(r"can be reached at (\S+?)\.?:\d+", text)]


def cert_sha256(host: str) -> str:
    pem = ssl.get_server_certificate((host, 443), timeout=10)
    return hashlib.sha256(ssl.PEM_cert_to_DER_cert(pem)).hexdigest()


def check_pin(host: str, insecure: bool) -> None:
    """Trust on first use: record the bridge certificate's fingerprint, then refuse a different one."""
    if insecure:
        log.warning("warning: --insecure: not checking the bridge certificate")
        return
    fp = cert_sha256(host)
    pin = PIN_DIR / ("bridge-" + re.sub(r"[^A-Za-z0-9.-]", "_", host) + ".sha256")
    if pin.exists():
        if pin.read_text().strip() != fp:
            raise SystemExit(f"the bridge at {host} has a different certificate than the one first seen ({pin}); "
                             "if the bridge was replaced or reset, delete that file and run again")
        return
    PIN_DIR.mkdir(parents=True, exist_ok=True)
    pin.write_text(fp + "\n")
    log.info("first contact with %s: certificate SHA-256 %s recorded in %s", host, fp, pin)


class Bridge:
    def __init__(self, host: str, key: str):
        self.base = f"https://{host}/clip/v2/resource"
        self.key = key
        # The bridge serves a certificate signed by Signify's own CA for its bridge id, on the local network;
        # we don't ship that CA, so the TLS check is off for this one host.
        self.ctx = ssl.create_default_context()
        self.ctx.check_hostname = False
        self.ctx.verify_mode = ssl.CERT_NONE

    def call(self, method: str, path: str, body: dict | None = None) -> dict:
        req = urllib.request.Request(self.base + path, method=method, headers={"hue-application-key": self.key, "Content-Type": "application/json"},
                                     data=json.dumps(body).encode() if body is not None else None)
        try:
            with urllib.request.urlopen(req, context=self.ctx, timeout=10) as r:
                out = json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            try:
                errors = [x.get("description") for x in json.loads(e.read() or b"{}").get("errors", [])]
            except ValueError:
                errors = []
            hint = " (is HUE_KEY the right app key for this bridge?)" if e.code in (401, 403) else ""
            raise SystemExit(f"{method} {path}: HTTP {e.code} {'; '.join(filter(None, errors))}{hint}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            raise SystemExit(f"{method} {path}: could not reach the bridge: {e}") from e
        if out.get("errors"):
            raise RuntimeError(f"{method} {path}: {out['errors']}")
        return out

    def get(self, kind: str) -> list[dict]:
        return self.call("GET", "/" + kind).get("data", [])


def plan_scene(scene: dict, lights: list[dict], rooms: list[dict]) -> tuple[str, list[dict], list[str]]:
    """Returns (room id, actions, warnings) for one scene against the bridge's lights and rooms."""
    room = next((r for r in rooms if r["metadata"]["name"].lower() == scene["room"].lower()), None)
    if not room:
        raise SystemExit(f"no room named {scene['room']!r} on the bridge (rooms: {', '.join(r['metadata']['name'] for r in rooms)})")
    # a Hue scene can only hold lights in its own room: a light belongs to the room when its device is a child of it
    in_room = {c["rid"] for c in room.get("children", [])}
    lights = [l for l in lights if l.get("owner", {}).get("rid") in in_room]
    actions, warnings = [], []
    for t in scene["targets"]:
        hit = [l for l in lights if matches(t, l["metadata"]["name"])]
        if not hit:
            warnings.append(f"{scene['hue_scene']}: no light in {scene['room']!r} named {t.get('match', 'exact')} {t['names']}")
        for l in hit:
            actions.append({"target": {"rid": l["id"], "rtype": "light"}, "action": fit_action(light_action(t), l)})
    return room["id"], actions, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scene", action="append", help="scene file slug, e.g. electric-forest (repeatable)")
    ap.add_argument("--bridge", help="bridge address; default: mDNS discovery")
    ap.add_argument("--dry-run", action="store_true", help="print what would be sent; send nothing")
    ap.add_argument("--activate", help="turn this scene on after writing")
    ap.add_argument("--insecure", action="store_true", help="skip the bridge certificate pin")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    scenes = load_scenes(args.scene)
    if args.activate and args.activate not in scenes:
        raise SystemExit(f"--activate {args.activate}: not among the scenes being written ({', '.join(scenes)})")
    key = os.environ.get("HUE_KEY")
    if args.dry_run and not key:
        log.info("dry run with no HUE_KEY: the plan by light name, nothing sent")
        for slug, s in scenes.items():
            log.info("%s -> Hue scene %r in %r", slug, s["hue_scene"], s["room"])
            for t in s["targets"]:
                log.info("  %s %s: %s", t.get("match", "exact"), t["names"], json.dumps(light_action(t)))
        if args.activate:
            log.info("would turn on %r", scenes[args.activate]["hue_scene"])
        return 0
    if not key:
        raise SystemExit("HUE_KEY is not set: run this through secret.py run --env HUE_KEY=op://... (see --help)")

    host = args.bridge or discover_bridge()
    check_pin(host, args.insecure)
    bridge = Bridge(host, key)
    lights, rooms, existing = bridge.get("light"), bridge.get("room"), bridge.get("scene")
    status = 0
    for slug, s in scenes.items():
        room_id, actions, warnings = plan_scene(s, lights, rooms)
        for w in warnings:
            log.warning("warning: %s", w)
            status = 1
        old = next((x for x in existing if x["metadata"]["name"] == s["hue_scene"] and x["group"]["rid"] == room_id), None)
        if old:
            method, path, body = "PUT", f"/scene/{old['id']}", {"actions": actions}
        else:
            method, path, body = "POST", "/scene", {"type": "scene", "metadata": {"name": s["hue_scene"]}, "group": {"rid": room_id, "rtype": "room"}, "actions": actions}
        if args.dry_run:
            log.info("%s %s\n%s", method, path, json.dumps(body, indent=2))
            if args.activate == slug:
                log.info("would turn on %r", s["hue_scene"])
            continue
        out = bridge.call(method, path, body)
        log.info("%s %r (%d lights)", "updated" if old else "created", s["hue_scene"], len(actions))
        if args.activate == slug:
            sid = old["id"] if old else out["data"][0]["rid"]
            bridge.call("PUT", f"/scene/{sid}", {"recall": {"action": "active"}})
            log.info("turned on %r", s["hue_scene"])
    return status


if __name__ == "__main__":
    sys.exit(main())
