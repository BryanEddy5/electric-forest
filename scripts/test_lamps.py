#!/usr/bin/env python3
"""Tests for lamps.py with no network: which lamp is which, the rows, the LedFx probe, changes and on-time.
Run: python3 scripts/test_lamps.py"""
import base64
import io
import json
import sqlite3
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamps as m  # noqa: E402

FOUND = {"id-w": {"sku": "H8072", "ip": "willow"}, "id-d": {"sku": "H16B0", "ip": "dusk"}}
PINS = {"Dusk Sprite": "id-d"}
ON = {"onOff": 1, "brightness": 100, "color": {"r": 255, "g": 146, "b": 40}}


def feed(ip, frames=0, active=False):
    return {"ip": ip, "active": active, "frames": frames, "rate": frames, "colour": "#010203"}


def by_name(rows):
    return {r["lamp"]: r for r in rows}


class ReadOnly(unittest.TestCase):
    def test_only_questions_are_sent(self):
        g = m.Govee.__new__(m.Govee)
        g.sock = mock.Mock()
        for cmd in ("turn", "brightness", "colorwc", "razer", "ptReal"):
            with self.assertRaises(ValueError):
                g.ask(("x", 1), cmd)
        g.sock.sendto.assert_not_called()
        g.ask(("x", 1), "devStatus")
        self.assertEqual(json.loads(g.sock.sendto.call_args[0][0]), {"msg": {"cmd": "devStatus", "data": {}}})

    def test_hue_is_only_read(self):
        bridge = mock.Mock()
        bridge.get.return_value = []
        m.read_hue(bridge)
        self.assertEqual({c[0] for c in bridge.method_calls}, {"get"})


class Rows(unittest.TestCase):
    def test_states(self):
        rows = by_name(m.govee_rows(FOUND, {"willow": ON}, PINS, {"govee-floor-lamp": feed("willow", 25, True)}))
        w = rows["Neon Willow"]
        self.assertEqual([w[f] for f in m.FIELDS], [True, True, 100, "#FF9228", "streaming"])
        self.assertEqual(rows["Dusk Sprite"]["online"], False)
        self.assertEqual(rows["Dusk Sprite"]["stream"], "not from LedFx")

    def test_ledfx_unread_leaves_stream_unknown(self):
        self.assertIsNone(by_name(m.govee_rows(FOUND, {}, PINS, None))["Neon Willow"]["stream"])

    def test_stream_to_an_old_address_is_flagged(self):
        rows = by_name(m.govee_rows(FOUND, {"willow": ON}, PINS, {"govee-floor-lamp": feed("old", 25, True)}))
        self.assertIn("another address", rows["Neon Willow"]["note"])

    def test_never_guesses_between_two_of_a_model(self):
        found = {**FOUND, "id-2": {"sku": "H16B0", "ip": "dawn"}}
        rows = by_name(m.govee_rows(found, {"dusk": ON, "dawn": ON}, {}, {}))
        self.assertIsNone(rows["Dusk Sprite"]["online"])
        self.assertNotIn("Govee H16B0 (1)", rows)
        rows = by_name(m.govee_rows(found, {"dusk": ON, "dawn": ON}, PINS, {}))
        self.assertTrue(rows["Dusk Sprite"]["online"])
        self.assertIn("Govee H16B0 (1)", rows)

    def test_address_from_ledfx_when_discovery_missed(self):
        firefly = next(x for x in m.LAMPS if x["lamp"] == "Firefly")
        self.assertEqual(m.locate(firefly, {}, {}, {"govee-new": feed("fly")})[0], "fly")
        self.assertIsNone(m.locate(firefly, FOUND, {}, {"govee-new": feed("willow")})[0])

    def test_hue(self):
        light = {"id": "l1", "owner": {"rid": "d1"}, "metadata": {"name": "Moonpetal"}, "on": {"on": True},
                 "dimming": {"brightness": 40.0}, "color": {"xy": {"x": 0.3, "y": 0.4}}}
        room = {"metadata": {"name": "Bedroom"}, "children": [{"rid": "d1"}]}
        link = {"owner": {"rid": "d1"}, "status": "connectivity_issue"}
        area = {"status": "active", "light_services": [{"rid": "l1"}]}
        row = m.hue_rows([light], [room], [link], [area])[0]
        self.assertEqual([row["room"], *(row[f] for f in m.FIELDS)], ["Bedroom", False, True, 40.0, "xy 0.300,0.400", "Hue sync"])

    def test_report_states_the_limit(self):
        text = m.report([{**m.blank("Bedroom", "Moonpetal"), "note": "not read"}], ["Hue: not read"])
        self.assertIn("Only a camera proves", text)
        self.assertIn("Bedroom: 1 lamps, 0 online, 0 on, 0 streaming, 1 not read", text)


