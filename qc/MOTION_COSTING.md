# Motion – cost per song (ElevenLabs Music v2.5)

ElevenLabs bills music by length: **≈23.3 credits per second of song**, so one render costs the same whatever the genre or voice. ElevenLabs' own figure in every generation result is **2,520 credits = $0.252**, i.e. 1,000 credits ≈ $0.10.

**Cost per delivered song** = every render made for that language (first takes + retries + takes that never passed) ÷ songs delivered. Retries are the hidden cost: a song that needs two retries costs three renders.

## Per language

| Language | Song length | 1 render (credits) | Renders made | Songs delivered | Total credits | Avg per delivered song | ≈ USD per song | Passed first time |
|---|---|---|---|---|---|---|---|---|
| English | 112 s | 2,613 | 27 | 19 | 70,551 | 3,713 | $0.37 | 16 of 20 |
| Hindi | 106 s | 2,473 | 15 | 10 | 37,095 | 3,710 | $0.37 | 7 of 10 |
| Bengali | 95 s | 2,217 | 14 | 8 | 31,033 | 3,879 | $0.39 | 5 of 8 |
| Tamil (68 s set) | 68 s | 1,587 | 13 | 7 | 20,631 | 2,947 | $0.29 | 4 of 8 |
| Tamil (121 s set) | 121 s | 2,823 | 12 | 6 | 33,876 | 5,646 | $0.56 | 2 of 6 |
| Gujarati | 99 s | 2,310 | 14 | 8 | 32,340 | 4,042 | $0.40 | 3 of 8 |
| Punjabi | 108 s | 2,520 | 12 | 8 | 30,240 | 3,780 | $0.38 | 5 of 8 |
| Odia | 97 s | 2,263 | 10 | 6 | 22,630 | 3,772 | $0.38 | 3 of 6 |
| Assamese | 97 s | 2,263 | 9 | 6 | 20,367 | 3,394 | $0.34 | 4 of 6 |
| Telugu | 109 s | 2,543 | 11 | 6 | 27,977 | 4,663 | $0.47 | 2 of 6 |
| Kannada | 116 s | 2,707 | 12 | 6 | 32,484 | 5,414 | $0.54 | 0 of 6 |
| Malayalam | 118 s | 2,753 | 9 | 6 | 24,780 | 4,130 | $0.41 | 4 of 6 |
| Marathi | 108 s | 2,520 | 13 ¹ | 6 | 32,760 | 5,460 | $0.55 | 4 of 6 |
| **Total** | | | **171** | **102** | **416,764** | **4,086** | **$0.41** | **59 of 104** |

**Total spend ≈ 416,764 credits ≈ $41.68.** A song that passes first time costs one render: ≈ $0.16 (68 s) to $0.28 (121 s).

¹ Marathi includes 5 renders that timed out on the ElevenLabs server and were re-run (12,600 credits). If ElevenLabs refunded those, Marathi is 20,160 credits = 3,360 per song (≈ $0.34).

## Per song

Renders = how many times the song was generated (1 = passed first time). Credits = renders × that language's price per render.

### English

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| acappella female | 3 | 7,839 | $0.78 | not delivered |
| acappella male | 1 | 2,613 | $0.26 | PASS |
| afrobeats female | 1 | 2,613 | $0.26 | PASS |
| afrobeats male | 1 | 2,613 | $0.26 | PASS |
| bhangra female | 1 | 2,613 | $0.26 | PASS |
| bhangra male | 1 | 2,613 | $0.26 | PASS |
| dnb female | 2 | 5,226 | $0.52 | PASS |
| dnb male | 1 | 2,613 | $0.26 | PASS |
| funk female | 1 | 2,613 | $0.26 | PASS |
| funk male | 1 | 2,613 | $0.26 | PASS |
| indie female | 1 | 2,613 | $0.26 | PASS |
| indie male | 1 | 2,613 | $0.26 | PASS |
| jazz female | 3 | 7,839 | $0.78 | PASS |
| jazz male | 1 | 2,613 | $0.26 | PASS |
| kpop female | 1 | 2,613 | $0.26 | PASS |
| kpop male | 1 | 2,613 | $0.26 | PASS |
| punk female | 1 | 2,613 | $0.26 | PASS |
| punk male | 1 | 2,613 | $0.26 | PASS |
| reggaeton female | 1 | 2,613 | $0.26 | PASS |
| reggaeton male | 3 | 7,839 | $0.78 | PASS |

### Hindi

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| bhajan edm female | 3 | 7,419 | $0.74 | REVIEW |
| bhajan edm male | 1 | 2,473 | $0.25 | PASS |
| bollywood female | 1 | 2,473 | $0.25 | REVIEW |
| bollywood male | 1 | 2,473 | $0.25 | PASS |
| hiphop female | 3 | 7,419 | $0.74 | REVIEW |
| hiphop male | 1 | 2,473 | $0.25 | PASS |
| lofi female | 2 | 4,946 | $0.49 | REVIEW |
| lofi male | 1 | 2,473 | $0.25 | REVIEW |
| sufi female | 1 | 2,473 | $0.25 | PASS |
| sufi male | 1 | 2,473 | $0.25 | PASS |

