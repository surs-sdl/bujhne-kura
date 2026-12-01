# Bujhne Kura — Video Editing Skills (learned 2026-11-29 → 2026-12-01)

For Surs, switching to another Muse account. Companion file: `Bujhne_Kura_Progress_Report.md` (same folder) — what was built, delivered and decided.

## How to install in the new account

Each numbered section below is one skill. Save it as its own file:

- Section 1 → `~/workspace/custom-skills/nepali-explainer-pipeline/SKILL.md`
- Section 2 → `~/workspace/custom-skills/flat-vector-explainer/SKILL.md`
- Section 3 → `~/workspace/custom-skills/video_delivery_gate/SKILL.md`

Keep the skill names exactly as given (one stable name per job). Also copy the registry note: `~/workspace/custom-skills/INDEX.md` should list the canonical stack (pipeline → flat-vector → delivery gate) and mark `nepali-news-explainer` as superseded (kept as backup) and `explainer-video` as "use the pipeline skill for Nepali videos".

## How to invoke

- New video: user sends transcript + audio (+ photos) and says (or implies) "make the video". Invoke **`nepali-explainer-pipeline`** — it calls `flat-vector-explainer` for the visual grammar and `video_delivery_gate` for verification.
- Style only: "flat-vector-explainer skill प्रयोग गरेर" + script/audio/SRT/photos.
- Never stack several skills/styles into one video — one design direction.

## Canonical stack

1. **`nepali-explainer-pipeline`** — THE skill for new videos. End-to-end: transcript + audio (+ photos) → word timings → beat plan → Remotion → SFX → FINAL CTA → content audit + gap scan + audio + hash. V6 first-build standard baked in.
2. **`flat-vector-explainer`** — the visual grammar (style). 40+ patterns, pacing rules, comparison lesson, first-build quality bar.
3. **`video_delivery_gate`** — delivery verification (hash, exact-moment frames, content audit).

## Full skill catalog (48 custom skills)

Canonical three are above (full text below). The rest, one line each:

- `auto-captions-skill` — auto captions
- `bang-motion` — motion-graphics web (not PPT)
- `clip-miner` — clip mining
- `copy-video-style` — copy a video's style (free version)
- `diagram-animation` — diagram & data animation
- `dual-subs` — dual subtitles
- `explainer-video` — generic product/how-it-works pipeline (for his Nepali videos use `nepali-explainer-pipeline` instead)
- `explainroo` — explainroo for coding agents
- `faceless-explainer` — faceless explainer
- `finishing-pro` — finishing pro
- `hook-lab` — hook lab
- `isometric-animation` — isometric (2.5D) animation
- `kinetic-launch` — kinetic launch
- `kinetic-typography` — typography in motion
- `localise-dub` — localise and dub
- `lyric-video` — lyric video
- `manim-video` — Manim video production pipeline
- `motion-design` — motion design
- `motion-explainer` — motion explainer
- `motion-video-director` — motion video director
- `nepali-news-explainer` — first Nepali explainer style (SUPERSEDED by flat-vector + pipeline; kept as backup)
- `news-desk` — news desk
- `news-explainer` — third-party news skill (presenter clips, sourcing, 16:9 master)
- `regional-devotional` — regional devotional
- `remotion-best-practices` — Remotion best practices (preserve user changes)
- `remotion-captions` — generating captions (Remotion)
- `remotion-create` — scaffold a Remotion project
- `remotion-docs` — searching the Remotion docs
- `remotion-elements` — Remotion elements/components (v4.0.547, already installed; `npx remotion elements use`)
- `remotion-interactivity` — schema fields / interactivity
- `remotion-license` — Remotion license
- `remotion-maps` — Remotion maps (pointed-Nepal rule lives here: `NEPAL.md`, tools `make_pointed_nepal.py` + `swap_nepal.py`)
- `remotion-markup` — Remotion markup (preserve user changes)
- `remotion-motion-graphics` — Remotion motion graphics
- `remotion-multimedia` — getting audio duration, multimedia
- `remotion-render` — general rendering strategy
- `remotion-saas` — choosing a template or framework
- `remotion-studio` — useful Studio flags
- `remotion-upgrade` — upgrade Remotion
- `review-loop` — review loop (contact sheets for the full pass)
- `river-draw-animation` — river draw-on animation (each river its own distinct colour, every confluence gets a pin; tested on the Saptakoshi system)
- `sound-design` — sound design
- `video-editing-effects` — 51 starter effects for video
- `video-explainer` — third-party marketplace skill (claude-video-kit)
- `video-studio-core` — video studio core v2
- `video-use` — video use
- `web-sims` — web sims
- `whiteboard-animation` — whiteboard animation
- `wrapped-video` — wrapped video

