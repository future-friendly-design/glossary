---
term: Alphabet
slug: alphabet
aliases: []
level: foundational
depth: core
summary: >-
  An alphabet is a type of script with separate letters for both consonants and
  vowels.
related:
  - script
  - abugida
  - abjad
  - syllabary
  - featural-alphabet
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Glossary: Alphabet'
    url: https://www.unicode.org/glossary/#alphabet
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Alphabet

## Definition

An alphabet is a type of [script](script.md) with separate letters for both consonants and vowels.<sup>1</sup> The [Latin](latin-script.md), [Greek](greek-script.md), and [Cyrillic](cyrillic.md) scripts are alphabets.

For example, the Russian word мир ("world") is written м, и, р: a consonant, a vowel, and a consonant, each its own letter.

Each letter stands for roughly one sound, and consonants and vowels alike get their own letters written in sequence. That sets an alphabet apart from an [abjad](abjad.md), where short vowels are usually left unwritten,<sup>2</sup> and an [abugida](abugida.md), where each consonant carries a built-in vowel that added [marks](mark.md) change.<sup>3</sup>

The alphabets the glossary has an entry for are listed below; the list grows as new scripts are added. Select a linked term to navigate to its glossary page.

| Script                                  | Languages                            | Example                                                  |
| --------------------------------------- | ------------------------------------ | -------------------------------------------------------- |
| [Armenian](armenian-script.md)          | Armenian                             | Բարև (barev): "hello"                                    |
| [Cyrillic](cyrillic.md)                 | Russian, Serbian, Ukrainian          | Здравствуйте (zdravstvujte): "hello" (Russian)           |
| [Georgian](georgian-script.md)          | Georgian                             | გამარჯობა (gamarjoba): "hello"                           |
| [Greek](greek-script.md)                | Greek                                | Γεια σου (ya su): "hello"                                |
| [Latin](latin-script.md)                | English, French, Spanish, Vietnamese | Hello                                                    |
| [Mongolian script](mongolian-script.md) | Mongolian                            | ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ (Mongol bichig): "Mongol script"            |
| [Ol Chiki](ol-chiki.md)                 | Santali                              | ᱚᱞ ᱪᱤᱠᱤ (Ol Chiki): the script's own name                |
| [Wancho script](wancho-script.md)       | Wancho                               | 𞋝𞋀𞋔 (ŋak): "banana leaf"                              |
| [Warang Citi](warang-citi.md)           | Ho                                   | 𑢹𑣗𑣁𑣜𑣊 𑣏𑣂𑣕𑣂 (Warang Citi): the script's own name |

### Why it matters in design systems

Alphabets are the structure most interface and [typeface](../../programming-terms/fonts/typeface.md) tooling assumes by default, so it is easy to wrongly define "one letter per sound, in a line" as how all scripts work. However, it is one type of script among several, and "alphabet" is technically not a fixed property of a script: it describes how a script is used for the writing system of a given [language](../linguistics/language.md).

For example, the [Arabic script](arabic-script.md) is an [abjad](abjad.md) when it writes Arabic, with short vowels omitted, but it works as an alphabet when it writes languages such as Kashmiri or Uyghur, where every vowel is written.<sup>4</sup>

So knowing that a script is being used as an alphabet is a starting point, not the whole picture.

It does tell you the structure: both consonants and vowels are written as full letters, so [font coverage](../../programming-terms/fonts/font-coverage.md) has to include the vowel letters and any [diacritic](diacritic.md) marks the language adds to them.

It does not tell you the script behaves like the Latin alphabet: whether it has uppercase and lowercase, how its letters sort, and how they are spaced are all set by the individual script's [rules](script-rules.md) and the language's [orthography](orthography.md), and several alphabets have no letter case at all.

Check the whole [writing system](writing-system.md), not just the fact that it is an alphabet, before you commit to a typeface or a layout.

***

## References

