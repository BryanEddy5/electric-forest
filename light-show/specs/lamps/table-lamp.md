# Firefly

**Former name:** Table Lamp. The file name and ids keep the old words.

**Status:** in the show; brightness improved, not final. **Version:** 1

Govee H8022. A small lamp you look straight at, so it looks stronger than its number.

## Place

- Left side by the window, next to the gold lamp

## Size and build

Looked up, not measured.

- About 0.21 m tall and 0.11 m across (one store listing)
- 500 lumens is stated for a sister model, not this one
- Measure at home: lit height, and how the zones wrap round it

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Body | at least 20, 0 at the bottom, 19 at the top | direct | live stream through LedFx | not measured | height mapped; angle round the lamp unknown |

## Job in the show

- The calmest lamp: slow swells, no beat hits
- Next: a slow spiral or climb through every part

## Not used yet

- Separate colours per zone in a song: LedFx sends 20 zones since 2026-12-21, but the song still paints them all one colour
- Spiral, climb and gradient, being built as test patterns

## Settings and limits

- Flips: 0.5 a second or fewer
- Level: 0.6 of what the part asks for, in every song
- Level against Neon Willow (Tree Lamp) in quiet parts: about 0.6 to 2.5 times, to confirm
- More zones must not make it brighter

## Feedback and history

- "flickering a lot": taken out of the beat
- "doesn't appear to be doing anything": it was dark blue and too dim
- "a little bright": cut to 0.6
- "Looks better", in daylight

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [x] Set 20 zones: light beside the lamp changed by about 1% or less (camera); Bryan's eyes pending
- [x] Gradient, 24 s a slide: "Looks good, show the next one"
- [x] Climb, 15 s: "Looks good, show the spiral"
- [ ] Spiral A, 8 s a turn: not accepted, "Too subtle", he can't tell what the colour does
- [x] Swirl (`calib/swirl.py`): four colours run from top to bottom, one band every 9 s, the two sides half a turn apart, steady level 0.12: "The table lamp looks great"
- [ ] Which way the spiral turns
- [ ] Speed limit
- [ ] Bryan, from the couch, after dark

## Open questions

- A true spiral or a zigzag?
- More than 20 zones?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: 20 zones live in LedFx; zone data in `lamps.json`. Test patterns shown in blue and cyan, not in any song.
- 2026-12-21: size and build added from published sources.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
