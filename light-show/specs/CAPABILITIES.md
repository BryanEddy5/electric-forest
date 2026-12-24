# Capabilities: what each light can do, and what we use

The gap list for using all of the hardware. Facts come from the lamp pages in [`lamps/`](lamps/README.md); this page only compares them. "Claimed" means a maker or another owner says so and we have not tested it. 2026-12-24.

The limit for every row: 3 flashes in any second at most, all lights together, projectors excepted ([no limit](../SPEC.md)). Using more of a lamp means more zones, layers and colours, not more speed.

| Light | Hardware can | Used today | Next step |
|---|---|---|---|
| Baddie Lamp | 3 layers (2 lit at once): ceiling ripple with its own speed, 8-zone ring, white lower light | Ceiling colour and movement | Ring in a second colour, turning slowly; test ripple speed; lower light in white only |
| Firefly | 20 or more zones, height mapped | A four-colour swirl, already in the helper | Spiral and climb |
| Neon Willow | 24 zones, measured; zone 0 at the floor | A rising fill in songs with no plan | Climb and run-up in planned songs |
| Dusk Sprite | 17 zones, all seen on camera: 0 at the top, 16 at the floor, evenly spaced. No separate base ring over local control | One colour in themes; gentle drift in the show | Fix the helper build that uses the zones, which failed its flash safety review: don't load it as it is. Let's Go, Love Darts, Over the Moon and Heavy are already at 3 red flashes a second, so add no red or accents to them |
| Dawn Sprite | Same model as Dusk Sprite, arrives Dec 27. 17 zones claimed, not tested on this lamp | Nothing | Map it, then mirror Dusk Sprite upside down |
| Third Floor Lamp 3 (no name yet) | Same model as Dusk Sprite. 17 zones claimed, not tested on this lamp | Nothing | A name and a spot from Bryan, then map it |
| Glow Moss (TV Strip) | Colour zones along the strip: 10 claimed by the Govee account; 7 seen one by one on camera, each lighting its own spot, red, green and blue as sent | Nothing | Map zones 7 to 9 with the strip's lower end in view, then pick its spot |
| Stargazer | Aurora, laser stars, motors | Nothing in the show | Find which parts answer on their own; laser label first |
| Vine Lights | 2 strings of 60 points | Nothing | Needs a small bridge; map points by camera |
| Spotlights | 4 lights, claimed one colour for the set | Nothing | Test a colour per light |
| Mirror Ball | Motor and 2 pin spots | On and off | Accent on big moments only |

## Outside the show

- **Google Home themes** can set only one colour and brightness for a whole lamp. Zones might be reachable by voice: a DIY scene per lamp saved in Govee Home, put in one Tap-to-Run, synced to Google Home and called with "Activate <name>". This comes from Govee and community pages and is not tested on these lamps; a routine may need it as a typed custom action, and snapshots may lose zone settings.
- **Hue:** the bridge has three colour lights, all in the bedroom and never in the show: the Bedroom Lamp and two Play bars, Moonpetal (right nightstand) and Starpetal (left), facing the headboard.
  - Used today: every theme runs the Hue scene of the same name in the bedroom, and All Off switches the three off.
  - Next step: check each theme on camera, and check which end of the Bedroom Lamp shows the first gradient colour.

## Change log

- 2026-12-24: first version.
- 2026-12-24: added the Play bars Moonpetal and Starpetal.
- 2026-12-24: added the third Floor Lamp 3, and what the bedroom lamps are used for.
- 2026-12-24: TV Strip is an H612F (first recorded as H619Z, from the store listing), and its spot is the one in the placement guide.
- 2026-12-24: Glow Moss (TV Strip): zones 0 to 6 seen on camera.
