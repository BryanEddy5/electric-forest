# Ceiling Light

**Status:** in the show; movement and ceiling colours approved for 1:24-1:50 of Moon Over Tacoma. **Version:** 1

Govee Uplighter H60B0, Bryan's "Baddie Lamp". Bryan: "There are 3 layers and each layer has its own zones".

## Place

- Right of the TV, by the plant
- Moved there from beside the couch, because the ceiling's different levels cast a shadow

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Ceiling projector (Govee calls it "ripple light") | unknown | ceiling, as a moving ripple | one colour for the lamp over the local network; on or off through the cloud | about 6 to 7 commands a second | not mapped |
| Halo (probably Govee's "side light") | probably 8 | direct, maybe the wall too | on or off through the cloud; zone colours probably cloud only | slow; not for beats | not mapped |
| Lower light (Govee's "bottom light") | unknown | to check | on or off through the cloud; the rest unknown | unknown | not mapped |

## Job in the show

- Ceiling: follows the song. Blue and cyan in quiet parts, rainbow at big moments
- Idea for the halo if it can only change slowly: hold the part's second colour and change at part boundaries

## Not used yet

- The halo's own zones
- The lower light
- The projector's zones, if it has any we can reach

## Settings and limits

- Pale colours and violet split into a rainbow in the lens. Use full blue and cyan for the blue look
- Colour drifts all the time, in small steps
- Big moments are sent 0.07 s early so it lands with the Tree Lamp
- It ignores the live stream the other two lamps use

## Feedback and history

- "Yes, looks good" for the movement
- Picked blue, with rainbow at big moments
- "many hard transitions in color": fixed in version 3, not yet confirmed by Bryan

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [x] List what the lamp reports: 8 segments (0-7) with colour and brightness, not said which layer; one on/off switch per layer. On today: ripple and side. Off: bottom
- [ ] Map each layer on its own
- [ ] Can the halo be set over the local network? Test it, don't assume
- [ ] Does a plain colour command change all three layers at once?
- [ ] Time a halo change through the cloud
- [ ] Bryan, from the couch, after dark

## Open questions

- Are the layers ceiling projector, halo and lower light?
- Ripple and side are switched on today. Does the one colour we send reach both?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: added what Govee's cloud lists for this lamp (read only).
