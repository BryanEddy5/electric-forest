# Light show spec

What the show must do, and how we decide it passes. `CLAUDE.md` holds the rules, `HANDOFF.md` what is live. First written 2026-12-21 while tuning "Moon Over Tacoma".

## Goal

- Misses must be too small for a person to notice (Bryan, 2026-12-21: "We need to have some tolerance for error. It shouldn't be human perceptible").
- **Bryan's eyes from the couch decide.** The numbers below only say when a piece is ready for him to judge. If they disagree with him, he wins.
- The numbers are working limits, not proven limits of human perception. Change them when his eyes say so, and log it at the bottom.

## How a check passes

- Measure 5 loops of the part being tuned.
- A per-loop target passes when at least 4 of 5 loops meet it and the fifth is close. No new build for a near miss.
- Say for each number whether it is **commands sent** (helper log, `uplighter.csv`, LedFx feed) or **light seen** (camera).

## Targets

### Sync between lamps (light seen)

Gap between Neon Willow (Tree Lamp) and the Baddie Lamp (Ceiling Light) at a big moment, either way:

- median 50 ms or less
- at least 4 of 5 loops at 100 ms or less
- no loop over 150 ms

The camera resolves about 33 ms. Don't tune finer than one or two frames.

### Light against sound

- Aim: light no more than 125 ms before the sound and no more than 45 ms after it (late light is noticed sooner; research in `specs/METRICS.md`).
- Not measured yet. The current figure is an estimate from the speaker's reported Bluetooth delay (about 228 ms).
- LedFx `delay_ms` is Bryan's call.

### Flicker (commands sent)

A flip is a brightness change of 10% or more.

- **There is no flash limit**, on any lamp or colour (Bryan, 2026-12-24: "Remove it completely", after being told what the limit was for). No build, plan or test fails for its flash count.
- Fast flashing, red above all, can trigger a seizure in a person with photosensitive epilepsy, and some people don't know they have it. Tell guests before the show runs.
- The numbers below are taste, not safety: what Bryan has liked so far. A livelier version may go past them when Bryan likes it by eye.
- Neon Willow and Baddie Lamp: 2 a second or less
- Firefly (Table Lamp): 0.5 a second or less; it is always the calmest lamp
- Beat pulses outside big moments: under 10% in every song, until Bryan decides whether bouncy and heavy songs may pulse more

### Big moments (commands sent)

Neon Willow and Baddie Lamp, at each lift:

- Dip just before: half the level before it, or lower
- The second after the downbeat: at least 2x the second before the dip
- Full level within 100 ms of the downbeat

Firefly has no dip and no hit. It eases in over about 1 s.

### Brightness across the song

- Each period of the song sets its own brightness; the live mood detector never does.
- The lifts are the brightest periods. Breakdown and Valley are dimmer than the period before them.
- No lamp in the show goes fully dark, with two exceptions: the end of a soft song ("Endings"), and the silence just before a drop in the songs written with one (Magic, Butterflies and Bass, Heavy).
- Outside big moments, brightness never moves more than 10 points in 100 ms.
- Judge brightness levels after dark, by eye. The camera's exposure can't be locked, so it is not a brightness meter.

### Endings

Bryan, 2026-12-21: "I would think one thing ok the softer songs when they come to an end that we slowly dim to close" and "The dim should match the beat and match the closing out".

- Applies to soft songs: Sweet Dreams, Soft Blankets, Slow Dance, Sunday Morning and Moon Over Tacoma (he called it "a soft song").
- **Follows the song's own close.** The fade starts where the song starts winding down and is shaped by how its loudness falls, not by a fixed time. If the music swells once more, the lights hold; they don't rise again.
- **Moves with the beat.** Each fall lands on a downbeat, or every second one in slow songs, and eases down over most of the bar, like a breath out. It should feel like it is settling with the beat, not stepping.
- If the drums stop before the end, the lights stop following the beat and glide down with the last notes.
- No beat flashes. Colour settles slowly on the song's deepest shade.
- **The song's close decides the timing.** Lamps close in turn, each on a downbeat. Default order when the music allows it: Baddie Lamp, Neon Willow, Firefly. Firefly is always last, or level with the last lamp, never before the others.
- The last light goes with the last sound. This is one of the two exceptions to "no lamp goes fully dark".
- The next song, or a repeat, starts from dark and rises over about 4 s.
- Other songs end their own way: a held glow or a clean stop on the last hit.

Check: brightness never rises during the ending; every fall starts within 50 ms of a downbeat while the drums play; each fall lasts at least half a bar; the lamps are out within 1 s of the last sound.

### Colour