---

<!-- The three canonical skills follow verbatim. -->

# 1. nepali-explainer-pipeline (canonical pipeline)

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


---

# 2. flat-vector-explainer (visual grammar)

# Flat Vector Explainer — Motion-Graphics Video Skill

General, topic-agnostic skill for turning ANY voiceover script (audio + SRT/text)
into a professional flat-vector motion-graphics explainer. Distilled from
frame-by-frame analysis of seven reference videos (30–76 s each) in different
genres — political explainer, emotional story, numbered listicle, sports
explainer. Nothing in the core below depends on any one story: every pattern is
described by the *type of sentence* it visualises, with abstract placeholders
([PERSON], [PLACE A], [NUMBER], [THING A], [THING B]) instead of real content.
Reproduce the grammar with code (Remotion), never as static Ken Burns slides.

## How to invoke (for the user)
Say **"flat-vector-explainer skill प्रयोग गरेर"** (or just "flat-vector-explainer
style मा") with the script attached. Copy-paste prompt:

> flat-vector-explainer skill प्रयोग गरेर यो script को professional
> motion-graphics explainer video बनाऊ। Audio र SRT attach गरेको छु, photos पनि
> attach गरेको छु (filename नै व्यक्ति/ठाउँको नाम हो — त्यही अनुसार label गर्नू)।
> Vertical 9:16, 1080×1920, 30 fps, H.264 + AAC MP4, पूरा audio duration।
> Dark canvas, flat vector diagrams, performed numbers, route/path draws,
> stamps, pills, word-swap, typing comment CTA, karaoke captions (बोलिसकेको
> सेतो, अहिलेको phrase पहेँलो, बाँकी खैरो), नयाँ element हरेक ~1–2 सेकेन्डमा।
> SFX हल्का (voice को 15% भन्दा कम), BGM pad 10%, no clipping।
> Storyboard होइन — पूरा rendered MP4 चाहिन्छ।

## Inputs (every new topic)
- **Audio (MP3)** — the voiceover; it is the master clock.
- **SRT / script text** — cue timings + exact words. Captions and scene
  boundaries come from THIS, never from a reference video's captions.
- **Photos** (optional) — supplied by the user, filename = the person's/place's
  name. Verify each photo against its filename (hash/content check) before
  using it; chat display order is NOT proof of identity. Photos appear only as
  framed cards with name pills — never as scenery.
- **Numbers, places, routes in the script** — extract them before building:
  every quantity, every [PLACE A] → [PLACE B] movement, every comparison,
  every list. Each one gets a diagram (see pattern catalog).

## The core rule (one sentence, one visual)
**One beat = one sentence.** Every caption line gets its own visual; nothing is
a static background with a voiceover on top. **The visual literally performs
the sentence** — it does not illustrate it decoratively. If the sentence states
a quantity, the number counts up on screen. If it describes a journey, a path
draws itself and a vehicle travels along it. If it compares two things, a scale
tips or bars grow. If it says "never", a clock cracks and a prohibition sign
draws over it. The diagram *is* the argument.

**Density rule:** a new visual element lands every ~1–2 seconds inside every
scene (a pill pops, a row ticks, a dot fills, a word lands). No frame sits
static longer than ~2 s without motion — except a *deliberate* pause beat
(max ~1 s, empty dark frame) placed right before a punchline to make it hit
harder. Scenes run 2–6 s; punchy headline-driven videos average ~2–3 s per
beat, explanatory diagram-driven videos ~5 s per scene.

**One design system per video.** One canvas, one accent palette, one caption
style, one headline style, from the first frame to the last. Never stack two
competing visual systems in one video. Colour carries meaning consistently
(see palette). Background colour may change per scene *only* when it carries
emotion or topic (night = serious, warm = memory/hope, a new accent per
numbered section) — never at random.

## Design system
- **Canvas:** dark navy/near-black (`#05070D`–`#0B1026`) with a faint grid or
  radial glow is the default. One light-canvas variant exists (warm off-white
  with a dot grid) for clean editorial listicles — pick ONE per video.
- **Palette (meaning-coded, fixed):**
  - Yellow (`#FFD21F` / `#FFC531`) = the key number / keyword / current phrase.
  - Red (`#E5484D`) = danger, pressure, question, negation, the losing side.
  - Green = positive, money, good, "can be done again".
  - Blue = the other side / the alternative / the comparison baseline.
  - Pink/magenta = love, waiting, warmth (use sparingly, only when the
    sentence is about affection or longing).
  - White = spoken text and headlines; grey = not-yet-spoken words.
- **Headline:** large bold text, top-centre (or top-left for editorial
  listicles), 1–2 lines. It is the line's **keyword phrase** (1–3 words),
  never a repeat of the full caption. It builds **word by word in narration
  order**; the keyword lands in its meaning colour, often with an underline
  sweep or a solid pill behind it. A single giant word may fill the screen
  for a title beat (one word = one frame, ~2 s).
- **Caption (karaoke), two variants — pick ONE per video:**
  1. **Full sentence:** the whole line is shown; the phrase being spoken right
     now is yellow, spoken words are white, not-yet-spoken words are grey.
     Suits long explanatory sentences.
  2. **Phrase only:** only the currently spoken 2–5 word phrase is shown,
     large, centred, keyword yellow, rest white, with a short red underline
     beneath; the next phrase fades in grey at the boundary. Suits punchy,
     slogan-like delivery.
  Both live in ONE bottom zone (dark rounded pill only when the background is
  busy/light, otherwise plain text on the dark canvas), max 2 lines.
- **Top of frame:** EITHER a thin progress bar (yellow fill growing
  left→right, optionally changing colour per section) OR a persistent kicker
  pill (a small category label, top-left, on every frame) — never both, never
  neither without a reason.
- **Photo cards:** rounded rectangles, white name pill bottom-left, role tag
  (yellow for the main role, blue for a new role). Grayscale + red X drawn
  across = removal/loss. A card sliding in from the right = a replacement.
- **Stamps:** red outline, rotated ~−6°, slam in with a scale-down + slight
  shake on the exact word they mark (a consequence, an accusation, a status).
- **Pills/badges:** red pill for a label or a warning; yellow pill/circle for
  a name or the key number; white pill for a neutral tag; green box for a
  replacement/positive reframe.
- **Icons:** flat, thick, geometric, drawn shapes/SVG only. **No emoji as
  icons.** A shield with a star = authority/protection; a checkmark = present/
  good; a heart = affection; a warning triangle = danger; a "?" = a question.
- **Transitions:** hard cuts, or a diagonal colour wipe in the next section's
  accent colour (~0.5 s). Never fade to black. A visible transition (slide
  with a slight colour offset, a dark-grid wipe, a curtain parting) is itself
  a beat — use it to mark a topic change, not between every scene.

## Script → scene mapping method
1. Split the script into beats: **one beat per sentence** (a long sentence may
   split at a clause). Each beat gets: headline (keyword phrase), one diagram
   from the catalog, caption line, duration from the audio.
2. Classify each sentence before drawing anything:
   - states a quantity → performed-number pattern
   - describes movement/journey → path-draw pattern
   - compares two things → scale / bars / VS pattern
   - says something changed state → flow-through-a-ring / clock-state pattern
   - says something is impossible/never → crack + prohibition pattern
   - asks a question → "?" / fork / target pattern
   - lists items → tiles / ladder / checklist pattern
   - quotes a source → quote-card / post-card pattern
   - denies/replaces a word → word-swap pattern
   - ends the video → question + typing-CTA pattern
3. Order the beats into the structure below. Then build each scene's elements
   in **narration order** — each element appears on the exact word that names
   it, never all at once.
4. Continuity: pick ONE travelling object or ONE recurring location/character
   and reuse it across scenes (the same object reappearing, the same place
   changing over time, a character ageing in place). The viewer tracks one
   thing through the whole video instead of a slideshow of unrelated images.

## Structure (every video)
1. **Hook (0–3 s):** a question or a shock claim, one giant visual (a map, a
   giant number, a clock, a "?" object). The first frame must already contain
   motion.
2. **Evidence / list / unpacking (middle):** the chain of beats, each with its
   own diagram. For a listicle: numbered sections with a giant outlined
   section number, a "No. N" pill, a per-section accent colour, and an empty
   panel shown for ~1–2 s before its content builds (anticipation beat).
3. **Pivot (~70% mark):** a turn — a giant "?" with the items orbiting it, or
   a tilted slam headline ("No!"/"Wait!") — that reframes everything before it.
4. **Payoff:** the resolution visual (a sunburst, warm light returning, a
   completed chart, a revealed word).
5. **CTA (last ~5 s):** a question to the viewer, visualised as an action:
   a comment box typing itself character by character with a blinking cursor
   and a send button being clicked; two option cards with a "VS" badge; a
   countdown timer; a phone calling screen. **The CTA visual is the action
   itself, not a slogan.** After the question CTA, **every video ends with the
   channel's signature tagline, spoken and shown: "यस्तै यस्तै जानकारीको लागि
   बुझ्ने कुरालाई फलो गर्नुहोस्। साना कुरा, ठूला बुझाइका लागि।" Never leave it
   out.** The opening phrase ("यस्तै यस्तै जानकारीको लागि") may be adapted to
   the script when it genuinely does not fit — but use the default wording
   whenever possible, and change it only when it really doesn't fit.

## Pattern catalog — how a sentence becomes a visual
Each pattern: when to use it, how it animates, and the timing rule. Combine
at most one pattern per beat; the pattern's motion must finish inside its
beat.

1. **Performed number.** Quantity words are never just typed. Count-up
   (0 → [NUMBER] with dots filling underneath), count-down, a grid of
   [NUMBER] identical objects that *is* the multiplication, a ring filling to
   [PERCENT]%, a slider dot travelling from [X] to [Y], a bar chart growing
   bar by bar with a label pill popping above each bar. The number is the hero
   of its frame: giant, heavy, accent-coloured, outlined.
2. **Route / path draw.** A dotted line draws itself from [PLACE A] to
   [PLACE B] while a vehicle/figure travels along it; a pin drops and a label
   lands at the destination. Same device at two scales (local map, then a
   globe) reads as "far away".
3. **Flow-through-a-ring.** An item travels through a rotating dashed ring and
   changes colour/state on the far side — the ring is a process (cleaning,
   converting, approving). Items before the ring one colour, after it another.
4. **Balance scale.** A comparison or trade-off. The beam starts level, then
   tips toward the winning side; objects fly off the losing pan (with motion
   blur) and hearts/light rise from the winning pan. **Animate the tip** — a
   static tilted scale in a still frame reads as ambiguous; the sequence
   (level → tip → objects flying) carries the meaning.
5. **Comparison bars.** Two bars side by side: the slow/weak side mostly
   empty, the fast/strong side instantly full. Speed or size made visible as
   bar length. Label each bar; the winning bar gets a badge.
6. **Clock state change.** One clock object transforms with the sentence:
   changes colour and gains a green check for "right time"; shatters into
   pieces flying outward for "wrong time"; hands spin fast with calendar
   pages flying off for "time passing"; characters beside it age in place
   (grey hair, a cane appearing) as the pages fly.
7. **Crack + prohibition.** For "never / cannot / impossible": the object
   cracks (red zigzag), then a red prohibition circle + slash draws itself
   over it. Two hits, in that order.
8. **Cycle vs one-way.** "Comes back / can be earned again" = circular arrows
   rotating around a stack, an item dropping back on top. "Never comes back"
   = the one-way clock (pattern 6) ending in pattern 7. The contrast between
   the two diagrams *is* the argument — use both when the script contrasts
   them.
9. **Hook flowchart.** A causal chain drawn literally top→bottom: [AUTHORITY]
   card → label pill + down arrow → [PERSON] card → consequence stamp slams
   and the person's photo desaturates at the same instant (colour leaving the
   photo = losing the post/role).
