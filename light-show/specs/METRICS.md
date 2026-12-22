# Metrics and lamp history

How we judge a look, and what happened to each lamp over time. First version 2026-12-21. Thresholds marked *guess* wait for the research and Bryan's feedback.

## Three kinds of evidence, never mixed

1. **Setting:** what the config asks for.
2. **Sent:** what the program sent (LedFx feed, `uplighter.csv`).
3. **Seen:** the camera (timing, movement and which lamp only; its exposure moves) and Bryan's eyes.

Bryan's feedback is the outcome. The metrics exist to explain it and predict it.

## Metrics, per lamp and per part of the song

| Metric | How | Catches | Threshold |
|---|---|---|---|
| Level | mean of the sent luminance | too bright, too dim | per lamp, *to learn* |
| Floor | 10th percentile | goes dark | above 0.05, *guess* |
| Swing | 90th minus 10th percentile | too strong, too flat | by song type, *to learn* |
| Flips | changes of 10% or more a second | flicker | 2; Table Lamp 0.5; never 3 |
| Lift | second after a big moment / second before the dip | weak or harsh moments | the song's target |
| Colour step | largest single jump, summed RGB | hard transitions | 15 until the check uses Lab: lightness 1, colour 5 per update |
| Colour moving | share of time the colour is changing | stop and go | 80% or more, *guess* |

## Metrics for the whole room

| Metric | How | Catches | Threshold |
|---|---|---|---|
| Balance | Table Lamp level / Tree Lamp level | one lamp stands out | *to learn*; 4x and more came with "a little bright" |
| Arc | brightest quiet part / dimmest big moment, per lamp | song feels flat or backwards | below 1 |
| Lamp sync | gap at a big moment, on camera | lamps not together | `SPEC.md` |
| Light against sound | not measured yet | feels late | 125 ms early to 45 ms late |

## Feedback scale

After a play, for each lamp: brightness, movement, colour. Each gets -2 (far too little), -1, 0 (just right), +1 or +2 (far too much). His own words are always kept beside the number. Only code a number from words when it is clear, and mark it "coded".

## Rule for a change

Feedback -> check the recording -> name the cause (confirmed or guess) -> write the prediction -> change one thing -> measure -> ask again. Record all of it below.

## What the first full play showed (version 2, sent)

Mean level by part. Quiet parts are dim by design; the Table Lamp was not.

| Part | Tree Lamp | Table Lamp | Table / Tree | Ceiling Light (command, not luminance) |
|---|---|---|---|---|
| Opening, 4 parts | 0.01-0.03 | 0.31 | 11-45x | 0.18-0.26 |
| Rise | 0.07 | 0.31 | 4x | 0.15 |
| Lift 1 | 0.38 | 0.38 | 1x | 0.57 |
| Breakdown | 0.02 | 0.13 | 8x | 0.25 |
| Second rise | 0.02 | 0.29 | 15x | 0.28 |
| Peak | 0.21 | 0.28 | 1.3x | 0.75 |
| Valley | 0.01 | 0.31 | 23x | 0.21 |
| Build | 0.03 | 0.31 | 12x | 0.29 |
| Final lift | 0.28 | 0.28 | 1x | 0.78 |
| Outro | 0.02 | 0.26 | 12x | 0.33 |

- The Table Lamp ran **backwards**: 0.31 in the quiet opening, 0.28 at the Peak and Final lift.
- It was 4 to 45 times the Tree Lamp in every quiet part.
- Limits: the Ceiling Light's number is a command, not luminance, so don't compare it with the others. The Table Lamp is seen directly and the others mostly as reflected light, so equal numbers don't look equal.

## What the second full play showed (version 3, sent; before the Table Lamp x 0.6)

| Part | Tree Lamp | Table Lamp | Table / Tree | Ceiling Light (command) | Tree flips/s |
|---|---|---|---|---|---|
| Opening, 4 parts | 0.05-0.08 | 0.14-0.17 | 2.1-2.8x | 0.18-0.26 | 0 |
| Rise | 0.09 | 0.28 | 3.1x | 0.21 | 0 |
| Lift 1 | 0.38 | 0.38 | 1.0x | 0.55 | 1.67 |
| Breakdown | 0.06 | 0.08 | 1.3x | 0.29 | 0.05 |
| Second rise | 0.07 | 0.24 | 3.4x | 0.22 | 0 |
| Peak | 0.38 | 0.44 | 1.2x | 0.75 | 2.90 |
| Valley | 0.06 | 0.21 | 3.5x | 0.34 | 0.05 |
| Build | 0.08 | 0.27 | 3.4x | 0.23 | 0 |
| Final lift | 0.43 | 0.47 | 1.1x | 0.78 | 2.27 |
| Outro | 0.06 | 0.24 | 4.0x | 0.40 | 0.13 |

