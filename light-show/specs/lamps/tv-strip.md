# Glow Moss (TV Strip)

**Status:** named, on local control, zones partly mapped, not in the show (2026-12-24). **Version:** 4

Govee RGBIC LED strip, 9.8 ft, H612F. Name in the Govee app: Glow Moss (Bryan, 2026-12-24). The id and file name keep the old words.

## Place

- Along the back edge of the TV stand's top shelf, under the TV, stuck to the furniture, not the wall (placement guide, item 10)
- Now, being tested: laid there with the backing still on, its ends hanging down both sides of the stand (camera, 2026-12-24)
- Tried 2026-12-24: behind the picture on the wall section left of the TV wall, backing on, iPhone camera, music playing, in daylight
  - The zone test saw no zone above the room's own changing light. The strip is hidden, so only its glow on the wall shows
  - At full steady white its glow lit about 1.5% of the phone's picture above the room's own change (amber 0.6%, blue 0.4%)
  - Not a fair comparison with the TV stand: another camera, another light level, music on. The fair test is the same camera at both spots after dark, judged by Bryan
- Tried 2026-12-24: behind the mirror, home Mac camera, music playing. At full steady white its glow lit about 3% of the picture, along the mirror's edges
  - Brightness steps on steady amber: from Govee 20 and LedFx 0.3 up to Govee 100 and LedFx 1.0, the glow rose from about half to about 0.8 of the brightest moving light nearby (taken as Baddie Lamp's ceiling wash; the strip's own light reaches that area too, so the share is uncertain). Left at full
- **On trial now: behind the mirror** (Bryan, 2026-12-24: "test it dancing behind the mirror"). Not the final spot
- For moves along the strip, the TV stand is the only spot tried where its zones show one by one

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

## Not used yet

- Everything

## Settings and limits

- At most 3 flashes a second for all lights together. The strip is not a projector, so the limit applies
- Gentle only (slow drift and swells) until it is tested
- Its own pattern changed up to about 4.5 times a second on camera (2026-12-24, auto exposure, other lamps on), over the limit. Set a steady colour instead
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
- [ ] With the approved lamps: balance, sync, and 3 flashes a second at most for all together
- [ ] Stays out unless listed in `show_lights`, checked after a restart
- [ ] Bryan, from the couch, after dark

## Open questions

- Can each zone be set over LAN, and how many are there?
- Which spot does Bryan keep: behind the mirror (on trial), the TV stand or behind the picture?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24, v2: model (H619Z, wrong), spot from the placement guide, LAN support as claimed, and the check that it is not set up yet.
- 2026-12-24, v3: model corrected to H612F from the Govee account, zone counts as claimed, the spot it is tested in, and its own pattern over the flash limit.
- 2026-12-24, v4: named Glow Moss, LAN Control on, zones 0 to 6 mapped on camera.
- 2026-12-24: tried behind the picture; TV stand recommended.
- 2026-12-24: tried behind the mirror; on trial there, dancing without flashes.
