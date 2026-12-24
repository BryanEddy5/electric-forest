# Stargazer

**Former name:** Star Projector. The file name and ids keep the old words.

**Status:** in Google Home as `Stargazer`, room `Living room`; not in the show. **Version:** 1

Govee Star Light Projector (H6093). Aurora and laser stars on the ceiling.

## Place

- "On the corner of the chaise couch pointing inwards at an angle" (Bryan, 2026-12-24)
- Not recorded: which corner of the chaise, the tilt, and which way "inwards" is beyond those words
- Not checked: whether the beam clears eye level. The rule under [Settings and limits](#settings-and-limits) still holds, and the laser label is still unread

## Size and build

Looked up, not measured.

- 0.15 x 0.16 x 0.22 m; the head pivots up and down ([Space.com](https://www.space.com/stargazing/astronomy-kit/govee-star-light-projector-review))
- Covers up to about 60 square metres, more than this ceiling

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Aurora | unknown | ceiling | on, off and brightness are likely; colour is unproven | unknown | not mapped |
| Laser stars | not zones: fixed points | ceiling | unknown | unknown | not mapped |
| Motors | 3, from the maker's page | turn the patterns | unknown | unknown | not mapped |

## Job in the show

- Accent: on for big moments only, at least 8 bars at a time

## Not used yet

- Everything, in the show. The Google Home themes only switch it on or off

## Settings and limits

- No beam at eye level for anyone lying, sitting or standing
- Laser class: one excerpt says Class 2. Check the label

Draft settings:

```json
{"job": "accent", "on": "big moments", "share": 0.3, "min_on_bars": 8}
```

## Feedback and history

- none yet

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [ ] Read the laser label and check every eye level first
- [ ] Right light: a slow colour fade, and Bryan says which lamp moved
- [ ] Control: colour, brightness and off, and it comes back after being unplugged
- [ ] Which of aurora, stars and motors answer on their own
- [ ] Alone on the loop: 5 loops against the limits above
- [ ] With the approved lamps: balance and sync; the other lamps stay at 3 flashes a second at most (Stargazer itself has no flash limit)
- [ ] Stays out unless listed in `show_lights`, checked after a restart
- [ ] Bryan, from the couch, after dark

## Open questions

- Does its aurora fight with the Baddie Lamp's (Ceiling Light) ripple? Try one at a time

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24: it is in Google Home, so no longer "arriving". Its spot, laser label and LAN control are not recorded.
- 2026-12-24: spot recorded, on the corner of the chaise couch, in place of the suggested one. Eye level is not checked and the laser label is still unread.
- 2026-12-24: the owner reports the laser label and where the beam lands are fine, so the voice themes may switch it on. The label's laser class was not passed on.
