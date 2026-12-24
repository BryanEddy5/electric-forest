# Lamps: the inventory

The show's lamps, in the living room, and the lamps named to join them. This file owns each lamp's id, name, former names and model. The names have been in use since 2026-12-23. Where each lamp stands, its role and its LedFx id are in [`SPEC.md`](../SPEC.md#lights); looks, limits and tests are on its own page.

The ids keep the old words on purpose: they tie together [`lamps.json`](lamps.json), the lamp pages and the mapping scripts. The running show finds its lamps by their LedFx ids instead.

| Id | Name | Former names | Model | Page |
|---|---|---|---|---|
| `tree-lamp` | **Neon Willow** | Tree Lamp, "Left Tree" | Govee H8072 floor lamp | [page](lamps/tree-lamp.md) |
| `ceiling-light` | **Baddie Lamp** | Ceiling Light, "Uplighter" | Govee H60B0 Uplighter | [page](lamps/ceiling-light.md) |
| `table-lamp` | **Firefly** | Table Lamp | Govee H8022 | [page](lamps/table-lamp.md) |
| `star-projector` | **Stargazer** (not in the show yet) | Star Projector | Govee H6093 Star Light Projector | [page](lamps/star-projector.md) |
| `dusk-sprite` | **Dusk Sprite** (gentle only) | Floor Lamp 3 | Govee Floor Lamp 3 H16B0 | [page](lamps/dusk-sprite.md) |
| `dawn-sprite` | **Dawn Sprite** (not here yet) | none | Govee Floor Lamp 3 H16B0 | [page](lamps/dawn-sprite.md) |
| `tv-strip` | **Glow Moss** (not in the show yet) | TV Strip, "Moss" | Govee H612F RGBIC strip, 9.8 ft | [page](lamps/tv-strip.md) |

The third Floor Lamp 3 has no name yet, so it has no id, row or page. The bedroom lamps (Bedroom Lamp, Moonpetal and Starpetal) are never in the show and are not listed here.

Lights still to join: [`ARRIVING-LIGHTS.md`](ARRIVING-LIGHTS.md).

## Change log

- 2026-12-23: first version.
- 2026-12-24: added Dusk Sprite.
- 2026-12-24: added Dawn Sprite, which has not arrived yet.
- 2026-12-24: added Glow Moss (TV Strip).
