#!/usr/bin/env python3
"""
Bulk name TTS with Cartesia, keeping ज (j) and ज़ (z) true to the written text.

Why this exists
---------------
Sonic 3.6 often speaks a plain ज as "z" in Urdu-looking words (अमजद -> "Amzad").
There is no API setting to stop it. This script:
  1. generates each name as written,
  2. measures every ज / ज़ in the audio (j-hiss sits ~4.5-6 kHz, z-hiss ~8.5-9.5 kHz),
  3. if a plain ज came out as z, retries with automatic syllable-split respellings
     (e.g. अमजद -> "अम जद") until every ज measures as j,
  4. writes the WAV, a report CSV, a pronunciation-dictionary JSON of the fixes
     that worked, and a review list of names it could not fix.

The written name is never changed in filenames or reports; only the text sent to
the model changes, and that is recorded per name.

Usage
-----
  SSL_CERT_FILE=/root/.ccr/ca-bundle.crt python3 tools/name_tts_bulk.py names.txt out_dir \
      [--voice VOICE_ID] [--language hi|<unset>] [--rate 48000] [--workers 6]

names.txt: one name per line (UTF-8). The API key is injected by the network proxy;
outside this environment set CARTESIA_API_KEY and it is sent as X-API-Key.
"""
import argparse, csv, json, os, struct, sys, urllib.request, wave
import concurrent.futures as cf
import numpy as np

NUKTA = "़"
JA = "ज"
VIRAMA = "्"
DEP = {chr(c) for c in range(0x093E, 0x094D)} | {"ँ", "ं", "ः"}  # matras, anusvara...
J_MAX_KHZ, Z_MIN_KHZ = 6.5, 7.5


# ---------- audio measurement ----------
def fric_segments(x, sr):
    """Centroid (kHz) of each >=20 ms high-frequency hiss segment, in time order."""
    win, hop = int(sr * .02), int(sr * .005)
    f = np.fft.rfftfreq(win, 1 / sr)
    band, cm = (f > 2500) & (f < 12000), (f > 1500) & (f < 12000)
    frames = []
    for i in range(0, len(x) - win, hop):
        P = np.abs(np.fft.rfft(x[i:i + win] * np.hanning(win))) ** 2
        tot = P.sum() + 1e-12
        frames.append((P[band].sum() / tot, 10 * np.log10(tot), P))
    if not frames:
        return []
    pk = max(fr[1] for fr in frames)
    segs, cur = [], []
    for r in frames + [(0, -999, None)]:
        if r[0] > 0.30 and r[1] > pk - 30:
            cur.append(r[2])
        else:
            if len(cur) >= 4:
                P = sum(cur)
                segs.append(round(float((f[cm] * P[cm]).sum() / P[cm].sum()) / 1000, 1))
            cur = []
    return segs


def max_gap_ms(x, sr):
    hop = int(sr * .005)
    e = np.array([10 * np.log10((x[i:i + hop] ** 2).mean() + 1e-12) for i in range(0, len(x) - hop, hop)])
    pk = e.max(); a = np.where(e > pk - 35)[0]
    g = c = 0
    for v in e[a[0]:a[-1] + 1] < pk - 35:
        c = c + 1 if v else 0; g = max(g, c)
    return g * 5


def expected(name):
    """Count plain ज (must be j) and ज़ (must be z) in the written name."""
    plain = sum(1 for i, ch in enumerate(name) if ch == JA and name[i + 1:i + 2] != NUKTA)
    nukta = name.count(JA + NUKTA) + name.count("ज़")
    return plain, nukta


def judge(name, x, sr, max_len_s):
    """Pass if: sane length, no internal break, #j-like hiss >= plain ज, #z-like hiss >= ज़,
    and no extra z-like hiss beyond what स/श/ज़/फ़ in the text can explain."""
    plain, nuk = expected(name)
    s = fric_segments(x, sr)
    lo = sum(c < J_MAX_KHZ for c in s)
    hi = sum(c >= Z_MIN_KHZ for c in s)
    allowed_hi = nuk + name.count("स")  # s also hisses high (f measured 5-7 kHz, so no allowance)
    ambiguous = any(J_MAX_KHZ <= c < Z_MIN_KHZ for c in s) and plain > 0  # between j and z: don't trust
    ok = (len(x) / sr <= max_len_s and max_gap_ms(x, sr) < 80
          and lo >= plain and hi >= nuk and hi <= allowed_hi and not ambiguous)
    return ok, s


# ---------- pronunciation library (applied client-side, whole words only) ----------
# Cartesia's own pronunciation dictionary is NOT used: with Devanagari "sounds-like" entries,
# sonic-3.6 reads its internal tag aloud ("sub alias ... /sub"), tested 2026-12-07.
LIB_FIELDS = ["word", "send_as", "locale", "issue", "verified_model", "verified_voice", "hiss_khz", "notes"]


