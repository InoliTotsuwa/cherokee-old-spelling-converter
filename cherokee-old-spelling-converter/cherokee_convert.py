#!/usr/bin/env python3
"""Cherokee old spelling converter.

Turns old spellings (Kilpatrick, Mooney, CED citation forms) into a modern
hyphenated phonetic spelling and the Cherokee syllabary. Oklahoma forms.
Rules by inoli, 2026. See "Cherokee old spelling converter.md" for the rules.

Usage:
  python3 cherokee_convert.py WORD [WORD ...]                 (Kilpatrick or CED spelling)
  python3 cherokee_convert.py --mooney WORD [WORD ...]        (Mooney's spelling)
  python3 cherokee_convert.py --dict base_forms.csv WORD ...  (also look each word up)

The dictionary file is public/data/base_forms.csv from the lily-bel/cherokee-corpus-app
project on GitHub. Without it, every word is "built by the rules".
"""
import csv, re, sys, unicodedata

V = "aeiouv"
SYL = {}
_order = ["", "g", "k", "h", "l", "m", "n", "hn", "qu", "s", "d", "t", "dl", "tl", "ts", "w", "y"]
_table = {
 "":   "Ꭰ Ꭱ Ꭲ Ꭳ Ꭴ Ꭵ",
 "g":  "Ꭶ Ꭸ Ꭹ Ꭺ Ꭻ Ꭼ",
 "h":  "Ꭽ Ꭾ Ꭿ Ꮀ Ꮁ Ꮂ",
 "l":  "Ꮃ Ꮄ Ꮅ Ꮆ Ꮇ Ꮈ",
 "m":  "Ꮉ Ꮊ Ꮋ Ꮌ Ꮍ Ᏽ",
 "n":  "Ꮎ Ꮑ Ꮒ Ꮓ Ꮔ Ꮕ",
 "qu": "Ꮖ Ꮗ Ꮘ Ꮙ Ꮚ Ꮛ",
 "s":  "Ꮜ Ꮞ Ꮟ Ꮠ Ꮡ Ꮢ",
 "d":  "Ꮣ Ꮥ Ꮧ Ꮩ Ꮪ Ꮫ",
 "tl": "Ꮭ Ꮮ Ꮯ Ꮰ Ꮱ Ꮲ",
 "ts": "Ꮳ Ꮴ Ꮵ Ꮶ Ꮷ Ꮸ",
 "w":  "Ꮹ Ꮺ Ꮻ Ꮼ Ꮽ Ꮾ",
 "y":  "Ꮿ Ᏸ Ᏹ Ᏺ Ᏻ Ᏼ",
}
for c, row in _table.items():
    for v, ch in zip(V, row.split()):
        SYL[c + v] = ch
SYL.update({"ka": "Ꭷ", "ta": "Ꮤ", "te": "Ꮦ", "ti": "Ꮨ", "dla": "Ꮬ", "hna": "Ꮏ", "nah": "Ꮐ", "s": "Ꮝ"})
# most common vowel for a consonant with no vowel (from Cherokee Nation dictionary counts)
GUESS = {"l": "li", "g": "ga", "k": "ga", "n": "nv", "y": "ya", "w": "wa", "t": "ti", "d": "ti",
         "ts": "tsi", "qu": "qui", "dl": "tli", "tl": "tli", "hn": "nv"}
# Ꮫ is written dv.

