# Moves: design for the `move` setting

**Status:** design, 2026-12-21. Nothing here is built or seen on a lamp. It turns [`MOVES.md`](MOVES.md) into data, checks and build steps, inside the limits in [`SPEC.md`](../SPEC.md).

**Main decision:** most moves need no new program code. A small offline script fills in a part's ordinary settings from its move and song type, and the helper plays them as it does today. Only Close, Open and four small settings need the helper to change.

## 1. The data
### Song fields
| Field | Values | Meaning |
|---|---|---|
| `type` | `gentle`, `flowing`, `bouncy`, `heavy` | picks the defaults column below |
| `peak` | 0 to 1 | the song's brightest `cap`; Moon Over Tacoma 0.90 |
| `lift` | number | target at a big moment; Moon Over Tacoma 2 |
| `move_set` | `{"verse": {"cap": 0.3}}` | this song's own numbers for a move |
| `moves_on` | list, default empty | which program-side moves run: `close`, `open` |

### Part fields
- `move`: one of `open`, `verse`, `build`, `drop`, `chorus`, `hook`, `breakdown`, `close`.
- `opening`: on the first part only (section 3).
- `ending`: on the last part only (section 3).
- `cap_to`, `cap_to_bars`: new. The level glides from `cap` to `cap_to` over that many bars, or over the whole part.

`dip`, `fill` and `between` are not parts. They sit on the edge between two parts, and a one-beat part would break the "starts on a downbeat" check. The script writes them onto the part before (`dip_s`, `dip_level`, `fill`) or onto the song change.

### Order, weakest first
1. The helper's built-in default
2. `default.feel`
3. The song's `feel`
4. The move's default for the song type
5. The song's `move_set`
6. The part's own value, which always wins

Steps 4 to 6 are worked out by `choreo/moves.py`, from a draft to a full score. The helper never looks up a move default. So:

- Existing scores play unchanged: they have no `moves_on`, and a `move` label alone does nothing.
- The draft is the source. Never run the script on the live file.
- Keep the defaults inside the script. The helper reads every `choreo/*.json`, and a `default` block there would replace the live one.

### Defaults by song type (levels are shares of `peak`)
| Setting | Gentle | Flowing | Bouncy | Heavy |
|---|---|---|---|---|
| Open | 0.40 | 0.22 | 0.25 | 0.15 |
| Verse | 0.65 | 0.35 | 0.40 | 0.35 |
| Build | 0.75 | 0.45 | 0.45 | 0.35 |
| First drop | not used | 0.72 | 0.75 | 0.65 |
| Last drop | not used | 1.00 | 1.00 | 1.00 |
| First chorus | 0.80 | 0.72 | 0.72 | 0.50 |
| Last chorus | 1.00 | 0.90 | 0.90 | 0.60 |
| Breakdown | 0.60 | 0.28 | 0.28 | 0.22 |
| `fade_s`, smooth parts | 5 | 3 | 2 | 1 |
| Dip | none | 1 beat | 1 beat | 2 beats |
| `pace_bars`, loud / quiet | 8 / 16 | 2 / 8 | 2 / 4 | 2 / 4 |

- Drops and choruses in between are spaced evenly.
- Flowing lands on Moon Over Tacoma's live numbers to within 0.01: Rise 0.41, Lift 1 0.65, Final lift 0.90. Its Peak (0.85) stays its own value; even spacing would give 0.77.
- Tree Lamp glow (`led_floor`): 0.25 x cap in quiet parts, 0.15 x in a build, 0.45 x in a drop or chorus.
- Table Lamp swell: 0.42 to 0.60 x cap in quiet parts, 0.37 to 0.55 x in loud ones. The 0.6 cut is already in these.
- Part before a big moment, from the approved Rise: `up_scale` 0.6, `up_amp` 0.4, `dip_level` 0.15.
- The script warns when that part's Ceiling Light level (`cap` x `up_scale`) or Tree Lamp glow is above the coming one divided by `lift`.
- The script refuses `fade_s` above 5: LedFx rejects the whole command, the level change included.

