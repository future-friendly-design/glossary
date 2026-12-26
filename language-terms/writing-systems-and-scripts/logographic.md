---
term: Logographic
slug: logographic
aliases:
  - logography
  - logogram
keywords:
  - logography
  - logogram
level: intermediate
depth: core
summary: >-
  Logographic is a type of script whose symbols stand for whole words or
  meaningful units (morphemes) rather than for sounds alone.
related:
  - syllabary
  - alphabet
  - script
  - logosyllabary
  - ideographic
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Glossary: Logograph'
    url: https://www.unicode.org/glossary/#logograph
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Logographic

## Definition

Logographic is a type of script whose symbols stand for whole words or meaningful units (morphemes) rather than for sounds alone.<sup>1</sup> [Han characters](han-characters.md) are the most widely used example; the [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md) quotes a Japanese dictionary, Kōjien, which calls them "logographic (each character represents a word, not just a sound)".<sup>2</sup> Because each [symbol](symbol.md) also maps to a spoken syllable, a system like Chinese is more precisely a [logosyllabary](logosyllabary.md).

For example, the Chinese character `山` writes the whole word "mountain", not the separate sounds in it.

The logographic [scripts](script.md) the glossary has an entry for are listed below, alongside a few other notable ones not yet covered; logographic systems are rare, and Han characters are the main one in modern use. Select a linked term to navigate to its glossary page.

| Script                              | Languages                       | Example |
| ----------------------------------- | ------------------------------- | ------- |
| [Han characters](han-characters.md) | Chinese (also Japanese, Korean) | 山       |
| Tangut                              | Tangut (historical)             |         |

### Why it matters in design systems

The common shortcut is to call these characters "ideographic", as if each were a picture of an idea. That is mostly wrong: Han characters are tied to specific words and morphemes of a spoken [language](../linguistics/language.md), and they represent them phonetically for the most part,<sup>3</sup> so logographic (or more precisely [logosyllabary](logosyllabary.md)) is the accurate term, not [ideographic](ideographic.md).

For type and product work the defining consequence is scale. A logographic script needs thousands of distinct symbols rather than a few dozen letters, which drives [font](../../programming-terms/fonts/font.md) file size and [subsetting](../../programming-terms/fonts/font-subsetting.md), [glyph](../../programming-terms/fonts/glyph.md) coverage, and input: text entry relies on an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md) that converts typed sounds or shapes into [characters](../../programming-terms/text-in-software/character.md), rather than one key per symbol.

***

## References

**Parent:** [Script](script.md)

**Also called:**

* Logogram: the word for one symbol of a logographic script. The [Unicode glossary](https://www.unicode.org/glossary/#logograph) gives it as another word for "logograph"
* Logography: a name for writing with logograms, used by researchers, as in this [paper from the University of Sheffield](https://eprints.whiterose.ac.uk/id/eprint/91110/). The word is also used for an old way of printing

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (10)</summary>

* [Alphabet](alphabet.md): a type of script whose letters stand for sounds, with separate letters for consonants and vowels. In a logographic script, a symbol stands for a word or a unit of meaning
* [Character](../../programming-terms/text-in-software/character.md): the usual name for one symbol of a logographic script. In software the same word means any stored unit of text, so say which one you mean
* [Han characters script](han-characters.md): the main logographic script today. The same character can need a different shape in Chinese, Japanese and Korean, so set the language of the text
* [Ideographic](ideographic.md): describes a symbol that stands for an idea. Han characters are often called this, but write "logographic", because each one stands for a word
* [Language](../linguistics/language.md): a logographic symbol is tied to a word in a language. It is not a picture that everyone can understand
* [Logosyllabary](logosyllabary.md): a more exact name for a logographic script like Chinese, where each character also stands for a syllable
* [Script](script.md): a set of symbols, marks and rules for writing. Logographic is a rare type of script, but Chinese and Japanese text both use it
* [Syllabary](syllabary.md): a type of script where each symbol stands for a syllable. Everyday Japanese mixes two syllabaries with logographic characters on one line
* [Symbol](symbol.md): one visual element of a script. A logographic script has thousands, and an alphabet has a few dozen, so plan for far more from the start
* [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md): the published document that defines Unicode. It quotes a dictionary that calls Han characters "logographic", but its own name for them is "ideographs", so expect to meet both words

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (3)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For a logographic script it can be very large, so plan how it loads
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font by leaving shapes out. This matters for a logographic script with thousands of them, but a name with a character you left out will not show in your font
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When a font has no glyph for a Han character, the reader sees an empty box or a shape from another font

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (1)</summary>

* [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md): software that turns typed sounds or shapes into characters. Do not react to each key press, because the person is still choosing the character

</details>

<details>

<summary>Backlinks: 14 pages that link to Logographic</summary>

**Writing systems & script terms (8):** [CJK](cjk.md) · [Han characters script](han-characters.md) · [Ideographic](ideographic.md) · [Logosyllabary](logosyllabary.md) · [Pictographic](pictographic.md) · [Script](script.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md)

**Font terms (3):** [Font](../../programming-terms/fonts/font.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md)

**Internationalization & localization terms (1):** [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md)

</details>

### Further learning

* Foundations: [Unicode Glossary: Logograph](https://www.unicode.org/glossary/#logograph)

## Cited sources

1. "Any symbol that primarily represents a word (or morpheme) in contrast to a sound or pronunciation." - Unicode Glossary: Logograph [https://www.unicode.org/glossary/#logograph](https://www.unicode.org/glossary/#logograph)
2. "They are logographic (each character represents a word, not just a sound) characters that developed from pictographic and ideographic principles." (Chapter 18 reproduces this from the dictionary Kōjien) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. "Chinese characters represent words (or better, morphemes), not ideas, and they represent them phonetically, for the most part, as do all real writing systems…" - John DeFrancis, The Ideographic Myth [https://www.pinyin.info/readings/texts/ideographic\_myth.html](https://www.pinyin.info/readings/texts/ideographic_myth.html)