10. **Case-file title card.** One word fills the whole screen for ~2 s: a
    grayscale subject photo full-bleed, a "CASE FILE" pill, the giant word in
    yellow, a red underline, a name tag. The word *is* the scene.
11. **List → network.** Each name spoken adds one row to a list UI; then the
    list shrinks to the side and dashed lines draw themselves from it to
    circular nodes on the right — "contacts found" becomes a visible network.
    A banner sweeps across the frame on the word that makes it public.
12. **Chat UI + magnifier.** Chat bubbles appear staggered in reading order
    (left/right alternating); a magnifier graphic travels across the chat and
    the key word highlights in the caption at the same moment — the search
    finds it.
13. **Document + stamp.** A tilted document card; the stamp slams onto it on
    the exact word; a lightning bolt flashes between the document and the
    related person's card; a label pill lands below. One object per spoken noun.
14. **Tension meter.** Two sides face off (two circles: [SIDE A] photo vs
    [SIDE B] symbol) with a flickering lightning line between them; a gradient
    meter below fills left→right, colour shifting green→yellow→red, and it
    *holds full* across the scene boundary — tension is a quantity that
    accumulates and persists.
15. **Removal + replacement.** The person's card desaturates + a red X draws
    across it on the removal word; a new-role badge appears on the same card
    (same person, new role); the replacement's card slides in from the right
    and a "new" tag lands on the appointment word.
