# Recipe: spec and build the light look for one song

For an agent. Taken from tuning Moon Over Tacoma on 2026-12-21. One song at a time. Input: a song with a file in `specs/songs/`. Output: an approved look, and a spec that says why it is that way.

**Status:** draft. Proven on one part (1:24-1:50) of one song. Full plays have been watched in daylight only; step 8, after dark, has not been run.

## Roles

- **Owner:** the one session that may touch the helper, the config and the lamps. Never two.
- **Reviewer:** another session. Reads the code, config, logs and pictures itself, sets the pass bar before the test, and never edits.
- **Bryan:** the only one who can approve how it looks.

## Before any light changes

- [ ] The lamps are free: no other session or scene is using them.
- [ ] `show_lights` lists only the lamps you need. The Bedroom Lamp is off the list, its LedFx virtual is inactive and its stream is off.
- [ ] Each lamp's name and place matches `SPEC.md`. If a lamp moved, run one slow colour fade per lamp and ask Bryan which moved.
- [ ] The running binary and the config are copied for rollback.

## Steps

1. **Write down the feel.** Quote Bryan's words. Turn them into colours, peak, lift, colour pace and one signature moment. Compare with the other song specs so it isn't a copy.
2. **Check the beat map.** Every bar within 10% of the song's median, or explained. Repair offline, and keep the original.
   - The tempo matches the listed BPM, not half or double it (a half-time reading passes the 10% test).
   - The bar count matches the song's length divided by the bar length, within about 2 bars.
3. **Map the song.** Cut it into parts from measured energy, starting on downbeats. Don't trust the lyric tags or the part finder's names.
4. **Set each part.** Mode, brightness cap, movement, bars per colour change, colours, fade, big moment or not. The part owns brightness, never the live mood detector.
5. **Simulate the whole song offline.** Check flips a second, dip, lift, jumps outside big moments, and that the big moments are the brightest parts.
6. **Tune one lamp at a time on one 25-30 s loop** that holds a quiet part and a big moment. Order: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), then all together. Hold the other lamps still, and prove they are still.
   - Measure 5 loops. Change one setting, measure again.
   - The reviewer checks the numbers and looks at the pictures.
   - Ask Bryan one plain question about one light. Say where it stands and what he should see.
7. **Tune the other parts** the same way: the quiet opening, then the biggest moment into the part after it.
8. **Play the full song** after dark. Bryan watches from the couch and says yes or no.
9. **Write it back.** Final settings, results, his words, new learnings and the change log go in the song spec. Anything true for every song goes in `SPEC.md` or here.

## Stop and ask

- Bryan says something looks wrong: stop, check which lamp he sees, and believe him over the numbers.
- A target needs a shared limit broken: the reviewer decides for one lamp in one part, and the spec records it.
- Same target missed 3 times: stop tuning and question the target.

## What went wrong once, and the check that catches it

| What happened | Check |
|---|---|
| Restarts switched the Bedroom Lamp back on, about 10 times, until Bryan saw it flicker | Read the lamp states before and after every restart; allow-list only |
| "The other lamps are held still" was not true | Measure the held lamps too, before asking Bryan |
| Commands were on time, but that said nothing about the light | Label every number: commands sent or light seen |
| Two lamps looked in sync because the camera's exposure moved the whole picture | Test sync with every other lamp steady |
| The first camera frame is dark and looked like a dark room | Drop the first 2 seconds |
| Low levels could not be judged by day | By day: movement and timing only. Levels after dark |
| Pale colours and violet became a rainbow on the ceiling | Look at a picture of the ceiling, not the colour code |
| Colour pace in seconds drifted against the bar | Count bars |
| The flicker count passed while the lamp went black between beats | Also check the lowest level |
| The dip worked on the first play only | Test after a loop and after a repeat |
| A config key the running version needed was dropped | Config changes must work with the version that is running |
| A question on the owner's screen held up every message | The owner sends questions to the reviewer |
| Bryan did not know which lamp a question was about | Use the `SPEC.md` name and say where it stands |

## Changing from feedback (2026-12-21)

- No change from feedback until the recording has been checked for a cause; mark the cause confirmed or a guess.
- Write the prediction before the change, and check it on the next play.
- Change one cause at a time where possible. Version 3 of Moon Over Tacoma bundled several changes, so we can't tell exactly which one fixed what.
- Look across the whole song for the same fault before fixing one spot, then decide whether it is a rule for every song.
- Every config or build change adds a row to the history in `specs/METRICS.md` before it goes live.
