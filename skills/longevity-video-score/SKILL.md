---
name: longevity-video-score
description: "Plan, replace or mix background music for a video (配乐、换 BGM、音乐对位). Use for cue sheets, matching musical phrasing to picture and protecting dialogue. Voice recording alone is outside scope."
---

[简体中文](SKILL.zh-CN.md)

# Longevity · Video scoring

Identify the approved cut and what must stay intact. A request for music ideas can end with a cue sheet. For a mix, use the available editor, audio stems and cleared music. Keep the user's language and delivery format.

## Listen against picture

1. Watch at normal speed and listen privately. Mark line openings, breaths that carry meaning, sound effects that explain an action, and the moment the audience learns something. Leave space where location sound tells the story. If the audio is unavailable, label the timing plan provisional.
2. For a musical reference, map each useful event from reference time to the new cut. Record whether the music leads, hits, trails or bridges the action. Listen for pickup notes, accents, phrase endings and changes in density. A tempo estimate alone cannot determine the downbeat.
3. Anchor the most important action first. With picture locked, move or trim whole musical phrases around it. Compare candidates against picture at similar perceived levels. Reject an isolated perfect hit if it leaves an awkward buildup or cuts off the ending.

## A 12-second example

In an invented repair scene, the audience must hear the latch before the test succeeds. Times below are elapsed seconds from each cut's first frame. The gain change is a starting point relative to the music fader.

| Reference event | New cut | Music and foreground |
|---|---|---|
| 2.00, tool lifted | 0.00–2.80 | Use a light pulse under the reach. Leave the tool scrape audible. |
| 5.10, warning | 2.80–5.20 | Pull music down 5 dB by 3.00, when “Wait. Try it now.” begins. Hold through the pause. |
| 8.30, latch clicks | 5.20–6.00 | End the pulse at 5.20. Keep room tone and the click at 5.60. |
| 8.70, light turns green | 6.00–12.00 | Bring the chord in with the light, 0.40 s after the click. Let it decay from 10.50. |

If the last word moves to 6.10, keep the click audible and delay the chord until the voice clears. Recheck the new entrance against the light. Preserve the spoken line and picture timing.

## Edit and deliver

- For a music swap, get clean dialogue and effects. If only a mixed master exists, look for the original session. Audition any separated stems for lost consonants, watery tails and traces of the old tune before layering a replacement. Flag unresolved overlap.
- Lower the score just before speech, hold through short gaps and restore it by ear. Check quiet words, numbers, cuts, doubled beats and the final decay in the exported file. Review at normal speed without speaker playback. Report which sections you actually heard separately from measurements.
- Keep the video stream unchanged for music-only edits when the container permits. For a picture revision with identical timing and a locked mix, copy the approved audio stream. Verify the preserved stream and check sync at the beginning, anchor and end. Equal durations alone cannot establish sync.
- Credit the source of each cue and check permissions for its intended use. For a new score, write a fresh theme and arrangement. Keep reference audio out of the deliverable unless cleared. Save the cue sheet, source versions, stems and gain moves with the project. Publication needs separate authorization.

## Optional export checks

With FFprobe and FFmpeg installed, replace `review.mp4` with the actual export. The second command measures the first audio stream without playing it. Select the intended stream for multilingual files.

```sh
ffprobe -v error -count_frames -show_entries stream=index,codec_type,start_time,duration,nb_read_frames,channels,sample_rate -of json review.mp4
ffmpeg -hide_banner -nostats -i review.mp4 -map 0:a:0 -af ebur128=peak=true:framelog=verbose -f null -
```

Read integrated loudness (LUFS) and the peak under `True peak` in the summary. FFmpeg may display this true-peak measurement in dBFS. Record it as dBTP. Compare them with the delivery specification when one exists. A passing loudness reading cannot establish that a whispered line is clear.