16. **Word swap.** A giant word in red → a white strikethrough line draws
    left→right across it → a green box with the replacement phrase pops below
    + swap arrows. The denial is performed on the word itself.
17. **Gift box opening.** "What was received" = a box whose lid lifts and
    items (vehicle, ship, plane, coin) fly out of it one by one, with rays
    behind. Stacking boxes + confetti = a bigger package.
18. **Building assembles.** An institution/project builds piece by piece:
    base → columns → roof → dome → a cap/symbol pops on top. Each piece lands
    on its own beat; the finished building gets a label pill.
19. **Problem → relief.** The problem scene plays literally (water rising over
    houses, rocks falling, a storm cloud) and then flips: a shield appears,
    the sun comes out, the water recedes. The flip is the relief; hold the
    problem long enough (~3 s) that the flip feels earned.
20. **Tunnel / passage.** Concentric arches receding into the distance with a
    road and a vehicle driving through — a journey through a passage. Label
    the two ends.
21. **Curtain reveal.** "Exposure/reveal" staged as theatre: a curtain with
    floating "!" badges → the curtain parts open with a slit of light → the
    revealed word in giant yellow with sunburst rays. The reveal *is* the
    metaphor made literal.
22. **Y-fork.** "Two possible meanings" = one stem splitting into two branches
    (two accent colours), each ending in a "?" circle that pops on. Two
    readings = two branches.
