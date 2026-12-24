# Glow Moss (TV Strip)

**Status:** in the show behind the TV, driven by its own program (2026-12-24). **Version:** 5

Govee RGBIC LED strip, 9.8 ft, H612F. Name in the Govee app: Glow Moss (Bryan, 2026-12-24). The id and file name keep the old words.

## Place

- **Behind the TV: its spot for good** (Bryan, 2026-12-24: "Yes, it's good there"). Backing still on, not stuck down yet
- Tried first, 2026-12-24: the back edge of the TV stand's top shelf (placement guide, item 10), behind the picture on the wall left of the TV wall, and behind the mirror. At the shelf its zones showed one by one; behind the picture and the mirror only its glow showed
- Behind the TV the home Mac camera sees none of its light, so its zones are not mapped there and the camera can't judge it: Bryan's eye is the check

## Size and build

Looked up, not measured.

- Model H612F, as the Govee account reports it. The [store listing](https://www.target.com/p/-/A-86783742) it was bought from says H619Z, which is wrong for this strip. The label is not read yet
- 9.8 ft (about 3 m), from the order. Number of LEDs unknown

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Strip | 7 seen of 10 sent (the Govee account claims 10, a [public library](https://github.com/Galorhallen/govee-local-api/blob/develop/SUPPORTED_DEVICES.md) 5) | direct, and the shelf under the TV | local control: each zone answers on its own | unknown | partly: zones 0 to 6 |

Zone map, home Mac camera facing the TV, 2026-12-24 (seen; the strip still lies loose with its backing on):

- 0: right end of the TV stand's top shelf
- 1 to 3: along the back edge of the shelf, right to left
- 3: left end of the shelf
- 4 to 6: down the stand's left leg. 6 is at the bottom edge of the picture, half seen
- 7 to 9: not seen. Most likely further down the left leg, below the picture. Count: unknown
- Each of 0 to 5 lights a small spot and nothing far from it. Red, green and blue come out as sent

## Job in the show

- Glow behind the TV, joining Neon Willow (Tree Lamp) and Baddie Lamp (Ceiling Light)
- Moves with the show by itself, from its own program in the private lab, not from the show's lamp list: while music plays it pulses on each bar of the song's beat map, down to 15% between bars, and moves on to the next colour each bar (songs with no beat map follow the Baddie Lamp's beat). Steady amber when the music stops, the relaxing scenes paint it, off for Lights off. Follows the room level by the time of day
- Bryan watched it behind the TV with this pulse and kept it (2026-12-24)

## Not used yet

- Everything

## Settings and limits

- Its own pattern changed up to about 4.5 times a second on camera (2026-12-24, auto exposure, other lamps on) and ignores the music. Set a steady colour instead
- Dancing trial: its colours move along the strip, one zone a bar, at one steady total light and with no saturated red, so it adds no flash. Replayed over the album with the lab's counters: 0.0 flashes and 0.0 red flashes in the worst second. That light is dimmer than full steady amber

## Feedback and history

- none yet

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [ ] Right light: a slow colour fade, and Bryan says which lamp moved (the camera saw the right strip move in the zone test; Bryan has not said)
- [ ] Control: colour, brightness and off, and it comes back after being unplugged
- [ ] Zones: one at a time, dim, forward and backward; count, order, position (0 to 6 done; 7 to 9 out of view)
- [ ] Speed: raise the update rate until it stutters
- [ ] Alone on the loop: 5 loops against the limits above
- [ ] With the approved lamps: balance and sync
- [ ] Stays out unless listed in `show_lights`, checked after a restart
- [ ] Bryan, from the couch, after dark

## Open questions

- Can each zone be set over LAN, and how many are there?
- Map zones 7 to 9 (out of the camera's view at the shelf; not visible behind the TV)

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24, v2: model (H619Z, wrong), spot from the placement guide, LAN support as claimed, and the check that it is not set up yet.
- 2026-12-24, v3: model corrected to H612F from the Govee account, zone counts as claimed, the spot it is tested in, and its own pattern over the flash limit.
- 2026-12-24, v4: named Glow Moss, LAN Control on, zones 0 to 6 mapped on camera.
- 2026-12-24: tried behind the picture; TV stand recommended.
- 2026-12-24: tried behind the mirror; on trial there, dancing without flashes.
- 2026-12-24, v5: behind the TV for good; moves with the show from its own program.
