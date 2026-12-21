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
    --dry-run        print what would be sent and send nothing (works without a bridge or key:
                     then it prints the plan by light name)
    --activate SLUG  after writing, turn this scene on
"""
from __future__ import annotations

import argparse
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
import urllib.request
from pathlib import Path

log = logging.getLogger("hue_apply")
ROOT = Path(__file__).resolve().parent.parent
SCENES = ROOT / "scenes"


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
    names = _dns_sd_lines(["dns-sd", "-B", "_hue._tcp", "local."], timeout, r"\s_hue\._tcp\.\s+(.+)$")
    if not names:
        raise SystemExit("no Hue Bridge answered mDNS (_hue._tcp): pass --bridge")
    hosts = _dns_sd_lines(["dns-sd", "-L", names[0].strip(), "_hue._tcp", "local."], timeout, r"can be reached at (\S+?)\.?:\d+")
    if not hosts:
        raise SystemExit(f"found {names[0].strip()!r} but could not resolve it: pass --bridge")
    return socket.gethostbyname(hosts[0])


def _dns_sd_lines(cmd: list[str], timeout: float, pattern: str) -> list[str]:
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    found: list[str] = []
    end = time.monotonic() + timeout
    try:
        os.set_blocking(proc.stdout.fileno(), False)
        buf = ""
        while time.monotonic() < end and not found:
            chunk = proc.stdout.read() or ""
            buf += chunk
            for line in buf.splitlines():
                m = re.search(pattern, line)
                if m:
                    found.append(m.group(1))
            time.sleep(0.2)
    finally:
        proc.kill()
    return found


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
        with urllib.request.urlopen(req, context=self.ctx, timeout=10) as r:
            out = json.loads(r.read() or b"{}")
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
    actions, warnings = [], []
    for t in scene["targets"]:
        hit = [l for l in lights if matches(t, l["metadata"]["name"])]
        if not hit:
            warnings.append(f"{scene['hue_scene']}: no light named {t.get('match', 'exact')} {t['names']}")
        for l in hit:
            actions.append({"target": {"rid": l["id"], "rtype": "light"}, "action": fit_action(light_action(t), l)})
    return room["id"], actions, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scene", action="append", help="scene file slug, e.g. electric-forest (repeatable)")
    ap.add_argument("--bridge", help="bridge address; default: mDNS discovery")
    ap.add_argument("--dry-run", action="store_true", help="print what would be sent; send nothing")
    ap.add_argument("--activate", help="turn this scene on after writing")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    scenes = load_scenes(args.scene)
    key = os.environ.get("HUE_KEY")
    if args.dry_run and not key:
        log.info("dry run with no HUE_KEY: the plan by light name, nothing sent")
        for slug, s in scenes.items():
            log.info("%s -> Hue scene %r in %r", slug, s["hue_scene"], s["room"])
            for t in s["targets"]:
                log.info("  %s %s: %s", t.get("match", "exact"), t["names"], json.dumps(light_action(t)))
        return 0
    if not key:
        raise SystemExit("HUE_KEY is not set: run this through secret.py run --env HUE_KEY=op://... (see --help)")

    bridge = Bridge(args.bridge or discover_bridge(), key)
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
