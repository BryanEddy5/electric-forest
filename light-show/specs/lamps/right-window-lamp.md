# Right Window Lamp

**Status:** arriving. **Version:** 1

Govee Floor Lamp 3 (H16B0). A 5 ft column of light. One of three.

## Place

- Suggested: right window corner, behind the tree

## Size and build

Looked up, not measured.

- 1.52 m tall, base 0.15 m across ([review](https://www.reviewed.com/home-outdoors/content/govee-floor-lamp-3-review))
- Lights front and back: 288 LEDs in the column, plus two rings of 48 and 60 LEDs in the base ([review](https://basic-tutorials.com/reviews/gadget-reviews/govee-floor-lamp-3-review/)). So it probably has three layers, not one
- Test on arrival: how the 17 zones split between the column and the rings

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Column | 17, from a project list, unproven | wall and direct | one colour over the local network is likely; per zone is unproven | unknown | not mapped |

## Job in the show

- Glow: slow swells, half a cycle after the left one

## Not used yet

- Everything: it has not arrived

## Settings and limits

- Up to 2,100 lumens, so start low
- Added after the lamps before it have passed

Draft settings:

```json
{"job": "glow", "segments": 17, "share": 0.4, "floor": 0.05, "flips_max": 0.5, "swell_bars": 8, "swell_offset_bars": 4}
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

- Can each zone be set live?
- Does Bryan agree with the spot?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
