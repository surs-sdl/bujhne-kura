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
