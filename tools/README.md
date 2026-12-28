# Video engine (`tools/`)

Everything that is the same in every video lives here, written once: timing from the voice script, the shot
library, the compositor, the score and SFX, the mix, transcription and alignment, the main and vertical renders,
contact sheets, thumbnails and QA. A video folder only holds what is new for that topic.

```
python3 tools/wi.py setup                    # once per machine: libraries + ASR model + orchestra samples (~2 min)
python3 tools/wi.py <slug> new               # creates runs/<slug>/video/{shots,cues,vertical_plan}.py from templates/
python3 tools/wi.py <slug> style collage     # visual style: atlas (default) | cinematic | collage -> video/run.json
python3 tools/wi.py <slug> timeline          # beat keys, aliases, spans, mood, hard cut
python3 tools/wi.py <slug> sheets            # Checkpoint 2: one still per shot, 9 per sheet (video/sheets/)
python3 tools/wi.py <slug> sheet firstframe 0  # + `vsheet short 0`, `vsheet reel 0`: the sound-off first-frame test (see below)
python3 tools/wi.py <slug> anchors all       # after the voiceover: real word timing for main, Short, Reel
python3 tools/wi.py <slug> render 1/3        # ... 2/3, 3/3 (each < 10 min on 2 CPUs), then:
python3 tools/wi.py <slug> render join       # mix + mux -> video/out/MAIN.mp4, then QA
python3 tools/wi.py <slug> vertical short 1/2   # ... 2/2, then `vertical short join` -> SHORT.mp4 (+ QA)
python3 tools/wi.py <slug> vertical reel     # a ~40 s Reel fits in one call
python3 tools/wi.py <slug> preview 40 55     # quick look at 40-55 s with the voice
python3 tools/wi.py <slug> remix             # audio fix only: rebuild the mix, re-mux MAIN.mp4
python3 tools/wi.py <slug> qa FILE [seconds] # -14 LUFS +-1, true peak <= -1 dB, no black > 0.5 s, length
python3 tools/wi.py <slug> check [part]      # every rule as code -> PASS / WARN / FAIL (see below)
python3 tools/wi.py <slug> voice plan --balance N   # AI Awaaz pre-flight (free): lint, chunks, cost vs balance
python3 tools/wi.py <slug> voice fetch main 3 URL   # after generate_speech: download chunk 3 (+ character ledger)
python3 tools/wi.py <slug> voice qa                 # every sentence: speed, gap, flat delivery, words not heard
python3 tools/wi.py <slug> voice build              # breathing room + exact pauses (speed untouched) -> audio/final/*.wav
python3 tools/wi.py <slug> broll get NAME URL PAGE CREDIT   # one real clip (direct file link) -> runs/<slug>/broll/
python3 tools/wi.py <slug> broll list               # clips, where they are used, footage share of the main video
python3 tools/wi.py voice measure FILE ...          # speed + pitch range of any audio (calibration)
```

## Voiceover: AI Awaaz (`krwi/awaaz.py`, Krishna, 13 Dec 2026)

Krishna's clone "Krishna Raba" (settings `awaaz`), model v2, language en-IN. One generation per beat (max ~1,200
characters), so a bad take costs one chunk. The flow, and what each step costs:

1. `voice plan --balance N` (free): digits, slang, sentences over 24 words, emotion tags (max 2 a beat, known ones
   only), subscribe asks (main: yes; verticals: never), chunk sizes, total characters + 15% redo reserve vs balance.
2. For each chunk in `voice/awaaz_plan.json`: `generate_speech` (text, voice_id, model, language, the job's speed,
   title) -> `voice fetch JOB IDX URL`. Tags and breaks are not charged.
3. `voice qa` measures each sentence against its words: speed inside the sentence (settings `wpm`), the gap after it
   (`gap`), pitch range vs the run's own median (flat), words the speech-to-text didn't hear.
4. Fixes, cheapest first. The voice's speed is never changed (Krishna, 13 Dec 2026: slowing it sounded unnatural;
   speed stays 1.0). `voice build` keeps each take ONE continuous recording (breaths, word tails and room stay), adds
   the take's own room tone where a gap is too short (a bit longer after a fast line, with natural variation), sets
   every planned pause to its exact length, and puts room tone in the beat gaps and the 2.4 s hard silence. Lines
   marked REGENERATE (flat, words not heard) are regenerated alone: `generate_speech` with only that sentence ->
   `voice fetch JOB IDX.S URL --chars N` splices it in -> `voice qa` + `voice build` again. Max 2 tries per line; a
   recurring wrong word goes to `add_pronunciation`.
5. `audio/final/{main,short,reel}.wav` + `audio/pauses_*.json` (the mix swells the music there) + `audio/report.json`
   (read by `check audio`). Then `anchors all` as before. Don't run `trim` on AI Awaaz audio (it would move the pauses).