def load_library(path):
    if not path or not os.path.exists(path):
        return {}
    return {r["word"]: r for r in csv.DictReader(open(path, encoding="utf-8"))}


def apply_library(name, lib):
    """Replace whole words only (split on spaces), so 'एजाज' never matches inside 'एजाज़'."""
    return " ".join(lib[w]["send_as"] if w in lib else w for w in name.split(" "))  # used only to detect library hits


def save_library(path, lib):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LIB_FIELDS); w.writeheader()
        for r in lib.values():
            w.writerow({k: r.get(k, "") for k in LIB_FIELDS})


# ---------- respelling candidates ----------
def aksara_end(w, i):
    j = i + 1
    while j < len(w) and (w[j] in DEP or w[j] == NUKTA):
        j += 1
    return j


def candidates(name):
    """Original first, then syllable splits around each plain ज."""
    out = [name]
    pos = [i for i, ch in enumerate(name) if ch == JA and name[i + 1:i + 2] != NUKTA]
    if not pos:
        return out
    def split(w, idxs):
        for i in sorted(set(idxs), reverse=True):
            if 0 < i < len(w) and w[i - 1] != " " and w[i - 1] != VIRAMA:
                w = w[:i] + " " + w[i:]
        return w
    before = [p for p in pos]
    after = [aksara_end(name, p) for p in pos]
    for idxs in ([before[0]], [before[-1]], before, [after[0]], after, before + after):
        c = split(name, idxs)
        if c not in out and c.strip():
            out.append(c)
    return out


CONS = {"क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ng", "च": "ch", "छ": "chh", "ज": "j", "झ": "jh",
        "ञ": "ny", "ट": "t", "ठ": "th", "ड": "d", "ढ": "dh", "ण": "n", "त": "t", "थ": "th", "द": "d", "ध": "dh",
        "न": "n", "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m", "य": "y", "र": "r", "ल": "l", "व": "v",
        "श": "sh", "ष": "sh", "स": "s", "ह": "h", "ड़": "r", "ढ़": "rh"}
VOW = {"अ": "a", "आ": "aa", "इ": "i", "ई": "ee", "उ": "u", "ऊ": "oo", "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au"}
MAT = {"ा": "aa", "ि": "i", "ी": "ee", "ु": "u", "ू": "oo", "े": "e", "ै": "ai", "ो": "o", "ौ": "au", "ं": "n", "ँ": "n"}


def romanize(text):
    """Plain-letter romanization (ज -> 'j', never 'z') with Hindi schwa deletion:
    the inherent 'a' is dropped word-finally and in V C _ C V position (अमजद -> amjad)."""
    out = []
    for word in text.split(" "):
        ak, i = [], 0                      # aksaras: [consonant_roman, vowel_roman or None(inherent) or '' (virama)]
        while i < len(word):
            ch = word[i]
            if ch in CONS:
                c = CONS[ch]; nxt = word[i + 1:i + 2]
                if nxt == NUKTA:
                    i += 1; nxt = word[i + 1:i + 2]
                if nxt in MAT:
                    ak.append([c, MAT[nxt]]); i += 1
                elif nxt == VIRAMA:
                    ak.append([c, ""]); i += 1
                else:
                    ak.append([c, None])
            elif ch in VOW:
                ak.append(["", VOW[ch]])
            elif ch in MAT and ak:
                ak[-1][1] = (ak[-1][1] or "") + MAT[ch]
            i += 1
        n = len(ak)
        for k in range(n - 1, -1, -1):     # right-to-left schwa deletion
            if ak[k][1] is None and ak[k][0]:
                if k == n - 1:
                    ak[k][1] = ""
                elif k > 0 and ak[k - 1][1] not in ("",) and ak[k + 1][0] and ak[k + 1][1] != "":
                    ak[k][1] = ""
                else:
                    ak[k][1] = "a"
        out.append("".join(c + (v or "") for c, v in ak))
    return "-".join(out).capitalize()


def romanize_word(word):
    """One whole word in English-style Roman letters: ज -> j, final ज -> dge (English
    drops a bare final 'j'), long vowels aa/ee/oo, final 'aa' -> 'a'."""
    r = romanize(word).replace("-", "")
    if word.rstrip(NUKTA).endswith(JA) and r.endswith("j"):
        r = r[:-1] + "dge"
    if r.endswith("aa"):
        r = r[:-1]
    return r[:1].upper() + r[1:]


