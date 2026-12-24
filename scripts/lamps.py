#!/usr/bin/env python3
"""Read every Electric Forest lamp: is it online, on, how bright, and is LedFx streaming to it. Changes nothing.

    python3 scripts/lamps.py scan                    every room
    python3 scripts/lamps.py scan --room bedroom     one room (living or bedroom)
    python3 scripts/lamps.py watch --seconds 3600    record every change for an hour, then print a summary
    python3 scripts/lamps.py watch                   the same until Ctrl-C

Sources, all read-only:
    Govee   the LAN API's scan and devStatus; this script refuses to send any other command
    LedFx   on the other laptop over ssh: GET /api/devices and /api/virtuals, then about a second of its
            websocket's pixel output
    Hue     GETs on the bridge, only when HUE_KEY is set (hue_apply.py --help shows how to set it by reference)

watch appends to ~/.local/state/electric-forest/lamps.db, whose tables refuse updates and deletes.
"""
from __future__ import annotations

import argparse
import inspect
import json
import os
import socket
import sqlite3
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hue_apply  # noqa: E402

LAMPS = [  # room, name, Govee model, LedFx id; "pin" = shares its model, so its id is read from govee.json
    {"room": "Living room", "lamp": "Neon Willow", "sku": "H8072", "ledfx": "govee-floor-lamp"},
    {"room": "Living room", "lamp": "Dusk Sprite", "sku": "H16B0", "ledfx": "govee-dusk-sprite", "pin": True},
    {"room": "Living room", "lamp": "Firefly", "sku": "H8022", "ledfx": "govee-new"},
    {"room": "Living room", "lamp": "Baddie Lamp", "sku": "H60B0", "ledfx": "govee-floor-lamp-2"},
    {"room": "Living room", "lamp": "Stargazer", "sku": "H6093"},
]
HUE_LAMPS = [("Bedroom", n) for n in ("Bedroom Lamp", "Moonpetal", "Starpetal")]  # shown as "not read" without a key
ROOMS = {"living": "Living room", "bedroom": "Bedroom"}
LEDFX_HOST = "homemac"
DB = Path.home() / ".local/state/electric-forest/lamps.db"
SCAN_TO, REPLY_PORT, COMMAND_PORT = ("239.255.255.250", 4001), 4002, 4003
FIELDS = ("online", "power", "brightness", "colour", "stream")
MISSES = 3  # polls in a row a lamp must miss before watch calls it offline: single UDP answers do get lost
LIMITS = """What this proves:
- online, power, brightness and colour are the lamp's own answer. While LedFx streams to a Govee lamp, that answer
  is its last static colour, not what it displays.
- "streaming" is LedFx's own pixel output for that lamp: frames were made and which colour (average, last frame).
  The stream gets no reply, so it does not prove the lamp received or showed them.
- "not from LedFx" does not rule out another program sending to the lamp.
- Only a camera proves a lamp responds."""


def blank(room: str, lamp: str) -> dict:
    return {"room": room, "lamp": lamp, **dict.fromkeys(FIELDS), "note": ""}


# ---------- Govee over the LAN ----------
class Govee:
    def __init__(self) -> None:
        self.found: dict[str, dict] = {}  # device id to model and address, kept between polls
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind(("", REPLY_PORT))

    def ask(self, to: tuple[str, int], cmd: str) -> None:
        if cmd not in ("scan", "devStatus"):
            raise ValueError(f"read-only: will not send {cmd!r}")
        data = {"account_topic": "reserve"} if cmd == "scan" else {}
        self.sock.sendto(json.dumps({"msg": {"cmd": cmd, "data": data}}).encode(), to)

    def replies(self, seconds: float):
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

    def read(self, pins: dict[str, str], ledfx: dict, rounds: int) -> dict[str, dict]:
        """Address to devStatus answer. Some lamps miss a scan or two, so it asks again until every lamp answered."""
        status: dict[str, dict] = {}
        for _ in range(rounds):
            self.ask(SCAN_TO, "scan")
            hosts = {locate(lamp, self.found, pins, ledfx)[0] for lamp in LAMPS} | {f["ip"] for f in self.found.values()}
            for ip in hosts - {None} - set(status):
                self.ask((ip, COMMAND_PORT), "devStatus")
            for ip, m in self.replies(0.8):
                if m.get("cmd") == "scan" and m["data"].get("device"):
                    self.found[m["data"]["device"]] = {"sku": m["data"].get("sku"), "ip": ip}
                elif m.get("cmd") == "devStatus":
                    status[ip] = m["data"]
            if all(locate(lamp, self.found, pins, ledfx)[0] in status for lamp in LAMPS):
                break
        return status


