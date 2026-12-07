# Names where Cartesia (sonic-3.6) mispronounces ज as ज़

`nukta_risk_names.csv` lists 223 names. 191 were tested on Cartesia `sonic-3.6`
(voice Bajaj_Wheeler_Jhanvi, language `hi`, normalization off, no pronunciation dictionary,
text exactly as written, 2 takes each, generated 2026-12-07). One take per name is in `audio/`.

How ज was judged: the hiss of each ज is measured. j ≈ 4.5–6 kHz, z ≈ 8.5–9.5 kHz.
This is a measurement, not a listener: use the audio to confirm.

| risk | meaning |
|---|---|
| HIGH | ज spoken as z in every clean take |
| MEDIUM | z in 1 of 2 takes |
| LOW | j in both takes |
| CHECK | a hiss between j and z (6.5–7.5 kHz) |
| UNSTABLE | every take ran far too long (2–26 s), so no verdict |
| NOT TESTED | group E (क़ ख़ ग़ फ़): needs ears or a phoneme recogniser |

Groups
- A: Urdu names whose original letter is jeem (ج) — the correct sound is j even in Urdu.
- B: Urdu names whose original letter is z (ز ذ ض ظ) but are usually written without nukta in Hindi.
  Cartesia's z matches Urdu, but not the text as written.
- C: native Hindi names with ज (control, including names ending in ज).
- D: names with राज at the start, middle or end, plus राज़ (with nukta) as a contrast.
- E: names with other nukta letters (क़ ख़ ग़ फ़) written without the nukta — listed, not tested.

Also seen: names beginning with म / मु / मो / मि (मजीद, माजिद, मुजीब, मुमताज, मुर्तजा, मनोज…)
often produced runaway takes of 2–26 s; रज़ with nukta (राज़) lost its nukta (spoken j) in both takes.