# ---------- Cartesia ----------
def tts(text, voice, lang, rate, model):
    body = {"model_id": model, "transcript": text, "voice": voice, "normalization": "off",
            "output_format": {"container": "raw", "encoding": "pcm_s16le", "sample_rate": rate}}
    if lang:
        body["locale" if "-" in lang else "language"] = lang
    h = {"Cartesia-Version": "2026-08-14", "Content-Type": "application/json"}
    if os.environ.get("CARTESIA_API_KEY"):
        h["X-API-Key"] = os.environ["CARTESIA_API_KEY"]
    req = urllib.request.Request("https://api.cartesia.ai/tts/bytes", data=json.dumps(body).encode(), headers=h)
    return np.frombuffer(urllib.request.urlopen(req, timeout=60).read(), dtype="<i2").astype(float) / 32768


def write_wav(path, x, rate):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names"); ap.add_argument("out")
    ap.add_argument("--voice", default="3b782f7f-7acd-46e3-a354-823aec68112b")  # Bajaj_Wheeler_Jhanvi
    ap.add_argument("--language", default=None, help="omit for auto")
    ap.add_argument("--model", default="sonic-3.6")
    ap.add_argument("--rate", type=int, default=48000)
    ap.add_argument("--takes", type=int, default=2, help="takes per candidate spelling")
    ap.add_argument("--retry-takes", type=int, default=4, help="extra takes per respelling for names still failing")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--library", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                     "..", "pronunciation_library", "hindi_names.csv"),
                    help="pronunciation library CSV (read before, updated after the run)")
    a = ap.parse_args()
    lib = load_library(a.library)
    os.makedirs(a.out, exist_ok=True)
    names = [l.strip() for l in open(a.names, encoding="utf-8") if l.strip()]
    max_len = lambda n: 0.6 + 0.12 * len(n)  # runaway guard, scales with name length

    def run(item):
        i, name = item
        tries, best = 0, None
        # No syllable splitting. Order: library spelling (if any) -> as written -> whole-word roman (en-IN)
        cands = [(name, a.language)]
        if expected(name)[0]:
            roman = " ".join(lib[w]["send_as"] if w in lib else romanize_word(w) if JA in w else romanize(w).replace("-", "").capitalize()
                             for w in name.split(" "))
            cands.append((roman, "en-IN"))
        if apply_library(name, lib) != name:
            cands = [cands[-1]] + cands[:-1]
        plan = [(c, a.takes) for c in cands] + [(c, a.retry_takes) for c in (cands[1:] or cands)]
        for (text, loc), n_takes in plan:
            for _ in range(n_takes):
                tries += 1
                x = tts(text, a.voice, loc, a.rate, a.model)
                ok, s = judge(name, x, a.rate, max_len(name))
                if best is None or ok:
                    best = (text, x, s, ok, loc)
                if ok:
                    break
            if best[3]:
                break
        text, x, s, ok, loc = best
        fn = f"{i:05d}_{name}.wav"
        write_wav(os.path.join(a.out, fn), x, a.rate)
        return dict(file=fn, written_name=name, text_sent=text, locale=loc or "(auto)", respelled=text != name,
                    seconds=round(len(x) / a.rate, 2), hiss_khz=" ".join(map(str, s)),
                    status="ok" if ok else "REVIEW", takes=tries)

    with cf.ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(run, enumerate(names, 1)))

    with open(os.path.join(a.out, "report.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    fixes = [{"text": r["written_name"], "pronunciation": r["text_sent"]}
             for r in rows if r["respelled"] and r["status"] == "ok"]
    json.dump(fixes, open(os.path.join(a.out, "pronunciation_dictionary.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    added = 0
    for r in rows:                     # grow the library with single-word fixes found in this run
        n = r["written_name"]
        if r["respelled"] and r["status"] == "ok" and " " not in n and n not in lib:
            lib[n] = {"word": n, "send_as": r["text_sent"], "locale": r["locale"], "issue": "ज→z (should be j)",
                      "verified_model": a.model, "verified_voice": a.voice, "hiss_khz": r["hiss_khz"]}
            added += 1
    if a.library:
        save_library(a.library, lib)
    print(f"library: {len(lib)} words ({added} added this run) -> {a.library}")
    review = [r["written_name"] for r in rows if r["status"] != "ok"]
    open(os.path.join(a.out, "needs_review.txt"), "w", encoding="utf-8").write("\n".join(review))
    print(f"{len(rows)} names | ok {len(rows) - len(review)} | review {len(review)} | "
          f"respelled {len(fixes)} | total takes {sum(r['takes'] for r in rows)}")
    for r in rows:
        print(r["file"], "|", r["text_sent"], "|", r["hiss_khz"], "|", r["status"], "| takes", r["takes"])


if __name__ == "__main__":
    main()
