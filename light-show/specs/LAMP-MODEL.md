# Lamp model: lamp, layer, zone, position

Bryan, 2026-12-21: "Layer, zone, position / 3d orientation for each zone in each layer". Draft, not read by the helper yet.

## The smallest unit

A **zone** is the smallest part of a lamp we can give its own colour. Every look is a colour and a brightness per zone over time. So the map is:

**room > lamp > layer > zone**

A zone needs four things before we can design with it:

1. **Address:** how to reach it (lamp, layer, number).
2. **Place:** where it is in the room, and which way it points.
3. **Seen as:** what the eye sees. A zone can light a shade, a wall or the ceiling, and that lit area is what counts, not the LED.
4. **Speed:** how often it can change. A zone that can only change every few seconds can't follow a beat, however well it is mapped.

## Room coordinates

- Origin: the floor under the centre of the TV. Units: metres.
- `x`: to the right, facing the TV. `y`: from the TV wall towards the couch. `z`: up.
- `aim`: where the zone points: `right`, `left`, `up`, `down`, `to-room`, `to-wall`, or a direction `[x, y, z]`.
- `around`: for zones that go round a lamp, the angle in degrees seen from above. 0 points at the couch, and it counts clockwise.
- Every value is marked `measured`, `seen` (camera), `estimate` or `unknown`. Never fill in an unknown with a guess.

## One zone, as data

```json
{
  "lamp": "table-lamp", "layer": "body", "zone": 4,
  "place": {"x": null, "y": null, "z": null, "height_in_lamp": 0.21, "around": null, "from": "seen"},
  "aim": "left",
  "seen_as": "direct",
  "control": {"path": "stream", "max_hz": null, "from": "unknown"},
  "colour": "rgb",
  "notes": "side seen by the camera: left or front"
}
```

- `seen_as`: `direct` (you look at it), `wall`, `ceiling`, `floor`.
- `path`: `stream` (live, many times a second), `lan` (whole lamp or layer), `cloud` (slow), `plug` (on or off).

## What we know per lamp

| Lamp | Layer | Zones | Order | Seen as | Control | Status |
|---|---|---|---|---|---|---|
| Firefly (Table Lamp) | Body | at least 20 | roughly bottom to top, not steady; sides alternate in pairs | direct | stream | height mapped; angle round the lamp unknown |
| Neon Willow (Tree Lamp) | Strip | at least 12 | 0 at the floor, 11 just under the TV | wall | stream | order and height mapped |
| Baddie Lamp (Ceiling Light) | Ripple (ceiling projector) | 1 | - | ceiling | lan, or slot 8 of the stream | mapped |
| Baddie Lamp | Side ring (halo) | 8 | 0 on the right from the couch, then clockwise from above | direct, and the wall behind | lan or stream | mapped |
| Baddie Lamp | Lower light | 1, white only | - | plant, wall and door | lan | mapped |
| Dusk Sprite | Body | 17 | 0 at the top, 16 at the floor, evenly spaced | unknown | local control; speed unknown | order and height mapped |
| Glow Moss (TV Strip) | Strip | 7 seen of 10 sent | 0 at the right end of the TV stand's top shelf, along it to the left, then down the left leg | direct, and the shelf | local control; speed unknown | 0 to 6 mapped; 7 to 9 out of view |

Bryan says the Baddie Lamp has 3 layers, each with its own zones. The mapping found them; only the ring has zones we can set.

The projector is special: its lens spreads each colour across the ceiling, and the pattern moves by itself. Map what area each zone lights, not a point.

## How to map a zone

1. Light one zone at a time, dim, everything else in that lamp dark. Forward, then backward.
2. From the camera: height in the lamp, side, and what surface it lights.
3. For zones that go round: a second view from another side, or Bryan's eyes on a slow chase, gives the angle and the turning direction.
4. Speed: raise the update rate until it stutters; note the last smooth one.
5. Lamp position: tape measure or the phone's Measure app: base to TV wall, base to TV centre, height of the lit part.

## Zone spec for a new lamp

Each zone has one entry in [`lamps.json`](lamps.json), in the shape above. Onboarding needs these per lamp:

| Field | Meaning | Allowed when not tested |
|---|---|---|
| zone count | how many zones answer, not what the box says | no |
| order | where zone 0 is and which way the numbers run | no |
| place | height, side or angle of each zone | `unknown` |
| seen as | direct, wall, ceiling or floor | `unknown` |
| control | path and fastest smooth rate | `unknown` |
| colour | rgb or white, and whether red, green and blue come out as sent | no |

## Discovery and smoke test

Run it when a lamp is onboarded, and again after a firmware update, a move or a change to how it is controlled.

Rules for every step: only the tested lamp leaves the show, the level is dim, each frame holds for at least 1 second, so no step can go over 3 flashes a second, the camera is used only on Bryan's word, and the lamp goes back to what it was doing even if a step fails.

| Step | Do | Passes when |
|---|---|---|
| 1. Reach | read the lamp's state without changing it | it answers with its model |
| 2. Count | all zones on, then all off; then try one zone past the expected count | the count is found and written down |
| 3. Chase | one zone at a time, forward then backward | each zone lights, and both passes agree |
| 4. Isolation | read the chase frames | only the addressed zone lights; bleed is noted |
| 5. Colour | red, then green, then blue on all zones | each colour shows as sent |
| 6. Restore | hand the lamp back | it returns to its earlier state |

Each step is `pass`, `fail` or `unknown`; `unknown` is never counted as a pass. Record the run as the [skill](../../skill/electric-forest/SKILL.md#record-every-run-baselines) sets out.

The lab's `choreo/lightmap.py` does the dim chase, forward only, and records each zone's height. The count probe, the backward pass, the colour check and the pass or fail report are not built yet.

## What this makes possible

- One picture drawn in the room, not per lamp: a wave that passes left to right through every lamp in the right order.
- Moves in `MOVES.md` written once ("rise from the floor", "sweep left to right", "spiral") and worked out per zone from its place.
- A new lamp joins by adding its zones, with no song rewritten.

## Change log

- 2026-12-21: first draft.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24: added Dusk Sprite to "What we know per lamp".
- 2026-12-24: added the zone spec for a new lamp and the discovery and smoke test.
- 2026-12-24: added Glow Moss (TV Strip) to "What we know per lamp".