23. **Target reticle.** A row of anonymous silhouettes; a red target reticle
    locks onto one as the question "who is this aimed at?" is asked.
24. **Folder + papers.** A folder that opens and spills papers, with a stamp
    landing on one paper — files/a case/a scandal. Then the same people become
    a network diagram (pattern 11) with one node circled in dashed red =
    "under investigation".
25. **Giant "?" + label pill.** A question beat gets a giant outlined "?"
    as the central visual with a tilted label pill across it and small objects
    appearing below it — never just a "?" in the headline.
26. **Spotlight + exit.** "Escape/survival" staged literally: a spotlight
    beam, a row of dark silhouettes, one figure in gold running toward a
    glowing exit door labelled with an arrow. The number of escapers is giant.
27. **Negation in three hits.** A word appears in a thought bubble → a red
    line strikes through it → a big red X slams below → a warning stamp lands.
    Three hits, one per beat, on the negation words.
28. **Play button = start.** "Begins/starts" = a giant play button with a
    pulsing ring and the start word beneath it — pressing play.
29. **Stat cards ticking up.** Social-proof numbers in small cards that tick
    upward while the question is asked — the audience is already reacting.
30. **Two-card contrast.** A grey card with a red ✗ (the wrong choice) beside
    an accent-coloured card with a green ✓ (the right choice) sliding in.
    The choice is the visual.
31. **Checklist ticking.** Rows tick green one by one (✓ appears per row) as
    each item is named.
32. **Chat simulation.** A customer message bubble slides in → typing dots
    "•••" → a reply bubble with ✓ and a badge → a "24/7" badge pops as the
    proof point.
33. **Typing text / translation card.** Text lines type in row by row; a gold
    "in seconds" pill pops on the speed word; a translation card shows
    [LANGUAGE A] text → arrow → [LANGUAGE B] text (the arrow is the act).
34. **Gear feeding a chart.** A gear rotates while a document feeds into it
    and a bar chart appears — a process/automation made visible.
35. **Countdown ring.** A time-based call to action is a timer ring counting
    down in real time (e.g. 2:00 → 1:26) with the relevant devices at the
    frame edges. The viewer feels the time.
36. **Lightbulb = lesson.** A glowing lightbulb with radiating rays fading in
    on a dark background, on the "remember / lesson" line.
37. **Same place, changing.** Reuse the exact same location/room across the
    video: warm and full in the past, the same room cold/desaturated/empty in
    the present, warm again in the payoff. Emotion is a colour grade, not a
    new object. Characters recur with consistent design and visibly age.
38. **Waiting = held shot + one moving detail.** A waiting scene barely moves:
    only a clock hand, steam, drifting leaves, a changing expression. Holding
    the shot *is* the waiting — do not add elements to fill it.
39. **VS cards.** A final choice between two options: two cards side by side
    with a "VS" badge between them, each card in its option's colour, the
    question headline above.
40. **Anticipation beat.** Show the empty panel/frame first (title + giant
    number only, or an empty room), hold ~1–2 s, then fill it element by
    element. The viewer's eye is already there when the content arrives.

## Pacing rules (measured from the references)
- One caption line ≈ 2–6 s; a new element every ~1–2 s inside it.
- Numbered/list sections: ~8–9 s each (empty panel ~1–2 s + content building).
- Explanatory diagram scenes: ~5 s. Punchy headline beats: ~2 s.
- Emotional beats (waiting, ageing, loss) are held longer (~6 s) — the hold
  is the feeling.
- Never two scenes with the same layout back to back; alternate diagram /
  photo card / UI mockup / giant word.
- The headline and the caption must never say the same thing twice. The
  headline extracts the keyword; the caption carries the full line.

## Audio
- Voice is the master clock; captions and scene boundaries follow the audio,
  never the other way round.
