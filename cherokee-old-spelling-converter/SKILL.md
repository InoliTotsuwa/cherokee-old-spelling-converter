---
name: cherokee-old-spelling-converter
description: Convert old Cherokee spellings from Mooney (1891, 1900), the Kilpatricks (1960s-1990s), and Cherokee-English Dictionary citation forms into modern hyphenated phonetic spelling and the Cherokee syllabary, using Oklahoma (Western) forms. Give it the words; it returns a table with the old spelling, phonetic spelling, syllabary, and a mark showing whether each word was found in a dictionary, built by the rules, or needs a person's look.
---

# Cherokee old spelling converter

**Instructions for any AI assistant (or a person).** Give this whole file to the AI, then give it the words to convert.

Rules by inoli (Oklahoma Cherokee), 2026. They turn the spellings in older sources — Mooney (1891, 1900), the Kilpatricks (1960s–1990s), and the Cherokee-English Dictionary (CED) citation forms — into one plain, modern phonetic spelling that matches the Cherokee syllabary letter for letter, plus the syllabary itself.

---

## What you (the AI) should do

For every word you are given:

1. Copy the old spelling exactly as given.
2. Use the source's rules below (Mooney's letters first if it is Mooney), then the general rules.
3. Split the word into syllables, one syllabary letter per syllable, joined by hyphens.
4. Write the syllabary, one letter per syllable.
5. If you have a Cherokee dictionary to check against, look the word up (see "Checking"). Say which words you found and which you built from the rules.
6. Mark each word:
   - **✓** found in a dictionary, with the same meaning (name the dictionary).
   - **✦** built by the rules, not found.
   - **⚠** needs a person's look (a vowel had to be guessed, or something odd is printed).
7. Never "fix" a word silently. If something looks wrong in the source, convert what is printed and say what looks wrong.

Answer as a table: **Old spelling | Phonetic | Syllabary | Mark | Note**.

**Use Oklahoma (Western) forms.** Where Oklahoma and North Carolina forms differ, use the Oklahoma one.

---

## The target spelling

- Lowercase. One syllable per hyphen. Each syllable is one syllabary letter: `i-no-li` ᎢᏃᎵ.
- Vowels: **a e i o u v** (v is the nasal "uh").
- A lone **s** is its own syllable, Ꮝ: `a-s-di` ᎠᏍᏗ, not `as-di`.
- **g series:** ga ge gi go gu gv. **k** only in **ka** (Ꭷ).
- **d series:** da de di do du dv, plus **ta te ti** (Ꮤ Ꮦ Ꮨ). There is no "to" or "tu" letter: write do, du. Ꮫ is written dv.
- **qu:** qua que qui quo quu quv. **ts:** tsa tse tsi tso tsu tsv. **tl:** tla tle tli tlo tlu tlv. **dla** is its own letter (Ꮬ).
- Extra letters: **hna** (Ꮏ), **nah** (Ꮐ).

## Syllabary table

| | a | e | i | o | u | v |
|---|---|---|---|---|---|---|
| (vowel) | Ꭰ | Ꭱ | Ꭲ | Ꭳ | Ꭴ | Ꭵ |
| g | Ꭶ | Ꭸ | Ꭹ | Ꭺ | Ꭻ | Ꭼ |
| k | Ꭷ | | | | | |
| h | Ꭽ | Ꭾ | Ꭿ | Ꮀ | Ꮁ | Ꮂ |
| l | Ꮃ | Ꮄ | Ꮅ | Ꮆ | Ꮇ | Ꮈ |
| m | Ꮉ | Ꮊ | Ꮋ | Ꮌ | Ꮍ | Ᏽ |
| n | Ꮎ | Ꮑ | Ꮒ | Ꮓ | Ꮔ | Ꮕ |
| hn / nah | Ꮏ hna, Ꮐ nah | | | | | |
| qu | Ꮖ | Ꮗ | Ꮘ | Ꮙ | Ꮚ | Ꮛ |
| s | Ꮜ | Ꮞ | Ꮟ | Ꮠ | Ꮡ | Ꮢ |
| s (alone) | Ꮝ | | | | | |
| d | Ꮣ | Ꮥ | Ꮧ | Ꮩ | Ꮪ | Ꮫ |
| t | Ꮤ | Ꮦ | Ꮨ | | | |
| dl | Ꮬ | | | | | |
| tl | Ꮭ | Ꮮ | Ꮯ | Ꮰ | Ꮱ | Ꮲ |
| ts | Ꮳ | Ꮴ | Ꮵ | Ꮶ | Ꮷ | Ꮸ |
| w | Ꮹ | Ꮺ | Ꮻ | Ꮼ | Ꮽ | Ꮾ |
| y | Ꮿ | Ᏸ | Ᏹ | Ᏺ | Ᏻ | Ᏼ |

---

## General rules (old → modern)

