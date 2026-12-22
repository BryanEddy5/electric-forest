# Mirror Ball

**Status:** arriving. **Version:** 1

Eliminator M502EL, 12 inch ball with a motor and two pin spots.

## Place

- Suggested: dining side, on a floor pole, or the hook only with the building's OK

## Size and build

Looked up, not measured.

- Ball 0.30 m across and about 1.7 kg; each pin spot about 1.45 kg
- One turn takes 10 s

## Layers and zones

Terms are in [`LAMP-MODEL.md`](../LAMP-MODEL.md). "unknown" stays until it is measured.

| Layer | Zones | Where it lights | Control | Speed | Map |
|---|---|---|---|---|---|
| Motor | not a zone | moves the specks | smart plug | one turn in 10 s, fixed | not needed |
| Pin spots | 2 | specks across the room | smart plug | on and off | not mapped |

## Job in the show

- Accent: Twitterpated only at first; other songs once it has passed its flicker test

## Not used yet

- Everything: it has not arrived

## Settings and limits

- It can't follow a beat
- About 10 specks a second may pass one point, by our arithmetic. That is close to the speed people find most flickery, so start dim and short
- The motor holds about 5 lb

Draft settings:

```json
{"job": "accent", "on": "big moments", "min_on_bars": 16}
```

## Feedback and history

- none yet

Full history: [`METRICS.md`](../METRICS.md).

## Tests before it is approved

- [ ] Hang it safely and check the weight
- [ ] Do the motor and pin spots need two plugs?
- [ ] Time ten turns and the plug's delay
- [ ] Watch it dim for 30 s: comfortable from the couch and the floor?
- [ ] Bryan, after dark

## Open questions

- Pole or hook?

## Change log

- 2026-12-21, v1: first version.
- 2026-12-21: size and build added from published sources.