- Arc (brightest quiet / dimmest big moment): Tree 0.23, Table 0.73, Ceiling 0.73. All below 1; in version 2 the Table Lamp was 1.10 (backwards).
- Ceiling colour: largest step 15-16 summed RGB except at the helper start; moving 64-89% of each part, but 0% in Intro 4 and Rise (the period-start fade ends after 2-3 s and the next step is 4-8 bars away). In Lab: lightness step median 0.69, 73% within 1; colour step median 1.95, 96% within 5.
- All three lamps together: worst second 3.5 flashes (1 second over the limit of 3), in a big moment.
- Lamp gap on camera (Ceiling minus Tree): Lift 1 0 ms, Peak +39 ms, Final lift -64 ms.
- Scene switches: 0 (version 2: 10).
- Rows per lamp, part and play: `calib/plays.csv` (written by `calib/score_pass.py`).

## Lamp history, 2026-12-21

| Order | Lamp | Change | Why | Feedback after |
|---|---|---|---|---|
| 1 | all | movement size set per part, vocal range cut, smaller beat kicks | "It's flickering frequency and amplitude is too much" | "the table lamp is flickering a lot, high amplitude and frequency" |
| 2 | Table | out of the music, dark blue, brightness 0.35 | table lamp flicker | "The table lamp doesn't appear to be doing anything" |
| 3 | Table | daylight test: swell 0.55-1.0, cyan, blue, violet | looked off | "Yes, it looks good" |
| 4 | Tree | lift sensitivity 0.5 to 0.4, blur 4 to 6 | flips 3.2 a second | not asked |
| 5 | Tree | steady glow added, 0.06 before and 0.38 in the lift; sensitivity 0.3, blur 10 | went dark, weak lift | "Looks good" |
| 6 | Ceiling | rise lowered to 0.6 of the part, own movement 0.4, dip 0.15 | lift too weak | "Yes, looks good" |
| 7 | Ceiling | blue in quiet parts, rainbow at big moments | Bryan's pick | full play: "many hard transitions in color" |
| 8 | Table | joins the show: 0.35-0.45 in the rise, 0.40-0.60 in the lift, default elsewhere | all three together | not asked for this version |
| 9 | Ceiling | big moments sent 0.07 s early | up to 0.15 s late | none yet |
| 10 | all | version 3: low glow for Tree in quiet parts, smooth colour, Table range per part (0.12-0.80) | full-play findings | Table: "The desk lamp seems a little bright", whole song |
| 11 | Table | every part's swell range x 0.6 (score v3.1, config only, no restart) | "The desk lamp seems a little bright" (whole song); cause a guess: a lamp seen directly looks brighter than wall and ceiling light | "Looks better" (on v3 with the cut, in daylight): improvement, not final approval; prediction held |
| 12 | Table | LedFx pixel_count 1 to 20, so each segment can have its own colour later; same effect, colours and swell range | LED map done; needed for climb and spiral | Prediction: no visible change, camera brightness on the lamp within 5% at a pinned level, Table / Tree balance unchanged. Result: light spilling beside the lamp and its reflection changed by about 1% or less at the switch (seen); the lamp itself is burnt out in the picture, so not measured there. Bryan: pending |
| 13 | Table | test only, not in the song: slow gradient, climb, spiral (both ways) in blue and cyan at a steady 0.14; the other lamps keep following the song | find which movement reads from the couch | Prediction: gradient and climb read clearly as soft bands; the spiral reads as a slow side-to-side turn at best, one direction smoother. Result: gradient (24 s a slide): "Looks good, show the next one", he sees it slide and the speed is right, brightness not mentioned. Climb (15 s): "Looks good, show the spiral", seen for under 30 s before he answered. Spiral A (8 s a turn): NOT accepted, "I can't tell" what the colour does and "Too subtle"; fits the zigzag reading, does not prove it. Spiral B skipped. Next: "sway", the two sides further apart in colour and level, after the mapping |
| 14 | Ceiling | switch `fix_ceiling_send`: brightness counts as sent only when it is sent; brightness and colour share the lamp's command limit | slow changes were held back and sent as one jump every 5 s, logged 57 to 22 at 2:17 in Moon Over Tacoma | Prediction: at 2:17 no single step over 5 points (reviewer's simulation: 3); no jumps every 5 s; 7 commands a second or fewer; hits land as before; colour fades in lifts may trail up to 4.8 s (3.0 today); small beat swings in lifts now show, so Lift 1 needs Bryan's eyes again. Result: pending |
| 15 | Tree | switch `tree_cap_ramp`, on before the Ceiling fix was judged by eye because the song drafts need it: the brightness limit eases over the part's fade | LedFx applies a new limit at once, so each new part jumped | Prediction: part changes ease with no visible step, under 2 points per 100 ms in Moon Over Tacoma; lifts look the same. Result: pending |
| 16 | all | Soft Blankets on repeat-one with draft score v1 (config only, today's helper) | Bryan: "can we play another song and test? I'm at my limit with moon over tacoma for a bit" | Prediction: warm amber glow, never over 50%, one gentle lift at 2:36, no hard jumps (simulator: largest step 10 points); no slow close yet, the last part holds a dim glow. Result: pending |
| 17 | all | song changed to So Much, no score: the live mood follower drives it, on the repaired beat map | Bryan: "Let's switch the song to the like you so much song" | Prediction: busier and less smooth than a scored song; parts may switch at odd moments. A score is being drafted. Result: pending |
| 18 | Table | swirl (`calib/swirl.py`, `swirl.json`): a magenta band winds up a blue-violet lamp, one band every 7.1 s (4 bars), band about 4x the rest, total steady at 0.12; out of the song's control while it runs | Bryan: "Can we make the lamp swirl with a spiral affect as well as have the frequency and amplitude adjusted. It definitely needs to be softer than the other lights, maybe? Idk" | Prediction: movement now visible (spiral A was "too subtle": near colours, no brightness difference); reads as winding upward more than turning; softer than the other two. Result: pending |
| 19 | Table | swirl strength 0.6 to 0.85, rest of the lamp from blue-violet to clear blue; same speed, same total 0.12 | Bryan: "Ensure the swirl has enough contrast to be noticable" | Prediction: the band is easy to see from the couch; the lamp does not look brighter overall, but the band itself does. Result: pending |
| 20 | Table | swirl v2: four colours (magenta, violet, light blue, blue) that travel round slowly, a band every 14 s instead of 7 s, softer band (about 4x the rest), colours drift round in 100 s; same total 0.12 | Bryan: "I like the brightness level, maybe the frequency of change can be longer durations, gradually changing to soft somewhat contrasting multi color swirls that rotate" | Prediction: calmer, clearly several colours, still easy to see moving. Result: pending |
| 21 | Tree, Ceiling | So Much gets draft score v1 (three drops: 1:11.6, 2:08.4, 2:50.8); own check only, independent review running | the live mood follower adds a dip and a hit at every new part | Prediction: hits only at the three drops, each bigger than the last; quiet breakdown stays quiet. Result: pending |
| 22 | all | repeat off, a run of different songs, softer first: Sweet Dreams (draft v1), Sunday Morning, Slow Dance, Over the Moon, Favorite Thought, Open Heart, Butterflies and Bass (draft v1), Magic. Repaired beat maps live for all but Sunday Morning, whose map was clean | Bryan: "Let's go through some other songs while you are testing out the zones" | Prediction: scored songs look planned, the rest still dip and hit at every new part. Result: pending |
| 23 | Table | swirl v3: travels from top to bottom, the two sides half a turn apart like a barber pole, wider bands (13 of 20 zones), one every 9 s | Bryan on v2: "yeah it looks cool", then "But it's not really swirling colors (top to bottom)" | Prediction: colour clearly runs down the lamp; the two sides show different colours at the same height. Result: pending |
| 24 | all | Butterflies and Bass (draft v1), then faster songs; slow ones dropped from the queue | Bryan: "put on butterflies and bass", then asked for a faster pace | Result: pending |
| 25 | Tree, Ceiling | So Much draft v1, revision 2, loaded (plays next time it comes up) | review: lime barely reached the ceiling, Drop 1 might flicker, falls looked like stairs | Prediction: lime ceiling in Drop 2 and the final drop, smooth falls. Result: pending |
| 26 | Tree | songs without a plan: "drop" mode off, steady glow 0.22, sensitivity 0.5 to 0.3, blur 4 to 10, contrast 0.35 to 0.25; planned songs keep their old values | Bryan: "Can you still run analysis and iterate based on the music playing?"; measured on songs outside the album: 5.0 flashes in the worst second, limit 3 | Result, same song, a later stretch, commands sent: worst second 1.0; Tree level 0.08-0.33 (was 0.00-0.68). Bryan's eyes: pending |
| 27 | Table | swirl v3 kept (`calib/swirl-liked.json`) | Bryan: "The table lamp looks great" | Approved in daylight |
| 28 | Tree | songs without a plan: 12 zones driven by place, light rises from the floor as the music gets fuller (`calib/treefill.py`); planned songs keep their look | Bryan: "yes" to filling with the music | Prediction: rise and fall readable on the wall, 1 flash a second or fewer. Result: camera, the top of the wall follows the height best (0.78), the bottom stays lit (0.17), as meant; worst second 0.5 flashes for this lamp, 1.0 with the Ceiling Light. The light sat too high (0.53-0.98), so `curve` 2 was added: now mostly 0.37-0.87 on the same song. Bryan's eyes: pending |
| 29 | all | unplanned album songs: "drop" mode off | this mode flickered most on songs without a plan | Prediction: 3 flashes a second or fewer. Result: pending |

Butterflies and Bass, first recorded play (2026-12-21), both fixes on (commands sent, 0:45 to the end): worst second for Tree and Ceiling together 2.0 flashes (limit 3), at the Outro; drops 1.0 or fewer. Tool: `calib/flash_count.py`, data `calib/bb_play_1/`.

## Balance target (first, to re-check after dark)

- Table / Tree in quiet parts: about 0.6-2.5x expected with the Table Lamp at x 0.6 (v3 before the cut: 1-4x). Confirm on the next recording; Bryan: "Looks better".
- The x 0.6 Table Lamp scale applies to every song.

## Known gaps

- Tree Lamp, every big lift: its short extra flash is overwritten almost at once by the beat pulse and the new limit (code reading, confirmed by the reviewer, 2026-12-21). Left as is until both brightness fixes are judged.

## Open questions

- What Table / Tree balance looks even from the couch? Find it by eye once, after dark, and use it for every song.
- Do blue and violet look brighter than their number? The research covers this.
- Version 3 changed several things at once, so its effects can't be separated.

## What the research says (2026-12-21)

"Read" = page opened. "Snippet" = search text only, check before relying on it. None of it was measured in this room.

| Topic | Finding | For us | Source |
|---|---|---|---|
| Flicker | No more than 3 flashes in any second; one flash is a pair of opposite changes of 10% or more | Hard limit for all lamps together. Our "flips" count single changes, so 2 flips is 1 flash: our limit is stricter | [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html), read |
| Colour fades | At 5-10 updates a second, lightness steps look smooth below about 0.6-1 unit, colour steps below about 5-14 (Lab) | Small brightness steps show sooner than colour steps. Fade brightness and hue separately. Replace our RGB limit of 15 with: lightness 1, colour 5 per update | [Sekulovski 2007](https://www.imaging.org/common/uploaded%20files/pdfs/Reporter/Articles/2008_23/Rep23_2_CIC15_SEKULOVSKI.pdf), read, values read off a chart |
| Light against sound | Noticed when light is more than about 45 ms late, or 125 ms early; accepted up to about 90 late, 185 early | Being early is safer than being late. Target: 125 ms early to 45 ms late | [ITU BT.1359](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf), read, a TV rule |
| Lamp against lamp | Under 20 ms can't be told apart; other estimates go to 60 ms | Our median limit of 50 ms fits. The camera can't measure 20 | [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933362), snippet |
| Small lamp in view | Halving the light looks about 30% dimmer on a small lamp, 20% on a wall | The Table Lamp needs a big cut to look a little dimmer. x 0.6 should look about 20-25% dimmer | [Stevens exponents](https://www.cis.rit.edu/people/faculty/montag/vandplite/pages/chap_6/ch6p10.html), snippet, then our arithmetic |
| Dark-adapted eyes | Full adaptation takes about 40 minutes | The same level looks brighter later in the evening. Judge levels after 20 minutes or more in the dark, and note the time | [Webvision](https://www.ncbi.nlm.nih.gov/books/NBK11525/), snippet |
| Music and colour | Faster, major-key music goes with lighter, more saturated, yellower colours; slower, minor-key with the opposite | Supports the direction of the song specs, not the amounts | [Palmer 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3670360), snippet |
| Rating | Short clips of 10-20 s, random order, compare two versions from -3 to +3, sessions under 30 minutes | Use A/B pairs for one question at a time, not long questionnaires | [ITU BT.500](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.500-13-201201-S!!PDF-E.pdf), read |

No good source found for: the right balance between lamps, how fast or strongly lights should move for a mood, or how much brighter blue and violet look than their number. Those come from Bryan's ratings.

## Change log

- 2026-12-21: first version.
- 2026-12-21: added the research table; light against sound is now 125 ms early to 45 ms late, and the colour-step limit moves from RGB to Lab units.
