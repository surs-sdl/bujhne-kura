---
name: nepali-explainer-pipeline
description: Turn a Nepali script/transcript + voiceover audio (+ photos) into a finished vertical motion-graphics explainer at the v6 first-build standard — creative, content-matched visuals, motion in every frame, word-synced, SFX, verified from the delivered MP4. Use when the user sends a transcript and audio for a new explainer video and expects v6 quality on the FIRST attempt, not after repeated corrections.
version: 1.0.0
---

# Nepali Explainer Pipeline — first build = v6 quality

The user sends a script/transcript + voiceover audio (+ photos, filename =
the person's/place's name) and expects a finished, post-ready vertical MP4
back at the quality of `Election_Simultaneous_v6.mp4` (2026-11-30) — on the
FIRST attempt. v6 was reached only after his repeated frame-by-frame
corrections across six versions; that is the weakness this skill exists to
fix. **Do not wait for his corrections to reach this bar. Build it in from
v1.**

## How to invoke
The user sends the transcript + audio and says (or implies) "make the video".
No reference video is needed. Invoke the `flat-vector-explainer` skill for the
visual grammar and this skill for the pipeline and the quality bar.

## The promise (v6 standard, first build)
- **Creative, content-matched visuals.** Read the script, understand its
  concept, and design each beat from the MEANING of its sentence — never just
  pattern-pick. The visual literally performs the sentence (see
  `flat-vector-explainer` pattern catalog + the five v5 patterns below).
  Judge by the finished video, not by claims.
- **Motion in every frame.** The focal subject itself must be moving or
  changing in every ~0.5 s slice — a number counts, a coin flies, a book
  opens, a hand reaches, a scale tips, a ballot drops, a card floats and
  breathes. A living background (drifting dots, glow, sheen) does NOT count.
  No static frame, no subject-less stretch.
- **Word-synced.** Every visual element is anchored to the word(s) it
  illustrates — nothing visible before its word starts, entrance completes
  within its word/phrase window (≤ ~0.2 s lag). Diagrams too: a gauge needle,
  a scale dip, a stamp must land ON their word.
- **SFX on every meaningful action**, ~10–20% of voice level, at LANDING
  times (a flying coin/ballot takes ~0.4–0.5 s — a tick at launch sounds
  ~0.5 s early). Light BGM pad, ducked under voiceover. No clipping.
- **Verified from the delivered MP4** before claiming anything is done
  (see Step 6).

## Inputs
- **Audio (MP3)** — the user's voiceover (ElevenLabs, supplied by him). It
  is the master clock. Muse's built-in voice cannot generate Nepali — never
  offer to generate the voiceover; the user supplies it.
- **Transcript / SRT** — exact words + cue timings. Captions and scene
  boundaries come from THIS.
- **Photos** (optional) — filename = the person's/place's name. The user's
  own labelling wins over any web-photo match; verify each photo against its
  filename before using it. Photos appear only as framed cards with name
  pills — never as scenery, never as a slow-zoom scene. Save every user
  upload under its ORIGINAL name as provided (strip only the platform
  suffix); if the name is numeric-only, ask the user to name it first.
  **Watermark rule (user, 2026-12-01):** if a photo carries a watermark or
  logo — a news portal's, a TV channel's, or any organisation's — crop it
  out before use. Never show another outlet's watermark or logo in the video.
- **No paid subscriptions, no API keys** for this work. The user supplies
  the SRT/audio himself.

## Pipeline

### Step 0 — Photo check (GitHub first, user 2026-12-01)
Before building any video from a script, list every person/place the script
names that needs a photo (leaders, buildings, locations). Check the GitHub
backup repo first — `https://github.com/surs-sdl/bujhne-kura`, `photos/` —
and download the needed photos from there (raw URLs). `photos/` is ONE flat
folder — every photo sits directly in `photos/` under its own name, no
per-project subfolders (user, 2026-12-01), so search by filename. If a needed photo is
NOT in the repo, do NOT guess, substitute, or generate one: list the missing
images by name ("यो यो इमेज छैन, भिडियोमा चाहिन सक्छ — प्रदान गर्नुहोस्") and
ask the user to provide them before building. A photo already in the repo is
always preferred over a web search.

