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

### Related terms and mentions

[Alphabet](alphabet.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](cjk.md) · [Font](../../programming-terms/fonts/font.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Han characters script](han-characters.md) · [Ideographic](ideographic.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Language](../linguistics/language.md) · [Logosyllabary](logosyllabary.md) · [Pictographic](pictographic.md) · [Script](script.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Unicode Glossary: Logograph](https://www.unicode.org/glossary/#logograph)

### Sources

1. "Any symbol that primarily represents a word (or morpheme) in contrast to a sound or pronunciation." - Unicode Glossary: Logograph [https://www.unicode.org/glossary/#logograph](https://www.unicode.org/glossary/#logograph)
2. "They are logographic (each character represents a word, not just a sound) characters that developed from pictographic and ideographic principles." (Chapter 18 reproduces this from the dictionary Kōjien) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. "Chinese characters represent words (or better, morphemes), not ideas, and they represent them phonetically, for the most part, as do all real writing systems…" - John DeFrancis, The Ideographic Myth [https://www.pinyin.info/readings/texts/ideographic\_myth.html](https://www.pinyin.info/readings/texts/ideographic_myth.html)