**Parent:** [Script](script.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (15)</summary>

* [Abjad](abjad.md): a type of script that has letters for the consonants and usually leaves short vowels out. An alphabet has letters for both
* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel, and marks can change it. In an alphabet, each vowel has its own letter
* [Arabic script](arabic-script.md): an abjad when it writes Arabic. In Kashmiri and Uyghur every vowel is written, so there it works as an alphabet: the label depends on the language
* [Armenian script](armenian-script.md): an alphabet with capitals and its own punctuation. A font that looks complete may have no Armenian letters at all, so check
* [Cyrillic script](cyrillic.md): an alphabet where some letters look the same as Latin ones, such as `а` and `a`, but are different characters. Russian, Serbian and Bulgarian also need different shapes for some letters
* [Featural script](featural-alphabet.md): a type of script where related sounds have related shapes. In an ordinary alphabet, the shape of a letter is not based on its sound
* [Georgian script (Mkhedruli)](georgian-script.md): an alphabet with no capital at the start of a word or a sentence. Styling text as uppercase can swap in a different set of letters, so test it
* [Greek script](greek-script.md): an alphabet with accented vowels. Check that the font has those and not only the plain letters
* [Latin script](latin-script.md): an alphabet, and the one many tools expect. Its capitals, spacing and direction are not true for every alphabet
* [Mongolian script (traditional)](mongolian-script.md): an alphabet that runs from top to bottom, with letters that join. A layout made for horizontal lines cannot be reused for it
* [Ol Chiki script](ol-chiki.md): an alphabet used to write Santali, with no capitals. Santali is written in other scripts too, so ask which one the community uses
* [Script](script.md): a set of symbols, marks and rules for writing. An alphabet is one type of script, so do not plan as if every script has one letter for each sound
* [Syllabary](syllabary.md): a type of script with one symbol for a whole syllable. An alphabet writes the same syllable with separate consonant and vowel letters
* [Wancho script](wancho-script.md): an alphabet where tone marks sit on the vowels. Check that the font can place those marks, not only that it has the letters
* [Warang Citi script](warang-citi.md): an alphabet with capital and small letters, which is unusual for scripts of its region. Check that the font has both

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (4)</summary>

* [Language](../linguistics/language.md): a new language that uses the same alphabet may need little work on the fonts, but its longer words can still break a layout with fixed widths
* [Orthography](orthography.md): the rules one language has for using a script. German gives every noun a capital and English does not, with the same alphabet
* [Script rules](script-rules.md): say how the symbols of a script behave. Look here for what the word "alphabet" does not tell you, such as direction and capitals
* [Writing system](writing-system.md): a script together with the orthography of one language. Check all of it before you choose a layout, because "alphabet" describes only one part

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (4)</summary>

* [Diacritic](diacritic.md): a small mark that changes the sound or meaning of a letter. A language can add many to an alphabet, as in the Vietnamese `ế`
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. "Supports Latin" is not enough: check every language you support, because each can add letters
* [Mark](mark.md): a symbol that is added to another symbol. Marks can be cut off when the line height was chosen for plain letters, so test letters that carry them
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One drawn for one alphabet may have nothing for another, so choose one for each script you support

</details>

<details>

<summary>Backlinks: 26 pages that link to Alphabet</summary>

**Writing systems & script terms (21):** [Abjad](abjad.md) · [Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Cyrillic script](cyrillic.md) · [Featural script](featural-alphabet.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Hangul script](hangul.md) · [Ideographic](ideographic.md) · [Latin script](latin-script.md) · [Logographic](logographic.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Script](script.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Tone mark](tone-mark.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

**Typography (1):** [Letter spacing](../../design-terms/typography/letter-spacing.md)

**Font terms (2):** [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (1):** [Collation](../../programming-terms/internationalization-and-localization/collation.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

</details>

### Further learning

* Foundations: [Unicode Glossary: Alphabet](https://www.unicode.org/glossary/#alphabet)

## Cited sources

1. "A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
2. "An abjad is a writing system in which consonant sounds are written but short vowel sounds are typically omitted. The main letters are all consonants (or long vowels)" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
3. "A writing system in which consonants are indicated by letters that have an inherent vowel, and in which vowels other than the inherent one are indicated by vowel marks or additional distinguishing marks." - Unicode Glossary: Abugida [https://www.unicode.org/glossary/#abugida](https://www.unicode.org/glossary/#abugida)
4. "When this script is used to represent the Arabic language, short vowels diacritics are omitted. In that case, the Arabic script is referred to as an 'abjad'... when this script is used to write some other languages (such as Kashmiri, Uighur, and most African languages), all vowels are represented, including short vowels. The Arabic script is then an 'alphabet'." - W3C: An Introduction to Writing Systems & Unicode [https://www.w3.org/International/questions/qa-scripts](https://www.w3.org/International/questions/qa-scripts)
