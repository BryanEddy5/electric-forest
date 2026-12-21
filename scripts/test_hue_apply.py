#!/usr/bin/env python3
"""Tests for hue_apply.py: colour conversion, scene files and the plan against a fake bridge. Run: python3 scripts/test_hue_apply.py"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hue_apply as h  # noqa: E402

LIGHTS = [
    {"id": "a", "metadata": {"name": "TV Halo Left"}, "color": {}, "dimming": {}},
    {"id": "b", "metadata": {"name": "TV Halo Right"}, "color": {}, "dimming": {}},
    {"id": "c", "metadata": {"name": "Signe"}, "color": {}, "dimming": {}, "gradient": {}},
    {"id": "d", "metadata": {"name": "Signe 2"}, "color": {}, "dimming": {}, "gradient": {}},
    {"id": "e", "metadata": {"name": "Lantern 1"}, "color": {}, "dimming": {}},
    {"id": "f", "metadata": {"name": "Mirror Ball"}},
]
ROOMS = [{"id": "r1", "metadata": {"name": "Living room"}}]


class HueApply(unittest.TestCase):
    def test_hex_to_xy_known_points(self):
        self.assertEqual(h.hex_to_xy("#FFFFFF"), (0.3227, 0.329))
        x, y = h.hex_to_xy("#FF0000")
        self.assertAlmostEqual(x, 0.7006, places=3)
        self.assertAlmostEqual(y, 0.2993, places=3)
        with self.assertRaises(ValueError):
            h.hex_to_xy("teal")

    def test_every_scene_file_is_valid(self):
        scenes = h.load_scenes(None)
        self.assertEqual(set(scenes), {"sherwood-dusk", "electric-forest", "bass-canopy", "starfall", "movie", "wind-down"})
        for slug, s in scenes.items():
            self.assertTrue(s["hue_scene"].endswith(" Hue"), slug)
            for t in s["targets"]:
                h.light_action(t)  # raises on a bad colour

    def test_plan_matches_prefix_and_fits_capabilities(self):
        s = json.loads((h.SCENES / "electric-forest.json").read_text())
        room, actions, warnings = h.plan_scene(s, LIGHTS, ROOMS)
        self.assertEqual(room, "r1")
        by = {a["target"]["rid"]: a["action"] for a in actions}
        self.assertEqual(set(by), {"a", "b", "c", "d", "e", "f"})
        self.assertIn("gradient", by["c"])
        self.assertNotIn("gradient", by["a"])
        self.assertEqual(by["f"], {"on": {"on": True}})  # the plug: on/off only
        self.assertEqual(warnings, [])

    def test_missing_light_is_a_warning(self):
        s = json.loads((h.SCENES / "movie.json").read_text())
        _, _, warnings = h.plan_scene(s, LIGHTS[:2], ROOMS)
        self.assertTrue(any("Signe" in w for w in warnings))

    def test_dry_run_without_key_sends_nothing(self):
        import os
        os.environ.pop("HUE_KEY", None)
        self.assertEqual(h.main(["--dry-run", "--scene", "starfall"]), 0)


if __name__ == "__main__":
    unittest.main()
