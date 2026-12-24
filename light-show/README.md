# Music light show

How the living room lamps follow each song on the album "Love Darts" by J Razz. This folder is the one home for the specs; the code that runs the show moves here next.

- [`SPEC.md`](SPEC.md): the shared targets, the lamps, endings
- [`specs/MOVES.md`](specs/MOVES.md): how the lights open, build, drop, chorus, hook and close
- [`specs/MOVES-DESIGN.md`](specs/MOVES-DESIGN.md): how those moves become settings, checks and build steps (design only)
- [`specs/RECIPE.md`](specs/RECIPE.md): how to build the look for one song
- [`specs/METRICS.md`](specs/METRICS.md): what we measure, the research, and each lamp's history
- [`specs/songs/`](specs/songs/README.md): one spec per song, each with its issue, plus the progress tracker and milestones
- [`specs/LAMPS.md`](specs/LAMPS.md): the lamp inventory, with new and former names
- [`specs/ONBOARDING.md`](specs/ONBOARDING.md): how to add any lamp, step by step, and where each lamp stands
- [`specs/lamps/`](specs/lamps/README.md): one spec per light
- [`specs/LAMP-MODEL.md`](specs/LAMP-MODEL.md): lamp, layer, zone and position
- [`specs/lamps.json`](specs/lamps.json): the mapped zones of the three lamps in the show and of Dusk Sprite
- [`specs/ARRIVING-LIGHTS.md`](specs/ARRIVING-LIGHTS.md): the lights still to join
- [`specs/led-mapping-research.md`](specs/led-mapping-research.md): what each lamp's LEDs can do

To change a look: edit the spec, add a change log line with the reason, then change the settings.

This repo is public. Local addresses, delivery dates, keys, lyrics and private notes stay out of it. Some specs name files such as `choreo/love-darts.json`, `calib/`, `sck/`, `CLAUDE.md` and `HANDOFF.md`; those are in the private working folder until the code moves here.

Light names here are the show's names. The [placement guide](../guide/index.html) is the plan for what goes where; [`specs/LAMPS.md`](specs/LAMPS.md) says what the lamps are called, and `SPEC.md` where the show's lamps stand today: Neon Willow (Tree Lamp) is guide item 7 (Lyra), Firefly (Table Lamp) is 8, Baddie Lamp (Ceiling Light) is 9 (Uplighter), TV Strip is 10, Stargazer (Star Projector) is 11, Mirror Ball is 13, Spotlights are 22 and Vine Lights are 24. The Bedroom Projector (12) is never in the show. The guide doesn't have the three Floor Lamp 3 units or the lamps' new spots yet, apart from Stargazer's.

The Hue lights on the bridge (the Bedroom Lamp and the Play bars Moonpetal and Starpetal, all in the bedroom) are out of this show. `skill/electric-forest/SKILL.md` describes a separate setup that uses Hue lights; don't run both.

What the hardware can do that the show does not use yet: [`specs/CAPABILITIES.md`](specs/CAPABILITIES.md).

The xLights trial (writing a song's look in xLights instead of the show's JSON) and why today's show stays: [`specs/XLIGHTS-TRIAL.md`](specs/XLIGHTS-TRIAL.md).
