---
term: Syllabary
slug: syllabary
aliases: []
level: intermediate
depth: core
summary: >-
  A syllabary is a type of script where each symbol stands for a whole syllable
  rather than a single sound.
related:
  - abugida
  - alphabet
  - logographic
  - script
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Syllabary (Wikipedia)
    url: https://en.wikipedia.org/wiki/Syllabary
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Syllabary

## Definition

A syllabary is a type of [script](script.md) where each symbol stands for a whole syllable rather than a single sound. Japanese hiragana and katakana are syllabaries,<sup>1</sup> and so is the Cherokee script that Sequoyah created.<sup>2</sup>

For example, the hiragana `あ` (a) and `い` (i) are two separate, unrelated [symbols](symbol.md), one for each syllable.

Each symbol standing for a whole syllable is what sets a syllabary apart from an [alphabet](alphabet.md), which spells a syllable out of separate consonant and vowel letters.<sup>3</sup>

The syllabaries the glossary has an entry for are listed below, alongside a few other notable syllabaries not yet covered. Select a linked term to navigate to its glossary page.

| Script                                                            | Languages               | Example                                                    |
| ----------------------------------------------------------------- | ----------------------- | ---------------------------------------------------------- |
| [Canadian Aboriginal Syllabics](canadian-aboriginal-syllabics.md) | Cree, Ojibwe, Inuktitut | ᑖᓂᓯ (tânisi): "hello" (Cree)                               |
| Cherokee                                                          | Cherokee                | ᎣᏏᏲ (osiyo): "hello"<sup>4</sup>                           |
| [Hiragana](hiragana.md)                                           | Japanese                | こんにちは (konnichiwa): "hello"                                |
| [Katakana](katakana.md)                                           | Japanese                | ハロー (harō): "hello" (English loanword)                     |
| Vai                                                               | Vai                     | ꘋꕯ ꖬꕎ ꘃꗡ ꗪ ꔤ ꕮ (ŋna suwa kɛɛ ɓɛ i ma): "hello"<sup>5</sup> |

### Why it matters in design systems

In a syllabary each symbol usually stands for a consonant-plus-vowel unit, and the symbols for different syllables are usually not built from a shared, systematic set of parts (Canadian Aboriginal Syllabics, where turning a shape changes the vowel, is an exception). That is usually the line between a syllabary and an [abugida](abugida.md): in an abugida, syllables that share a consonant share a base shape with vowel [marks](mark.md) added,<sup>6</sup> whereas most syllabaries give each syllable its own distinct symbol. It also differs from a [logographic](logographic.md) script, whose symbols stand for words or meaningful units rather than for sounds alone.

For a [design system](../../design-terms/design-system.md) the payoff is knowing what kind of set you are covering. A syllabary is a fixed, learnable inventory of symbols, so [font coverage](../../programming-terms/fonts/font-coverage.md) and keyboard or [input method](../../programming-terms/internationalization-and-localization/input-method-editor.md) support target that whole set rather than a small recombining alphabet. Syllabaries also tend to appear mixed with other scripts: everyday Japanese runs hiragana and katakana together with logographic [kanji](han-characters.md) on one line, so "supports Japanese" is never a single-script decision.

***

## References

**Parent:** [Script](script.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (9)</summary>

* [Abugida](abugida.md): a type of script where syllables with the same consonant share a base shape, and marks change the vowel. Most syllabaries give each syllable its own symbol
* [Alphabet](alphabet.md): a type of script with separate letters for consonants and vowels. A syllabary has one symbol for the whole syllable
* [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md): a syllabary where turning a symbol changes its vowel. Check the font for each language, because some need symbols beyond the common Cree set
* [Hiragana script](hiragana.md): one of two syllabaries used to write Japanese. It is normally mixed with katakana and kanji, so choose a font that has all three
* [Katakana script](katakana.md): one of two syllabaries used to write Japanese. It is used for words from other languages, such as `ハロー` ("hello"), and to make Japanese words stand out
* [Logographic](logographic.md): the type of script whose symbols stand for words or units of meaning. It needs thousands of symbols, so do not plan the font for a syllabary in the same way
* [Mark](mark.md): a symbol that is added to another symbol. A syllabary can use marks too: in hiragana, one turns か (ka) into が (ga), so check that your font shows them
* [Script](script.md): a set of symbols, marks and rules for writing. A syllabary is one type, and one language can use it together with other types
* [Symbol](symbol.md): one visual element of a script. In a syllabary, each symbol stands for a whole syllable, so the Cherokee word `ᎣᏏᏲ` ("osiyo") has only three

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (4)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. "Supports Japanese" means planning for two syllabaries, Han characters and Latin letters, not for one script
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A syllabary is a fixed set, so check that the font has every symbol in it for each language you support
* [Han characters script](han-characters.md): called kanji in Japanese. They share a line with hiragana and katakana, so check that the weights and sizes look right together
* [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean. Someone typing Japanese sees unfinished text first, so do not search or check the field too early

</details>

<details>

<summary>Backlinks: 15 pages that link to Syllabary</summary>

**Writing systems & script terms (12):** [Abugida](abugida.md) · [Alphabet](alphabet.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [CJK](cjk.md) · [Ethiopic script](ethiopic-script.md) · [Featural script](featural-alphabet.md) · [Hangul script](hangul.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Logographic](logographic.md) · [Script](script.md) · [Symbol](symbol.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (1):** [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Internationalization & localization terms (1):** [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md)

</details>

### Further learning

* Foundations: [Syllabary (Wikipedia)](https://en.wikipedia.org/wiki/Syllabary)

## Cited sources

1. "A collective term for the two syllabic scripts used (along with kanji and romaji) by the Japanese writing system." (hiragana and katakana) - Unicode Glossary: Kana [https://www.unicode.org/glossary/#kana](https://www.unicode.org/glossary/#kana)
2. "The Cherokee script is a syllabary developed between 1815 and 1821, to write the Cherokee language... The Cherokee syllabary, as invented by Sequoyah between 1815 and 1821, contained 6 vowels and 17 consonants." - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
3. "A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet." ... "In a syllabary, each symbol of the system typically represents both a consonant and a vowel, or in some instances more than one consonant and a vowel." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
4. ᎣᏏᏲ (osiyo) is listed as the Cherokee word for "hello" (general greeting) - Omniglot: Useful phrases in Cherokee [https://www.omniglot.com/language/phrases/cherokee.php](https://www.omniglot.com/language/phrases/cherokee.php)
5. ꘋꕯ ꖬꕎ ꘃꗡ ꗪ ꔤ ꕮ (ŋna suwa kɛɛ ɓɛ i ma) is listed as the Vai phrase for "hello" (general greeting, addressing one person) - Omniglot: Useful phrases in Vai [https://www.omniglot.com/language/phrases/vai.htm](https://www.omniglot.com/language/phrases/vai.htm)
6. "A writing system in which consonants are indicated by letters that have an inherent vowel, and in which vowels other than the inherent one are indicated by vowel marks or additional distinguishing marks." - Unicode Glossary: Abugida [https://www.unicode.org/glossary/#abugida](https://www.unicode.org/glossary/#abugida)
