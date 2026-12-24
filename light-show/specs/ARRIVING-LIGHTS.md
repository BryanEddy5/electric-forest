# Arriving lights: type, place and draft settings

Draft, 2026-12-21. Nothing here is live. Spots are suggestions until Bryan confirms them. Control is what documents suggest, not tested on our units. Research sources are listed at the end.

**Rule:** a new light stays out of `show_lights` until it passes its tests and Bryan says yes.

## Overview

**Three Floor Lamp 3s in all, not four** (2026-12-24): one is [Dusk Sprite](lamps/dusk-sprite.md), already placed. Two are left, [Dawn Sprite](lamps/dawn-sprite.md) included, and their spots are not decided. The Couch, Left Window and Right Window entries are only suggestions, and which of them Dusk Sprite takes the place of is not assigned. On Dusk Sprite all 17 sections were seen on camera over local control; the other two are not tested.

**Stargazer** is already in Google Home (2026-12-24). It stays on this list because its parts are not tested, its laser label is unread and its beam is not checked against eye level.

| Name | Model | Type | Suggested spot | Control, likely | Job |
|---|---|---|---|---|---|
| Couch Lamp | Govee Floor Lamp 3 (H16B0) | Tall wall wash and glow, 17 sections, 2,100 lm | Behind the couch, aimed at the wall | One colour over Wi-Fi; sections unproven | Beat, gentle |
| Left Window Lamp | Govee Floor Lamp 3 (H16B0) | Same | Left window corner, behind the tree, aimed up through the leaves | Same | Glow |
| Right Window Lamp | Govee Floor Lamp 3 (H16B0) | Same | Right window corner, behind the tree | Same | Glow |
| Stargazer (Star Projector) | Govee Star Light Projector (H6093) | Ceiling projector: aurora and laser stars | There now: on the corner of the chaise couch, pointing inwards at an angle | On, off and brightness; parts unproven | Accent |
| Spotlights | Govee Outdoor Spotlights 2, 4-pack (H7094) | 4 narrow uplights, up to 700 lm each | Balcony, at the outdoor tree | One colour for the set; per light unproven | Glow |
| Vine Lights | 2 Twinkly Dots | String of small colour points | Curtain track and TV console | Live, through a small bridge we'd write | Glow, sparkle at big moments |
| Mirror Ball | Eliminator M502EL, motor and 2 pin spots | Moving specks across the room | Dining side: floor pole, or the hook only with the building's OK | On and off by smart plug | Accent |
| TV Strip | Govee RGBIC strip (H612F), 9.8 ft, already owned | Glow behind furniture | Back edge of the TV stand's top shelf, under the TV | Colour and brightness over Wi-Fi; zones unproven | Glow |
| Bedroom Projector | Govee Galaxy Light Projector 2 Pro (H609D) | Ceiling projector | Bedroom | Keep LAN Control off | Never in the show |

## Draft settings

`share` is how much of the part's brightness the lamp may use. Start low: Firefly (Table Lamp) came in too bright and needed x 0.6. Tune `share` by eye after dark.

```json
{
  "couch-lamp":        {"job": "beat",   "segments": 17, "share": 0.5, "floor": 0.05, "flips_max": 1.0, "dip": true,  "colours": "part"},
  "left-window-lamp":  {"job": "glow",   "segments": 17, "share": 0.4, "floor": 0.05, "flips_max": 0.5, "swell_bars": 8, "colours": "part"},
  "right-window-lamp": {"job": "glow",   "segments": 17, "share": 0.4, "floor": 0.05, "flips_max": 0.5, "swell_bars": 8, "swell_offset_bars": 4, "colours": "part"},
  "star-projector":    {"job": "accent", "on": "big moments", "share": 0.3, "min_on_bars": 8, "colours": "own"},
  "spotlights":        {"job": "glow",   "segments": 4,  "share": 0.3, "floor": 0.05, "flips_max": 0.5, "colours": "part"},
  "vine-lights":       {"job": "glow",   "segments": "read from the lights", "share": 0.3, "floor": 0.05, "flips_max": 0.5, "sparkle": "big moments"},
  "mirror-ball":       {"job": "accent", "on": "big moments", "songs": ["Twitterpated"], "min_on_bars": 16}
}
```

These names are a proposal. The helper doesn't read them yet.

## Things to watch

- **Three floor lamps at 2,100 lm each** can drown the others. Add them one at a time and re-check the balance each time.
- **All lamps together** still share one limit: 3 flashes in any second. Projectors are exempt.
- **Stargazer laser:** one manual excerpt says Class 2, "do not stare into the beam". Check the unit's label. It must not reach eye level for someone lying on the couch or floor, or standing.
- **Mirror Ball:** it turns once every 10 s whatever the song does. By our arithmetic about 10 specks a second could pass one point, close to the speed people find most flickery. Test it dim and short first. The motor holds about 5 lb.
- **Spotlights:** the lamps are for outdoors, but the power adapter is marked indoor use only.
- **Vine Lights:** LedFx doesn't support this model directly.

## First test when each arrives

| Light | Test | What the answer means |
|---|---|---|
| Floor Lamp 3 | LAN on, 17 sections, one red dot moving slowly | A dot: every section can move. One colour: whole lamp only |
| Stargazer | Send on, brightness, then red | Shows which of aurora, stars and motors respond |
| Spotlights | 4 sections: red, green, blue, white | Four colours: each can be set alone |
| Vine Lights | Read the number of lights, then one moving point at rising speed | The fastest smooth speed |
| Mirror Ball | Motor and pin spots switched separately, ten turns timed | Whether they need two plugs, and the plug's delay |
| TV Strip | Same as Floor Lamp 3 | Same |
| Bedroom Projector | LAN off, then a network scan | It must not answer |

Then the six-step test plan in `SPEC.md`, one light at a time.

## Sources

- Floor Lamp 3: [Govee](https://us.govee.com/products/govee-floor-lamp-3), [segment count](https://raw.githubusercontent.com/Galorhallen/govee-local-api/develop/SUPPORTED_DEVICES.md)
- Local control of H16B0, H6093, H7094: [Home Assistant](https://www.home-assistant.io/integrations/govee_light_local/)
- Stargazer: [Govee US](https://us.govee.com/products/govee-star-light-projector), laser class from an excerpt of a [manual copy](https://manuals.plus/govee/h6093-star-light-projector-aurora-manual), not opened
- Spotlights: [Govee US](https://us.govee.com/products/govee-outdoor-spotlights-2), [Govee UK](https://uk.govee.com/products/govee-outdoor-spotlights-2)
- Twinkly protocol: [xled](https://xled-docs.readthedocs.io/en/latest/protocol_details.html)
- Mirror ball kit: [Markertek](https://markertek.com/product/AMDJ-M502EL)

## Change log

- 2026-12-21: first draft.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
- 2026-12-24: added what Dusk Sprite showed about this model, and that Stargazer is in Google Home.
- 2026-12-24: Stargazer's spot recorded: on the corner of the chaise couch.
- 2026-12-24: TV Strip is an H612F (first recorded as H619Z, from the store listing), and its spot is the one in the placement guide.
