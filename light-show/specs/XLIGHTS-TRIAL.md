# xLights trial

Can the open-source sequencer [xLights](https://github.com/xLightsSequencer/xLights) write a song's look, in place of the show's per-song JSON? Tried on 2026-12-24 with Moon Over Tacoma. **Result: no. Today's show stays** (Bryan, after a side-by-side: "First: today's show"). The code, the runs and the full write-up are in the private lab (`xlights-trial/README.md`); every run is a row in its baselines.

## What was tried

- xLights 2026.23 on the home Mac. A script writes the show, the sequence and the headless render to `.fseq`, so nobody clicks anything. The sequence was built from the song's approved score, timeline and big moments.
- A player sends the render to the Govee lamps over the local network in time with Spotify. An offline gate checks the render first.
- Two live tests:
  - Neon Willow and the Baddie Lamp for the whole song.
  - A side-by-side (Bryan: "I think we need to do a side by side test 30 seconds each with all lights"). Song 70-100 s, which holds the build and Lift 1, played first with today's show, then from xLights on Neon Willow, Baddie Lamp, Dusk Sprite, Firefly, Glow Moss and Stargazer.

## What it showed

- **Rendering:** xLights renders from the command line (`--headless`) in under a tenth of a second.
- **Big moments:** they land on the exact frame. Every big-moment check passed after one fix: a hit changes colour at once, not over 2 s.
- **Safety:** the render's worst second was 1.5 flashes for the room and 0 red flashes. The player never had to soften a frame.
- **Timing, by camera:**
  - Baddie Lamp light against the sound: Lift 1 20 ms early, Peak 76 ms early, Final lift 22 ms early. All three are inside the aim (no more than 125 ms early or 45 ms late).
  - Neon Willow at Lift 1: 59 ms late, which is borderline at the camera's resolution.
  - The lamp-to-lamp gap was not measured.
- **Side-by-side, by camera** (today's show / xLights):
  - The same mean light on the trees and on Glow Moss.
  - A brighter ceiling from xLights: 0.13 / 0.22.
  - A wider swing on the trees from xLights: x1.2 / x1.6.
  - More flicker on Dusk Sprite from xLights: 1 / 5 in the worst second (rough, because the camera's exposure moves).
- **Verdict:** nothing in it measured clearly better than today's show.

## Why it lost, as far as the data says

- Not like for like. In the xLights half, Glow Moss had no beat pulse and Firefly drifted colour without its swirl.
- Today's show reacts to the live audio. A render only knows the timings it was given.
- The cost is about 2,000 lines of scripts for one song, and xLights' own effects and editor went almost unused, because an agent writes the files anyway.

## What a retry would need

- Bake the song's measured level, punch and bass into xLights value curves.
- Give Glow Moss its pulse and Firefly its swirl.
- Measure the delays of Dusk Sprite, Firefly and Glow Moss.
- Aim the camera at the whole TV wall to measure the gap between lamps.

## Change log

- 2026-12-24: first version, after the side-by-side.
