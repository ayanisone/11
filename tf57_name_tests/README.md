# TF_57 name tests: "हाए [name]." vs "हाए [name]!"

Template: TF_57.wav (Bajaj Finserv Christmas/New Year message, Malayalam). Its original opening
"हाई स्नेहा वसंत बाला साहिब कुलकर्णी," (0.00–3.00 s) was cut at the pause at 3.00 s and replaced.

Each new opening: Cartesia sonic-3.6, voice Bajaj_Wheeler_Jhanvi (3b782f7f-7acd-46e3-a354-823aec68112b),
language hi, normalization off. Same 20 names (short to long) in both folders:
- A_fullstop: text sent = `हाए {name}.`
- B_exclamation: text sent = `हाए {name}!`

Assembly (no level changes of any kind): Cartesia's output exactly as generated (its own leading and
trailing silence kept, no gain, no fades, no trimming), converted only in format (mono to stereo, float to
24-bit) and followed directly by TF_57 from 3.00 s. The template part is bit-identical to TF_57.
Output: 48 kHz, 24-bit, stereo (as the template).

`names.csv` in each folder lists the text sent, opening length, peak level as generated, and a
speech-to-text reading of the opening (a rough check only; it often mis-spells correct audio).
`openings_only/` holds just the generated "हाए [name]" part. Full files are in the zips.