### Step 1 — Word timings (the clock)
Extract word-level timings from the audio with Whisper (tiny) + the SRT
anchors, then hand-correct them. Save as `word-timings.json` (words +
phrases). Every later step keys off these timings, never off fixed
frame offsets. (Election video: 135 words, 26 phrases.)

### Step 2 — Beat plan (concept first)
Split the script into beats: **one beat = one sentence** (a long sentence
may split at a clause). **Script delivery (user, 2026-12-01): present the
script to the user as ONE flowing paragraph — never as labelled beats
("बुँदा १, बुँदा २"). The beat plan is internal working notes; the script
the user reads and records is continuous.** For each beat, classify the
sentence, then design the visual from its meaning:
- states a quantity → performed number (count-up, range, coins, vault)
- describes movement/journey → map-based route draw (pointed Nepal/Asia
  maps; a vehicle/figure travels; pin + label land WITH arrival). Money
  or people travelling between countries → a PLANE flying Nepal →
  destination on the JSON Asia/world map (Kathmandu → Kuala Lumpur for
  Malaysia), with a trail + coins, never just a line + coin arcs on an
  empty canvas.
- compares two things → scale that dips to EACH side on its own word
- says something is fixed by law/constitution → constitution book
  (pops on the naming word, opens on the "fixed" word, article + term,
  chips stamp, seal slams)
- says people are freed from a hassle / voting → ballot-drop queue
  (ballot box + voter figures shuffling forward, ballots arc in with ✓
  puffs, the problem word struck through, "मुक्त!" slams)
- says something cannot be taken/blocked → snatch-block (hand reaches
  for the protected thing on the "snatch" word, bounces off, padlock
  clicks, prohibition completes)
- transitions between money beats → coin-arc bridge (coins fly from the
  cost stacks into the vault mouth as it slides in)
- money coming from people → the source image stays as background with coins overlaid (e.g. TIA workers photo behind the २.३७ अर्ब count-up — the money comes from those workers, so they stay behind the money; v9 lesson)
- shows arrest status → bars (user, 2026-12-01, refined after v4):
  arrested people behind bars in their own beats; the person NOT
  arrested gets bars ONLY at the exact moment the video asks "किन पक्राउ
  पर्दैनन्?" — bars crack and fall away on that word. NEVER put bars on
  the person's card in normal explanation beats (hook, money, custody
  of others) — bars in every frame dilutes the one moment they mean
  something. And never show a person in a beat that is not about them
  (DP must not appear in the Eaknarayan-custody beat).
- asks a question → "?" + word-synced scale / VS cards / typing CTA
Write the beat plan down (one line per beat: words, visual, entrance
time) BEFORE building. If a beat has no performing visual, it is not
designed yet.

### Step 3 — Build (Remotion)
- Project: `~/workspace/explainer/remotion/` (Remotion 4.0.547).
  Render: `cd ~/workspace/explainer/remotion && npx remotion render
  src/index.js <CompId> <output.mp4> --codec=h264 --concurrency=2`.
  Do NOT pass `--browser-executable`. CRF 18, 1080×1920, 30 fps, H.264 +
  AAC, full audio duration.
- **Easing:** `Easing.inOut` / `Easing.out` are factories — always
  `Easing.inOut(Easing.quad)` / `Easing.out(Easing.quad)`; bare factories
  return NaN and blank frames mid-transition.
- **Layout bug:** invisible (opacity-0) spans still occupy layout space —
  in helpers, return null when progress ≤ 0, don't just set opacity 0.
- **Photo cutouts:** rembg venv `~/workspace/explainer/cutout_env/`,
  Python API, `new_session('u2net')` (the default `bria-rmbg-2.0`
  OOM-kills on this 6 GB VM). Cut out only when the removal is clean AND
  the subject fills the frame; otherwise frame the photo as a card.
- **Design system:** one canvas, one accent palette, one caption style
  per video (see `flat-vector-explainer`). Dark navy canvas, yellow =
  key number/keyword, red = danger/negation, green = positive/money,
  blue = the other side. Karaoke captions (spoken white, current phrase
  yellow, not-yet-spoken grey). Never stack two competing visual systems.
