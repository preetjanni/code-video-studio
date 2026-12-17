# Verification (v1.2.0, 17 Dec 2026)

Everything below was run in a Linux sandbox using only free tools. Older claims in earlier versions of this file (1015 features, multi-engine support, Gemini/Azure/Google voices) were not re-tested and are not part of the packaged skill.

## Test render: `examples/sher-chuha.json`
Command: `python3 scripts/make.py examples/sher-chuha.json out` (about 50 s on 1 CPU after the model download).

| Item | Result |
|---|---|
| Size / fps / codecs | 1080x1920, 30 fps, H.264 + AAC 192k |
| Duration | 52.3 s, 6 scenes, 14 voiced lines |
| Loudness | -14.8 LUFS integrated, true peak -4.4 dBTP |
| Voice over music | at least 13.5 dB in every line |
| Music in pauses | -23.6 dBFS (audible, not silent) |
| Silence over 1 s | none |
| Voices (median pitch) | narrator ~163 Hz, lion ~136 Hz, mouse ~259 Hz |
| Speech check | sherpa-onnx Whisper-small on the final MP4: all 14 lines intelligible, similarity to script 0.74-0.97, mean 0.87 |
| Frames | contact sheet + full-size frames inspected: correct characters, captions readable, speaker name shown, no bars, no overlap with the characters |

## Defects found and fixed during the test
- Characters were hidden behind the caption box: moved and enlarged in `render.mjs`.
- Thin black edge on camera shake: extra zoom margin.
- One line was garbled (start of the word clipped by silence trimming): lead-in kept (80 ms), threshold lowered.
- Trapped lion was drawn asleep while talking: now uses the line's action.
- Only the speaker's mouth moves (lion and mouse); narrator lines keep both closed.

## Known limits
- Whisper agreement is not a listening test; Kokoro Hindi is intelligible but not studio quality.
- `cropdetect` reports 1072 px width because the vignette darkens the outer 4 px; there are no black bars.
- Loudness lands about 0.8 LU under target (within the 1 LU limit).
- Kokoro is Apache-2.0. Piper Hindi voices pratham and priyamvada are CC BY-NC-SA (non-commercial) and are not used.
