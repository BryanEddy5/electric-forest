#!/usr/bin/env python3
"""Set an Electric Forest theme in one room or every room, straight from this Mac over the local network.

    python3 scripts/scene.py wind-down                 every room
    python3 scripts/scene.py wind-down living-room     one room (rooms and themes: themes.json)
    python3 scripts/scene.py wind-down --dry-run       change nothing: look for the Govee lamps, print the plan
    python3 scripts/scene.py --pin "Dusk Sprite"       remember which lamp this is (needed once, see below)
    python3 scripts/scene.py --alfred "wind"           the rows Alfred shows

Static colours only. Govee lamps answer the Govee LAN API and are told apart by model. A lamp marked "pin"
in themes.json shares its model with others, so its id is kept in ~/.config/electric-forest/govee.json.
Hue lamps go through the bridge. Its app key is read by reference: with no HUE_KEY set, this script runs
its Hue half again under secret.py, which caches the key, so it is never printed or stored here.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import google_home  # noqa: E402
import hue_apply  # noqa: E402

CONFIG = hue_apply.PIN_DIR
SECRET = Path.home() / "repos/claude-os/scripts/secret.py"
KEY_REF = "op://Personal AI Access/eyoxehdmhko3ynjcsbb3ayaioa/credential"
SCAN_TO, REPLY_PORT, COMMAND_PORT = ("239.255.255.250", 4001), 4002, 4003
SCAN_SECONDS = 8.0


# ---------- the plan ----------
def govee_plan(data: dict, theme: dict, room_id: str) -> dict[str, dict]:
    """Lamp name to its target: {"on": bool} and, when it has a colour, "rgb" and "brightness"."""
    lamps, part = data["rooms"][room_id]["lamps"], theme["rooms"][room_id]
    plan: dict[str, dict] = {}
    for look in part.get("colours", []):
        rgb = tuple(bytes.fromhex(data["colours"][look["colour"]]))
        plan.update({n: {"on": True, "rgb": rgb, "brightness": part["brightness"]} for n in look["lamps"]})
    plan.update({n: {"on": True} for n in part.get("on", [])})
    plan.update({n: {"on": False} for n in part.get("off", [])})
    return {n: t for n, t in plan.items() if "govee" in lamps[n]}


def commands(target: dict) -> list[dict]:
    out = [{"cmd": "turn", "data": {"value": int(target["on"])}}]
    if "rgb" in target:
        out.append({"cmd": "brightness", "data": {"value": target["brightness"]}})
        out.append({"cmd": "colorwc", "data": {"color": dict(zip("rgb", target["rgb"])), "colorTemInKelvin": 0}})
    return out


def reached(target: dict, status: dict) -> bool:
    """True when a devStatus answer shows the target (lamps round a colour by a step or two)."""
    if bool(status.get("onOff")) != target["on"]:
        return False
    if "rgb" not in target:
        return True
    colour = status.get("color", {})
    return abs(status.get("brightness", -99) - target["brightness"]) <= 2 and all(abs(colour.get(k, -99) - v) <= 6 for k, v in zip("rgb", target["rgb"]))


def choose(lamps: dict[str, dict], found: list[dict], pins: dict[str, str]) -> tuple[dict[str, str], dict[str, str]]:
    """Lamp name to address, and lamp name to the reason it was left out. Never guesses between two lamps of one model."""
    hosts, skipped = {}, {}
    for name, lamp in lamps.items():
        same = [f for f in found if f["sku"] == lamp["govee"]]
        if name in pins:
            same = [f for f in same if f["device"] == pins[name]]
        elif lamp.get("pin"):
            skipped[name] = f'not pinned: run scene.py --pin "{name}"'
            continue
        if len(same) == 1:
            hosts[name] = same[0]["ip"]
        else:
            skipped[name] = "did not answer" if not same else f"{len(same)} lamps of model {lamp['govee']}: pin one"
    return hosts, skipped


# ---------- Govee over the LAN ----------
class Govee:
    def __init__(self) -> None:
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind(("", REPLY_PORT))

    def send(self, to: tuple[str, int], message: dict) -> None:
        self.sock.sendto(json.dumps({"msg": message}).encode(), to)

    def replies(self, seconds: float):
        """(address, message) for each answer that arrives within `seconds`."""
        end = time.monotonic() + seconds
        while (left := end - time.monotonic()) > 0:
            self.sock.settimeout(left)
            try:
                raw, sender = self.sock.recvfrom(4096)
                message = json.loads(raw)["msg"]
                if isinstance(message.get("data"), dict):
                    yield sender[0], message
            except (socket.timeout, ValueError, KeyError, TypeError, AttributeError):
                continue

    def scan(self, done, seconds: float = SCAN_SECONDS) -> list[dict]:
        """Lamps that answer, until done(lamps) or time runs out. Some lamps miss a scan or two, so it repeats."""
        found: dict[str, dict] = {}
        end = time.monotonic() + seconds
        while time.monotonic() < end and not done(list(found.values())):
            self.send(SCAN_TO, {"cmd": "scan", "data": {"account_topic": "reserve"}})
            for ip, m in self.replies(0.4):
                if m.get("cmd") == "scan" and m["data"].get("device"):
                    found[m["data"]["device"]] = {"sku": m["data"].get("sku"), "device": m["data"]["device"], "ip": ip}
        return list(found.values())

    def apply(self, targets: dict[str, dict], hosts: dict[str, str], tries: int = 3) -> list[str]:
        """Send each lamp its target, read it back, resend where it did not take. Returns the lamps never confirmed."""
        pending = list(hosts)
        for _ in range(tries):
            for step in range(3):
                for name in pending:
                    todo = commands(targets[name])
                    if step < len(todo):
                        self.send((hosts[name], COMMAND_PORT), todo[step])
                time.sleep(0.1)
            time.sleep(0.5)
            for name in pending:
                self.send((hosts[name], COMMAND_PORT), {"cmd": "devStatus", "data": {}})
            status = {ip: m["data"] for ip, m in self.replies(0.8) if m.get("cmd") == "devStatus"}
            pending = [n for n in pending if not reached(targets[n], status.get(hosts[n], {}))]
            if not pending:
                break
        return pending


def read_pins() -> dict[str, str]:
    f = CONFIG / "govee.json"
    return json.loads(f.read_text()) if f.exists() else {}


def pin(data: dict, name: str) -> int:
    lamp = next((r["lamps"][name] for r in data["rooms"].values() if name in r["lamps"]), {})
    if "govee" not in lamp:
        raise SystemExit(f"no Govee lamp named {name!r} in themes.json")
    same = [f for f in Govee().scan(lambda _: False) if f["sku"] == lamp["govee"]]
    if len(same) != 1:
        raise SystemExit(f"{len(same)} lamps of model {lamp['govee']} answered: leave only {name} plugged in and run this again")
    CONFIG.mkdir(parents=True, exist_ok=True)
    (CONFIG / "govee.json").write_text(json.dumps({**read_pins(), name: same[0]["device"]}, indent=2) + "\n")
    print(f"pinned {name}")
    return 0


def run_govee(data: dict, theme: dict, room_id: str, dry_run: bool) -> bool:
    targets = govee_plan(data, theme, room_id)
    lamps = {n: data["rooms"][room_id]["lamps"][n] for n in targets}
    pins = read_pins()
    govee = Govee()
    found = govee.scan(lambda seen: len(choose(lamps, seen, pins)[0]) == len(lamps))
    hosts, skipped = choose(lamps, found, pins)
    for name in hosts if dry_run else ():
        print(f"would send {name}: {json.dumps(commands(targets[name]))}")
    unsure = [] if dry_run else govee.apply(targets, hosts)
    parts = [f"{len(hosts) - len(unsure)} lamps {'found' if dry_run else 'set'}"]
    if unsure:
        parts.append(f"sent but not confirmed: {', '.join(unsure)}")
    parts += [f"{n} {why}" for n, why in skipped.items()]
    print(f"{data['rooms'][room_id]['name']}: {'; '.join(parts)}")
    return not skipped


# ---------- Hue through the bridge ----------
def connect(key: str) -> "hue_apply.Bridge":
    """The bridge, at the address it had last time if it still answers there (mDNS takes 8 seconds)."""
    remembered = CONFIG / "bridge-host"
    if remembered.exists():
        host = remembered.read_text().strip()
        try:
            hue_apply.check_pin(host, False)
            return hue_apply.Bridge(host, key)
        except OSError:
            pass
    host = hue_apply.discover_bridge()
    hue_apply.check_pin(host, False)
    remembered.write_text(host + "\n")
    return hue_apply.Bridge(host, key)


def hue_writes(bridge, room_name: str, part: dict) -> list[tuple[str, dict]]:
    """The (path, body) PUTs for one room: recall its scene, or switch its lamps off."""
    room = next((r for r in bridge.get("room") if r["metadata"]["name"].lower() == room_name.lower()), None)
    if not room:
        raise SystemExit(f"no room named {room_name!r} on the bridge")
    if "hue_scene" in part:
        names = {part["hue_scene"].lower(), f"{part['hue_scene']} - {room_name}".lower()}
        scene = next((s for s in bridge.get("scene") if s["group"]["rid"] == room["id"] and s["metadata"]["name"].lower() in names), None)
        if not scene:
            raise SystemExit(f"no Hue scene {part['hue_scene']!r} in {room_name!r}")
        return [(f"/scene/{scene['id']}", {"recall": {"action": "active"}})]
    in_room = {c["rid"] for c in room["children"]}
    lights = {l["metadata"]["name"]: l["id"] for l in bridge.get("light") if l["owner"]["rid"] in in_room}
    missing = [n for n in part["off"] if n not in lights]
    if missing:
        raise SystemExit(f"no light in {room_name!r} named {', '.join(missing)}")
    return [(f"/light/{lights[n]}", {"on": {"on": False}}) for n in part["off"]]


def run_hue(data: dict, theme: dict, room_id: str, dry_run: bool, key: str | None) -> bool:
    name, part = data["rooms"][room_id]["name"], theme["rooms"][room_id]
    what = f"Hue scene {part['hue_scene']}" if "hue_scene" in part else f"{', '.join(part['off'])} off"
    if key:
        bridge = connect(key)
        for path, body in hue_writes(bridge, name, part):
            if not dry_run:
                bridge.call("PUT", path, body)
    checked = "found on the bridge" if key else "bridge not read, no HUE_KEY"
    print(f"{name}: would set {what} ({checked})" if dry_run else f"{name}: {what}")
    return True


def is_hue(data: dict, room_id: str) -> bool:
    return any("hue" in lamp for lamp in data["rooms"][room_id]["lamps"].values())


# ---------- Alfred ----------
def alfred_items(data: dict, query: str) -> dict:
    """Every theme for every room together, then for each room; each typed word must start a word of the row."""
    items = []
    for t in data["themes"]:
        rows = [("all", t["name"], "Every room", "all both global everywhere every rooms")]
        rows += [(r, f"{t['name']}: {data['rooms'][r]['name']}", f"{data['rooms'][r]['name']} only", "only") for r in t["rooms"]]
        for room_id, title, where, extra in rows:
            words = re.findall(r"\w+", f"{title} {t['say']} {extra}".lower())
            if all(any(w.startswith(q) for w in words) for q in re.findall(r"\w+", query.lower())):
                items.append({"title": title, "subtitle": where, "arg": f"{t['slug']} {room_id}"})
    return {"skipknowledge": True, "items": items or [{"title": f"No scene for {query.strip()}", "valid": False}]}


def main(argv: list[str] | None = None) -> int:
    data = google_home.load()
    themes = {t["slug"]: t for t in data["themes"]}
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("theme", nargs="?", choices=themes)
    ap.add_argument("room", nargs="?", default="all", choices=["all", *data["rooms"]])
    ap.add_argument("--dry-run", action="store_true", help="change nothing; print the plan")
    ap.add_argument("--pin", metavar="LAMP", help="remember the one lamp of this model that answers")
    ap.add_argument("--alfred", metavar="QUERY", help="print the Alfred rows for what was typed")
    args = ap.parse_args(argv)
    if args.alfred is not None:
        print(json.dumps(alfred_items(data, args.alfred)))
        return 0
    if args.pin:
        return pin(data, args.pin)
    if not args.theme:
        ap.error("name a theme")

    theme, key = themes[args.theme], os.environ.get("HUE_KEY")
    rooms = [r for r in theme["rooms"] if args.room in ("all", r)]
    hue_rooms = [r for r in rooms if is_hue(data, r)]
    children = []
    if not key and not args.dry_run:
        # the Hue half runs beside the Govee half, with the key in its environment only
        children = [subprocess.Popen([sys.executable, str(SECRET), "run", "--env", f"HUE_KEY={KEY_REF}", "--",
                                      sys.executable, str(Path(__file__).resolve()), theme["slug"], r]) for r in hue_rooms]
        hue_rooms = []
    ok = True
    for r in rooms:
        try:
            if not is_hue(data, r):
                ok &= run_govee(data, theme, r, args.dry_run)
            elif r in hue_rooms:
                ok &= run_hue(data, theme, r, args.dry_run, key)
        except (OSError, RuntimeError, SystemExit) as e:  # one room failing must not stop the other
            print(f"{data['rooms'][r]['name']}: {e}")
            ok = False
        sys.stdout.flush()
    codes = [c.wait() for c in children]
    return 0 if ok and not any(codes) else 1


if __name__ == "__main__":
    sys.exit(main())