- **Every beat shows ≥3 visible elements** (headline word + diagram/photo
  + pill). Never caption-only on an empty canvas.
- **Keyframe sync + minimum hold (v9 lesson, 2026-12-01):** every visual element's entrance lands on its word (≤0.2 s lag) and stays visible ≥0.5 s — an element that flashes for milliseconds is invisible. Audit EVERY element against word-timings.json, not just the named beats.
- **Captions break at sentence pauses (v9 lesson):** karaoke phrases break at meaningful pauses / sentence boundaries — each phrase has a clear start and end INSIDE its beat, never bleeding into the next beat. A phrase with no start, no end, or spilling over is a defect.
- **Fill the canvas (v4 lesson, 2026-12-01; v5 lesson):** no big empty band anywhere
  — top, bottom, or middle. Compose to fill 1080×1920: bigger subjects,
  multi-element scenes, layered backgrounds. One small card + caption in
  a sea of dark canvas is a defect, not minimalism. Check the 2 fps audit
  for empty bands, not just for motion. No empty band >150px anywhere.
  **NO ticker strip:** the scrolling headline-like ticker at the bottom was removed at the user's request (v9 lesson, 2026-12-01) — fill the bottom band with the subject and graphics instead, never with a ticker.
- **Photo hold:** a photo card must stay long enough to be read (≥2 s,
  large, slow zoom if needed) — never flash in and out.
- **Cuts happen at meaningful beats only:** cut at sentence/beat boundaries, never mid-sentence — a card gliding in during the wrong words reads as a mistimed cut (v9→v10 lesson: the CIB glide-in during 'मलेसिया गयो' felt like a cut in the middle, so B89 became two scenes with a hard cut at 'गयो। / तर'). Within one continuous flow about ONE subject, keep one scene — elements enter/exit without a hard cut. **Waveform rule (user, 2026-12-01):** look at the audio waveform first — never cut at an audio peak; cut only where the waveform is low AND the sentence has a meaningful break.
- **Power access is a photo, not a building:** for "सत्ताको पहुँच", use
  the photo of the person TOGETHER with the powerful person (Balen+DP)
  — a building photo does not say "access".
- **Main + supporting images:** the main photo is large/central; other
  relevant photos appear SMALL top/bottom as supporting images — never
  drop a relevant photo entirely, and never let two photos compete at
  the same size. Fill top/bottom blank bands with animation, hook text
  and graphics, not just by scaling the main subject up.
- **Hook (frame 1):** the whole claim is visible at once — giant
  number/word + evidence photo + pill. A "?" alone is not a hook. If a
  giant number sits over a bright photo, put a dark scrim behind the
  number so it reads cleanly. **Name rule (user, 2026-12-01): the FIRST
  sentence of the script must name the central person — the audience
  must hear the name immediately, or they scroll past wondering what
  the video is about.** **Fill the pre-name seconds:** the giant name
  lands only on its spoken word, so the seconds before it must still be
  full — put a big headline for the words already spoken (e.g. giant
  "मलेसिया काण्ड" at 0.22 s) + pills landing on their words. A pill-only
  first second is an empty hook (v4 lesson, 2026-12-01). **Destination
  flag/map:** in the starting hook, use a real downloaded image of the
  destination's flag or map (e.g. Malaysia flag from Wikimedia) as a framed
  card — never a drawn/AI flag (v9 lesson, 2026-12-01).

### Step 4 — SFX + mix
Synthesize SFX (no paid libraries): pops on element landings, thuds on
stamp slams, ticks on coin/ballot LANDINGS, whooshes on wipes, clicks on
locks/sends. Peak ~0.100 (≈16% of voice peak). BGM: very light pad
(A2+E3+A3, 0.05 base), ducked to ~45% under voiceover, fades out before
the CTA. Measured targets: voiceover-only peak −4.0 dB, main-region max
≤ −3.5 dB, no clipping. The CTA clip's original sound passes through
untouched (its 0.0 dB peak is its own, not a regression).