- Colour steps land on a downbeat, evenly spaced in bars: every 2 bars in lifts, 4 in rises and builds, 8 in calm periods.
- Close colours most of the time, strong contrast only at big moments.
- Ceiling, Moon Over Tacoma: blue and cyan, with rainbow in Lift 1, Peak and Final lift (Bryan's pick, 2026-12-21). Pale colours and violet split into a rainbow in the lamp's lens, so leave them out of the blue parts.

### Colour smoothness (commands sent; Baddie Lamp)

- Colour is always drifting in a scored song: each fade lasts the whole gap to the next change (about 3.7 s in lifts, 7.5 s in rises, 8 bars in calm parts), eased at both ends. Target: moving at least 80% of the time.
- No single colour command more than 15 summed RGB from the one before; commands about 6-7 a second while fading.
- Big moments: brightness hits on the beat; colour eases into the rainbow over about 2 s.
- No cloud scene switches in a scored song (0); calm parts stay on the ripple in blue and cyan.
- Lift palettes move between neighbouring colours (cyan, blue, violet); the lens makes the rainbow.

### Beat map (offline)

- Moon Over Tacoma: every bar 1.7 to 2.0 s, and every period starts on a downbeat.
- Other songs: every bar within 10% of that song's median bar, or the exception explained.

## Lights

This table says where the show's lamps stand today, their role and their LedFx id. Names, former names and models are owned by [`specs/LAMPS.md`](specs/LAMPS.md) and repeated here for reading; where they differ, that file wins. The placement guide stays the source for the planned layout and shopping; where the two differ, fix the guide.

Use these names in notes and messages. Ids, file names, code and LedFx's display names keep the old words for now. Left and right are as seen facing the TV. Positions as of 2026-12-21.

| Name | Model | Where it stands | Role | LedFx id |
|---|---|---|---|---|
| **Neon Willow** (was Tree Lamp) | Govee floor lamp H8072 | Left of the TV, behind the plant | Glows on the wall, dips and lifts with the song | `govee-floor-lamp` |
| **Baddie Lamp** (was Ceiling Light) | Govee Uplighter H60B0 | Right of the TV, by the plant | Throws the moving pattern on the ceiling | `govee-floor-lamp-2` (driven by the helper over LAN) |
| **Firefly** (was Table Lamp) | Govee H8022 (read from the lamp, 2026-12-21) | Left side by the window, next to the gold lamp | Slow, calm swells; no beat hits | `govee-new` |
| **Dusk Sprite** | Govee Floor Lamp 3 H16B0 | Right of the TV as seen from the couch, behind the olive tree, by the open door | Slow colour drift and a 4-bar swell; no beat hits | `govee-dusk-sprite` |
| **Bedroom Lamp** | Philips Hue Signe floor lamp | Bedroom | Not in the show: steady deep green, 5% | `hue-electric-forest` |

Old names, don't use: "Tree Lamp" and "Left Tree" (now Neon Willow), "Ceiling Light" and "Uplighter" (now Baddie Lamp), "Table Lamp" (now Firefly), "Star Projector" (now Stargazer), "Right Tree" (the Hue, now the Bedroom Lamp; for a while also Firefly).

- In the show: Neon Willow, Baddie Lamp and Firefly, listed in `show_lights`.
- Never the Bedroom Lamp. Check before and after every helper restart that its LedFx virtual is inactive and its Entertainment stream is off.
- The Baddie Lamp moved from beside the couch to the right of the TV on 2026-12-21, because the ceiling's different levels cast a shadow (Bryan).
- When a light moves, update this table in the same step and redo the camera regions.

## LED maps (light seen by the couch camera)

### Firefly, mapped 2026-12-21

- Model H8022. 20 segments addressed (0-19), all light up, none dark, none an exact repeat. More than 20 was not tried, so 20 is a working count, not a proven one.
- Order: roughly bottom to top, but not steady: in the measured heights zone 3 sits far too high for its number, and 19 sits below 18 (`specs/lamps.json`). Settle this before building a climb from zone numbers.
- Around the lamp: sides alternate in pairs, about 4 segments a turn. Left or front: 1, 4, 5, 8, 9, 12, 13, 16. Right, towards the gold lamp: 0, 3, 6, 7, 10, 11, 14, 15, 18. Spread or unclear: 2, 17, 19.
- Not known: whether it is a true spiral or a zigzag, and which way it turns. The camera sees one side only.
- Repeatable: 19 of 20 segments looked the same in the second, reversed pass (match 0.96-0.99). Segment 0 was seen once; the recording ended before its second turn.
- The shade spreads each segment over about a third of the lamp's height.
- Update limit: not measured. LedFx sends it 20 zones since 2026-12-21.
- Data, picture and script: `calib/map_table_1/` (`sheet.png`; `analyze.py` runs from that folder).

Each light has its own spec in [`specs/lamps/`](specs/lamps/README.md).

### Neon Willow and Baddie Lamp, mapped 2026-12-21

- **Neon Willow:** 12 segments tried, all light up, each a separate step up the wall. 0 is at the floor, 11 just under the TV. Not mirrored. More than 12 not tried. LedFx still sends 10.
- **Baddie Lamp, three layers,** each switched and set over the local network:
  - Ripple: the moving pattern on the ceiling. Follows its own colour and the plain one.
  - Ring: 8 zones, each on its own. 0 is on the right (seen from the couch side), then towards the room, left, and round the back.
  - Lower light: warm white, lights the plant, wall and door. Already strong at 5%.
- A plain colour changes the ripple and the ring together. That is what the show sends today.
- Two layers at most: switching on a third switched off the one that had been on longest.
- **It does follow the live stream** with ripple and ring on: 8 slots. The first ones light parts of the ring in order, and the ripple took the colour of the last one. This corrects the earlier note that it ignores the stream.
- **Speed (ring, seen):** it follows colour changes at 3 a second with about three quarters of the size it shows at one every 2 s, about 0.14 s behind, camera delay included. Faster was not tried. The ripple's speed was not measured.
- Pictures and script: `calib/map_tree_ceiling_1/`.

## Lights arriving

Type, suggested spot, draft settings and first test for each: [`specs/ARRIVING-LIGHTS.md`](specs/ARRIVING-LIGHTS.md).

Not in the show until each passes its own test and Bryan says yes. Names and spots are suggestions. Wi-Fi control is unverified for all of them.

**Three Floor Lamp 3s in all, not four** (2026-12-24): one is [Dusk Sprite](specs/lamps/dusk-sprite.md), already placed. Two are left, [Dawn Sprite](specs/lamps/dawn-sprite.md) included, and their spots are not decided. The Couch, Left Window and Right Window entries are only suggestions, and which of them Dusk Sprite takes the place of is not assigned.

Stargazer is already in Google Home (2026-12-24), but not tested for the show.

| Name | Model | Planned job |
|---|---|---|
| **Couch Lamp** | Govee Floor Lamp 3 (H16B0) | beat |
| **Left Window Lamp** | Govee Floor Lamp 3 (H16B0) | glow |
| **Right Window Lamp** | Govee Floor Lamp 3 (H16B0) | glow |
| **Stargazer (Star Projector)** | Govee Star Light Projector (H6093) | accent; no beam at eye level |
| **Vine Lights** | 2 Twinkly Dots | glow |
| **Mirror Ball** | Eliminator M502EL kit on a smart plug | accent; on, off and speed only |
| **Spotlights** | 4 Govee Outdoor Spotlights 2 | to settle |
| **Bedroom Projector** | Govee Galaxy Light Projector 2 Pro | never in the show |

Jobs: beat = dips and lifts; glow = slow swells; accent = on only at big moments.

Test for each: right light, control and reconnect, alone (5 loops), together with the passed lights, stays out unless listed in `show_lights`, then Bryan's eyes after dark.

## Songs

Each song has its own spec in [`specs/songs/`](specs/songs/README.md). A song's targets overrule the general lift and colour-pace targets above; the flicker, sync and never-dark limits always hold.

## Change log

- 2026-12-21: first version. The sync limit went from 80 ms on every loop to the tolerance above.
- 2026-12-21: added the Lights table with one name per light and current positions.
- 2026-12-21: added the arriving lights and one spec per song.
- 2026-12-21: "Baddie Lamp" is Bryan's own name for the Ceiling Light; both names are fine.
- 2026-12-21: added Colour smoothness after Bryan's "the baddie lamp (floor lamp) seems to have many hard transitions in color" on the first full play.
- 2026-12-21: light against sound aim changed from 0-40 ms after to 125 ms before through 45 ms after, from the threshold research.
- 2026-12-21: soft songs dim slowly to a close (Bryan).
- 2026-12-21: endings follow the beat and the song's own close, instead of one straight fade (Bryan).
- 2026-12-21: arriving lights now have their own spec.
- 2026-12-21: one spec per light added.
- 2026-12-21: Endings: the song's own close now outranks the lamp order; the Table Lamp stays last or level with the last. Reason: Soft Blankets swells just before its end, and Bryan asked for the dim to "match the closing out".
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-23: LedFx's display names no longer follow the show's names. They keep the old words for now.
- 2026-12-24: added Dusk Sprite to the Lights table.
- 2026-12-24: noted that Stargazer is in Google Home, and linked Dawn Sprite's page.
