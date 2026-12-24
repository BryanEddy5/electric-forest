# Dawn Sprite

**Status:** not here yet, arrives 2026-12-27. **Version:** 1

Govee Floor Lamp 3 (H16B0), the same model as [Dusk Sprite](dusk-sprite.md). Id `dawn-sprite`. It has no LedFx id yet. Nothing on this page is measured on this lamp.

## Place

- Not decided

## Zones

- Unknown until it is mapped. Dusk Sprite, the same model, has 17: zone 0 at the top, zone 16 at the floor.

## Job in the show

- Planned: mirror Dusk Sprite, upside down (its bottom zone takes the colour of Dusk Sprite's top zone). Not in the show until it passes its tests and Bryan says yes.

## Settings and limits

- Dusk Sprite's limits apply from the start: never dance, strobe or kick it. Making Dusk Sprite dance went over 3 flashes a second.
- A static colour from a Google Home theme is the only planned use before the tests.

## When it arrives

The steps and their "passes when" lines are in [`ONBOARDING.md`](../ONBOARDING.md). Don't add any of the lines below before the lamp is here: a theme that names a missing device fails Validate.

- [ ] Steps 1 to 3: check the model is H16B0, label it, name it `Dawn Sprite` in Govee Home, set its room, turn on LAN Control, check Google Home. Record its spot above.
- [ ] Step 5: map the zones one at a time, forward then backward, on camera. Then add the [zone lines](#zone-lines-for-lampsjson).
- [ ] Step 6: test flash safety with every other light in use.
- [ ] Step 7: add the [theme lines](#theme-lines), then Validate, Save and try each phrase on camera.
- [ ] Steps 8 and 9: the show test, then the guide and walkthrough.
- [ ] Update this page, its rows in [`LAMPS.md`](../LAMPS.md) and the [lamp list](README.md), and its status row in `ONBOARDING.md`.

### Theme lines

Add this line straight after every `Dusk Sprite` line, so both lamps get the same colour, brightness and off. It assumes the room is `Living room`; change it if step 2 says otherwise.

```yaml
          - Dawn Sprite - Living room
```

| File | Times to add it |
|---|---|
| [`all-off.yaml`](../../../google-home/all-off.yaml) | 1 |
| [`bass-canopy.yaml`](../../../google-home/bass-canopy.yaml) | 2 |
| [`electric-forest.yaml`](../../../google-home/electric-forest.yaml) | 2 |
| [`living-room-only.yaml`](../../../google-home/living-room-only.yaml) | 13 |
| [`movie.yaml`](../../../google-home/movie.yaml) | 2 |
| [`sherwood-dusk.yaml`](../../../google-home/sherwood-dusk.yaml) | 2 |
| [`starfall.yaml`](../../../google-home/starfall.yaml) | 2 |
| [`wind-down.yaml`](../../../google-home/wind-down.yaml) | 2 |

### Zone lines for lamps.json

Copied from Dusk Sprite's zones, not measured. Add them to `zones` in [`lamps.json`](../lamps.json), after Dusk Sprite's zone 16 (put a comma after that entry), only once the camera pass is done. For each zone the camera confirms, set `lit` to `true` and `from` in `place` to `"seen"`. Correct any that differ, and add or drop zones if the count is not 17.

```json
{"lamp": "dawn-sprite", "layer": "body", "zone": 0, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 1.0, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 1, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.94, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 2, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.88, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 3, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.81, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 4, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.75, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 5, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.69, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 6, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.62, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 7, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.56, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 8, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.5, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 9, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.44, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 10, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.38, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 11, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.31, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 12, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.25, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 13, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.19, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 14, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.12, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 15, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.06, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null},
{"lamp": "dawn-sprite", "layer": "body", "zone": 16, "place": {"x": null, "y": null, "z": null, "around": null, "height_in_lamp": 0.0, "from": "estimate"}, "aim": null, "side_seen": null, "lit": null, "seen_as": null, "control": {"path": null, "max_hz": null, "from": "unknown"}, "colour": "rgb", "passes_agree": null, "facing": null}
```

## Change log

- 2026-12-24, v1: first version, before the lamp arrived.