## 2. Each move
"Now" = settings that exist. "New" = helper code. "Can't" = not with today's lamps.

- **Open**
  - Now: `cap`, `led_floor`, swell range, `up_scale`.
  - New: `opening`, the rise from dark with lamps waking in turn.
  - Can't: a guaranteed dark start after a different song (section 3, "Skip").
- **Verse**
  - Now: everything. Second verse: one more colour, or 10% more `cap`.
  - Can't: "add one lamp". All three are already on.
- **Build**
  - Now: `cap`, `pace_bars`, colours narrowed to one family.
  - New: `cap_to` for the climb. Faster colour changes (4, 2, 1 bars) come from splitting the build into parts.
  - Can't: climb the Tree Lamp. Its zones are mapped now, but its music effect fills by loudness, not by place; a climb needs the helper to set the zones itself.
- **Dip**
  - Now: `dip_s`, `dip_level` (Ceiling Light). `dip_s` 0 turns it off.
  - New, only for songs with real silence: a dip to dark. The Tree Lamp's dip is fixed at 0.4 x; keep that.
- **Drop**
  - Now: `moment`, `moment_amp` 0.16, rainbow colours, Table Lamp easing in.
  - New: `cap_to` = 0.85 x `cap` over 2 bars, the "settle".
  - Can't: colour running up from the base; hard colour changes with the hit (Ceiling Light colour steps are limited).
- **Chorus**
  - Now: `moment` false and `fade_s` of one bar, so it swells in. Level by repeat.
  - The rise happens in the chorus's first bar, not the bar before. Accept that.
  - Can't: "wider". Three lamps are the full width.
- **Hook**
  - Now: one fixed colour list for the Ceiling Light, the same at each return, with no level change.
  - New, later: Tree Lamp and Table Lamp swap colours.
  - Can't: a dart from lamp to lamp with only three lamps, or the Table Lamp spiral (tried, "Too subtle"). Its climb was liked, but needs zone colours: a later build.
- **Breakdown**
  - Now: everything. Mode `calm` has no pulses.
  - Can't: "one or two lamps only", since no lamp may go dark mid-song. Use the glow floor on the third.
- **Fill**
  - New: `fill` starts the Ceiling Light's fade to the next part's first colour one bar early.
  - Can't: the other two lamps. Their colour change is a whole-effect blend; leave them out.
- **Close**
  - Now: only a dim glow that holds.
  - New: `ending` (section 3).
  - Can't: Ceiling Light fully out by brightness alone; its lowest is 1. It needs the lamp's off command, untested.
- **Between**
  - Now: the last glow holds until the next song.
  - New: start the first part's Ceiling Light colour when the song changes. Today no colour is sent until the first colour step.

## 3. Close and Open
### Fields
One format replaces the two in the Soft Blankets and Sweet Dreams drafts. Both fit it without changing their numbers. Times are song positions in seconds, worked out offline from the beat map.

```json
"ending": {
  "from":   {"ceiling": 0.78, "tree": 0.90, "table": 0.48},
  "falls":  [[236.00, 0.55], [237.84, 0.47], [241.52, 0.30], [243.36, 0.15]],
  "fall_s": 1.47,
  "close":  {"ceiling": [241.52, 1.47], "tree": [243.36, 1.47], "table": [245.20, 0.95]},
  "tree_still": 0.67,
  "settle": "#1E40FF"
},
"opening": {"table": [0.22, 4.0], "tree": [4.02, 4.0], "ceiling": [7.82, 4.0]}
```

- `from`: each lamp's level as the ending starts. Fixed in the data, so a seek needs no memory.
- `falls`: `[start, share of from]`. An optional third value is that fall's own length. A bar with no entry is a hold.
- `close`: `[start, length]` of that lamp's last fall, to 0. It leaves the shared falls there.
- `opening`: `[start, length]` of each lamp's rise.
- The ending begins at the first fall, which may come before the last part's `at`.

