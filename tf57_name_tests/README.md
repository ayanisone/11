# TF_57 name tests: "हाए [name]." vs "हाए [name]!"

Template: TF_57.wav (Bajaj Finserv Christmas/New Year message, Malayalam). Its original opening
"हाई स्नेहा वसंत बाला साहिब कुलकर्णी," (0.00–3.00 s) was cut at the pause at 3.00 s and replaced.

Each new opening: Cartesia sonic-3.6, voice Bajaj_Wheeler_Jhanvi (3b782f7f-7acd-46e3-a354-823aec68112b),
language hi, normalization off. Same 20 names (short to long) in both folders:
- A_fullstop: text sent = `हाए {name}.`
- B_exclamation: text sent = `हाए {name}!`

Assembly: 0.24 s lead-in (as in the template) + opening (trimmed, level-matched to the template's
original name section, 3 ms fade-in / 12 ms fade-out) + 0.15 s pause + template from 3.00 s (5 ms fade-in).
The template part is unchanged sample-for-sample. Output: 48 kHz, 24-bit, stereo (as the template).

`names.csv` in each folder lists the text sent, opening length, gain applied, and a speech-to-text
reading of the opening (a rough check only; it often mis-spells correct audio).
`openings_only/` holds just the generated "हाए [name]" part. Full files are in the zips.
