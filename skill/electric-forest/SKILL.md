---
name: electric-forest
description: Work on the Electric Forest apartment light setup: apply the Hue scenes to the Hue Bridge, load the Google Home themes, and keep the placement guide (claude.ai artifact), its copy in this repo and the 3D walkthrough in step. Use when asked to change a light, an item, a scene or a theme for Electric Forest, to refresh the guide or the walkthrough, to set up the scenes on the bridge, to play music on the 1 Home Jams speaker from any device, or to make the lights follow the music.
---

# Electric Forest

Everything lives in the public repo `bryaneddy5/electric-forest` (default branch `gh-pages`, served at https://bryaneddy5.github.io/electric-forest/). Keep order numbers, the address, LAN IPs, MAC addresses, serials and keys out of it: it is public.

**Light process** (Bryan, 2026-12-20: "We can skunk works this. It's just a personal project"). Move fast: a branch and PR into `gh-pages`, merged by the author as soon as the tests pass. No reviewer or architect agents, no ADRs, no stacked-PR ceremony. The public-repo rule above still holds.

**Runs from Bryan's iPhone or either MacBook** (Bryan, 2026-12-20: "run from my iphone or macbooks"). Every step works from the iPhone or from either MacBook, whichever is at hand: play from any Spotify device, set up the speaker in that device's Bluetooth settings, and drive the lights from the Hue and Govee iPhone apps or from the bridge's local API with this repo's scripts. No step may need one particular computer, so no tool that syncs only one computer's audio (the Hue Sync desktop app). Known gap: the Hue app's Spotify sync starts only from the iPhone app; a MacBook can't start it yet.

## Where things are

- The placement guide, the source of truth for items, spots and status: the claude.ai artifact https://claude.ai/artifact/NMSCaHFBy5No3wG6SmxgRH ("Electric Forest placement guide", shared public).
- `guide/index.html`: the repo's copy of the guide, with order numbers removed.
- `index.html`: the 3D walkthrough. Its `var GUIDE=` line is the guide's item list (number, label, item, room, spot, status).
- `check_guide.mjs`: fails on any difference between the guide and the walkthrough.
- `scenes/*.json`: the six Hue scenes. `scripts/hue_apply.py` writes them to the bridge.
- `scripts/iphone/phone.sh`: taps, types and takes pictures in iPhone Mirroring on the home Mac.
- `google-home/*.yaml`: one Google Home Script Editor automation per theme.
- Bryan's notes, in his personal vault, folder Home/Electric Forest: Electric Forest Setup (scene colours, section 3), Electric Forest Google Home themes (device names, scripts, load steps) and Electric Forest Apartment.

## Change an item (guide first)

1. Edit the artifact with the claude-artifacts `edit_version` tool on the live version, with `shared_live: "public"` and `artifact_title: "Electric Forest placement guide"`. Never republish it from a local copy: another session may have edited it. On a version conflict, read it again and retry.
2. Save the new artifact HTML as `guide/index.html`, with order numbers removed.
3. Copy the guide's item rows into the walkthrough's `var GUIDE=` line (number, label, item, room, spot, status), and move or add the item in the 3D scene with a `dots.push({... id:<n> ...})` so it has a numbered dot. Add the item's wall to `ITEMVIEW`.
4. Run `node check_guide.mjs` until it prints PASS.
5. Render each wall (`index.html#tv`, `#win`, `#sofa`, `#ceil`, `#bed`, `#bal`) in a headless browser and compare it with the guide's wall drawing.
6. Land it by PR into `gh-pages`.

## Add a lamp

Follow [`light-show/specs/ONBOARDING.md`](../../light-show/specs/ONBOARDING.md): the steps from unboxing to the show, each with a "passes when", and the status of every lamp.

**LAN Control:** turn it on yourself for a Govee lamp in the show; don't ask Bryan to do it (Bryan, 2026-12-24: "drive the iphone to turn on the lan", "remember to do this in future sessions"). Drive the iPhone's Govee Home app through iPhone Mirroring on the home Mac with [`scripts/iphone/phone.sh`](../../scripts/iphone/phone.sh), looking at the picture it returns after every tap. Name the lamp in the same visit. Never turn LAN Control on for the Bedroom Projector.

- It needs the home Mac unlocked and the iPhone locked and nearby. A locked home Mac is the one thing to ask Bryan for.
- One session drives the phone at a time. The script stops if someone is using the Mac.
- Done when the lamp answers on the local network, not when the switch looks on.

## Record every run (baselines)

Every test, tuning or onboarding run is recorded, so a lamp can start from what has already worked (Bryan, 2026-12-24). The record lives with the show's code in the private lab (`specs/BASELINES.md` and `specs/baselines.csv`), never in this public repo.

One row per run and lamp:

- **Run:** id, date, time.
- **Lamp:** name, model, room, spot.
- **Configuration:** a saved copy of the exact settings and the code version that used them.
- **Music:** song, part, level, punch, bass.
- **Sent:** what the program sent.
- **Seen:** camera result and flash count.
- **Verdict:** Bryan's own words.

Write `unknown` for anything not recorded; never guess or backfill from memory. Add rows; don't rewrite old ones, except to fill in a result that arrives after the run.

Before tuning or onboarding a lamp, read the rows for that model, or the closest one, and start from the best-rated settings.

## Measure every change

Bryan, 2026-12-24: "We should be data driven in this development". His eyes are for taste, not for finding broken lamps.

1. **Before:** name the one number the change should move, its value now and its target. No number, no change.
2. **Change one thing**, with a backup and an undo line.
3. **After:** in the lab, run `calib/check_lights.sh <name>` from kitty while music plays. It films 20 s and compares, lamp by lamp, the light seen with the light sent (light log).
4. **Decide by the number:** better, keep it; the same or worse, undo it. Report before and after, the song, and what the film can't show.
5. **Never explain a reading away.** A lamp that is sent a big swing but shows none is broken until proven otherwise. Glow Moss read "0% of beats" in three films while sessions said the camera couldn't see it; it was ignoring every command.
6. **Check that the measurement fits the song.** Numbers for two trees were once taken against another song's beats. A film is compared only with the log of the same minutes.
7. **Then ask Bryan** one taste question at most: too strong, too dim, wrong mood.

First targets, from the film of 1:28 PM on 2026-12-24 (first values, to re-check on more songs and after dark):

| Number | Target | Film |
|---|---|---|
| Light seen follows light sent (1.0 is perfect) | 0.7 or more for each lamp | 0.80 to 0.91 |
| Peak of any lamp against the brighter tree's peak | 0.6 to 1.2 times | 0.61 to 1.10 |
| Delay from sent to seen, spread between lamps | 80 ms or less | 0 ms |
| Lamps frozen while music plays | never | 2 times that day |

## Coordinating lamp sessions

Several sessions may work on the lamps at once. Bryan answers in one place (Bryan, 2026-12-24: answering in each terminal "shouldn't be that way").

- One session coordinates: the one Bryan asked to manage them.
- While there is a coordinator, the other lamp sessions don't open question dialogs. They send the coordinator the question, its options and their recommendation, and carry on with whatever doesn't depend on it.
- The coordinator asks Bryan once and passes back his exact words.
- A permission prompt, or a step Bryan does with his hands at a lamp, still happens in the session that needs it. So does anything that session won't accept second-hand; the coordinator says which session and why.
- No questionnaires (Bryan, 2026-12-24: stop "running commands that have me answer a bunch of questions"). Don't hand him a script that prompts him step by step. Use the cameras and tell for yourself (Bryan, 2026-12-24: "use the cameras and tell for itself"), with lamp status and safe defaults. What a camera can't settle goes to the coordinator as one short question.
- Before reporting on a session, read what it is waiting on; never say it needs something without saying what.

## Apply the Hue scenes

The app key is in 1Password, in the vault Personal AI Access, referenced by its item ID. Read it by reference only:

```
python3 ~/repos/claude-os/scripts/secret.py run --env "HUE_KEY=op://Personal AI Access/eyoxehdmhko3ynjcsbb3ayaioa/credential" -- python3 scripts/hue_apply.py --dry-run
```

Drop `--dry-run` to write the scenes; add `--scene electric-forest` for one scene and `--activate electric-forest` to turn it on. The bridge is found by mDNS; pass `--bridge <host>` if that fails, and never write the address into the repo.

Name the lights in the Hue app first: `TV Halo Left`, `TV Halo Right`, `Signe`, `Signe 2`, `Lantern 1` to `Lantern 5` (the Hue Go lights), and `Mirror Ball` (the Hue Smart Plug), all in the room "Living room". The two Play bars and the first Signe are not among them: they stand in the bedroom as `Moonpetal`, `Starpetal` and `Bedroom Lamp`, so `TV Halo Left`, `TV Halo Right` and `Signe` match no light in the living room until one there gets the name.

## Load the Google Home themes

1. The account must be in Google Home Public Preview for the Script Editor (Bryan's call; see the themes note).
2. On home.google.com, Automations, Add new: paste one file from `google-home/`, Validate, Save.
3. Fix any flagged device from the auto-complete list. Names must match the themes note letter for letter. `Dusk Sprite` (Govee H16B0 floor lamp) takes static colour only from a script; its dancing comes from the show.
4. Test each phrase ("Hey Google, Sherwood Dusk", and the rest).

The scripts name only the lamps Google Home has: `Neon Willow`, `Baddie Lamp`, `Firefly`, `Stargazer` and `Dusk Sprite` in the living room, and `Bedroom Lamp`, `Moonpetal` and `Starpetal` in the bedroom (`balcony-add-on.yaml` is the exception: don't load it yet); a script naming a missing device fails Validate. The themes note keeps the full design. Never tap a Google Home group tile to open it: it toggles the lights.

## Play music on the speaker

The apartment speaker is the Bluetooth speaker "1 Home Jams". Any phone or computer can play to it.

1. Pair the device that plays the music with the speaker in that device's own Bluetooth settings (iPhone or MacBook alike), and pick the speaker as the sound output there.
2. Play from Spotify on that device. The Spotify device is the phone or computer; the speaker gets its audio over Bluetooth.
3. Volume: the speaker keeps its own level and drifts out of sync with the source's. Set the speaker itself to about 80 to 100% once, change the volume only on the source after that, and keep one source connected at a time.

## Make the lights follow the music

Both halves react to the music whichever device plays it:

- **Hue:** Spotify sync, started from the Hue iPhone app. It follows Spotify's track analysis through Spotify's cloud, so it works with any Spotify device. The bridge has a music Entertainment area named "Electric Forest" (created 2026-12-20). When last checked it held only the Signe gradient floor lamp, "Bedroom Lamp" in the room "Bedroom", so starting Spotify sync on it drives the bedroom lamp, which is never in the show. The bridge also has two Hue Play bars, "Moonpetal" and "Starpetal", in the bedroom and never in the show either. It has no living-room colour light yet: no living-room Signe and no "Signe 2". Add each living-room colour light to the area in the Hue app (Settings, Entertainment areas) once it's paired.
  - First take the bedroom lamps out of the "Electric Forest" area (Hue app, Settings, Entertainment areas). They are never in the music show, and sync drives every lamp in the area. With no living room colour light there yet, don't start sync.
  - Start it: Hue app, Sync, link Spotify the first time (free Spotify works), choose the "Electric Forest" area, Start sync.
  - Bluetooth delays the speaker by about 0.2 seconds; move the sync's latency slider until the lights hit with the beat.
- **Govee:** each Govee light listens through its own microphone, so it follows whatever the speaker plays. In the Govee Home iPhone app, put the group in Music mode and turn the sensitivity up. Keep the lamps within a few metres of the speaker.
- Agents can't start either sync: both run only from their apps.

## Tests

```
python3 scripts/test_hue_apply.py && node check_guide.mjs
```