### How it runs
- **Level:** one pure function, `share(lamp, position)`, eased at both ends, sent every 100 ms to all three lamps' senders. A fall lasts 0.8 of a bar, then rests.
- **While an ending runs it owns all three lamps.** These stop: downbeat kicks, the Table Lamp swell, loudness following, part repaints, and the lowest-level limits (8 and `direct_min_visible`).
- **Never up:** the level sent is the lower of the last one and the curve. A jump in position resets this.
- **Limit:** 5 points per 100 ms both ways, so any jump becomes a glide of 2 s or less.
- **Tree Lamp:** switch once, at the first fall, to a still effect (`fade`, as the Table Lamp uses). Its music effect can't be silenced: LedFx's lowest sensitivity is 0.3, so the swell at 3:59 could brighten it. `tree_still` is that effect's brightness, set to match the light before it.
- **Colour:** Tree Lamp and Table Lamp slide once to `settle`. The Ceiling Light changes colour only between falls: sharing commands during a fall makes its brightness steps up to 8 points, against 5 without (worked out from the sender's rules).
- **Opening** multiplies the part's normal level by 0 to 1. At 1 the song plays exactly as today. If the lamps aren't dark at the start, a lamp still waiting holds the lower of its own level and the opening level.

### Falls and holds, worked out offline
For each bar, compare its loudness with the quietest bar so far in the ending:

- 10% or more quieter: fall to follow it.
- Within 10%: a small fall, x 0.85.
- 10% or more louder: hold. The author can overrule any bar; nothing listens live.

**When the drums stop,** use one long last fall (a third value in `falls`, or a longer `close`) down to the last note instead of bar-by-bar falls.

### What happens when
| Event | Result |
|---|---|
| Seek into the ending | glides to that position's level in 2 s or less |
| Seek or loop back out | normal level and effect return, same glide |
| Repeat-one | dark at the end; `opening` starts from dark. The position is read every 0.5 s, so the first rise can start up to 0.5 s late |
| Skip during the ending | the ending is dropped; the next song eases from the current level, not from dark |
| Skip back to the start while bright | lamps glide down to the opening level, not to dark first |
| Next song has no `opening`, lamps dark | all lamps rise together over 4 s |
| Pause | levels freeze within about 1 s. Today the position runs on, so a pause would play the fade to dark |
| Resume | holds until the curve reaches that level, so no rise |
| No next song | stays dark |

- **Skip risk:** at each new song the helper switches the Govee lamps off and on in LedFx. After a dark close that could flash a lamp's own scene. Check it on camera; if it flashes, skip that step after a dark close.
- **Spotify crossfade and Automix must be off,** or the close is cut short. Not checked.

### Moon Over Tacoma, worked
The music winds down **one bar before the live Outro part**: at 236.00 s loudness halves and the bass falls by more than half (read from the audio file). The live part starts at 237.84 s. So the ending starts at 236.00 s.

One bar is 1.84 s. Loudness is the beat map's energy, mean per bar; the bar before 236.00 s is 0.96.

| Downbeat | Loudness | Rule | Share | Ceiling Light | Tree Lamp cap | Table Lamp |
|---|---|---|---|---|---|---|
| 236.00 | 0.48 | fall | 0.55 | 78 to 43 | 90 to 50 | 48 to 26 |
| 237.84 | 0.53 | small fall (9.7% up, just under a hold) | 0.47 | 37 | 42 | 23 |
| 239.68 | 0.54 | hold (swell) | 0.47 | 37 | 42 | 23 |
| 241.52 | 0.32 | fall | 0.30 | closes, out 242.99 | 27 | 14 |
| 243.36 | 0.14 | fall | 0.15 | out | closes, out 244.83 | 7 |
| 245.20 | 0.03 | last fall | 0 | out | out | closes, out 246.15 |

- Fastest change per 100 ms (arithmetic, not a lamp): Ceiling Light 3.7 points, Tree Lamp 4.1, Table Lamp 2.2.
- `from`: the Ceiling Light's 0.78 is its mean in the last recorded Final lift. The Tree Lamp's is the live `cap`, the Table Lamp's the live `gentle_hi`; its swell is at the top at 236.0 s.
- `tree_still` 0.67: the Tree Lamp averaged 0.43 in that recording; cyan at cap 0.90 gives 0.64; 0.43 / 0.64 = 0.67.
- The last clear note is at about 244.0 to 244.5 s. A faint tail runs to the end of the file at 246.5 s.
- **If the Table Lamp seems late,** use `"table": [243.36, 2.2]` and drop the 243.36 fall: it goes out at 245.56 s, sharing the Tree Lamp's downbeat.
- **Colour:** today the Outro turns the Tree Lamp and Table Lamp amber, because the part's other colour (`#0A1A4F`) is too dark to glow. `#1E40FF` is the deepest blue already used that still shows.

**Opening:** the Table Lamp wakes on the first downbeat (0.22 s), the Tree Lamp two bars later (4.02 s), the Ceiling Light two bars after that (7.82 s). Each rises over 4 s, so all are up at 11.8 s, at today's intro levels: 8 to 12, 20 and 20.

## 4. One simulator check per move
All on commands sent, not light seen. The simulator must first learn `ending`, `opening`, `cap_to`, the 5-point limit and the Table Lamp's song-wide swell.

| Move | Pass |
|---|---|
| Open | each lamp starts at 0 within 50 ms of its downbeat, never falls while rising, takes 4 s (within 0.2 s), and stays at or below the first verse |
| Verse | mean at most 0.67 x the next chorus or drop; gentle 0.85 x |
| Build | no bar more than 2 points below the one before; 2 flips a second or fewer |
| Dip | 0.5 x or lower; back to full within 100 ms; gentle songs have none |
| Drop | lift at or above the song's `lift`; no drop dimmer than an earlier one; last one brightest; whole room 3 flashes a second or fewer |
| Chorus | no chorus dimmer than the one before; no step over 10 points in 100 ms |
| Hook | same colour list every time; level within 10% of the part before |
| Breakdown | dimmer than the part before; no pulses |
| Fill | level moves 10 points or less in that bar; colour starts within 50 ms of its downbeat |
| Close | no rise at all; each fall starts within 50 ms of a downbeat while the drums play and lasts half a bar or more; no step over 5 points; Table Lamp last or level with the last; all at 0 within 1 s of the last sound |
| Between | dark stays 0, or the glow stays within 2 points; colour steps 15 RGB or less |

Run Close and Open again with a seek to 240.0 s, a loop from 246.5 to 0, a pause at 238 s and a skip at 242 s. Pass: no step over 5 points per 100 ms.

Two faults in today's simulator to fix with this:
- It fails any score whose first part starts at 0.0. Exempt the first part.
- It judges the Tree Lamp's lift on `cap` alone, so Lift 1 reads 1.65x and fails, though the recorded feed gave 2.47 to 2.62x. Judge `led_floor` as well.

## 5. Conflicts and recommendations
| Conflict | Found by | Recommendation |
|---|---|---|
| Gentle lift: eased over 1 bar, no dip (MOVES); dip and full in 100 ms (SPEC) | Soft Blankets | Follow MOVES for gentle songs; add the exception to SPEC |
| Build to 60% of the next level; a 2.5x lift allows 40%, 3x a third | Butterflies, Heavy | The lift wins: next level divided by `lift` |
| Verse a third below the chorus; gentle songs may rise only 1.4x | Sweet Dreams, Heavy | Keep a third for flowing and bouncy; 15% for gentle; a warning for heavy |
| Breakdown 25-30% of peak and dimmer than any verse | all four | Keep only "dimmer than the part before" (SPEC) |
| Open from dark, one lamp at a time; no lamp dark mid-show (SPEC) | Butterflies, Sweet Dreams | Allow dark only after a dark close; otherwise wait at the last glow |
| Whole opening 4 s (SPEC); one lamp every 2 to 4 bars (MOVES) | this design | 4 s per lamp, 2 bars apart |
| Ending order against the song's own close | Soft Blankets | Settled in SPEC: the song decides, Table Lamp last |
| Falls on downbeats; Sweet Dreams has one on a plain beat | Sweet Dreams | Allow it as the glide after the drums stop |
| Heavy close: full hit, then a 2 s fade; the song ends 0.9 s after its last hit | Butterflies, Heavy | Hold the glow unless 2.5 s remain |
| Dark silence before drops; the audio has none | Butterflies, Heavy | Measure first. Remove both songs from the SPEC exception; check Magic |
| Heavy dip of 2 beats to 1 bar; the music doesn't dip | Heavy | 1 beat unless the audio dips too |
| New colours with the hit; colour steps are limited (SPEC) | Butterflies, Heavy | Brightness hits, colour eases over 2 s |
| Chorus colours every 2 bars; song specs say 8 or 16 | Soft Blankets, Sweet Dreams | The song spec wins |
| Pulses: none for gentle, stronger for heavy; under 10% (SPEC) | all but Sweet Dreams | Stay under 10%; the song spec may allow them in a gentle chorus |
| Crackle on the Table Lamp, the calmest lamp (SPEC) | Soft Blankets | Leave it out |
| Ceiling colour always drifting (SPEC); still during falls here | this design | Exempt endings |
| Soft Blankets' Closing has `fade_s` 8; LedFx's limit is 5 | this design | Set 5 in the draft, and cap it in the helper |

## 6. Build order
First, the two fixes waiting in `sck/next` must be live and judged: `fix_ceiling_send`, then `tree_cap_ramp`. Close needs both. Each step below that reaches a lamp gets its own [`METRICS.md`](METRICS.md) row before it goes live.

| Step | What | Switch | Rollback | Prediction |
|---|---|---|---|---|
| 1 | `share()` in the helper's tested logic block, the same in the simulator, and the Close and Open checks | none; no lamp | delete it | Moon Over Tacoma passes Close with no step over 5 points |
| 2 | Close on Moon Over Tacoma; Ceiling Light stops at 1 | `moves_on: ["close"]` | empty the list; 15 s, no restart | the last 10 s read as one settling fade; a faint ceiling glow is left |
| 3 | Ceiling Light fully off and back on, tested alone first | `ceiling_off` | set false | dark within 0.5 s, and no flash when it returns |
| 4 | Open on Moon Over Tacoma | add `"open"` | remove it | repeat-one rises from dark, Table Lamp first, all up by 12 s |
| 5 | Song change after a dark close | `dark_rejoin_skip` | set false | no flash between two songs |
| 6 | `choreo/moves.py` with the defaults | none; offline | keep the old score | the live Moon Over Tacoma score comes out identical |
| 7 | Breakdown, then `cap_to` and Drop on a heavy song | `cap_to` in that song's score | restore the score | the second bar after a drop is about 15% lower and the lift still passes |
| 8 | Fill, Between and the hook swap, one at a time | one field each | remove the field | colour turns before the part does, with no visible brightness change |

If Step 2 fails its check on the lamps, stop there. Steps 3 to 5 depend on it.

## 7. Open choices, recommendation first
- **Closing colour, Moon Over Tacoma:** blue `#1E40FF`, or the amber it ends on today. Taste.
- **Last light:** Table Lamp out at 246.15 s with the faint tail, or 245.56 s with the last clear note. Needs a listen.
- **Opening:** lamps wake two bars apart, or all together over 4 s. Taste.
- **After the last song:** stay dark, or return to a low glow after 10 s so nobody lies in a black room. Taste.
- **Gentle songs:** no dip, eased lift, or keep the dip. Taste, on Soft Blankets.