### Step 5 — CTA + tagline (never leave out)
Append the FINAL CTA clip
(`~/workspace/bujhne-kura/CTA_BujhneKura_FINAL.mp4`, the user's own
Gemini clip, ORIGINAL sound) with frame 0 aligned to the tagline's first
spoken word "यस्तै...". Every script and video ends with the tagline
"यस्तै यस्तै जानकारीको लागि बुझ्ने कुरालाई फलो गर्नुहोस्। साना कुरा,
ठूला बुझाइका लागि।" — after the question/comment CTA. One CTA only,
never a code-built CTA + the clip back-to-back.

### Step 6 — Verify (content audit, not pixel scan)
Verify the DELIVERED MP4 itself, never a draft or preview:
- **Content audit (mandatory):** review at 2 fps; for each ~0.5 s slice
  ask "what is the focal subject, and does it perform the words spoken
  then?" List every slice with no subject or a frozen subject and fix it.
  The gap scan (`scan_gaps.py`, per-frame luma + frame diff) is necessary
  but NOT sufficient — it measures pixel motion, not content; a living
  background passes it while the frame is empty of subject. v4 passed
  the scan and still had a black-only stretch at 24–25 s.
- **Gap scan:** zero ≥0.5 s near-black / near-static / low-motion.
  Report median frame-diff (v6: 1.48).
- **Frames:** check the exact flagged moments (plus one frame before and
  after), every changed beat, and one regression frame per working beat.
  No caption overlap/clipping anywhere checked.
- **Audio:** volumedetect — voiceover peak, SFX level, main-region max,
  no clipping.
- **Hash:** a new filename per version; compare old vs new MD5 before
  delivering — a matching hash means the fix did not reach the file.
- **A claimed fix that is not visible in the delivered file is not a
  fix.** If verification catches a defect, fix it and re-render + re-verify
  (v5 seal overlap, v6 chip-stamp overlap were both caught this way).

## Standing rules (always apply)
- **Maps:** render from the JSON/GeoJSON data itself, never AI photos.
  Nepal ALWAYS with the pointed (चुच्चे) outline — canonical files in
  `~/workspace/data/` (`nepal-pointed.geojson`, `world_10_nnfu-pointed.json`,
  `asia_9_jus2-pointed.json`); never overlay the old pre-2020 border in
  final maps. Verify every pinned place's real coordinates online first;
  if unverifiable, leave it off rather than guessing. Matplotlib labels
  English only (Devanagari does not shape in Matplotlib). **Map style
  (user, 2026-12-01): NO satellite view — the map background uses
  glowing / colourful outlined boundaries (Nepal gold glow, destination
  red glow, other borders colourful glow) on the dark canvas; the
  Nepal↔destination money/people connection (plane + coins) animates as
  the script flows, money visibly travelling along the route.** **Map
  straight:** the map is perfectly horizontal — no rotation, tilt or
  skew; smaller scale is fine if clearer (v9 lesson, 2026-12-01).
- **Photo identity:** the user's labelling wins; filenames are identity.
- **File naming:** the user's ORIGINAL name as provided — strip only the
  platform-added suffix (e.g. `_1_zw3k`), keep the user's spelling/format.
  If a file arrives with a numeric-only name, do NOT guess a name from
  content — ask the user to name it first (user, 2026-12-01).
- **Deliver promptly** as soon as each version is ready and verified,
  with MD5 + what changed + honest nits. A terse "leave it" = closed
  thread; do not re-raise closed work.

## What NOT to do
- Do not stack several skills/styles into one video — one design
  direction, or it becomes an empty slide deck.
- Do not wait for the user's corrections to reach the quality bar — the
  bar is v1's bar.
- Do not verify with the pixel scan alone; do not claim a fix without
  checking the delivered file at the exact fixed moment.
- Do not redesign working beats when the ask is "make it better" — add
  motion ONTO them. (Creative latitude is invited-only; unprompted
  redesigns are overreach.)
- Do not show a static tilted scale, a static "before/after", or a
  caption-only frame — animate the change.
- Do not fade to black between scenes; do not repeat the same line in
  the headline, the caption, and a button.
- Do not use emoji as icons, stock photos as scenery, or a Ken Burns
  zoom on a still image as a "scene".