Speed test (13 Dec 2026): 0.80 / 0.85 / 0.92 -> ~188 / 185 / 209 wpm inside sentences, but any slowing sounded
unnatural to Krishna, so speed stays 1.0 and only pauses are added.

## Real footage (`krwi/broll.py`)

~60% of the main video is real footage, full frame, natural colour (light grade, light vignette, fine grain, a slow
1.00 -> 1.06 push), with the style's labels drawn on top via `layer(clip("name"), ...)`. Clips come from Pexels via
the Chrome extension: the page's direct `videos.pexels.com/video-files/...` link -> `broll get`. `sources.json`
keeps page, credit and `focus` (0-1, where the subject sits, so crops never cut it). A missing clip renders as a
red "CLIP MISSING" frame, so contact sheets show it. In collage, footage plays smooth (not 12 fps).

## Verticals are native 9:16

`vertical_plan.py` builds plans from `native(start, fn)` shots drawn on the 1080x1920 canvas: `vclip()` (footage
filling the frame), `vbig()`, `vcount()`, `vstack()`, or a vertical redraw of a hero shot. `scene()` (a reframed
main-video frame) only where it still reads; `check shots` warns under 70% native.

## One check (`wi.py <slug> check [script|audio|shots|video|text]`)

| Part | Checks |
| --- | --- |
| script | slang/filler, emotion tags (max 2 a beat), like/subscribe in the main video (after the first third) and never in a Short/Reel, the verticals end pointing to the full video; minute one: no setup talk, no spoken channel line, 2+ curiosity lines; digits / `"""` / moods in the voice scripts, length band, hook <= 15 s, first sentence short, KEY_BEATS and HARD_CUT_BEFORE resolve, hard cut ~65-75% in, sign-off; retention (all WARN): title's words said by 0:05, no 'What if...?' opener, story starts by 0:20, an effort line in the first 60 s, 'I ran the numbers' max once, energy curve (no two high beats in a row, no low stretch over 60 s, first peak within 45 s of the setup), 30 s max after the payoff/twist beat with a warm or playful line in it; Short/Reel 40-240 words with no target length (as long as the story needs, not one second longer; Krishna 14 Dec 2026), hook scores |
| audio | `audio/report.json` (from `voice build`): word match (main >= 97%), every line still needing a regenerate; wav peaks <= -1 dBFS; lengths vs word count |
| shots | footage share ~60%, missing clips, smooth edit (max 2 whip/flash, few shots under 1.5 s), SFX budget, Short/Reel native share >= 70%; shot list order, frame 0 shot, logo sting right after the hook and by 0:16, sting on screen 2 s max, a papers/counter shot in the first 60 s (effort beat), chapter cards, shots over 8 s, end card, anchor match % |
| video | QA of MAIN/SHORT/REEL.mp4 (-14 LUFS, true peak, black frames, length), thumbnail size |
| text | `publish/package.json` (vidIQ): YouTube titles, 15-30 tags (500 chars), chapters, Short links; Instagram line 1, hashtags (settings max), `tags` list of strings; Instagram caption lint + human score (vendored `tools/vendor/ig`), main title <= 60, chapters start 0:00 (>= 3), Shorts link the main video, Short titles <= 60 chars before hashtags with `#shorts` + 1-2 topic hashtags (~5% lift) |

Parts with nothing to check yet print INFO. Exit code 1 on any FAIL.

**Sound-off first-frame test (Krishna, 14 Dec 2026; before Checkpoint 2).** Take frame 0 of the main video, the
Short and the Reel (commands above). A separate reviewer gets only those three stills, no words, no audio, no
script, and answers for each: what is happening, and why is it strange or interesting? If it can't answer both,
or its answer isn't the hook, redraw that frame 0 (the most shocking moment of the story goes there; explain it
later). New Shorts get shown to a small group first; if they swipe in the first second, the Short stops at ~1k.

## What a video folder contains

| File | What you write |
| --- | --- |
| `video/shots.py` | `SHOTS()`: the shot list `(start, shot, transition)`, built mostly from library shots, plus hero shots |
| `video/art.py` (optional) | topic drawings (a dragonfly, a coal seam); `from krwi.art import *` for the rest |
| `video/cues.py` | `HITS()` (a sound on every visible hit) and `AMB()` (ambience beds); everything else is automatic |
| `video/vertical_plan.py` | `HOOK`, `SUB`, `FIX`, `plan_short(vt)`, `plan_reel(vt)` built from `scene(...)` |
| `video/run.json` | `{"style": "collage"}` (set with `wi.py <slug> style NAME`; rule in `brand/styles/README.md`), optional `"beats": [...]` to name beats yourself |
| `video/thumbs.py` | the thumbnail drawing, using `krwi.thumb.canvas()`, `save()`, `compare()` |

## Timing

