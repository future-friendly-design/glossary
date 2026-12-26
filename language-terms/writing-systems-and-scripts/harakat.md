---
term: Harakat
slug: harakat
aliases:
  - tashkil
  - arabic vowel marks
keywords:
  - tashkil
  - arabic vowel marks
level: advanced
depth: core
summary: >-
  Harakat are the optional vowel marks of the Arabic script, written above and
  below the consonants to show short vowels.
related:
  - arabic-script
  - abjad
  - diacritic
  - mark
  - combining-mark
  - precomposed-character
child_of: diacritic
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Harakat (Unicode Glossary)
    url: https://www.unicode.org/glossary/#harakat
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Harakat

## Definition

Harakat are the optional vowel marks of the [Arabic script](arabic-script.md), written above and below the consonants to show short vowels.

For example, the Arabic letter `ب` (b) takes a different short vowel with each mark: `بَ` (ba), `بِ` (bi), `بُ` (bu).

### Why it matters in design systems

For the Arabic language, the Arabic script is an [abjad](abjad.md): it writes consonants and long vowels, while short vowels are normally left out and supplied by the reader. Harakat are the optional [marks](mark.md) that spell those short vowels out when needed, for example in the Quran, in children's books, in dictionaries, and anywhere ambiguity has to be removed.<sup>1</sup> They are [combining marks](../../programming-terms/text-in-software/combining-mark.md) layered on the base letters, so in software a letter plus its harakat is a sequence, not a single [precomposed character](../../programming-terms/text-in-software/precomposed-character.md). That has direct consequences: search and matching usually need to ignore harakat so a word is found whether or not it is voweled, and input methods have to let users add the marks.

***

## References

**Parent:** [Diacritic](diacritic.md)

**Also called:**

* Arabic vowel marks: a plain description. [r12a's page on Arabic](https://r12a.github.io/scripts/arab/arb.html) calls them "short vowel marks"
* Tashkil: the name of a larger group in the [Unicode glossary](https://www.unicode.org/glossary/#tashkil). Harakat are one part of it, together with other marks that guide pronunciation

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (4)</summary>

* [Abjad](abjad.md): a type of script that usually leaves short vowels out. When Arabic is written this way, harakat are the optional marks that show the short vowels
* [Arabic script](arabic-script.md): the script that harakat belong to. If your product shows them, test the line height with them, because they add height above and below
* [Diacritic](diacritic.md): a small mark that changes the sound or meaning of a symbol. Harakat change how a consonant is read, as in `بَ` (ba) and `بِ` (bi)
* [Mark](mark.md): a symbol that changes or goes with another symbol. Harakat are vowel marks, because they add a short vowel to a consonant

</details>

<details>

<summary>To store and search text: how is it saved, and will it match? (2)</summary>

* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. Harakat are stored this way, after their letter, and search usually needs to ignore them
* [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md): one character with its mark already built in. A letter with harakat is not stored this way, but as a letter followed by its marks

</details>

<details>

<summary>Backlinks: 5 pages that link to Harakat</summary>

**Writing systems & script terms (2):** [Arabic script](arabic-script.md) · [Mark](mark.md)

**Font terms (1):** [GPOS](../../programming-terms/fonts/gpos.md)

**Text encoding & character terms (2):** [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md)

</details>

### Further learning

* Foundations: [Harakat (Unicode Glossary)](https://www.unicode.org/glossary/#harakat)

## Cited sources

1. "the combining mark diacritics are not normally used" ... "However these diacritics and other phonetic information can be written where needed, and are regularly used for Qur'anic texts, dictionaries, educational materials, and where the pronunciation needs to be made clear." - Arabic (Modern Standard) Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