### Bengali

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| folk female | 1 | 2,217 | $0.22 | PASS |
| folk male | 1 | 2,217 | $0.22 | PASS |
| rabindra female | 1 | 2,217 | $0.22 | PASS |
| rabindra male | 1 | 2,217 | $0.22 | REVIEW |
| rnb female | 3 | 6,650 | $0.67 | PASS |
| rnb male | 1 | 2,217 | $0.22 | PASS |
| rock female | 3 | 6,650 | $0.67 | PASS |
| rock male | 3 | 6,650 | $0.67 | PASS |

### Tamil (68 s set)

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| carnatic female | 2 | 3,174 | $0.32 | REVIEW |
| carnatic male | 1 | 1,587 | $0.16 | PASS |
| edm female | 2 | 3,174 | $0.32 | REVIEW |
| edm male | 3 | 4,761 | $0.48 | not delivered |
| gaana female | 1 | 1,587 | $0.16 | REVIEW |
| gaana male | 1 | 1,587 | $0.16 | PASS |
| kollywood pop female | 1 | 1,587 | $0.16 | PASS |
| kollywood pop male | 2 | 3,174 | $0.32 | PASS |

### Tamil (121 s set)

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| hiphop female | 1 | 2,823 | $0.28 | PASS |
| hiphop male | 2 | 5,646 | $0.56 | PASS |
| kollywood female | 3 | 8,469 | $0.85 | PASS |
| kollywood male | 1 | 2,823 | $0.28 | PASS |
| rock female | 2 | 5,646 | $0.56 | PASS |
| rock male | 3 | 8,469 | $0.85 | PASS |

### Gujarati

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| bhajan female | 2 | 4,620 | $0.46 | PASS |
| bhajan male | 1 | 2,310 | $0.23 | PASS |
| dandiya female | 2 | 4,620 | $0.46 | PASS |
| dandiya male | 2 | 4,620 | $0.46 | PASS |
| garba female | 2 | 4,620 | $0.46 | PASS |
| garba male | 3 | 6,930 | $0.69 | PASS |
| gpop female | 1 | 2,310 | $0.23 | PASS |
| gpop male | 1 | 2,310 | $0.23 | PASS |

### Punjabi

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| bhangra female | 2 | 5,040 | $0.50 | PASS |
| bhangra male | 2 | 5,040 | $0.50 | PASS |
| hiphop female | 1 | 2,520 | $0.25 | PASS |
| hiphop male | 3 | 7,560 | $0.76 | PASS |
| rnb female | 1 | 2,520 | $0.25 | PASS |
| rnb male | 1 | 2,520 | $0.25 | PASS |
| sufi female | 1 | 2,520 | $0.25 | PASS |
| sufi male | 1 | 2,520 | $0.25 | PASS |

### Odia

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| cinepop female | 2 | 4,526 | $0.45 | PASS |
| cinepop male | 1 | 2,263 | $0.23 | PASS |
| folk female | 1 | 2,263 | $0.23 | PASS |
| folk male | 3 | 6,789 | $0.68 | PASS |
| odissi female | 1 | 2,263 | $0.23 | PASS |
| odissi male | 2 | 4,526 | $0.45 | PASS |

### Assamese

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| bihu female | 3 | 6,789 | $0.68 | PASS |
| bihu male | 1 | 2,263 | $0.23 | PASS |
| borgeet female | 1 | 2,263 | $0.23 | PASS |
| borgeet male | 1 | 2,263 | $0.23 | PASS |
| indie female | 2 | 4,526 | $0.45 | PASS |
| indie male | 1 | 2,263 | $0.23 | PASS |

### Telugu

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| folk female | 1 | 2,543 | $0.25 | PASS |
| folk male | 3 | 7,630 | $0.76 | PASS |
| hiphop female | 2 | 5,087 | $0.51 | PASS |
| hiphop male | 2 | 5,087 | $0.51 | PASS |
| tollywood female | 1 | 2,543 | $0.25 | PASS |
| tollywood male | 2 | 5,087 | $0.51 | PASS |

### Kannada

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| folk female | 2 | 5,414 | $0.54 | PASS |
| folk male | 2 | 5,414 | $0.54 | PASS |
| indierock female | 2 | 5,414 | $0.54 | PASS |
| indierock male | 2 | 5,414 | $0.54 | PASS |
| sandalwood female | 2 | 5,414 | $0.54 | PASS |
| sandalwood male | 2 | 5,414 | $0.54 | PASS |

### Malayalam

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| folk female | 1 | 2,753 | $0.28 | PASS |
| folk male | 1 | 2,753 | $0.28 | PASS |
| mollywood female | 3 | 8,260 | $0.83 | PASS |
| mollywood male | 1 | 2,753 | $0.28 | PASS |
| rnb female | 2 | 5,507 | $0.55 | PASS |
| rnb male | 1 | 2,753 | $0.28 | PASS |

### Marathi

| Song (style, voice) | Renders | Credits | ≈ USD | Delivered as |
|---|---|---|---|---|
| cinesoul female | 1 | 2,520 | $0.25 | REVIEW |
| cinesoul male | 1 | 2,520 | $0.25 | PASS |
| hiphop female | 2 | 5,040 | $0.50 | REVIEW |
| hiphop male | 1 | 2,520 | $0.25 | REVIEW |
| lavani female | 2 | 5,040 | $0.50 | REVIEW |
| lavani male | 1 | 2,520 | $0.25 | PASS |
| *5 server time-outs (re-run)* | 5 | 12,600 | $1.26 | – |

## Not included
QC transcription (ElevenLabs Scribe ×3 + Sarvam per song, plus spot checks) is billed separately and is not in these figures. Lyrics and fact checks have no per-song charge.