- SFX: a soft pop on each element landing, a deeper thud on each stamp slam,
  a whoosh on wipes — all 10–20% of voice level, ducked under speech.
- BGM: a soft ambient pad at ~10%, ducked further under the hook and the CTA.
- No clipping; mix peak below −3 dB.

## Render & QA (non-negotiable)
- Vertical 1080×1920, 30 fps, H.264 + AAC, full audio duration.
- Render with code (Remotion). Easing: `Easing.inOut` and `Easing.out` are
  factories — always call them as `Easing.inOut(Easing.quad)` /
  `Easing.out(Easing.quad)`; passing them bare returns NaN and blanks frames
  mid-transition.
- **Verify the delivered MP4 itself before claiming anything is done:**
  extract frames at 1 fps and check (a) no blank/black frame mid-transition,
  (b) every beat has its diagram, (c) captions match the audio, (d) the
  headline keyword is in its meaning colour, (e) the CTA types itself.
  A claimed fix that is not visible in the delivered file is not a fix.
- Check the mid-zoom / mid-transition frames specifically — a transition that
  looks fine at its start and end can still be blank in the middle.

## What NOT to do (learned from failed builds)
- Do not stack several skills/styles into one video — one design direction,
  or the video becomes an empty slide deck with competing chrome.
- Do not repeat the same content in the headline, the caption, and a button
  — three copies of one line is not emphasis, it is emptiness.
- Do not use emoji as icons, stock photos as scenery, or a Ken Burns zoom on
  a still image as a "scene".
- Do not hold a static frame with no motion for more than ~2 s (except a
  deliberate pause beat).
- Do not show a static tilted scale or a static "before/after" as the
  argument — animate the change (pattern 4, 6, 8).
- Do not fade to black between scenes.
- Do not put two different caption systems or two different progress bars in
  one video.

## Comparison lesson — 2026-11-30 election video (his build vs this skill's build)
The user sent a 72.49 s, 49 MB build of the same simultaneous-elections script
(same voiceover, same 11 beats) made elsewhere, and asked for an honest
comparison against this skill's delivered `Election_Simultaneous_Final.mp4`
(66.96 s, 9.7 MB). Frame-by-frame verdict: his is clearly better overall.
The gap is specific, not taste. These rules come from that comparison — they
are now part of the skill.

**Background system (the biggest single gap).** His canvas is dark navy with
diagonal hairlines + floating dots + a soft gold radial glow behind the focal
element + a "बुझ्ने कुरा" watermark + a bottom progress bar, on EVERY frame.
Mine was a plain dark grid with nothing behind the focal element, so frames
read as empty dark void. Rule: every frame carries texture — hairlines, dots,
glow, watermark, progress bar. Never a bare grid.

**Hook must perform the claim in frame 1.** His hook at 1 s: giant red २ +
"चुनाव" + the voting photo dimmed full-bleed behind + "एकै वर्षमा" pill +
"चुनाव १" pill — the whole claim is visible at once. Mine at 1 s: a bare red
"?" outline on an empty grid. Rule: a "?" alone is not a hook (pattern 25
needs the label pill + objects with it); the first frame must already contain
the claim — giant number/word + evidence photo + pill.

**No sparse beats — ever.** His beat 3 (मंसिर १०): calendar card + framed
Balen photo + "प्रधानमन्त्री बालेन" pill + caption, all at once. Mine at 8 s:
one "मंसिर १०" pill on an empty grid for ~3 s. Rule: every beat shows ≥3
visible elements (headline word + diagram/photo + pill). If a beat is caption
+ one pill on empty canvas, redesign it — add the photo card, the big word,
or the diagram. Never caption-only.

**Photos as framed cards, not cutouts, when the photo's background is part
of the image.** His Balen photo (orange chair) as a rounded-corner card reads
as intentional; my rembg cutout left the chair floating in the frame and it
read as a mistake. Rule: cut out a person only when the background removal is
clean AND the subject fills the frame; otherwise frame the photo as a card.
A dimmed full-bleed photo may back a giant-number hook when the photo IS the
evidence (voting photo behind "२ चुनाव") — never as a slow-zoom scene.

**People = faces, never initials.** His "सबै पक्ष" beat: five leader photo
cards fanned out. Mine: four letter-dot chips (कां / रा / ओ / प्र) around a
cutout — a puzzle, not content. Rule: never reduce a person to an initial.

**Numbers as ranges with a performing object.** His cost beat: giant
"३०–३५" (range counting up 10–12 → 30–35) + coin stacks growing beside it;
his treasury beat: a vault with gold liquid draining and coins spilling out.
Mine: a single counting number ("२७" mid-count) + a small green bar in a
corner box. Rule: a range is shown as a range; the number gets a performing
object (coins, vault, gauge) beside it, never just a big typed digit.