def strip_marks(w):
    w = re.sub(r"\{\d+\}", "", w).replace("[", "").replace("]", "")
    w = w.lower().replace("ʔ", "").replace("?", "").replace("'", "").replace("’", "").replace(":", "")
    w = w.replace("(", "").replace(")", "")
    w = unicodedata.normalize("NFD", w)
    w = "".join(ch for ch in w if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", "", w)

# onsets the book spelling allows (after Kilpatrick letters are mapped)
def map_onset(c, v, flags):
    """c = consonant cluster (Kilpatrick letters) before vowel v. Returns list of syllables."""
    out = []
    # Kilpatrick letter changes
    c = c.replace("Q", "qu").replace("tsh", "ts").replace("dhl", "tl").replace("hl", "tl").replace("dh", "d").replace("gh", "g")
    c = c.replace("j", "ts").replace("gw", "qu").replace("kw", "qu").replace("qw", "qu")
    while c:
        for on in ("qu", "tl", "dl", "ts", "hn", "g", "k", "h", "l", "m", "n", "s", "d", "t", "w", "y"):
            if c.startswith(on):
                rest = c[len(on):]
                if rest == "":
                    out.append(onset_vowel(on, v, flags))
                    return out
                # consonant not directly before the vowel
                if on == "s":
                    out.append("s")
                elif on == "h":
                    pass   # lone h before a consonant: drop
                elif on in GUESS:
                    out.append(GUESS[on])
                    flags.append(f"lone '{on}': vowel guessed ({GUESS[on]})")
                elif on == "n" and rest in ("h",):
                    flags.append("nh: h dropped")
                else:
                    flags.append(f"consonant '{on}' with no vowel before '{rest}{v}' — needs a look")
                    out.append(on + "?")
                c = rest
                break
        else:
            flags.append(f"unknown letters '{c}'")
            out.append(c + "?")
            return out
    out.append(v)
    return out

def onset_vowel(on, v, flags):
    if on == "k":
        return "ka" if v == "a" else "g" + v
    if on == "t":
        return "t" + v if v in "aei" else "d" + v
    if on == "dl":
        return "dla" if v == "a" else "tl" + v
    if on == "hn":
        return "hna" if v == "a" else "n" + v   # hna keeps Ꮏ; other hn drop the h
    return on + v

def convert(word):
    flags = []
    raw = strip_marks(word)
    w2 = unicodedata.normalize("NFD", re.sub(r"\{\d+\}", "", word.lower()))
    w2 = "".join(ch for ch in w2 if not unicodedata.combining(ch))
    if re.search(r"eli:ga[ʔ?]?$", w2):
        raw = raw[:-5] + "eiga"
        flags.append("-eli:ga at the end written -e-i-ga")
    raw = re.sub(r"qu(?=[aeiouv])", "Q", raw)       # qu + vowel: the u belongs to the consonant
    sy = []
    i = 0
    while i < len(raw):
        m = re.match(r"([^aeiouv]*)([aeiouv])", raw[i:])
        if not m:
            tail = raw[i:]
            for ch in tail:
                if ch == "s":
                    sy.append("s")
                elif ch in GUESS:
                    sy.append(GUESS[ch])
                    flags.append(f"lone '{ch}' at the end: vowel guessed ({GUESS[ch]})")
                else:
                    flags.append(f"word ends in '{ch}' — needs a look")
                    sy.append(ch + "?")
            break
        c, v = m.group(1), m.group(2)
        sy.extend(map_onset(c, v, flags))
        i += m.end()
    syll = "".join(SYL.get(s, s) for s in sy)
    if any(s not in SYL for s in sy):
        flags.append("part of the syllabary line is plain letters (no letter exists)")
    return {"raw": raw, "phon": "-".join(sy), "syll": syll, "flags": flags}

# ---------- Mooney's letters ----------
def mooney(w):
    """Mooney 1891/1900 spelling -> the plain letters the rules above expect."""
    w = w.lower()
    w = re.sub(r"[′'·0-9+]", "", w).replace("-", "")
    w = w.replace("ʻ", "")                        # breath mark: drop
    w = w.replace("ûⁿ", "v").replace("ŭⁿ", "v")    # û = v
    w = w.replace("gwû", "gwu")                    # -gwû ending: quu unless a dictionary shows quo/quv
    w = w.replace("û", "v").replace("ŭ", "u").replace("â", "o")
    for a, b in (("ĭ","i"),("ĕ","e"),("ă","a"),("ā","a"),("ᵘ","u"),("ⁱ","i"),("ʷ","w"),("ⁿ","")):
        w = w.replace(a, b)
    return w

# ---------- optional dictionary ----------
MERGE = str.maketrans({"Ꭷ": "Ꭶ", "Ꮤ": "Ꮣ", "Ꮦ": "Ꮥ", "Ꮨ": "Ꮧ", "Ꮏ": "Ꮎ", "Ꮬ": "Ꮭ"})
def load_dict(path):
    csv.field_size_limit(10**9)
    idx = {}
    for r in csv.DictReader(open(path, encoding="utf-8")):
        g = lambda k: (r.get(k) or "").strip()
        syl = g("lily-dict.csv_Syllabary") or g("cn-app-dictionary.csv_Syllabary")
        dfn = g("lily-dict.csv_Definition") or g("cn-app-dictionary.csv_English Glosses Combined")
        src = g("lily-dict.csv_Source") or "cn"
        for part in re.split(r"[;,]|\(w\)|\(e\)", syl):
            part = part.strip()
            if part and " " not in part:
                idx.setdefault(part.translate(MERGE), []).append((part, dfn, src))
    return idx

def main(argv):
    moo = "--mooney" in argv
    argv = [a for a in argv if a != "--mooney"]
    idx = None
    if "--dict" in argv:
        i = argv.index("--dict"); idx = load_dict(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    if not argv:
        print(__doc__); return
    print("| Old spelling | Phonetic | Syllabary | Dictionary (check the meaning!) | Notes |")
    print("|---|---|---|---|---|")
    for w in argv:
        c = convert(mooney(w) if moo else w)
        hits = []
        if idx is not None:
            hits = idx.get(c["syll"].translate(MERGE), [])
        d = "; ".join(f'{s} "{dfn[:40]}" ({src})' for s, dfn, src in hits[:3]) if hits else ("not found" if idx is not None else "")
        print(f"| {w} | {c['phon']} | {c['syll']} | {d} | {'; '.join(c['flags'])} |")

if __name__ == "__main__":
    main(sys.argv[1:])
