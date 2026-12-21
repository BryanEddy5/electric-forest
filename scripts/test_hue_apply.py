#!/usr/bin/env python3
"""Tests for hue_apply.py: colour, scene files, discovery parsing, the plan and the writes against a fake bridge.
Run: python3 scripts/test_hue_apply.py"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hue_apply as h  # noqa: E402


def light(i, name, dev, **caps):
    return {"id": i, "owner": {"rid": dev, "rtype": "device"}, "metadata": {"name": name}, **caps}


C = {"color": {}, "dimming": {}}
LIGHTS = [
    light("a", "TV Halo Left", "d1", **C), light("b", "TV Halo Right", "d2", **C),
    light("c", "Signe", "d3", gradient={}, **C), light("d", "Signe 2", "d4", gradient={}, **C),
    light("e", "Lantern 1", "d5", **C), light("f", "Mirror Ball", "d6"),
    light("x", "Signe", "d9", gradient={}, **C),  # a Signe in another room: must be left out
]
ROOMS = [{"id": "r1", "metadata": {"name": "Living room"}, "children": [{"rid": f"d{n}", "rtype": "device"} for n in range(1, 7)]},
         {"id": "r2", "metadata": {"name": "Bedroom"}, "children": [{"rid": "d9", "rtype": "device"}]}]


class FakeBridge:
    """Stands in for Bridge: serves lights, rooms and scenes, and records every write."""
    def __init__(self, scenes=()):
        self.data = {"light": LIGHTS, "room": ROOMS, "scene": list(scenes)}
        self.writes = []

    def get(self, kind):
        return self.data[kind]

    def call(self, method, path, body=None):
        self.writes.append((method, path, body))
        return {"data": [{"rid": "new-scene", "rtype": "scene"}], "errors": []}


def run_main(argv, bridge):
    with mock.patch.dict(os.environ, {"HUE_KEY": "test-key-not-real"}), \
         mock.patch.object(h, "Bridge", lambda host, key: bridge), mock.patch.object(h, "check_pin", lambda host, insecure: None):
        return h.main(argv + ["--bridge", "bridge.test"])


class Colour(unittest.TestCase):
    def test_known_points(self):
        self.assertEqual(h.hex_to_xy("#FFFFFF"), (0.3227, 0.329))
        x, y = h.hex_to_xy("#FF0000")
        self.assertAlmostEqual(x, 0.7006, places=3)
        self.assertAlmostEqual(y, 0.2993, places=3)
        with self.assertRaises(ValueError):
            h.hex_to_xy("teal")


class SceneFiles(unittest.TestCase):
    def test_every_scene_file_is_valid(self):
        scenes = h.load_scenes(None)
        self.assertEqual(set(scenes), {"sherwood-dusk", "electric-forest", "bass-canopy", "starfall", "movie", "wind-down"})
        for slug, s in scenes.items():
            self.assertTrue(s["hue_scene"].endswith(" Hue"), slug)
            for t in s["targets"]:
                h.light_action(t)


class Discovery(unittest.TestCase):
    BROWSE = ("Browsing for _hue._tcp.local.\n"
              "DATE: ---Sun 20 Dec 2026---\n"
              "23:41:02.123  ...STARTING...\n"
              "Timestamp     A/R    Flags  if Domain               Service Type         Instance Name\n"
              "23:41:02.456  Add        2  14 local.               _hue._tcp.           Hue Bridge - 1A2B3C\n")
    LOOKUP = ("Lookup Hue Bridge - 1A2B3C._hue._tcp.local.\n"
              "23:41:03.001  Hue\\032Bridge\\032-\\0321A2B3C._hue._tcp.local. can be reached at bridge-test.local.:443 (interface 14)\n")

    def test_parse_browse_and_lookup(self):
        self.assertEqual(h.parse_browse(self.BROWSE), ["Hue Bridge - 1A2B3C"])
        self.assertEqual(h.parse_lookup(self.LOOKUP), ["bridge-test.local"])
        self.assertEqual(h.parse_browse("Browsing for _hue._tcp.local.\n"), [])

    def test_dns_sd_returns_output_after_timeout(self):
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / "dns-sd"
            fake.write_text("#!/bin/sh\necho 'can be reached at bridge-test.local.:443'\nsleep 30\n")
            fake.chmod(0o755)
            self.assertEqual(h.parse_lookup(h._dns_sd([str(fake)], 1.0)), ["bridge-test.local"])


class Plan(unittest.TestCase):
    def test_room_only_prefix_match_and_capabilities(self):
        s = json.loads((h.SCENES / "electric-forest.json").read_text())
        room, actions, warnings = h.plan_scene(s, LIGHTS, ROOMS)
        by = {a["target"]["rid"]: a["action"] for a in actions}
        self.assertEqual(room, "r1")
        self.assertEqual(set(by), {"a", "b", "c", "d", "e", "f"})  # not "x", the Signe in the bedroom
        self.assertIn("gradient", by["c"])
        self.assertNotIn("gradient", by["a"])
        self.assertEqual(by["f"], {"on": {"on": True}})
        self.assertEqual(warnings, [])

    def test_missing_light_is_a_warning(self):
        s = json.loads((h.SCENES / "movie.json").read_text())
        _, _, warnings = h.plan_scene(s, LIGHTS[:2], ROOMS)
        self.assertTrue(any("Signe" in w for w in warnings))


class Writes(unittest.TestCase):
    def test_new_scene_is_posted_then_activated(self):
        b = FakeBridge()
        self.assertEqual(run_main(["--scene", "starfall", "--activate", "starfall"], b), 0)
        (m1, p1, body), (m2, p2, recall) = b.writes
        self.assertEqual((m1, p1), ("POST", "/scene"))
        self.assertEqual(body["metadata"]["name"], "Starfall Hue")
        self.assertEqual(body["group"], {"rid": "r1", "rtype": "room"})
        self.assertEqual((m2, p2, recall), ("PUT", "/scene/new-scene", {"recall": {"action": "active"}}))

    def test_existing_scene_is_updated_in_place(self):
        b = FakeBridge([{"id": "s9", "metadata": {"name": "Movie Hue"}, "group": {"rid": "r1", "rtype": "room"}}])
        run_main(["--scene", "movie"], b)
        self.assertEqual([(m, p) for m, p, _ in b.writes], [("PUT", "/scene/s9")])
        self.assertIn("actions", b.writes[0][2])

    def test_dry_run_with_key_reads_but_writes_nothing(self):
        b = FakeBridge()
        run_main(["--dry-run", "--scene", "bass-canopy", "--activate", "bass-canopy"], b)
        self.assertEqual(b.writes, [])

    def test_dry_run_without_key_needs_no_bridge(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("HUE_KEY", None)
            self.assertEqual(h.main(["--dry-run", "--scene", "starfall"]), 0)

    def test_activate_must_be_a_written_scene(self):
        with self.assertRaises(SystemExit):
            run_main(["--scene", "movie", "--activate", "starfall"], FakeBridge())


if __name__ == "__main__":
    unittest.main()
