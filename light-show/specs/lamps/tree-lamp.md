# Tree Lamp

**Status:** in the show; one look approved for 1:24-1:50 of Moon Over Tacoma. **Version:** 1

Govee floor lamp H8072. A tall strip of light, seen mostly as a glow on the wall.

## Place

- Left of the TV, behind the plant
- Distance to the wall and height of the lit part: not measured

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Strip | probably 8; the settings say 10, never checked | wall, partly direct | live stream through LedFx | about 30 a second sent; what the lamp keeps up with is not measured | not mapped |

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

## Feedback and history

- "Looks good" for the lift, in daylight
- Version 3 play: 2.9 flips a second at the Peak and 2.3 in the Final lift, over the aim of 2

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [ ] Map the zones: count, order, mirrored or not
- [ ] Set the zone count to match, and check the brightness stayed the same
- [ ] Three patterns: gradient, climb, run-up from the base
- [ ] Peak and Final lift at 2 flips a second or fewer
- [ ] Bryan, from the couch, after dark

## Open questions

- Is it 8 zones?
- Does zone 0 start at the top or the bottom?

## Change log

- 2026-12-21, v1: first version.