def locate(lamp: dict, found: dict[str, dict], pins: dict[str, str], ledfx: dict) -> tuple[str | None, str]:
    """(address, reason there is none). Never guesses between two lamps of one model; a lamp that missed discovery
    is asked at the address LedFx has for it, unless another lamp answered from there."""
    same = {d: f for d, f in found.items() if f["sku"] == lamp["sku"]}
    if lamp["lamp"] in pins:
        same = {d: f for d, f in same.items() if d == pins[lamp["lamp"]]}
    elif lamp.get("pin") and same:
        return None, "not pinned in govee.json"
    if len(same) > 1:
        return None, f"{len(same)} lamps of model {lamp['sku']}: pin one"
    if same:
        return next(iter(same.values()))["ip"], ""
    ip = ledfx.get(lamp.get("ledfx"), {}).get("ip")
    return (ip, "") if ip and ip not in {f["ip"] for f in found.values()} else (None, "")


def govee_rows(found: dict, status: dict, pins: dict, ledfx: dict | None) -> list[dict]:
    rows = []
    for lamp in LAMPS:
        row = blank(lamp["room"], lamp["lamp"])
        ip, why = locate(lamp, found, pins, ledfx or {})
        answer = status.get(ip)
        row.update(online=None if why else answer is not None, note=why)
        if answer:
            row.update(power=bool(answer.get("onOff")), brightness=answer.get("brightness"))
            if all(k in answer.get("color", {}) for k in "rgb"):
                row["colour"] = "#" + "".join(f"{answer['color'][k]:02X}" for k in "rgb")
        if ledfx is not None:
            feed = ledfx.get(lamp.get("ledfx"), {})
            row["stream"] = "streaming" if feed.get("frames") else "active, no frames" if feed.get("active") else "not from LedFx"
            if feed.get("frames"):
                row["note"] = f"{feed['rate']:.0f} frames/s, sent {feed['colour']}"
                if ip and feed["ip"] != ip:
                    row["note"] += ", to another address than the lamp's"
        rows.append(row)
    known = {locate(lamp, found, pins, {})[0] for lamp in LAMPS}
    waiting = {lamp["sku"] for lamp in LAMPS if locate(lamp, found, pins, {})[1]}  # already explained in that lamp's row
    extra = sorted(f["sku"] or "unknown model" for f in found.values() if f["ip"] not in known and f["sku"] not in waiting)
    for n, sku in enumerate(extra, 1):
        rows.append({**blank("Unlisted", f"Govee {sku} ({n})"), "online": True, "note": "answers, but is not in LAMPS"})
    return rows


