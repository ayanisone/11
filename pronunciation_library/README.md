# Hindi name pronunciation library

`hindi_names.csv` maps a written word to the text that must be sent to Cartesia (sonic-3.6)
so that plain ज is spoken as **j** (not z).

**The fix (sonic-3.6 only, no syllable splitting):** send the name as one whole word in
English-style Roman letters with `locale: "en-IN"`. ज is written `j`; a word-final ज is
written `dge` (English drops a bare final "j": "Ajeej" came out "Ajay", "Ajeedge" works).
Tested 2026-12-07 on 15 names: 40/45 first-try takes passed, 42/42 after per-take checks. Sonic 3.6 turns plain ज into z in Urdu-looking words
(अमजद → "Amzad") and has no setting to stop it.

| column | meaning |
|---|---|
| word | the word exactly as written (with or without nukta) |
| send_as | text actually sent to the model |
| locale | locale sent with it (`en-IN`) |
| issue | what it fixes |
| verified_model / verified_voice | model and voice the fix was measured on |
| hiss_khz | measured frication centroid(s): j ≈ 4.5–6 kHz, z ≈ 8.5–9.5 kHz |

## How it is used
`tools/name_tts_bulk.py` loads this file, replaces **whole words only** before sending
(so `एजाज` never touches `एजाज़`), verifies every take, and appends new fixes it finds.

## Why not Cartesia's pronunciation dictionary
Tested 2026-12-07 with sonic-3.6: a dictionary entry with a Devanagari "sounds-like"
pronunciation makes the model read Cartesia's internal tag aloud
(transcribed as "sub alias अमजद अमजद अमजद /sub"), with language `hi`, `en` or unset.
Cartesia also matches substrings, so `एजाज` would fire inside `एजाज़`.
Until Cartesia fixes this, the library must be applied client-side.

## Re-verify when
the model snapshot or the voice changes — fixes are learned behaviour, not rules.
