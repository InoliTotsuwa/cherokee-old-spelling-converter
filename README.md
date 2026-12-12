# Cherokee Old Spelling Converter

Turn the spellings in older Cherokee sources into one plain, modern phonetic
spelling that matches the Cherokee syllabary letter for letter — plus the
syllabary itself.

It covers **Mooney (1891, 1900)**, **the Kilpatricks (1960s–1990s)**, and
**Cherokee-English Dictionary (CED) citation forms**, using Oklahoma
(Western) forms.

Rules by Inoli Totsuwa (Oklahoma Cherokee), 2026.

## What it does

Every man who wrote Cherokee down in Roman letters invented his own way of
doing it. Mooney marks stress and vowel quality with accents, circumflexes,
and little raised letters for faint sounds. Kilpatrick marks length with
colons and the glottal stop with ʔ, and writes `v` for the nasal vowel.
Same word, different spelling.

This skill converts them all to the same modern spelling:

| Old spelling | Modern | Syllabary |
|---|---|---|
| Mooney `hatû′ⁿgani′ga` | ha-dv-ga-ni-ga | ᎭᏛᎦᏂᎦ |
| Kilpatrick `haʔdhv:gá:ni:gá` | ha-dv-ga-ni-ga | ᎭᏛᎦᏂᎦ |
| Kilpatrick `nige:sv́:na` | ni-ge-sv-na | ᏂᎨᏒᎾ |

"You have just come to hear it" — the heart of a rheumatism formula in
Mooney, and a going-to-water prayer in Kilpatrick's Notebook. Same word.

Each converted word is marked:

- **✓** found in a dictionary, with the same meaning
- **✦** built by the rules, not found
- **⚠** needs a person's look (a vowel had to be guessed, or something odd
  is printed)

It never "fixes" a word silently. If something looks wrong in the source,
it converts what is printed and says what looks wrong.

## What's in here

- `cherokee-old-spelling-converter/SKILL.md` — the skill: the rules, the
  syllabary table, and how to check a word against a dictionary. Give this
  whole file to any AI assistant (or read it yourself), then give it the
  words to convert.
- `cherokee-old-spelling-converter/cherokee_convert.py` — the same rules as
  a script, for converting words without an AI. Needs only Python 3.
  Optionally checks words against the dictionary file
  `public/data/base_forms.csv` from the
  [lily-bel/cherokee-corpus-app](https://github.com/lily-bel/cherokee-corpus-app)
  project on GitHub.

## Install in Claude Code

Copy the skill folder into your skills directory:

```sh
cp -r cherokee-old-spelling-converter ~/.claude/skills/
```

Or add this repo as a plugin marketplace:

```
/plugin marketplace add InoliTotsuwa/cherokee-old-spelling-converter
```

## Use the script

```sh
# Kilpatrick or CED spelling
python3 cherokee-old-spelling-converter/cherokee_convert.py "haʔdhv:gá:ni:gá"

# Mooney's spelling
python3 cherokee-old-spelling-converter/cherokee_convert.py --mooney "hatû′ⁿgani′ga"

# Also look each word up in the dictionary file
python3 cherokee-old-spelling-converter/cherokee_convert.py --dict base_forms.csv "haʔdhv:gá:ni:gá"
```

## Use with any AI

Paste the contents of `SKILL.md` into Claude, ChatGPT, or Grok, then give it
the words. It answers as a table: Old spelling | Phonetic | Syllabary |
Mark | Note.

## License

MIT — see [LICENSE](LICENSE). Use it freely, give credit.
