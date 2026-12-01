> **Superseded (2026-11-30) — kept as backup.** For new videos use
> `nepali-explainer-pipeline` (pipeline + v6 quality bar), which uses
> `flat-vector-explainer` for the visual grammar. This skill's patterns
> (hook flowchart, phone/chat UI, tension meter) live on in the flat-vector
> catalog. Do not use this skill for new videos; it is kept intact as a
> backup.
>
# Nepali News Explainer — Motion-Graphics Video Skill

General, topic-agnostic skill for turning ANY Nepali voiceover script (audio + SRT)
into a professional motion-graphics explainer. Learned from one reference explainer,
but nothing in the core below depends on that story — the IGP/Karki video is kept
only as a worked example at the end. Reproduce the grammar with code (Remotion),
never as static Ken Burns slides.

## How to invoke (for the user)
Say **"nepali-news-explainer skill प्रयोग गरेर"** (or just "nepali-news-explainer
style मा") with the audio + SRT + photos attached. No reference video needed.
Copy-paste prompt:

> nepali-news-explainer skill प्रयोग गरेर यो script को professional motion-graphics
> explainer video बनाऊ। Audio र SRT attach गरेको छु, photos पनि attach गरेको छु
> (filename नै व्यक्ति/ठाउँको नाम हो — त्यही अनुसार label गर्नू)।
> Vertical 9:16, 1080×1920, 30 fps, H.264 + AAC MP4, पूरा audio duration।
> Dark canvas, hook flowchart, photo cards + name pills, phone UI (contact list /
> chat), diagrams (coin-flow / tension meter / balance scale), stamps, word-swap,
> comment-typing CTA, centered karaoke captions (बोलिसकेको सेतो, अहिलेको phrase
> पहेँलो, बाँकी खैरो), yellow top progress bar, नयाँ element हरेक ~1 सेकेन्डमा।
> SFX हल्का (voice को 15% भन्दा कम), BGM pad 10%, no clipping।
> Storyboard होइन — पूरा rendered MP4 चाहिन्छ।

## Inputs (every new topic)
- **Audio (MP3)** — the voiceover; it is the master clock.
- **SRT** — cue timings + exact words. Captions and scene boundaries come from
  THIS, never from a reference video's captions (wording may differ).
- **Photos** — supplied by the user, filename = the person's/place's name.
  Verify each photo against its filename (hash/content check) before using it;
  display order in a chat is NOT proof of identity. Never guess who is who.
- **Topic beats** — read the SRT and identify the story's own beats (see
  "Mapping any script to scenes"). Do NOT reuse another story's names, words
  or timings.

## Canvas & system (same for every topic)
- Vertical 9:16, dark near-black canvas `#05070D`, faint grid + soft radial glow.
- Thin top progress bar (yellow `#FFD21F`) filling left→right over the whole video.
- Scene changes every ~4–6 s; inside a scene a NEW visual element enters roughly
  every 1 s (card, arrow, stamp, tag, diagram part). Nothing sits still.
- Scene transitions: accent-color wipe panel sweeps + previous scene slides out.

## Palette & type (same for every topic)
- Yellow `#FFD21F` (highlight boxes, key words), red `#E5484D` (stamps, tension,
  removal), teal/blue `#1E6FEB` (shields, chat, badges), green `#22C55E`
  (positive swap), white text, dark panels `#0E1626`.
- Headlines: heavy bold Devanagari, 1–2 short lines. The accent word gets a solid
  yellow or red highlight BOX behind it (dark text on the box), not just a color.
- Name pills: small white pill, dark text, under a photo. Role tags: yellow pill.
- Photo cards: rounded rect (radius ~20), thin border, name pill overlapping the
  bottom edge. "Removed" people: card turns grayscale + red X draws on.
- Stamps: red text + red outline box, rotated ~-7°, slam in with a spring
  overshoot (scale ~1.9 → 1).

## Captions (same for every topic)
- Centered text, NO background bar, bottom ~110 px, ~46 px bold.
- Spoken words = white, current phrase (spoken in the last ~0.7 s) = yellow,
  upcoming words = `rgba(255,255,255,0.42)`. Words come from the user's SRT.

## Motion rules (same for every topic)
- Everything enters with a spring or eased slide/scale (pop ~0.2–0.3 s), never a
  slow fade. Stamps slam. Banners sweep. Lines draw. Meters fill.
- Idle motion always on: photos bob, "?" pulses, scanner rings rotate,
  meters fill, scale beam sways.
- Sound: original voiceover is the main track; soft pad BGM at ~10% of voice
  RMS, ducked under speech; one soft pop SFX per new element, never louder
  than 15% of voice peak; no clipping (final max ≈ −3.5 dB).

## Scene-pattern catalog (pick per beat — patterns, not fixed scenes)
Each pattern is a reusable layout with slots. Fill the slots from the current
script; skip patterns the script has no beat for; invent a new pattern only
when no pattern fits the beat.

1. **Hook flowchart** — Slots: [authority] → [instruction] → [person affected].
   Headline = the script's opening question (accent word in a yellow box).
   Photo card of the authority + name pill, red instruction pill + down arrow,
   photo card of the affected person + rotated red stamp + grayscale.
2. **Case-file title** — Slots: [case word], [person]. Giant yellow case word
   over a grayscale full-bleed photo, "CASE FILE" red pill, thin cyan scan
   lines, red underline growing, yellow name tag.
