---
term: Segmentation
slug: segmentation
aliases:
  - text segmentation
  - text boundaries
keywords:
  - text segmentation
  - text boundaries
level: advanced
depth: deep
summary: >-
  Segmentation is the process of dividing text into meaningful units, such as
  sentences, words, or the units that a reader counts as one character.
related:
  - icu
  - cldr
  - internationalization
  - grapheme-cluster
child_of: internationalization
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Intl.Segmenter (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter
    type: code
  - title: 'UAX #29: Unicode Text Segmentation'
    url: https://unicode.org/reports/tr29/
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Segmentation

## Definition

Segmentation is the process of dividing text into meaningful units, such as sentences, words, or the units that a reader counts as one character.

For example, the Thai text `คนไทย` ("Thai people") is two words, `คน` ("people") and `ไทย` ("Thai"), with no space between them.<sup>1</sup>

### Why it matters in design systems

Finding where one word ends and the next begins looks easy if you have only ever read English: split the text at the spaces. That rule does not work for every [language](../../language-terms/linguistics/language.md). [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), Lao, Chinese, and Japanese are written with no spaces between words. Thai and Lao do have spaces, but between phrases.<sup>2</sup> Even the smaller job, finding where one "character" ends, stops being obvious once a single written unit can be built out of several pieces.

So what counts as a "character", word, or sentence boundary differs by [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md), and segmentation cannot rely on a simple rule like splitting on spaces. [Unicode](unicode.md) Standard Annex #29 has default rules for finding the edges of [grapheme clusters](grapheme-cluster.md) (roughly, the units a reader counts as one character), of words, and of sentences.<sup>3</sup> For words, the rules that fit one [script](../../language-terms/writing-systems-and-scripts/script.md) are not enough for another: in languages such as Thai, Lao, Chinese, or Japanese, software also needs a dictionary or another method.<sup>4</sup>

For a [design system](../../design-terms/design-system.md), this decides whether a component that counts, cuts, or searches text works in each language. A reading time that splits a Japanese article at the spaces finds only a few very long "words", so it comes out far too short. And a counter that counts stored [characters](character.md) can give a higher number than a reader does.

### Common mistake

Splitting text at the spaces to count words, cut text, or prepare it for a search. In text with no spaces between words, a whole phrase or sentence comes out as one "word", and no error appears. So a search for one word can miss the text that has it.

### In practice

* **Use a segmenter,** which is code that knows these rules: in JavaScript, `Intl.Segmenter` with `granularity: "word"` (or `"sentence"`, `"grapheme"`) builds on the default rules of UAX #29.<sup>5</sup> It can also find words in text without spaces, such as Japanese.<sup>6</sup> [ICU](../internationalization-and-localization/icu.md) is ready-made code for other programming languages. It finds words with a dictionary in Thai and, among the [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) languages, in Chinese and Japanese.<sup>7</sup> See [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter).
* **Match the unit to the task:** count and truncate by grapheme cluster for "characters," segment by word for word counts and search, by sentence for snippets. Each is a different boundary.
* **Test each language:** software does not find words equally well in all of them, so test with real text, and ask somebody who reads the language whether the words are right.

***

## References

**Parent:** [Internationalization (i18n)](../internationalization-and-localization/internationalization.md)

### Related terms and mentions

<details>

<summary>To find where a word ends: what if there are no spaces? (5)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Chinese and Japanese have no spaces between words, so a word count made for English is wrong there
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. In some, words are written without spaces, and software needs a dictionary to find them. It does not have one for every language, so test with real text in yours
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. One rule for finding words does not work in all of them, so test a search and a line break in each one
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. It has no spaces between words, so code that looks for spaces can take a whole phrase for one word
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. It decides what shows the end of a word or a sentence, and that is not always a space or a period

</details>

<details>

<summary>To count or cut text: which unit fits the task? (4)</summary>

* [Character](character.md): the basic unit of text that software stores. Several can make up what a reader counts as one, so do not use them as the unit for a limit
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there which unit each component counts, such as words for a reading time and grapheme clusters for a limit
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use this unit to limit or cut text, and use words for a search
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. To cut after a whole word, software has to find the end of that word first

</details>

<details>

<summary>To build it: who has solved this already? (2)</summary>

* [ICU](../internationalization-and-localization/icu.md): ready-made code for many languages. It finds words in Thai, Chinese and Japanese with a dictionary, so your developers do not have to write that
* [Unicode](unicode.md): the standard that gives every character a number. It also has default rules for dividing text, and says that they are not enough for a script without spaces

</details>

<details>

<summary>Backlinks: 14 pages that link to Segmentation</summary>

**Text encoding & character terms (2):** [Grapheme cluster](grapheme-cluster.md) · [Unicode Standard](unicode-standard.md)

**Writing systems & script terms (7):** [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tsheg](../../language-terms/writing-systems-and-scripts/tsheg.md)

**Internationalization & localization terms (3):** [ICU](../internationalization-and-localization/icu.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (1):** [Reordering](../text-shaping-and-layout/reordering.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
* Foundations: [UAX #29: Unicode Text Segmentation](https://unicode.org/reports/tr29/)

## Cited sources

1. "person; people; human being", with the example คนไทย, "Thai people" - Wiktionary: คน [https://en.wiktionary.org/wiki/คน](https://en.wiktionary.org/wiki/%E0%B8%84%E0%B8%99)
2. "Thai words are not separated by spaces. Instead, text is laid out with spaces introduced at text segments where Western typography would typically make use of commas or periods" ... "Lao words are not separated by spaces. Use of spaces and Latin-based punctuation is very similar to that of Thai" - The Unicode Standard, Version 18.0, Core Specification, Chapter 16 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
3. "This annex describes guidelines for determining default segmentation boundaries between certain significant text elements: grapheme clusters ("user-perceived characters"), words, and sentences" - Unicode Standard Annex #29: Unicode Text Segmentation [https://unicode.org/reports/tr29/](https://unicode.org/reports/tr29/)
4. "reliable detection of word boundaries in languages such as Thai, Lao, Chinese, or Japanese requires the use of dictionary lookup or other mechanisms, analogous to English hyphenation" - Unicode Standard Annex #29: Unicode Text Segmentation, section 2 Conformance [https://unicode.org/reports/tr29/#Conformance](https://unicode.org/reports/tr29/#Conformance)
5. "Boundary determination is implementation-dependent, but general default algorithms are specified in Unicode Standard Annex #29" - ECMAScript Internationalization API Specification (ECMA-402), Abstract Operations for Segmenter Objects [https://tc39.es/ecma402/](https://tc39.es/ecma402/)
6. "if the locale of the text does not use whitespaces between words (which is the case for Japanese, Chinese, Thai, Lao, Khmer, Myanmar, etc.)", followed by a Japanese example - Intl.Segmenter, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
7. "ICU provides dictionary support for word boundaries in Chinese, Japanese, Thai, Lao, Khmer and Burmese" - ICU User Guide: Boundary Analysis [https://unicode-org.github.io/icu/userguide/boundaryanalysis/](https://unicode-org.github.io/icu/userguide/boundaryanalysis/)
