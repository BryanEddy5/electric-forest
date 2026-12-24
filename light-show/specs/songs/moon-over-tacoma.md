# Moon Over Tacoma

**Status:** 5 Parts approved. **Version:** 3. **Issue:** [#13](https://github.com/BryanEddy5/electric-forest/issues/13)

Targets for this song only. The limits every song keeps are in [`SPEC.md`](../../SPEC.md).

## Feel

In Bryan's words (2026-12-21):

- "A soft song like moon over tocoma should flow with smooth transitions and then key timing for more bigger transitions (amplitude & frequency)"
- "We probably want the colors not to contrast too hard in most situations"
- "the lights dancing should be based on the instrumentals, not voices"

From the album notes: Late-night melodic house: midnight blue and silver-blue moonlight with a sunset-amber glow, warm groove, one euphoric drop, calm bridge and outro.

**Signature:** Moonlight breaking into a rainbow.

## What the song was written to do

From the Suno style and section tags. It is what was asked for; the audio decides where they differ.

- Sound: shuffling drums, warm pulsing bass, airy pads, plucked guitar; slow builds that bloom
- Shape: one drop after chorus 1, then a bridge and a build into the final chorus
- Light idea: each lift blooms: brightness on the beat, rainbow easing in after
- Ending idea: settles with the beat

## Targets

- Type: flowing
- Colours: blue and cyan, rainbow at lifts
- Palette in the config: #0A1A4F, #A9C8FF, #00E5FF, #FF9329, #8A2BE2
- Peak brightness: 90%
- Lift at a big moment: 2x the level just before it
- Colours change: every 2 bars in lifts, 4 in rises in the main groove, half as often or less in quiet parts

- Ending: slow dim to a close (see "Endings" in `SPEC.md`)

## Measured facts

- Length: 4:06
- Tempo: 128.4 BPM listed, 130.4 in the beat map
- One bar: 1.86 s
- Beat map: clean

## Song map

Live settings on 2026-12-21, copied from `choreo/love-darts.json`. The config is what runs; update this table when it changes.

| Start | Part | Mode | Brightness | Movement | Colours change | Big moment |
|---|---|---|---|---|---|---|
| 0:00 | Intro glow | calm | 20% | 0.1 | every 8 bars |  |
| 0:19 | Intro 2 | calm | 22% | 0.12 | every 8 bars |  |
| 0:57 | Intro 3 | calm | 25% | 0.14 | every 8 bars |  |
| 1:10 | Intro 4 | calm | 28% | 0.16 | every 8 bars |  |
| 1:23 | Rise | groove | 40% | 0.25 | every 4 bars |  |
| 1:31 | Lift 1 | groove | 65% | 0.4 | every 2 bars | yes |
| 2:12 | Breakdown | calm | 25% | 0.15 | every 8 bars |  |
| 2:36 | Second rise | groove | 40% | 0.25 | every 4 bars |  |
| 2:51 | Peak | groove | 85% | 0.5 | every 2 bars | yes |
| 3:06 | Valley | calm | 25% | 0.12 | every 8 bars |  |
| 3:28 | Build | groove | 45% | 0.3 | every 4 bars |  |
| 3:35 | Final lift | groove | 90% | 0.5 | every 2 bars | yes |
| 3:57 | Outro | calm | 20% | 0.1 | every 8 bars |  |

## Settings by lamp, rise into the first lift

| Lamp | Rise (1:23) | Lift 1 (1:31) |
|---|---|---|
| Neon Willow (Tree Lamp) | steady glow 0.06, kept low so the lift reads | steady glow 0.38, sensitivity 0.3, blur 10, effect brightness 0.8 |
| Baddie Lamp (Ceiling Light) | 0.6 of the part's brightness, movement 0.4, dip to 0.15; blue and cyan | full part brightness; rainbow from the downbeat |
| Firefly (Table Lamp) | swell 0.21-0.27 over 4 bars | swell 0.24-0.36 over 4 bars, eases in over 1 s. Both are after the x 0.6 cut |

- The dip lasts about one beat (0.45 s).
- The Baddie Lamp's hit is sent 0.07 s early, so it lands with Neon Willow.

## What we learned on this song

- The lift reads because the part before it is low. Raising the lift alone did not work: the first try rose by only a third.
- More swing before the lift made the dip fail. A lower base worked.
- The opening is a third of the song. It needs small steps up, not one flat look.
- Blue parts need full blue and cyan. Pale blue and violet turn into a rainbow in the Baddie Lamp.
- The vocal range is filtered out, which also removes some keys and pads. Nobody has checked yet whether that hurts this song.

## Approved so far

- 2026-12-21, Neon Willow, 1:24-1:50: "Looks good"
- 2026-12-21, Baddie Lamp movement, same part: "Yes, looks good"
- 2026-12-21, Baddie Lamp colour: blue and cyan, rainbow at big moments
- Lamp sync at the first lift: median 31 ms, 4 of 5 loops within 100 ms, worst 101 ms (camera)

## Results

Part 1:24-1:50, 2026-12-21, 5 loops:

| Lamp | Dip (0.5x or lower) | Lift (2x or more) | Flips a second in Lift 1 | Source |
|---|---|---|---|---|
| Neon Willow | 0.38-0.41x | 2.47-2.62x | 1.20 | commands sent |
| Baddie Lamp | 0.38-0.50x | 2.82-3.62x | 0.02 | commands sent |
| Firefly | none, by design | none, by design | 0.28 | commands sent |

Flips are from the run before the 0.07 s lead was added. All pass. Bryan has approved Neon Willow and Baddie Lamp alone. He has watched full plays of all three in daylight and given feedback (`METRICS.md`), but has not approved the full song. Still open: Neon Willow at the Peak and Final lift, 2.9 and 2.3 flips a second against an aim of 2.

## Open questions

- Peak into Valley, the intro and the full song are still to be tuned.

## Version 3 (2026-12-21)

Why, in Bryan's words after the first full play: "the baddie lamp (floor lamp) seems to have many hard transitions in color".

- Baddie Lamp: stays on the ripple in blue and cyan all song, never the Aurora scene; colour drifts continuously (each fade lasts until the next change, eased); big moments ease into the rainbow over about 2 s; Peak and Final lift use cyan, blue and violet, no amber.
- Neon Willow: a steady glow at a quarter of the part's brightness in calm parts; Peak and Final lift use the approved Lift 1 settings.
- Second rise and Build: set up like Rise (low Neon Willow glow, Baddie Lamp at 0.6 of the part's brightness, deep dip).
- Firefly: its own swell range per part, inside the part's brightness; one swell rhythm for the whole song.
- Score: `choreo/drafts/moon-over-tacoma-v3.json` (now live in `choreo/love-darts.json`); version 2 kept in `choreo/drafts/moon-over-tacoma-v2-rollback.json`.

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21, v2: added Bryan's words, per-lamp settings, results and learnings. Reason: this song is the model for the recipe in `specs/RECIPE.md`.
- 2026-12-21, v3: smoother Ceiling Light colour, calm floor for the Tree Lamp, all three lifts set up like Lift 1 (Bryan: "the baddie lamp (floor lamp) seems to have many hard transitions in color").
- 2026-12-21: ending added, slow dim to a close. Reason: Bryan's request for soft songs.
- 2026-12-21: added the song's intended sound, shape, light idea and ending, from its Suno prompt.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