# ---------- LedFx, on the other laptop ----------
def ledfx_probe(seconds: float) -> dict:
    """Runs on the LedFx host (its source is piped to python3 there), so it stands alone and prints only what is needed:
    /api/devices also holds keys. Sends two GETs and one websocket subscription, which only asks to be sent pixels."""
    import base64, json, os, socket, struct, time, urllib.request

    def get(path):
        with urllib.request.urlopen("http://127.0.0.1:8888/api/" + path, timeout=5) as r:
            return json.loads(r.read())

    devices, virtuals = get("devices")["devices"], get("virtuals")["virtuals"]
    out = {i: {"ip": d["config"].get("ip_address"), "active": bool(virtuals.get(i, {}).get("active")), "frames": 0, "rate": 0, "colour": None}
           for i, d in devices.items() if d["type"] == "govee"}
    s = socket.create_connection(("127.0.0.1", 8888), 5)
    s.sendall(("GET /api/websocket HTTP/1.1\r\nHost: 127.0.0.1:8888\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
               "Sec-WebSocket-Version: 13\r\nSec-WebSocket-Key: %s\r\n\r\n" % base64.b64encode(os.urandom(16)).decode()).encode())
    f = s.makefile("rb")
    if b" 101 " not in f.readline():
        raise SystemExit("LedFx refused the websocket")
    while f.readline().strip():
        pass
    body, mask = json.dumps({"id": 1, "type": "subscribe_event", "event_type": "visualisation_update"}).encode(), os.urandom(4)
    s.sendall(bytes([0x81, 0x80 | len(body)]) + mask + bytes(c ^ mask[i % 4] for i, c in enumerate(body)))
    s.settimeout(seconds)
    start = time.time()
    try:
        while time.time() - start < seconds:
            kind, size = f.read(2)
            size &= 127
            if size > 125:
                size = struct.unpack(">H" if size == 126 else ">Q", f.read(2 if size == 126 else 8))[0]
            payload = f.read(size)
            m = json.loads(payload) if kind & 15 == 1 else {}
            if m.get("event_type") == "visualisation_update" and m.get("vis_id") in out:
                lamp, px = out[m["vis_id"]], base64.b64decode(m["pixels"])
                lamp["frames"] += 1
                lamp["colour"] = "#" + "".join("%02X" % round(sum(px[c::3]) / max(1, len(px) // 3)) for c in range(3))
    except (socket.timeout, ValueError):
        pass  # nothing is streaming, or LedFx closed the connection
    s.close()
    for lamp in out.values():
        lamp["rate"] = lamp["frames"] / seconds
    return out


def read_ledfx(seconds: float = 1.0) -> tuple[dict | None, str]:
    code = f"{inspect.getsource(ledfx_probe)}\nimport json\nprint(json.dumps(ledfx_probe({seconds})))\n"
    try:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=5", LEDFX_HOST, "python3 -I -"],
                           input=code, capture_output=True, text=True, timeout=25)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"LedFx: not read ({type(e).__name__})"
    if r.returncode:
        return None, f"LedFx: not read ({'ssh failed' if r.returncode == 255 else 'it did not answer'})"
    return json.loads(r.stdout), ""


# ---------- Hue through the bridge ----------
def connect_hue() -> tuple["hue_apply.Bridge | None", str]:
    key = os.environ.get("HUE_KEY")
    if not key:
        return None, "Hue: not read (HUE_KEY is not set; hue_apply.py --help shows how to set it by reference)"
    try:
        host = hue_apply.discover_bridge()
        hue_apply.check_pin(host, False)
        return hue_apply.Bridge(host, key), ""
    except (OSError, SystemExit) as e:
        return None, f"Hue: not read ({e})"


def hue_rows(lights: list[dict], rooms: list[dict], links: list[dict], areas: list[dict]) -> list[dict]:
    room_of = {c["rid"]: r["metadata"]["name"] for r in rooms for c in r.get("children", [])}
    linked = {z["owner"]["rid"]: z.get("status") == "connected" for z in links}
    synced = {s["rid"] for a in areas if a.get("status") == "active" for s in a.get("light_services", [])}
    rows = []
    for l in lights:
        owner, xy = l["owner"]["rid"], l.get("color", {}).get("xy")
        row = blank(room_of.get(owner, "No room"), l["metadata"]["name"])
        row.update(online=linked.get(owner), power=l["on"]["on"], brightness=l.get("dimming", {}).get("brightness"),
                   colour=f"xy {xy['x']:.3f},{xy['y']:.3f}" if xy else None, stream="Hue sync" if l["id"] in synced else "none")
        rows.append(row)
    return rows


def read_hue(bridge) -> tuple[list[dict], str]:
    unread = [{**blank(r, n), "note": "not read"} for r, n in HUE_LAMPS]
    if bridge is None:
        return unread, ""
    try:
        return hue_rows(*(bridge.get(k) for k in ("light", "room", "zigbee_connectivity", "entertainment_configuration"))), ""
    except (RuntimeError, SystemExit) as e:
        return unread, f"Hue: not read ({e})"


# ---------- one reading of everything ----------
class Reader:
    def __init__(self, room: str | None) -> None:
        self.room, self.govee, self.bridge, self.notes = ROOMS.get(room), None, None, []
        pins = hue_apply.PIN_DIR / "govee.json"
        self.pins = json.loads(pins.read_text()) if pins.exists() else {}
        if self.room != "Living room":
            self.bridge, why = connect_hue()
            self.notes += [why] if why else []
        if self.room != "Bedroom":
            try:
                self.govee = Govee()
            except OSError as e:
                self.notes.append(f"Govee: not read (port {REPLY_PORT}: {e.strerror})")

    def read(self, rounds: int = 8) -> tuple[list[dict], list[str]]:
        rows, notes = [], list(self.notes)
        if self.govee:
            ledfx, why = read_ledfx()
            notes += [why] if why else []
            status = self.govee.read(self.pins, ledfx or {}, rounds)
            rows += govee_rows(self.govee.found, status, self.pins, ledfx)
        if self.room != "Living room" or self.bridge:
            hue, why = read_hue(self.bridge)
            rows += hue
            notes += [why] if why else []
        return [r for r in rows if self.room in (None, r["room"])], notes


# ---------- printing ----------
def shown(field: str, value) -> str:
    if value is None:
        return "-"
    if field == "online":
        return "yes" if value else "no answer"
    if field == "power":
        return "on" if value else "off"
    return f"{value:.0f}%" if field == "brightness" else str(value)


def table(head: list[str], rows: list[list[str]]) -> str:
    widths = [max(len(r[i]) for r in [head, *rows]) for i in range(len(head))]
    return "\n".join("  ".join(c.ljust(w) for c, w in zip(r, widths)).rstrip() for r in [head, ["-" * w for w in widths], *rows])


def report(rows: list[dict], notes: list[str]) -> str:
    body = [[r["room"], r["lamp"], *(shown(f, r[f]) for f in FIELDS), r["note"]] for r in rows]
    out = [table(["Room", "Lamp", "Online", "Power", "Brightness", "Colour", "Stream", "Note"], body), ""]
    for room in dict.fromkeys(r["room"] for r in rows):
        out.append(totals(room, [r for r in rows if r["room"] == room]))
    return "\n".join([*out, totals("All", rows), *notes, "", LIMITS])


def totals(name: str, rows: list[dict]) -> str:
    unread = sum(r["online"] is None and r["power"] is None for r in rows)
    return (f"{name}: {len(rows)} lamps, {sum(r['online'] is True for r in rows)} online, {sum(r['power'] is True for r in rows)} on, "
            f"{sum(r['stream'] in ('streaming', 'Hue sync') for r in rows)} streaming, {unread} not read")


# ---------- watch ----------
def open_db(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS changes (at TEXT, run TEXT, room TEXT, lamp TEXT, field TEXT, old TEXT, new TEXT);
        CREATE TABLE IF NOT EXISTS on_time (at TEXT, run TEXT, room TEXT, lamp TEXT, seen_seconds REAL, on_seconds REAL);
    """)
    for t in ("changes", "on_time"):
        for verb in ("UPDATE", "DELETE"):
            db.execute(f"CREATE TRIGGER IF NOT EXISTS {t}_no_{verb} BEFORE {verb} ON {t} BEGIN SELECT RAISE(ABORT, 'append only'); END")
    db.commit()
    return db


class Watch:
    """Turns readings into change rows and on-time. An unread value is "unknown", never a change."""

    def __init__(self, db: sqlite3.Connection, run: str) -> None:
        self.db, self.run = db, run
        self.last: dict[tuple, dict] = {}
        self.misses: dict[tuple, int] = {}
        self.read_at: dict[tuple, float] = {}  # when the lamp last gave its power
        self.pending: dict[tuple, list[float]] = {}
        self.changes: dict[tuple, int] = {}

    def take(self, rows: list[dict], now: float, at: str) -> list[str]:
        lines = []
        for r in rows:
            key = (r["room"], r["lamp"])
            before = self.last.setdefault(key, {})
            self.misses[key] = self.misses.get(key, 0) + 1 if r["online"] is False else 0
            if r["power"] is None or r["online"] is False:
                self.read_at.pop(key, None)  # time across a gap is not counted
            else:
                if key in self.read_at:
                    spent = self.pending.setdefault(key, [0.0, 0.0])
                    spent[0] += now - self.read_at[key]
                    spent[1] += now - self.read_at[key] if before.get("power") else 0
                self.read_at[key] = now
            for f in FIELDS:
                new, old = r[f], before.get(f)
                if new is None or new == old or (f == "online" and new is False and self.misses[key] < MISSES):
                    continue
                before[f] = new
                self.db.execute("INSERT INTO changes VALUES (?,?,?,?,?,?,?)",
                                (at, self.run, *key, f, None if old is None else shown(f, old), shown(f, new)))
                if old is not None:  # the first value is the starting point, not a change
                    self.changes[key] = self.changes.get(key, 0) + 1
                    lines.append(f"{at}  {r['lamp']}: {f} {shown(f, old)} -> {shown(f, new)}")
        self.db.commit()
        return lines

    def save_on_time(self, at: str) -> None:
        self.db.executemany("INSERT INTO on_time VALUES (?,?,?,?,?,?)", [(at, self.run, *k, *v) for k, v in self.pending.items()])
        self.pending = {}
        self.db.commit()

    def summary(self) -> str:
        sums = "SELECT room, lamp, SUM(seen_seconds), SUM(on_seconds) FROM on_time {} GROUP BY room, lamp"
        run = {(a, b): (s, o) for a, b, s, o in self.db.execute(sums.format("WHERE run = ?"), (self.run,))}
        ever = {(a, b): o for a, b, _, o in self.db.execute(sums.format(""))}
        body = [[*k, clock(run.get(k, (0, 0))[0]), clock(run.get(k, (0, 0))[1]), clock(ever.get(k, 0)), str(self.changes.get(k, 0))] for k in self.last]
        return table(["Room", "Lamp", "Seen for", "On for", "On, all runs", "Changes"], body)


def clock(seconds: float) -> str:
    s = round(seconds)
    return f"{s // 3600}:{s // 60 % 60:02}:{s % 60:02}"


def stamp() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def watch(reader: Reader, path: Path, seconds: float | None, every: float) -> None:
    db = open_db(path)
    w, start, saved, told = Watch(db, stamp()), time.monotonic(), time.monotonic(), None
    print(f"recording to {path}")
    try:
        while True:
            began = time.monotonic()
            rows, notes = reader.read(8 if not w.last else 3)
            if notes != told:
                print("\n".join(notes))
                told = notes
            for line in w.take(rows, time.monotonic(), stamp()):
                print(line, flush=True)
            if time.monotonic() - saved >= 60:
                w.save_on_time(stamp())
                saved = time.monotonic()
            wait = max(0.0, every - (time.monotonic() - began))
            if seconds is not None and time.monotonic() + wait - start > seconds:
                break
            time.sleep(wait)
    except KeyboardInterrupt:
        print()
    w.save_on_time(stamp())
    print(f"\n{w.summary()}\n\n\"On\" is the lamp's power, not proof of light.\n{LIMITS}")
    db.close()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    for name, text in (("scan", "read every lamp once"), ("watch", "record changes and on-time")):
        p = sub.add_parser(name, help=text)
        p.add_argument("--room", choices=ROOMS)
    p.add_argument("--seconds", type=float, help="how long to watch; default: until Ctrl-C")
    p.add_argument("--every", type=float, default=10, help="seconds between readings (default 10)")
    p.add_argument("--db", type=Path, default=DB, help="SQLite file, kept outside this repo")
    args = ap.parse_args(argv)
    if args.command == "watch":
        path = args.db.expanduser().resolve()
        if hue_apply.ROOT in path.parents:
            ap.error("--db must be outside this public repo")
        watch(Reader(args.room), path, args.seconds, args.every)
    else:
        print(report(*Reader(args.room).read()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
