# Vine Lights

**Status:** arriving. **Version:** 1

Twinkly Dots, two sets. A string of small colour points.

## Place

- Suggested: curtain track and TV console

## Size and build

Looked up, not measured.

- The placement guide lists two 60-LED USB strings. Their size is not looked up yet
- For comparison only: the common 200-light set is 10 m lit, one light every 5 cm, with a 2.5 m lead

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| String | 2 strings of 60 by the guide; confirm by reading the lights | direct points | live over the local network, through a small bridge we would write | unknown | not mapped |

## Job in the show

- Glow, with sparkle at big moments

## Not used yet

- Everything: they have not arrived

## Settings and limits

- Each point is a zone, so a point's place on the wall must be mapped by camera

Draft settings:

```json
{"job": "glow", "share": 0.3, "floor": 0.05, "flips_max": 0.5, "sparkle": "big moments"}
```

## Feedback and history

- none yet

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [ ] Right light: a slow colour fade, and Bryan says which lamp moved
- [ ] Control: colour, brightness and off, and it comes back after being unplugged
- [ ] Zones: one at a time, dim, forward and backward; count, order, position
- [ ] Speed: raise the update rate until it stutters
- [ ] Alone on the loop: 5 loops against the limits above
- [ ] With the approved lamps: balance, sync, and 3 flashes a second at most for all together
- [ ] Stays out unless listed in `show_lights`, checked after a restart
- [ ] Bryan, from the couch, after dark

## Open questions

- Which model and how many points?
- Where should they hang?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
