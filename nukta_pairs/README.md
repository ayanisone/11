# Nukta minimal pairs (Devanagari)

`nukta_minimal_pairs.csv`: names and proper nouns only, in pairs that differ only by a nukta.

| column | meaning |
|---|---|
| category | 1 = ज/ज़ name pairs, 2 = क़ name pairs, 3 = names whose other spelling has a different meaning (फ़, ग़, ख़ pairs removed) |
| without_nukta / with_nukta | the two Devanagari spellings |
| common_spelling | which form is the usual correct spelling of the name (plain = Urdu jeem/plain letter) |
| meaning_without / meaning_with | filled where the meaning differs |
| without_is_inside_with | YES when the plain form is a prefix of the nukta form (राज → राज़) |
| with_nukta_codepoints | nukta written as letter + U+093C (two characters) |

Notes for a Cartesia pronunciation dictionary
- Cartesia matches entries anywhere in the text. Where `without_is_inside_with` is YES (see that column for the count,
  e.g. राज/राज़, नाज/नाज़, मुमताज/मुमताज़), an entry for the plain form also fires on the nukta form.
  Add both forms, and check that Cartesia prefers the longer match before relying on it.
- Nukta letters can also be typed as single precomposed characters (ज़ = U+095B, फ़ = U+095E,
  क़ = U+0958, ख़ = U+0959, ग़ = U+095A). These will not match two-character entries, so normalise
  input text to one form first.
- Tested 2026-12-07 on sonic-3.6: Devanagari "sounds-like" entries made the model read the
  dictionary's markup aloud. IPA entries were not tested, and Cartesia's IPA covers only English and
  Spanish sounds, so q, x (ख़) and ɣ (ग़) cannot be written exactly.
