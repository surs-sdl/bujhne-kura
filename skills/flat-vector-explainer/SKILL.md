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
