# Baddie Lamp

**Former names:** Ceiling Light, "Uplighter". The file name and ids keep the old words.

**Status:** in the show; movement and ceiling colours approved for 1:24-1:50 of Moon Over Tacoma. **Version:** 2

Govee Uplighter H60B0. Bryan: "There are 3 layers and each layer has its own zones".

## Place

- Right of the TV, by the plant
- Moved there from beside the couch, because the ceiling's different levels cast a shadow

## Size and build

Looked up, not measured.

- 1.70 m tall, base 0.31 m across. The head tilts up to 30 degrees any way ([review](https://basic-tutorials.com/reviews/gadget-reviews/govee-uplighter-floor-lamp/), [review](https://the-gadgeteer.com/2025/09/01/govee-uplighter-floor-lamp-review-more-than-just-a-lamp/))
- Upper ripple lights the ceiling, middle ring lights sideways with 8 zones, lower light points straight down and is white only
- Only two layers can be lit at once; a third switches off the one lit longest ([owner tests](https://github.com/SamWiIIiams/govee-lan-bridge))
- Measure at home: height of each layer, where ring zone 1 is, ripple size on this ceiling

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Ripple (ceiling projector) | 1 colour, brightness, and its own speed | ceiling, moving pattern | local network, layer command | one change every 0.15 s | mapped 2026-12-21 |
| Side ring (halo) | 8, set by zone | direct, and the wall behind | local network, layer command | one change every 0.15 s | mapped 2026-12-21 |
| Lower light | white only, brightness | plant, wall and door | local network, layer command | one change every 0.15 s | mapped 2026-12-21 |

These come from other owners of the same model ([govee-lan-bridge](https://github.com/SamWiIIiams/govee-lan-bridge), [govee-local-api issue 296](https://github.com/Galorhallen/govee-local-api/issues/296)). Tested on this lamp 2026-12-21: colour, ring zones, lower light and switching all work. Ripple speed not tried.

- Never send a colour to the lower light, and keep whites between 2700 and 6500 K. Other owners report that either mistake can black the lamp out until a valid setting arrives.
- Only two layers can be on at once.
- Fast enough for cues and drifts, not for every beat on every zone.

## Job in the show

- Ceiling: follows the song. Blue and cyan in quiet parts, rainbow at big moments
- Ideas: the ripple's speed rises in builds; the ring holds the part's second colour and turns slowly, zone by zone

## Not used yet

- The halo's own zones
- The lower light
- The projector's zones, if it has any we can reach

## Settings and limits

- Pale colours and violet split into a rainbow in the lens. Use full blue and cyan for the blue look
- Colour drifts all the time, in small steps
- Big moments are sent 0.07 s early so it lands with Neon Willow (Tree Lamp)
- It follows the live stream when ripple and ring are on: 8 slots, the last one colours the ripple. The ring keeps up with 3 colour changes a second, about 0.14 s behind on camera; the show still uses plain commands
- The lower light is strong even at 5%

## Feedback and history

- "Yes, looks good" for the movement
- Picked blue, with rainbow at big moments
- "many hard transitions in color": fixed in version 3, not yet confirmed by Bryan

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [x] List what the lamp reports: 8 segments (0-7) with colour and brightness, not said which layer; one on/off switch per layer. On today: ripple and side. Off: bottom
- [x] Map each layer on its own
- [x] Layer commands: on and off, each ring zone, lower light brightness
- [ ] Ripple speed: today's value can't be read, so it can't be put back
- [x] A plain colour changes ripple and ring together
- [x] Two layers at most: a third switches off the one lit longest
- [ ] Bryan, from the couch, after dark

## Open questions

- Ring over the live stream: at least 3 colour changes a second. How fast is the ripple?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: added what Govee's cloud lists for this lamp (read only).
- 2026-12-21, v2: the three layers and their local commands, from other owners of this model.
- 2026-12-21: size and build added from published sources.
- 2026-12-21: mapped on camera. Ring zone 0 is on the right seen from the couch side, then clockwise from above; zone data in `lamps.json`.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
