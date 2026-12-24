Electric Forest: the [3D walkthrough](https://bryaneddy5.github.io/electric-forest/), its [placement guide](https://claude.ai/artifact/NMSCaHFBy5No3wG6SmxgRH), the Hue scenes and the Google Home themes for one festival-lit apartment, kept in step in this repo.

- **Live site:** https://bryaneddy5.github.io/electric-forest/ (this repo's `gh-pages` branch). Open a wall directly with `#tv`, `#win`, `#sofa`, `#ceil`, `#bed` or `#bal`.
- **Placement guide (source of truth):** https://claude.ai/artifact/NMSCaHFBy5No3wG6SmxgRH, the claude.ai artifact "Electric Forest placement guide". Every item's number, name, spot and status starts there.
- **Notes:** the owner's own vault, folder Home/Electric Forest: "Electric Forest Setup", "Electric Forest Google Home themes" and "Electric Forest Apartment". They are private and not in this repo.

## What is in each folder

- `index.html`: the 3D walkthrough (three.js), with the music player, tour stops, setup tiers and scenes. Its `var GUIDE=` line is the guide's item list.
- `check_guide.mjs`: fails on any difference in names, rooms, spots or status between the guide and the walkthrough.
- `guide/`: a copy of the placement guide (`guide/index.html` and its photos), with order numbers removed. Refresh it whenever the artifact changes.
- `scenes/`: the six Hue scenes as JSON: Sherwood Dusk, Electric Forest, Bass Canopy, Starfall, Movie and Wind Down.
- `scripts/hue_apply.py`: writes those scenes to the Hue Bridge through its local API (CLIP v2). `scripts/test_hue_apply.py` tests it.
- `google-home/`: one Google Home Script Editor automation (YAML) per theme, plus the balcony add-on.
- `light-show/`: the specs for the music light show, one per song, with the shared targets, moves, metrics and recipe. Start with `light-show/README.md`.
- `skill/electric-forest/`: a short skill for agents working on this project.

## Check the guide and the walkthrough agree

```
node check_guide.mjs
```

It reads `guide/index.html` by default. To check against the artifact itself, save its HTML and pass `--guide <file>`; to check the live site, pass `--walk https://bryaneddy5.github.io/electric-forest/`.

## Apply the Hue scenes

The bridge's app key is read from 1Password by reference, never stored. The bridge is found by mDNS, or pass `--bridge <host>`.

```
python3 ~/repos/claude-os/scripts/secret.py run --env "HUE_KEY=op://Personal AI Access/eyoxehdmhko3ynjcsbb3ayaioa/credential" -- python3 scripts/hue_apply.py --dry-run
```

Drop `--dry-run` to write them. `--scene <name>` picks one scene; `--activate <name>` turns it on. The lights must be named in the Hue app first: `TV Halo Left`, `TV Halo Right`, `Signe`, `Signe 2`, `Lantern 1` to `Lantern 5`, and `Mirror Ball` (the smart plug), in the room "Living room". Each scene is saved as "<theme> Hue", so a Google Home theme and its Hue scene never share a name.

## Load the Google Home themes

Paste each file in `google-home/` into the Script Editor at home.google.com (Automations, Add new), Validate and Save. The Script Editor needs Google Home Public Preview. Device names must match the themes note exactly. The scripts name `Dusk Sprite` (Govee floor lamp H16B0, across the TV from Neon Willow): rename it from "Floor Lamp 3" before you paste them.

The scripts are copied as-is from the themes note, which names one `Signe` and one `Lanterns` device. With the second Signe and five Hue Go lanterns, either group them so one device of each name syncs to Google Home, or add `Signe 2` and each lantern name under `devices:` in every script (the note's own workaround). Until then, the Google Home themes, All Off included, don't reach Signe 2 or the lanterns; the Hue scenes do.

## Speaker and music sync

The iPhone or either MacBook plays music to the Bluetooth speaker "1 Home Jams". The Hue lights follow it through the Hue app's Spotify sync on the bridge's music Entertainment area, "Electric Forest", and the Govee lights through their own Music mode (microphone). Every step runs from the iPhone or either MacBook. Steps: `skill/electric-forest/SKILL.md`, sections "Play music on the speaker" and "Make the lights follow the music".

## Pending

- **Google Home scripts must cover Signe 2 and all five Hue Go lanterns.** The scripts in `google-home/` name one `Signe` and one `Lanterns`. Update the themes note so every theme, All Off included, sets Signe 2 and each lantern (or a group that syncs under one name), then copy the scripts here again.
- **Signe gradient direction:** check on the real lamp that the first colour in each scene's gradient is the top of the lamp.

## Keep out of this repo

It is public: no order numbers, address or unit, LAN IP or MAC addresses, device serials or keys.

## Tests

```
python3 scripts/test_hue_apply.py && node check_guide.mjs
```
