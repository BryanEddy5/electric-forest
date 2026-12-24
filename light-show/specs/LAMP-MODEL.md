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

Bryan says the Baddie Lamp has 3 layers, each with its own zones. The mapping found them; only the ring has zones we can set.

The projector is special: its lens spreads each colour across the ceiling, and the pattern moves by itself. Map what area each zone lights, not a point.

## How to map a zone

1. Light one zone at a time, dim, everything else in that lamp dark. Forward, then backward.
2. From the camera: height in the lamp, side, and what surface it lights.
3. For zones that go round: a second view from another side, or Bryan's eyes on a slow chase, gives the angle and the turning direction.
4. Speed: raise the update rate until it stutters; note the last smooth one.
5. Lamp position: tape measure or the phone's Measure app: base to TV wall, base to TV centre, height of the lit part.

## What this makes possible

- One picture drawn in the room, not per lamp: a wave that passes left to right through every lamp in the right order.
- Moves in `MOVES.md` written once ("rise from the floor", "sweep left to right", "spiral") and worked out per zone from its place.
- A new lamp joins by adding its zones, with no song rewritten.

## Change log

- 2026-12-21: first draft.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24: added Dusk Sprite to "What we know per lamp".