`T("beat", "word", n)` is the start of the n-th `word` in that beat; `at("beat", "word", -0.2)` adds an offset;
`B(beat)` / `E(beat)` are its start and end. Before the voiceover exists these come from an estimate
(150 wpm, `(beat)` = 1 s, 1.2 s between beats, 2.4 s before the `HARD_CUT_BEFORE` beat). After
`wi.py <slug> anchors main` they come from the real audio, and no shot code changes.

Beat keys: the beat name before ` - `, lowercased (`[Night one - the fire | deep]` -> `night_one`). Any word of a beat
name used by only one beat is an alias (`fire`, `night`). `wi.py <slug> timeline` prints them.

## Shot library (`krwi.lib`)

| Shot | Use it for |
| --- | --- |
| `card(value, name)` | chapter card ("DAY 10", "The flood") |
| `end_screen()` | the end card. The opening has no logo sting (Krishna, 13 Dec 2026: biggest drops at 0:07-0:17, where it sat); the compositor shows a small corner logo through the first chapter (`run.json` `"logo_bug": false` turns it off). `logo_sting()` only on request |
| `counter(v0, v1, fmt, until=, label=)` | an animated big number |
| `statement(line, sub=)` | one big line |
| `pills([(label, time, color)], title=)` | a list popping in word by word |
| `bars([(label, value, color)], title=, unit=)` | scale comparison |
| `india_pin(label, lon, lat, pin_at)` / `india_states(states, label, hl_at)` | the complete India map (brand rule) |
| `split(left_fn, right_fn, "TODAY", "THEN")` | before/after, with/without |
| `kr_react(expr, line)` | KR reaction (neutral, curious, shocked, thinking, happy, worried, pointing) |
| `papers((title, sub), (title, sub), right_at)` | scientists disagree |
| `comment_prompt(question, card_at)` | the comment question |
| `tease("NEXT: ...")` | next-video tease |
| `layer(a, b, ...)`, `stamp_at(label, t)`, `pop_at(label, t)`, `zoom(shot)` | overlays and push-ins on any shot |

Every factory returns `fn(c, t, t0)`; times are absolute seconds; `bg=` takes any `fn(c, t)` background.

## Styles (`krwi.style`)

`STYLE` (from `video/run.json`) switches the library's backgrounds, `big_text`, pills/pops, stamps, glow strength,
chapter cards and the frame finish; collage also renders as 12 fps stop-motion with a small per-drawing jitter (held
frames are reused, so it costs about the same as atlas). KR, the logo and the end card never change. Topic art
is drawn in the style with its helpers (all exported by `krwi.lib`): collage `cutout(c, lambda k: ...)`,
`paper_circle`, `halftone`, `tape`, `torn_strip`, `type_text`, `index_card`, `marker_circle`, `marker_line`,
`red_string`, `pin`, `jit(key, t)`; cinematic `cinematic_bg`, `bloom`, `light_stream`, `shock_ring`, `countdown`,
`starfield`. `brand/styles/demo/video/shots.py` shows one shot drawn in all three (branch on `STYLE`).
`run.json` `"motion": "smooth"` makes collage move at the full 30 fps instead of 12 fps stop-motion (about 2.5x the
render time). `krwi/stickers.py` `st(c, "foot", x, y, h)` draws printed paper objects (hands, feet, brain, rat, shoe...;
list in `krwi/stickers/`). Verticals: `CAPTIONS = "bold"` in `vertical_plan.py` gives the Style 2 caption look (Anton, white + yellow, black
outline, pop); use it only sometimes (rule in `brand/styles/README.md`).

## Sound (automatic)

Minimal SFX (Krishna, 13 Dec 2026): a soft impact into each chapter card, logo and end hits, a whoosh only on the rare
zoom/iris transition, hard silence before the `HARD_CUT_BEFORE` beat; extra `HITS()` max ~1 per 30 s. The music is
stereo (hall reverb whose tail darkens), humanised (timing and velocity), ducked 6 dB under the voice with a hold so it
doesn't pump between sentences, and swells 2-5 dB inside the planned pauses (`audio/pauses_*.json`). Plus and a score in the channel family chosen from each beat's mood tag: hook = ticking clock +
music-box motif, wonder = choir + harp, tense = contrabass pulse + timpani, the hard-cut beat = drone + cello +
accelerating heartbeat, last beat = soft piano + motif callback + rumble on "next". `SCORE()`, `SECTIONS()` or
`BUILD()` in the run's `cues.py` replace parts of it.

## Speed (2-CPU workspace)

Main video ~0.13 s per frame (5 min ~ 20 min: render in 3 parts). Verticals ~0.3 s per frame (58 s Short ~ 9 min:
2 parts). `KR_WORKERS` sets the number of processes. Caches live in `~/.cache/kr-whatif` (`KR_CACHE`).

## Checked

`runs/woke-up-300-million-years-ago` was moved onto this engine and re-rendered: 26 main frames and 12 vertical
frames are pixel-identical to the original code, and the main, Short and Reel mixes are sample-identical.