**Contrast words at full scale.** His "तर" fills the frame width in white.
Mine was a small red "तर" at the top. Rule: the pivot word IS the frame.

**Comparison diagrams complete from the start.** His scale appears with BOTH
pans labelled (खर्च ३०–३५ अर्ब / कार्यकाल ५ वर्ष) and the beam already
tipping. Mine at 57 s showed only the खर्च pan — the other side arrived
later, so the frame was half a diagram. Rule: both sides of a comparison are
visible together from the moment the diagram appears.

**Render bitrate.** Same 1080×1920/30 fps: his 49 MB (~5.4 Mbps) vs mine
9.7 MB (~1.2 Mbps). Photos and gradients are visibly crisper in his. Rule:
render finals at high bitrate (CRF ~18 / ~5 Mbps); the file-size saving is
not worth the soft look.

**His mistakes in that same build (the user is fixing them — do not copy):**
- Caption overlap at transitions (38 s): the outgoing line ghosts behind the
  incoming line. Outgoing caption must fully exit before the next enters.
- Treasury % obscured by coins (27 s): a coin covers the first digit of
  "६०%" mid-drain. Numbers sit ABOVE the particle layer, never under it.
- Gauge needle lags the claim (38 s): needle still in red while Congress/RPP
  ✓✓ are shown and "सकारात्मक" is about to be spoken. Diagram state must
  land ON the word it illustrates (word-sync applies to diagrams too).
- Route destination unlabeled at arrival (11 s): pin + photo land before the
  "बुढानिलकण्ठ" label (12 s). The label lands WITH the pin.
- Double CTA / long ending: code-built Follow CTA under the spoken tagline
  (62–66 s) + the phone clip after it (67–72 s) = ~10 s of CTA, tagline
  presented twice. One CTA only: either the phone clip under the tagline
  (tight, ~5.6 s — what my build did better) or a code-built follow CTA,
  never both back-to-back.
- Cost beat empty middle (23 s): giant number top + coins bottom-left leaves
  a big empty dark centre-right. Centre the performing object under the
  number, or shrink the number so the object sits beside it.

**What my build did better (keep):** tighter ending (phone clip under the
tagline, 67 s total vs 72.5 s); cleaner caption transitions with no ghosting.

## First-build quality bar — 2026-11-30 election v1→v5 (the user's verdict)
v5 is "almost perfection" — but only after the user's repeated frame-by-frame
corrections across five versions. His instruction for every future video:
**the first build must already be at v5 level.** Do not wait for his
corrections to reach this bar. These rules are now the first-build standard,
not a polish pass.

**Every frame has motion — the subject itself, not just the background.**
The user: "प्रत्येक फ्रेममा केही न केही मोशन भइरहेको, केही न केही हल्लिरहेको,
भिडियो हो भन्ने फिल आउने खाले चाहियो" — every frame must feel like a video,
something moving. This supersedes the ~2 s static rule above: the focal
subject must be moving or changing in every ~0.5 s slice. A living background
(drifting dots, breathing glow, diagonal sheen) does NOT count — v4 had all of
that and still showed black-only, subject-less stretches. Motion means the
subject performs: a number counts, a coin flies, a book opens, a hand reaches,
a scale tips, a ballot drops. If a slice has no moving subject, it is a
static frame even if the background pixels change.

**Content audit, not pixel scan.** The gap scan (per-frame mean luma + frame
diff) measures pixel motion, not content — v4 passed it with zero ≥0.5 s
near-static stretches yet still had a black-only stretch at 24–25 s, because
drifting dots kept the diff above threshold. Before delivery, review the
rendered MP4 at 2 fps and ask per ~0.5 s slice: "what is the focal subject,
and does it perform the words spoken at that moment?" List every slice with
no subject or a frozen subject and fix it. The scan is a necessary check, not
a sufficient one.

**New creative patterns from the election v5 build (reuse for any topic):**
41. **Constitution / law book.** For "the law/constitution fixed X": a book
    pops on the naming word, cover swings open on the "fixed/set" word (left
    page = article number, right page = the term in red), year/term chips
    stamp in one by one, a gold seal slams on the final word. Witness cards
    shrink to the sides while the book takes the stage.
42. **Ballot-drop queue.** For "freeing people from hassle / voting": a
    ballot box + a queue of simple flat figures shuffling forward; ballots
    arc into the box one by one with a ✓ puff on each landing; the problem
    word ("झन्झट") gets struck through as the ballots drop, and a green
    "मुक्त!" slams. The hassle dissolving *is* the relief.