| Old | Modern | Example |
|---|---|---|
| k before a vowel (except ka) | g | aktosdi → a-ga-do-s-di |
| t (except ta, te, ti) | d | to → do, tu → du, tv → dv |
| ja je ji jo ju jv | tsa tse tsi tso tsu tsv | jinoheha → tsi-no-he-ha ᏥᏃᎮᎭ. **j is always the ts sound, never g.** |
| gw, kw, qw | qu | dagwadoa → da-qua-do-a; qwatloya → qua-tlo-ya ᏆᏠᏯ |
| qu before a vowel | one qu letter (the u is part of the letter, not a vowel) | aquadé:dowadi → a-qua-de-do-wa-di ᎠᏆᏕᏙᏩᏗ |
| hl, dhl | tl series | dhlv:datsi → tlv-da-tsi ᏢᏓᏥ "panther". (ts here is the North Carolina form; use tl.) |
| dh | d (t where the letter is Ꮤ Ꮦ Ꮨ) | |
| gh | g | ghaʔ → ga |
| tsh | ts | tshane:tsv:hi → tsa-ne-tsv-hi |
| : (long vowel), accents, tone marks, tone numbers | drop | une:sdala → u-ne-s-da-la ᎤᏁᏍᏓᎳ "ice" |
| ʔ, ?, ' (glottal stop) | drop | |
| -eli:ga at the end of a completive | -e-i-ga | tsahyido:seli:ga → tsa-yi-do-se-i-ga ᏣᏱᏙᏎᎢᎦ |
| a letter in ( ) or [ ] | keep it as its own syllable | v:n(v)tsi → v-nv-tsi ᎥᏅᏥ "snow" |

**Keep every syllable**, including a leading de-, di- or wi-. Dropping one changes the word.

### h before a consonant

The Cherokee Nation dictionary does this the same way in all of its cases. Drop the h from the phonetic too, so phonetic and syllabary match.

- hn, hw, hy + vowel → drop the h: hne → ne Ꮑ, hwi → wi Ꮻ, hyv → yv Ᏼ.
  uhyv:dla → u-yv-dla ᎤᏴᏜ "cold"; aʔhwi → a-wi ᎠᏫ "deer".
- **hna keeps its own letter, Ꮏ.**
- hl + vowel → tl series (hla Ꮭ, hli Ꮯ …).
- Any other lone h before a consonant: drop it.

### Consonants with no vowel

A consonant with no vowel after it has no letter of its own. Find the vowel in this order:

1. **The same word in a dictionary.** Look the word up allowing any vowel there. If found with the same meaning, use the dictionary's letters.
2. **The same neighbours in a dictionary.** Look at the letters on each side and use the vowel the dictionary most often has between them.
3. **The most common vowel**, and mark the word ⚠ "vowel guessed": l → li Ꮅ, g/k → ga Ꭶ, n → nv Ꮕ, y → ya Ꮿ, w → wa Ꮹ, t/d → ti Ꮨ, ts → tsi Ꮵ, kw → qui Ꮘ, hl → tli Ꮯ.

A lone **s** is not a problem: it is always Ꮝ.

---

## Mooney's letters (Mooney 1891, 1900)

Do these first, then the general rules. Each was tested against the dictionaries.

| Mooney | Modern | Example |
|---|---|---|
| â (the vowel in "law") | o | Yâ′na → yo-na ᏲᎾ "bear"; nû′ⁿwâtĭ → nv-wo-ti ᏅᏬᏘ "medicine" |
| û, ûⁿ (the vowel in "but") | v | Gûⁿnage′ĭ → gv-na-ge-i ᎬᎾᎨᎢ "black" |
| the ending -gwû ("just", "also") | quu, quo or quv, as a dictionary shows; quu if not found | Yeli′gwû′ → ye-li-quo ᏰᎵᏉ |
| ʻ (breath mark), ′ (accent), ⁿ (nasal mark) | drop | Gi′ʻlĭ → gi-li ᎩᎵ "dog" |
| ĭ ĕ ă | i e a | |
| North Carolina ts where Oklahoma says tl | the Oklahoma tl form, when a dictionary shows it with the same meaning | tsa, û′ⁿtsa "no, not" → tla, vtla ᎥᏝ |
| small words joined by hyphens (Ha-Nûⁿdâgû′ⁿyĭ) | split them, but keep endings like -gwû and -ʻnû on their word | |

Mooney prints no word-by-word English. Count a dictionary match as ✓ only when its meaning is also in Mooney's English for that text.

## Kilpatrick's letters

Kilpatrick marks length with a colon, the glottal stop with ʔ, and tone with accents: drop them all. His **dh, gh, dhl, hl, tsh** and **h before a consonant** are covered by the general rules above. When a dictionary has the same word with the same meaning, use the dictionary's letters, even where it keeps Ꮏ, Ꭷ or Ꮤ: gv:hnage → gv-hna-ge ᎬᎿᎨ "black".

---

## Checking against a dictionary

A good free word list is the lily-bel/cherokee-corpus-app project on GitHub (file `public/data/base_forms.csv`). It has about 23,000 words from the Cherokee-English Dictionary, Raven Rock, Noquisi, Cherokee Nation and Consortium lists, with syllabary.

- Compare on the syllabary. Treat Ꭷ = Ꭶ, Ꮤ = Ꮣ, Ꮦ = Ꮥ, Ꮨ = Ꮧ, Ꮏ = Ꮎ and Ꮬ = Ꮭ as the same when matching.
- Some entries give a western (w) and an eastern (e) form. Use the (w) form.
- **A match is only ✓ if the meaning matches too.** The same letters can be a different word.
- **Not found does not mean made up.** Old texts use rare and ceremonial words and long verb forms. Say "not found".

## Cautions

- Never mark a word ✓ without a real dictionary entry with the same meaning.
- Never change the source's text. Put the modern spelling beside it.
- Some older notes say ji → gi or ja → ga, or dhl → ts. Those are wrong for Oklahoma Cherokee: j → ts, dhl → tl.
