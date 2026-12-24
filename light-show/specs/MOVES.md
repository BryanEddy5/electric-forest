# Moves: how the lights handle each part of a song

Bryan, 2026-12-21: "We we should think through some transitions, opening closing algorithms", "Beat drops, course, hooks, etc". One shared set of moves; each song picks its own and sets the numbers. First draft, not built. Only the build, dip and lift in Moon Over Tacoma have been seen on the lamps.

## Ideas behind every move

1. **Contrast makes the moment.** Take light away first, then give it back.
2. **Each moment beats the last one.** The final chorus or drop is the biggest.
3. **The same part looks related each time**, never identical: same colours and movement, one thing added.
4. **Save something.** Rainbow, sparkle, Mirror Ball and Stargazer (Star Projector) are for a few moments, not every chorus.
5. **Everything starts on a downbeat** and is measured in bars.

## Words used

- `L` = brightness of the part, 0 to 1. `peak` = the song's brightest level.
- `ease(t)` = slow start, slow end.
- Movement: `drift` (colour slides), `swell` (slow rise and fall), `climb` (light rises up a lamp), `spiral` (turns round a lamp), `pulse` (small beat kick).
- Climb and spiral need the LED maps. Until then use drift and swell.

## The moves

### Open
- **When:** first sound to the first steady beat.
- **Do:** start dark. One lamp wakes first, usually Firefly (Table Lamp), then one more every 2 to 4 bars. `L` rises with `ease` over the intro to about 25% of peak. One colour, the song's deepest.
- **Loud songs:** same, but over 2 to 4 bars.
- **Check:** never brighter than the first verse.

### Verse
- **Do:** steady level, slow drift, small pulses only if the song has a clear beat. Second verse: add one colour or one lamp.
- **Check:** below the chorus by at least a third.

### Build (pre-chorus, riser)
- **When:** energy rises for 4 to 16 bars into a big moment.
- **Do:** `L` climbs by `ease` to 60% of the coming level. Colour changes speed up: every 4 bars, then 2, then 1. Light climbs Neon Willow (Tree Lamp). Colours narrow to one shade.
- **Don't** speed up the flashing, however fast the drum roll goes. Speed up colour and climb instead.
- **Check:** rises all the way, flips stay under the limit.

### Dip
- **When:** just before a drop or a big chorus.
- **Do:** fall to half or lower for 1 beat in flowing songs, 2 beats to 1 bar in heavy songs. If the music goes silent, stay down for the whole silence.
- **Check:** back up within 100 ms of the downbeat.

### Beat drop
- **When:** the downbeat where the bass returns.
- **Do:** Neon Willow and Baddie Lamp (Ceiling Light) hit together at the song's lift; Firefly eases in over about 1 s. New colours arrive with the hit in heavy songs, or ease in over 2 s in flowing ones. Colour runs up from the base of Neon Willow. Then settle by 15% over 2 bars so the groove has room.
- **After:** pulse on every downbeat in bouncy songs, every second one in heavy songs. Pulses stay under 10% (`SPEC.md`) until Bryan decides otherwise. Heavy songs go low between hits, never dark.
- **Second drop:** same colours plus one accent. **Last drop:** full peak and every accent the song is allowed.
- **Check:** lift target met; the last drop is the brightest; 3 flashes or fewer in any second for all lamps together.

### Chorus
- **Do:** wider than a drop, less sharp. The song's main colour pair on all lamps, `L` 70 to 90% of peak, colours changing every 2 bars. Rise into it over the last bar rather than hitting.
- **Repeats:** 1st at 80%, 2nd at 90%, last at 100% of the song's chorus level.
- **Check:** each chorus is at least as bright as the one before.

### Hook
- **When:** the short phrase people remember, sung or played.
- **Do:** one small signature move, the same every time the hook comes back. Examples: two lamps swap colours, one turn of the Firefly spiral, one colour dart from lamp to lamp. Colour or place changes, not brightness.
- **Check:** used only for the hook; recognisable with the sound off.

### Breakdown and bridge
- **Do:** drop to 25 to 30% of peak over 1 to 2 bars. One or two lamps only. No pulses. Slowest drift. A bridge gets a colour the song hasn't used yet, close to its palette.
- **Check:** dimmer than any verse.

### Fill (the last bar before a new part)
- **Do:** a small turn: colours begin sliding to the next part's colours over that bar.
- **Check:** no brightness change over 10%.

### Close
- **Soft songs:** settle with the beat and the song's own close. Rules in `SPEC.md`, "Endings".
- **Flowing and bouncy:** hold the last chorus colour, then ease down over 2 to 4 bars.
- **Heavy:** full hit on the last note, hold for 1 beat, then fade over 2 s.
- **Sudden stop in the music:** lights stop with it.