3. **Money flow** — Slots: [amount/topic], [offence]. Bank icon → row of coins
   (red → gold) passing through a glowing rotating dotted scanner ring; photo
   card + rotated red "under investigation" stamp.
4. **Phone contact list → network** — Slots: [contact 1 (photo)], [contact 2
   (shield icon)], [contact 3 (person icon)]. Phone UI panel, rows appearing
   one by one; then phone shrinks left and dashed lines draw out to circular
   nodes on the right; red banner sweeps across ("news made public" or the
   script's equivalent line).
5. **Chat UI** — Slots: [chat partner], [discovery tag]. Chat header with
   avatar + name, message bubbles sliding in alternately (grey/teal),
   magnifier travelling across the bubbles, green tag when the discovery lands.
6. **Document + stamp** — Slots: [issuing office photo], [document title],
   [stamp word], [linked person]. Office photo card, tilted paper document,
   red stamp slamming on it, linked person's photo card sliding in, lightning
   bolt + red pill for the dispute.
7. **Tension meter** — Slots: [side A photo], [side B icon], [meter label].
   Giant glowing red word, two circular nodes, crackling lightning between
   them, horizontal meter bar filling green → yellow → red.
8. **Removal / replacement** — Slots: [outgoing person], [new role badge],
   [incoming person]. Old photo turns grayscale, big red X draws on, blue
   role badge slides in, new person's photo card (yellow border) slides up
   with a "new" tag.
9. **Word swap** — Slots: [old word], [new word], [speaker photo]. Speaker
   photo card + "says" pill, old word in red, white strikethrough draws
   across it, new word pops in inside a green box, swap arrows below.
10. **Balance-scale CTA** — Slots: [left side photo + label], [right side
    icon + label], [typed CTA text]. Giant glowing yellow "?" above a scale;
    beam tilts slowly; then scale shrinks and a comment input box slides in,
    CTA text typing character by character with a blinking cursor, send
    button, yellow CTA button below.

## Mapping any script to scenes
1. Parse the SRT into cues with per-word timings (character-length weighting
   inside each cue is fine when no forced alignment exists).
2. Group consecutive cues into scenes of ~4–6 s at natural narration breaks.
3. For each scene, name its ONE beat (question / case / money / contacts /
   chat / document / conflict / removal / official line / closing question)
   and pick the matching pattern above. A scene may hold two phases
   (e.g. document first, tension meter second) when one cue covers both.
4. Time the sub-beats inside the scene ~1 s apart, in narration order:
   headline → first card → connector → second card → stamp/tag → diagram payoff.
5. Headline per scene = the scene's own key phrase from the SRT (1–2 short
   lines); accent word = the word the narration stresses.
6. If a beat matches no pattern, build the simplest diagram that literally
   shows the action (arrows, counters, before/after) — do not fall back to
   a static photo + caption.

## Photos & names (every topic)
- Filename = identity. Verify before use; a previous render once swapped two
  people because display order was trusted instead of filenames.
- Cutouts (when the design needs them): rembg `u2net_human_seg`,
  EXIF-transposed, trimmed, min height 1200 px; crop any watermark strip
  off the cutout bottom. Photo cards use the original JPGs; cutouts are for
  hero/subject compositions only.
- After any cutout/label change, spot-check frames at the scenes where each
  person first appears before delivering.

## Render & QA (every topic)
- Remotion 4, 1080×1920, 30 fps, H.264 + AAC, full audio duration.
- Render stills at ~2 s and at each scene's payoff moment; check: Devanagari
  correct, no text clipped/overlapping faces, names match photos, stamps not
  covering mouths, captions synced to the SRT. Fix and re-render on any failure.
- Verify final: ffprobe (1080×1920, 30 fps, full frame count), audio
  mean ≈ −24 dB, max ≈ −3.5 dB. New render must have a fresh filename and a
  different file hash from the previous version.

## Worked example — IGP / Karki story (ONE topic, not the template)
- Hook: Balen (authority) → "निर्देशन" → Karki (affected), stamp "पद गुमाए?".
- Case file: "प्रकरण" + Inam Sapkota (young man, sunglasses, white jacket).
- Money flow: "सम्पत्ति शुद्धीकरण" + "बैंकिङ कसुर", Inam card, "अनुसन्धानमा" stamp.
- Phone → network: Cholendra Shumsher Rana (photo), senior police officer
  (shield), political person (person icon); banner "समाचार सार्वजनिक".
- Chat: "IGP कार्की", tag "कुराकानी भेटियो".
- Document: PM Office photo, "निर्देशन" doc, "पक्राउ" stamp, Kumar Ben
  (bearded man, checkered shirt); then tension meter (PM Office vs police).
- Removal: Karki grayscale + red X → "सुरक्षा सल्लाहकार" badge → Manoj KC,
  "नयाँ IGP".
- Word swap: "कारबाही" struck through → "जिम्मेवारी हेरफेर" (green box).
- Scale CTA: Inam प्रकरण vs सत्ता–प्रहरी टकराव → comment box typing
  "तपाईंको विचार..." → "कमेंटमा लेख्नुहोस्".
- Frame-beat timings from the reference: 0s "?" only; 1s headline + first
  card; 3s second card; 4s stamp; 7s all shields; 9s shields fall; 11s name
  tag; 15s investigation stamp; 24s banner; 29s chat tag; 33s lightning;
  35–40s meter fills; 42s red X; 43s badge; 45s new person; 50s strikethrough
  + green box; 52s scale; 57–58s comment typing.
