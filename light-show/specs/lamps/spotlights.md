# Spotlights

**Status:** arriving. **Version:** 1

Govee Outdoor Spotlights 2, set of 4 (H7094). Narrow uplights.

## Place

- Suggested: balcony, at the outdoor tree

## Size and build

Looked up, not measured.

- Stake or wall mount. About 2.9 m of cable between lights, from one owner review
- Measure at home: beam angle and first cable

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Set | 4, probably one per light | the tree, seen through the glass | one colour for the set is likely; per light is unproven | unknown | not mapped |

## Job in the show

- Glow: a slow wash outside, behind the room

## Not used yet

- Everything: they have not arrived

## Settings and limits

- The power adapter is marked indoor use only
- Consider neighbours: dim, and off late at night

Draft settings:

```json
{"job": "glow", "segments": 4, "share": 0.3, "floor": 0.05, "flips_max": 0.5}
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

- Can each light have its own colour?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