class Probe(unittest.TestCase):
    def test_counts_frames_and_leaves_keys_behind(self):
        api = {"devices": {"devices": {"g": {"type": "govee", "config": {"ip_address": "a"}},
                                       "h": {"type": "hue", "config": {"username": "SECRET"}}}},
               "virtuals": {"virtuals": {"g": {"active": True}}}}
        event = json.dumps({"event_type": "visualisation_update", "vis_id": "g", "pixels": base64.b64encode(bytes([10, 20, 30] * 50)).decode()}).encode()
        stream = b"HTTP/1.1 101 Switching\r\nA: b\r\n\r\n" + (bytes([0x81, 126]) + struct.pack(">H", len(event)) + event) * 2
        sock = mock.Mock()
        sock.makefile.return_value = io.BytesIO(stream)
        with mock.patch("urllib.request.urlopen", lambda url, timeout: io.BytesIO(json.dumps(api[url.rsplit("/", 1)[1]]).encode())), \
                mock.patch("socket.create_connection", return_value=sock):
            out = m.ledfx_probe(1)
        self.assertEqual(out, {"g": {"ip": "a", "active": True, "frames": 2, "rate": 2, "colour": "#0A141E"}})


class Watching(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = m.open_db(Path(tmp.name) / "sub/lamps.db")
        self.addCleanup(self.db.close)
        self.w = m.Watch(self.db, "run1")

    def take(self, now, **state):
        return self.w.take([{**m.blank("Living room", "Firefly"), "online": True, **state}], now, f"t{now}")

    def test_first_reading_is_a_baseline_then_changes(self):
        self.assertEqual(self.take(0, power=True, brightness=50), [])
        self.assertEqual(self.take(10, power=True, brightness=50), [])
        self.assertEqual(self.take(20, power=False, brightness=50), ["t20  Firefly: power on -> off"])
        self.assertEqual(self.db.execute("SELECT at, old, new FROM changes WHERE field='power'").fetchall(), [("t0", None, "on"), ("t20", "on", "off")])

    def test_on_time_skips_gaps(self):
        self.take(0, power=True)
        self.take(10, power=True)
        self.take(20, online=False)
        self.take(100, power=True)
        self.take(105, power=False)
        self.take(115, power=False)
        self.w.save_on_time("t")
        self.assertEqual(self.db.execute("SELECT seen_seconds, on_seconds FROM on_time").fetchall(), [(25.0, 15.0)])
        self.assertIn("0:00:15", self.w.summary())

    def test_one_lost_answer_is_not_offline(self):
        self.take(0, power=True)
        self.assertEqual(self.take(1, online=False) + self.take(2, online=False), [])
        self.assertEqual(self.take(3, online=False), ["t3  Firefly: online yes -> no answer"])

    def test_append_only(self):
        self.take(0, power=True)
        for sql in ("DELETE FROM changes", "UPDATE changes SET new='x'"):
            with self.assertRaises(sqlite3.IntegrityError):
                self.db.execute(sql)

    def test_db_inside_the_repo_is_refused(self):
        with mock.patch("sys.stderr"), self.assertRaises(SystemExit):
            m.main(["watch", "--db", str(m.hue_apply.ROOT / "lamps.db")])


if __name__ == "__main__":
    unittest.main()
