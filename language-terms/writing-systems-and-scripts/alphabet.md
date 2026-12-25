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

### Related terms and mentions

[Abjad](abjad.md) · [Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Character](../../programming-terms/text-in-software/character.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Cyrillic script](cyrillic.md) · [Diacritic](diacritic.md) · [Featural script](featural-alphabet.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Georgian script](georgian-script.md) · [Greek script](greek-script.md) · [Hangul script](hangul.md) · [Ideographic](ideographic.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Logographic](logographic.md) · [Mark](mark.md) · [Mongolian script](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Tone mark](tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Unicode Glossary: Alphabet](https://www.unicode.org/glossary/#alphabet)

### Sources

1. "A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
2. "An abjad is a writing system in which consonant sounds are written but short vowel sounds are typically omitted. The main letters are all consonants (or long vowels)" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
3. "A writing system in which consonants are indicated by letters that have an inherent vowel, and in which vowels other than the inherent one are indicated by vowel marks or additional distinguishing marks." - Unicode Glossary: Abugida [https://www.unicode.org/glossary/#abugida](https://www.unicode.org/glossary/#abugida)
4. "When this script is used to represent the Arabic language, short vowels diacritics are omitted. In that case, the Arabic script is referred to as an 'abjad'... when this script is used to write some other languages (such as Kashmiri, Uighur, and most African languages), all vowels are represented, including short vowels. The Arabic script is then an 'alphabet'." - W3C: An Introduction to Writing Systems & Unicode [https://www.w3.org/International/questions/qa-scripts](https://www.w3.org/International/questions/qa-scripts)
