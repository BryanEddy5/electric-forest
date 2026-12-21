---
name: electric-forest
description: Work on the Electric Forest apartment light setup: apply the Hue scenes to the Hue Bridge, load the Google Home themes, and keep the placement guide (claude.ai artifact), its copy in this repo and the 3D walkthrough in step. Use when asked to change a light, an item, a scene or a theme for Electric Forest, to refresh the guide or the walkthrough, or to set up the scenes on the bridge.
---

# Electric Forest

Everything lives in the public repo `bryaneddy5/electric-forest` (default branch `gh-pages`, served at https://bryaneddy5.github.io/electric-forest/). Keep order numbers, the address, LAN IPs, MAC addresses, serials and keys out of it: it is public.

## Where things are

- The placement guide, the source of truth for items, spots and status: the claude.ai artifact https://claude.ai/artifact/NMSCaHFBy5No3wG6SmxgRH ("Electric Forest placement guide", shared public).
- `guide/index.html`: the repo's copy of the guide, with order numbers removed.
- `index.html`: the 3D walkthrough. Its `var GUIDE=` line is the guide's item list (number, label, item, room, spot, status).
- `check_guide.mjs`: fails on any difference between the guide and the walkthrough.
- `scenes/*.json`: the six Hue scenes. `scripts/hue_apply.py` writes them to the bridge.
- `google-home/*.yaml`: one Google Home Script Editor automation per theme.
- Bryan's notes, in his personal vault, folder Home/Electric Forest: Electric Forest Setup (scene colours, section 3), Electric Forest Google Home themes (device names, scripts, load steps) and Electric Forest Apartment.

## Change an item (guide first)

1. Edit the artifact with the claude-artifacts `edit_version` tool on the live version, with `shared_live: "public"` and `artifact_title: "Electric Forest placement guide"`. Never republish it from a local copy: another session may have edited it. On a version conflict, read it again and retry.
2. Save the new artifact HTML as `guide/index.html`, with order numbers removed.
3. Copy the guide's item rows into the walkthrough's `var GUIDE=` line (number, label, item, room, spot, status), and move or add the item in the 3D scene with a `dots.push({... id:<n> ...})` so it has a numbered dot. Add the item's wall to `ITEMVIEW`.
4. Run `node check_guide.mjs` until it prints PASS.
5. Render each wall (`index.html#tv`, `#win`, `#sofa`, `#ceil`, `#bed`, `#bal`) in a headless browser and compare it with the guide's wall drawing.
6. Land it by PR into `gh-pages`.

## Apply the Hue scenes

The app key is in 1Password, item "Hue Bridge local API key (Electric Forest)" in the vault Personal AI Access. Read it by reference only:

```
python3 ~/repos/claude-os/scripts/secret.py run --env "HUE_KEY=op://Personal AI Access/Hue Bridge local API key (Electric Forest)/credential" -- python3 scripts/hue_apply.py --dry-run
```

Drop `--dry-run` to write the scenes; add `--scene electric-forest` for one scene and `--activate electric-forest` to turn it on. The bridge is found by mDNS; pass `--bridge <host>` if that fails, and never write the address into the repo.

Name the lights in the Hue app first: `TV Halo Left`, `TV Halo Right`, `Signe`, `Signe 2`, `Lantern 1` to `Lantern 5` (the Hue Go lights), and `Mirror Ball` (the Hue Smart Plug), all in the room "Living room".

## Load the Google Home themes

1. The account must be in Google Home Public Preview for the Script Editor (Bryan's call; see the themes note).
2. On home.google.com, Automations, Add new: paste one file from `google-home/`, Validate, Save.
3. Fix any flagged device from the auto-complete list. Names must match the themes note letter for letter.
4. Test each phrase ("Hey Google, Sherwood Dusk", and the rest).

The scripts name one `Signe` and one `Lanterns` device, as the themes note does. Signe 2 and the five Hue Go lanterns need a group that syncs under those names, or their own lines under `devices:` in every script; until then the Google Home themes, All Off included, miss them. Update the themes note first, then copy the scripts again.

## Tests

```
python3 scripts/test_hue_apply.py && node check_guide.mjs
```
