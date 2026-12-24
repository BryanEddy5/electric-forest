#!/usr/bin/env python3
"""Write google-home/*.yaml from themes.json: one file per theme (every room), and one file per room ("<room>-only.yaml").

    python3 scripts/google_home.py           write the files
    python3 scripts/google_home.py --check   write nothing; exit 1 if a file differs

A theme is defined once per room in themes.json; its global file is those rooms one after another.
balcony-add-on.yaml is written by hand and left alone.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "google-home"


def load() -> dict:
    return json.loads((ROOT / "themes.json").read_text())


def action(kind: str, devices: list[str], *tail: str) -> list[str]:
    return [f"      - type: device.command.{kind}", "        devices:", *(f"          - {d}" for d in devices), *(f"        {t}" for t in tail)]


def room_actions(data: dict, theme: dict, room_id: str) -> list[str]:
    room, part = data["rooms"][room_id], theme["rooms"][room_id]

    def devices(names: list[str]) -> list[str]:
        return [f"{lamp} - {room['name']}" for lamp in room["lamps"] if lamp in names]

    if "hue_scene" in part:
        return ["      - type: device.command.ActivateScene", f"        devices: {part['hue_scene']} - {room['name']}", "        activate: true"]
    out: list[str] = []
    looks = part.get("colours", [])
    for look in looks:
        out += action("ColorAbsolute", devices(look["lamps"]), "color:", f"  spectrumRGB: {data['colours'][look['colour']]} # {look['colour']}")
    if looks:
        out += action("BrightnessAbsolute", devices([n for look in looks for n in look["lamps"]]), f"brightness: {part['brightness']}")
    for key, value in (("on", "true"), ("off", "false")):
        if part.get(key):
            out += action("OnOff", devices(part[key]), f"on: {value}")
    return out


def automation(data: dict, theme: dict, room_ids: list[str], phrase: str) -> list[str]:
    return ["  - starters:", "      - type: assistant.event.OkGoogle", "        eventData: query", f"        is: {phrase}", "    actions:",
            *(line for r in room_ids for line in room_actions(data, theme, r))]


def document(name: str, description: str, automations: list[list[str]]) -> str:
    lines = ["metadata:", f"  name: Electric Forest - {name}", f"  description: {description}", "automations:"]
    return "\n".join(lines + [line for a in automations for line in a]) + "\n"


def render(data: dict) -> dict[str, str]:
    """File name to content, for every generated file."""
    files = {f"{t['slug']}.yaml": document(t["name"], t["description"], [automation(data, t, [r for r in data["rooms"] if r in t["rooms"]], t["say"])])
             for t in data["themes"]}
    for room_id, room in data["rooms"].items():
        files[f"{room_id}-only.yaml"] = document(f"{room['name']} only", room["description"], [
            automation(data, t, [room_id], f"{room['say']} {t['say']}") for t in data["themes"] if room_id in t["rooms"]])
    return files


def differing(files: dict[str, str]) -> list[str]:
    return [n for n, text in files.items() if not (OUT / n).exists() or (OUT / n).read_text() != text]


def main(argv: list[str]) -> int:
    files = render(load())
    stale = differing(files)
    if "--check" in argv:
        print(f"differs from themes.json: {', '.join(stale)}" if stale else f"{len(files)} files match themes.json")
        return 1 if stale else 0
    for name in stale:
        (OUT / name).write_text(files[name])
    print(f"wrote {', '.join(stale)}" if stale else "nothing to change")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
