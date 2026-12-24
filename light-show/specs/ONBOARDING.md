# Onboarding a lamp

The standard steps for adding any lamp, in order. A step is done only when its "passes when" line is true. The status of every lamp is in [the table below](#status).

A lamp that is never in the show (the bedroom lamps) skips steps 3, 4, 5 and 8. This repo is public: no addresses, device ids, serials or keys in any step.

## Steps

Before steps 5 to 8, read the recorded runs for the same or the closest model and start from their best-rated settings. Record every test run, as the [skill](../../skill/electric-forest/SKILL.md#record-every-run-baselines) sets out.

1. **Unbox and label.** Check the model against the order, plug the lamp in, and put a label with its name on the lamp or its plug. For a laser projector, read the laser label first and aim it away from eye level.
   - Passes when: it lights up, and the label matches the name in step 2.
2. **Name and room.** Pick one name and use it in every app. Set the name and the room (`Living room`, `Bedroom` or `Balcony`) in the Govee or Hue app, then check Google Home.
   - Passes when: Google Home shows exactly that name in that room, and no old name is left.
3. **LAN control.** For a Govee lamp used in the show, turn on LAN Control in the Govee Home app. The session does this itself through iPhone Mirroring ([how](../../skill/electric-forest/SKILL.md#add-a-lamp)). Never turn it on for the Bedroom Projector. A lamp of another make: write how it is controlled on its page.
   - Passes when: a slow colour fade sent over the local network moves the right lamp, and control comes back after the lamp is unplugged and plugged in.
4. **Id and page.** Give it an id, add its page in [`lamps/`](lamps/README.md) and its row in [`LAMPS.md`](LAMPS.md).
   - Passes when: the page, its row in the `lamps/` list and its `LAMPS.md` row all use the same id and name.
5. **Zone map and smoke test.** Run the [discovery and smoke test](LAMP-MODEL.md#discovery-and-smoke-test) and map the zones as in [`LAMP-MODEL.md`](LAMP-MODEL.md#how-to-map-a-zone). Fill in the [zone spec](LAMP-MODEL.md#zone-spec-for-a-new-lamp).
   - Passes when: every smoke test step is `pass`, the count, order and position are on the lamp's page and in [`lamps.json`](lamps.json). Anything not seen is marked `unknown`, never guessed.
6. **Movement test.** There is no flash limit ([`SPEC.md`](../SPEC.md)). Try the lamp moving with every other light in use, and turn off any pattern of its own that ignores the music.
   - Passes when: it follows what the show sends, and Bryan likes how it moves. Its settings are on its page.
7. **Scene test.** Add the lamp to the themes in [`google-home/`](../../google-home/), using the exact name and room from step 2. Paste each theme into the Script Editor, Validate, Save and activate it. Colours are bare hex, such as `spectrumRGB: FF00A0`; the editor rejects whole numbers.
   - Passes when: every theme that names the lamp validates, and saying each phrase, All Off included, shows the right result on camera.
8. **Show test.** Run the lamp alone, then with the lamps already in the show. The show's code is in a separate private lab: use its `add-light` skill to add the lamp and its `test-show` skill to test it.
   - Passes when: the tests on the lamp's page pass and Bryan says yes after seeing it after dark. Only then is it listed in `show_lights`.
9. **Guide and walkthrough.** Add or update the item in the placement guide artifact, then its copy in this repo and the 3D walkthrough, as in the [skill](../../skill/electric-forest/SKILL.md), "Change an item (guide first)".
   - Passes when: both show the lamp's current name and spot, and `node check_guide.mjs` prints PASS.
10. **Capabilities row.** Add the lamp to [`CAPABILITIES.md`](CAPABILITIES.md): what it can do, what we use and the next step. A lamp outside the show goes under "Outside the show".
    - Passes when: its entry is there, with untested claims marked "claimed".

## Status

As of 2026-12-24, from this repo and the owner's report of what Google Home and the Hue bridge hold. "Unknown" means no record either way. "n/a" means the step doesn't apply. Update a lamp's row in the same PR as the step.

| Lamp | 1 Label | 2 Name, room | 3 LAN | 4 Page | 5 Zones | 6 Movement | 7 Scenes | 8 Show | 9 Guide | 10 Capabilities |
|---|---|---|---|---|---|---|---|---|---|---|
| Neon Willow | unknown | done | done | done | done | unknown | not done | not done (a) | not done (b) | done |
| Baddie Lamp | unknown | done | done | done | done | unknown | not done | not done (a) | not done (b) | done |
| Firefly | unknown | done | done | done | not done (c) | unknown | not done | not done (a) | not done (b) | done |
| Dusk Sprite | unknown | done | done | done | done | not done (e) | not done | not done | not done | done |
| Stargazer | unknown | done | unknown | done | not done | not done | not done | not done | partly (k) | done |
| Bedroom Lamp | unknown | done | n/a | n/a | n/a | unknown | not done (f) | n/a | partly (g) | done |
| Moonpetal | unknown | done | n/a | n/a | n/a | unknown | not done (f) | n/a | partly (g) | done |
| Starpetal | unknown | done | n/a | n/a | n/a | unknown | not done (f) | n/a | partly (g) | done |
| Dawn Sprite (arrives Dec 27) (h) | not done | not done | not done | done | not done | not done | not done | not done | not done | done |
| Third Floor Lamp 3 (no name yet) | unknown | not done | unknown | not done (j) | not done | not done | not done | not done | not done | done |
| Glow Moss (TV Strip) (l) | unknown | partly | partly | done | partly | not done | not done | partly | not done | done |
| Mirror Ball | unknown | not done | n/a | not done (i) | n/a | not done | not done | not done | done | done |
| Spotlights | unknown | not done | unknown | not done (i) | not done | not done | not done | not done | done | done |
| Vine Lights | unknown | not done | n/a | not done (i) | not done | not done | not done | not done | done | done |
| Bedroom Projector | unknown | not done | n/a, keep off | n/a | n/a | not done | not done | n/a | done | not done |

Notes:

- **Scenes, all lamps:** the All Off and Bass Canopy themes are being loaded into Google Home on 2026-12-24. No phrase has a recorded camera check yet.
- **(a)** In the show and listed in `show_lights`, but the after-dark check on its page is still open.
- **(b)** The guide has the item under an older name, and not the lamp's new spot where it moved.
- **(c)** Height is mapped. The angle round the lamp and the turning direction are not.
- **(e)** It dances in the show; Bryan has asked to keep iterating on it.
- **(f)** Every theme sets it through the Hue scene of the same name. No camera check yet.
- **(g)** The repo's guide and walkthrough show it in the bedroom: Bedroom Lamp is item 3 (Signe 1), Moonpetal and Starpetal are item 2 (Play L + R), one behind each nightstand. Facing the headboard from the foot of the bed, Moonpetal is on the right and Starpetal on the left (Bryan, 2026-12-24). Not recorded: Bedroom Lamp's exact spot. The live placement guide artifact still has the old living room spots.
- **(h)** Its page has a [checklist for when it arrives](lamps/dawn-sprite.md#when-it-arrives), with the theme and zone lines to add.
- **(i)** It has a page, but no `LAMPS.md` row.
- **(j)** Its id, page and row need a name first.
- **(k)** The repo's guide and walkthrough show it on the corner of the chaise couch, pointing inwards at an angle, under its older name (item 11, Star Projector). The live placement guide artifact still shows the old spot, the top shelf of the TV stand. Not recorded: which corner of the chaise, and the tilt. Not checked: whether the beam clears eye level. The laser label is still unread.
- **(l)** Model H612F, as the Govee account reports it; the label is not read. Named Glow Moss in the Govee app on 2026-12-24; its room and Google Home are not checked (step 2). LAN Control is on and a slow change moved it, but it has not been unplugged and checked again (step 3). The zone test saw zones 0 to 6; 7 to 9 were out of the camera's view (step 5). Final spot: behind the TV, where the camera can't see it (step 9 still to do: the placement guide shows the TV stand shelf). In the show from its own program, kept by Bryan after watching it (step 8 partly: no camera check possible there).

The guide also plans a second Signe, five Hue Go lights and a Hue smart plug. They have no onboarding record here; add a row when each one is set up.

## Change log

- 2026-12-24: first version.
- 2026-12-24: every test run is recorded, and onboarding starts from the recorded baselines.
- 2026-12-24: moved Bedroom Lamp, Moonpetal and Starpetal to the bedroom in the repo's guide and walkthrough (step 9).
- 2026-12-24: recorded the sides: Moonpetal right, Starpetal left.
- 2026-12-24: added Dawn Sprite's page (step 4) and the third Floor Lamp 3's capabilities row (step 10).
- 2026-12-24: moved Stargazer to the corner of the chaise couch in the repo's guide and walkthrough (step 9).
- 2026-12-24: TV Strip is on the Wi-Fi and the Govee account, without LAN control yet. Model corrected to H612F.
- 2026-12-24: Glow Moss (TV Strip) named, on local control and partly mapped.
- 2026-12-24: Glow Moss behind the TV for good, in the show from its own program.