### Between songs
- **Do:** stay at a low glow in the last song's colour, then slide to the next song's opening colour over about 4 s. A soft song that closed in the dark opens from the dark.

## Numbers by song type

| | Gentle | Flowing | Bouncy | Heavy |
|---|---|---|---|---|
| Open over | 8 bars or more | the intro | 4 bars | 2 to 4 bars |
| Dip | none | 1 beat, to half | 1 beat, to half | 2 beats to 1 bar, to a third |
| Lift | up to 1.4x, eased over 1 bar | 1.7 to 2x | 1.8 to 2.2x | 2.5 to 3x |
| New colours arrive | over 4 to 8 bars | over 2 s | over 1 bar | with the hit |
| Beat pulses, all under 10% for now | none | downbeats | every downbeat, *clearer if Bryan agrees* | every second downbeat, *stronger if Bryan agrees* |
| Close | settles with the beat | eases over 2 to 4 bars | eases over 2 bars | last hit, short fade |

Moon Over Tacoma is a flowing song that closes like a gentle one.

## One idea per song

From each song's Suno style and tags; details in its spec.

- **Moon Over Tacoma:** each lift blooms: brightness on the beat, rainbow easing in after. *Ending:* settles with the beat.
- **Soft Blankets:** choruses warm up like a candle catching; crackle as tiny Firefly shimmer. *Ending:* settles with the beat.
- **So Much:** the looped hook gets a two-lamp colour swap each time. *Ending:* filtered fade: colours dull and dim together.
- **Over the Moon:** one more step of sunrise at each drop: blue, then rose, then amber. *Ending:* filtered fade, holding the last amber.
- **Longer Days:** builds add one lamp per percussion layer; drops widen instead of hitting. *Ending:* percussion leaves, lamps leave one by one.
- **Magic:** full dark in the silence, then violet bloom. *Ending:* last chord held, slow fade.
- **Favorite Thought:** two lamps answer each other when the voices trade. *Ending:* clean ending: ease out over 2 bars.
- **Twitterpated:** steady disco bounce, sparkle on the strings. *Ending:* hold the chorus colour, ease out.
- **Open Heart:** soft double beat like a heart, low and close. *Ending:* eases out on red.
- **The Way You Laugh:** light rolls slowly over the fast drums; true half speed in the breakdown. *Ending:* sunset fade.
- **Sunday Morning:** one long sunrise from first note to final chorus. *Ending:* settles with the beat.
- **Butterflies and Bass:** pink flutter for one voice, purple weight for the other; dark in the silence. *Ending:* last hit, short fade.
- **Let's Go:** fast colour changes, hard edges, little brightness between hits. *Ending:* clean stop.
- **Heavy:** cyan glint for the sweet hook, red and purple for the drops. *Ending:* last hit, short fade.
- **Slow Dance:** sway from side to side, one lean per bar. *Ending:* settles with the beat.
- **Sweet Dreams:** one shared breath; a faint star glint on the bells. *Ending:* the slowest close: the last lamp follows the music box down.
- **Love Darts:** the swoosh throws one colour dart across the lamps and it lands on the drop. *Ending:* fading arps: small glints thinning out.

Three songs were written with silence before every drop: Magic, Butterflies and Bass, and Heavy. The lights go dark for that silence, and only there.

## How a part gets its label

1. Bass, drums and loudness per bar, from the audio.
2. Drop: bass and loudness jump together on a downbeat after a quieter bar. Build: loudness or high sounds rise for 4 bars or more. Breakdown: drums or bass leave. Chorus: the loud section that repeats. Hook: the short phrase that repeats most.
3. The lyrics' section tags are a hint, not proof. They were wrong in places on Moon Over Tacoma.
4. Bryan confirms the hook and the biggest moment of each song. That is one question per song.

## To build

- A `move` name per part in the song's score, with the type's numbers as defaults and overrides per song.
- One simulator check per move, from the lines above.
- Try them in this order on Moon Over Tacoma: Close, Open, Breakdown, then Drop on a heavy song.

## Open questions

- Beat pulses: how clear should they be in bouncy and heavy songs? They are kept under 10% outside big moments today, so they barely show.
- Which moments deserve the rainbow, if every song shouldn't have it?

## Change log

- 2026-12-21: first draft.
- 2026-12-21: added one idea and one ending per song from the Suno prompts.
- 2026-12-23: new lamp names in the text: Neon Willow (Tree Lamp), Baddie Lamp (Ceiling Light), Firefly (Table Lamp), Stargazer (Star Projector). Ids and file names keep the old words.
