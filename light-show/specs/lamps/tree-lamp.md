# Neon Willow

**Former names:** Tree Lamp, "Left Tree". The file name and ids keep the old words.

**Status:** in the show; one look approved for 1:24-1:50 of Moon Over Tacoma. **Version:** 1

Govee floor lamp H8072. A tall strip of light, seen mostly as a glow on the wall.

## Place

- Left of the TV, behind the plant
- Distance to the wall and height of the lit part: not measured

## Size and build

Looked up, not measured.

- About 1.47 m tall and 0.13 m wide at the base; 1,500 lumens for its near twin, the H6072
- One straight strip on one side of the pole, so it matters whether it faces the wall or the room
- Lit part, estimated from a manual drawing: starts about 0.26 m above the floor and is about 1.19 m long
- Measure at home: which way the strip faces, exact start and length, zone order

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Strip | at least 12, 0 at the floor, 11 just under the TV; the settings still say 10 | wall, partly direct | live stream through LedFx | about 30 a second sent; what the lamp keeps up with is not measured | mapped, order and height |

## Job in the show

- Beat: dips and lifts with the song
- Steady glow in quiet parts so it never goes black
- Next: light climbs it in builds, colour runs up from the base at a drop

## Not used yet

- Separate colours per zone. It gets close shades today
- Climb and run-up, waiting for the map

## Settings and limits

- Flips: 2 a second or fewer
- Dip to half or lower, lift at least 2x, for flowing songs
- Lift 1: glow 0.38, sensitivity 0.3, blur 10. Quiet parts: glow about a quarter of the part's brightness

- On trial since 2026-12-21, about: songs without a plan fill the lamp from the floor up as the music gets fuller (`calib/treefill.py`)

## Feedback and history

- "Looks good" for the lift, in daylight
- Version 3 play: 2.9 flips a second at the Peak and 2.3 in the Final lift, over the aim of 2

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [x] Map the zones: at least 12, bottom to top, not mirrored
- [ ] Set the zone count to match, and check the brightness stayed the same
- [ ] Three patterns: gradient, climb, run-up from the base
- [ ] Peak and Final lift at 2 flips a second or fewer
- [ ] Bryan, from the couch, after dark

## Open questions

- More than 12 zones?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: mapped on camera; zone data in `lamps.json`.
- 2026-12-21: size and build added from published sources.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
