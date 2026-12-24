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
- `scripts/lamps.py`: reads every lamp's state and records its use; it never changes a lamp. `scripts/test_lamps.py` tests it.
- `scripts/iphone/phone.sh`: drives the iPhone through iPhone Mirroring on the home Mac, so a session can change a lamp's settings in the Govee Home app.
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

Drop `--dry-run` to write them. `--scene <name>` picks one scene; `--activate <name>` turns it on. The lights must be named in the Hue app first: `TV Halo Left`, `TV Halo Right`, `Signe`, `Signe 2`, `Lantern 1` to `Lantern 5`, and `Mirror Ball` (the smart plug), in the room "Living room". The two Play bars and the first Signe are not among them: they stand in the bedroom as `Moonpetal`, `Starpetal` and `Bedroom Lamp`, so `TV Halo Left`, `TV Halo Right` and `Signe` match no light in the living room until one there gets the name. Each scene is saved as "<theme> Hue", so a Google Home theme and its Hue scene never share a name.

## Check the lamps

```
python3 scripts/lamps.py scan
```

It lists each lamp per room: online, power, brightness, colour and whether LedFx is streaming to it. `--room living` or `--room bedroom` reads one room. `watch --seconds 3600` records every change and each lamp's on-time for an hour in `~/.local/state/electric-forest/lamps.db`, then prints a summary. The Hue lamps are read only when `HUE_KEY` is set, the same way as above.

While LedFx streams to a Govee lamp, the lamp reports its last static colour, not what it displays. The LedFx pixel output shows what was sent. Only a camera proves that the lamp responded.

## Load the Google Home themes

Paste each file in `google-home/` into the Script Editor at home.google.com (Automations, Add new), Validate and Save. The Script Editor needs Google Home Public Preview. Device names must match the themes note exactly. `Dusk Sprite` is the Govee floor lamp H16B0 across the TV from Neon Willow; Google Home already has it under that name.

The scripts name the lamps in Google Home on 2026-12-24: `Neon Willow`, `Baddie Lamp`, `Firefly`, `Stargazer` and `Dusk Sprite` in the living room, and `Bedroom Lamp`, `Moonpetal` and `Starpetal` in the bedroom. Every theme also sets the bedroom: it runs the Hue scene of the same name in the room "Bedroom" (All Off switches the three lamps off). `living-room-only.yaml` holds the same themes without the bedroom, said as "Living <theme>". `bedroom-only.yaml` holds them for the bedroom alone, said as "Bedroom <theme>". The themes note keeps the full design; add a lamp's lines back from it (or from git history) when the lamp is added to Google Home. `balcony-add-on.yaml` is not trimmed: don't load it until the balcony lights and a "Balcony" room exist. Whether a theme phrase clashes with the Hue bedroom scene of the same name is not tested.

## Bedroom scenes

The themes run these Hue scenes, saved on the bridge in the room "Bedroom". `scenes/` and `hue_apply.py` don't make them (those are the living room "<theme> Hue" scenes), so they are recorded here.

| Scene | Bedroom Lamp | Moonpetal and Starpetal | Brightness |
|---|---|---|---|
| Sherwood Dusk | #FFB000 | #008080 | 40 |
| Electric Forest | #FF00A0 | #8A2BE2 | 80 |
| Bass Canopy | #FF1A1A | #5B00FF | 100 |
| Starfall | #0A1A4F | #00E5FF | 10 |
| Movie | off | #FFFFFF | 10 |
| Wind Down | #FF9329 | #FF9329 | 15 |

## Speaker and music sync

The iPhone or either MacBook plays music to the Bluetooth speaker "1 Home Jams". The Hue lights follow it through the Hue app's Spotify sync on the bridge's music Entertainment area, "Electric Forest", and the Govee lights through their own Music mode (microphone). Every step runs from the iPhone or either MacBook. Steps: `skill/electric-forest/SKILL.md`, sections "Play music on the speaker" and "Make the lights follow the music".

## Pending

- **Add each new lamp to the Google Home scripts** once Google Home has it, starting with Dawn Sprite, mirrored with Dusk Sprite: [the lines to add](light-show/specs/lamps/dawn-sprite.md#when-it-arrives).
- **Signe gradient direction:** check on the real lamp that the first colour in each scene's gradient is the top of the lamp.

## Keep out of this repo

It is public: no order numbers, address or unit, LAN IP or MAC addresses, device serials or keys.

## Tests

```
python3 scripts/test_hue_apply.py && python3 scripts/test_lamps.py && node check_guide.mjs
```