43. **Snatch-block.** For "X cannot be taken / blocked": the protected thing
    (a term badge) pops; a hand reaches in from the side on the "snatch"
    word, touches it and bounces off; a padlock clicks onto it; the
    prohibition circle completes. The block is performed, not stated.
44. **Word-synced scale.** For "A or B?" questions: the beam must dip to
    EACH side on its own word — A pan down on "A", B pan down on "B", with a
    spring overshoot — then settle into a question wobble. A fixed tilt is
    not a scale; the two dips *are* the question. (Pattern 4 updated: never
    a static tilt.)
45. **Coin-arc bridge.** For transitions between money beats: instead of a
    hard cut from the cost scene to the vault, coins arc from the cost stacks
    into the vault mouth as the vault slides in — the money spent *becomes*
    the vault draining. A bridge animation links the two beats causally.

**SFX land on landing times, not launch times.** A flying coin/ballot takes
~0.4–0.5 s to travel; a tick at launch sounds ~0.5 s early. Put the tick at
the moment it lands. (Applies to every fly-in in the catalog.)

**Hook number vs bright photo.** The giant hook number must not compete with
a bright photo behind it — scrim/dim the photo edge behind the number, or
the first frame reads as two fighting elements. (v5 hook nit, 2026-11-30.)

**SFX verdict (2026-11-30):** the user's SFX are all fine; visuals got
better. Keep the SFX level (~15% of voice) and keep adding a matching SFX
for every new animation.

**The pipeline that delivers this bar:** `nepali-explainer-pipeline` skill —
word timings → beat plan → Remotion build → SFX → FINAL CTA → content
audit + gap scan + audio + hash. When the user sends a transcript + audio
for a new video, use that skill; it encodes the v6 first-build standard so
the first version already carries it.


---

# 3. video_delivery_gate (verification)

# Video delivery gate

## Choose one direction before you build

- Pick one primary skill or style that owns the look of the video before you render anything.

- Give every other skill one named subordinate job and drop it when it adds no new job.

- Drop any element that repeats the same words in the headline, the caption and a button.

- Drop any masthead, thread, caption box or background that adds empty space without adding meaning.

- Follow the primary skill when two skills disagree about layout, type or motion.

## Verify a fix against the delivered file

- Render a fresh file under a fresh filename after every fix and never rename the old file and send it as new.

- Compute the hash of the old file and the hash of the new file and compare the two values before you send anything.

- Stop and re-render when the two hashes match, because a matching hash means the fix did not reach the delivered file.

- Extract still frames from the delivered MP4 itself, not from a draft, a preview or an earlier render.

- Load review-loop with `muse.skill_search` when the project has draft and sheet commands and use its contact sheets for the full pass.

- Check the frames and the hash yourself before you claim the fix is done.

## Check the exact moments that were flagged

- Check frames at the exact timestamps the user flagged, plus one frame just before and one frame just after each flagged time.

- Never check only a later settled moment, because a word that lands late looks fine after it lands and still wrong at the flagged time.

- Check that an underline, highlight or box covers only the words that have already landed at that exact time.

- Check every changed word, name and price at its own flagged time, including all caps changes and Devanagari rendering.

- Fix the timing at the flagged moment and re-render when any check fails, then repeat the exact moment check on the new file.

## Content audit (not just pixel scan)

- A gap scan (per-frame luma + frame diff) measures pixel motion, not content. A living background (drifting dots, glow, sheen) keeps the diff above threshold while the frame is empty of any subject — v4 passed the scan with zero near-static stretches and still had a black-only stretch at 24–25 s.
- Review the delivered MP4 at 2 fps and ask per ~0.5 s slice: what is the focal subject, and does it perform the words spoken at that moment? List every slice with no subject or a frozen subject and fix it, or report it as a known nit.
- The bar is every frame in motion: the focal subject itself must be moving or changing in every ~0.5 s slice. A moving background does not count as the motion.

## Check names and text before you deliver

- Treat each supplied photo filename as that person identity and verify the photo against its filename before you use it.

- Never infer who is who from upload order, display order or a number only filename.

- Check the frame where each person first appears and confirm the name shown matches the filename for that photo.

- Check that no text is clipped, overlapping a face or cut by a mask at the moments you inspected.

- Treat a terse leave it as a closed thread and stop iterating on that video.

- Say what you checked, which timestamps you checked and how the new hash differs when you deliver the video.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the exact timestamps and the exact words that look wrong when a report is vague, then check those times first.

- Rebuild only the broken section when a full re-render would take too long, then verify the rebuilt section at its exact times and confirm the full file hash still differs.

- Deliver one clear design direction with fewer effects when the stacked version looks emptier than a plain build.

