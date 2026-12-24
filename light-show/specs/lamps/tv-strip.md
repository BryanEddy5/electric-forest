# TV Strip

**Status:** owned, not set up: not on the Govee account or the network (checked 2026-12-24). **Version:** 2

Govee RGBIC Pro LED strip, 9.8 ft, H619Z.

## Place

- Along the back edge of the TV stand's top shelf, under the TV, stuck to the furniture, not the wall (placement guide, item 10). Not checked whether it is up yet

## Size and build

Looked up, not measured.

- Model H619Z, sold as H619ZAD1: from the order and the [store listing](https://www.target.com/p/-/A-86783742). The label on the strip is not read yet
- About 3 m and about 72 LEDs

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Strip | unknown | unknown | colour and brightness over LAN, claimed by a [public library](https://github.com/Galorhallen/govee-local-api/blob/develop/SUPPORTED_DEVICES.md), which gives no zone count; not tested | unknown | not mapped |

## Job in the show

- Glow behind the TV, joining Neon Willow (Tree Lamp) and Baddie Lamp (Ceiling Light)

## Not used yet

- Everything

## Settings and limits

- At most 3 flashes a second for all lights together. The strip is not a projector, so the limit applies
- Gentle only (slow drift and swells) until it is tested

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

- Is it stuck up and plugged in?
- Can each zone be set over LAN, and how many are there?
- What name does it get?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24, v2: model, spot from the placement guide, LAN support as claimed, and the check that it is not set up yet.
