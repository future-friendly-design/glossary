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
updated: 2027-01-02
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

For example, the Thai text คนไทย ("Thai people") is two words, คน ("people") and ไทย ("Thai"), with no space between them.<sup>1</sup> A person who reads Thai sees two words. Software that looks for spaces sees one.

Each unit has its own use:

| Unit | What software uses it for |
| --- | --- |
| [Grapheme cluster](grapheme-cluster.md), roughly what a reader counts as one [character](character.md) | To count or cut a text |
| Word | To search a text, or count its words |
| Sentence | To show the first sentence of a longer text |

Words are the hard part. [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), Lao, Chinese and Japanese are written with no spaces between words. Thai and Lao do have spaces, but between phrases.<sup>2</sup>

[Unicode](unicode.md), the standard that aims to give every character a number, also publishes general rules for finding all three units.<sup>3</sup> For words, those rules are not enough in [languages](../../language-terms/linguistics/language.md) such as these four. There, software also needs a dictionary or another method.<sup>4</sup> So two programs can divide the same text in two ways. In our test, Chrome 159 found three words in รองเท้าผู้หญิง ("women's shoes"), and Firefox 162 found four, because it cut รองเท้า ("shoes") in two (December 2026).<sup>5</sup>

Segmentation is the work, and a grapheme cluster is one of the units that it finds. Segmentation does not change the text.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), segmentation is part of the code behind your components, and is related to the [components](../../design-terms/component.md) that search text, such as a search field, and to the languages you support. It matters because, in a language written without spaces between words, a search cannot see where a word ends. It can then find one word inside another. So your team has to decide how a search finds a word in each language: anywhere inside a longer text, or only as a whole word. Then people find what they typed, and fewer things that they did not mean.

Say your product lists museums in Japan, and somebody types 京都 (Kyoto) into the search. The simplest search looks for these two characters anywhere in a title. That needs no spaces, and it finds the museums in Kyoto. It also finds the wrong city:<sup>6</sup>

| Title | Found anywhere in the text? | Found as a whole word? |
| --- | --- | --- |
| 歴史ある京都の美術館 ("art museums in historic Kyoto") | Yes | Yes |
| 東京都の美術館 ("art museums in Tokyo") | Yes, by mistake | No |

東京都 is the full name of Tokyo, and its last two characters are the same as the name of Kyoto. A tool that divides text into words, called a segmenter, finds 東京 and 都 there, so 京都 is not one of the words.

But whole words have a cost too. Somebody who types 美術 ("art") no longer finds 美術館 ("art museum"), because that is one word. A search anywhere in the text finds more things that nobody asked for, and a search for whole words misses more.<sup>7</sup> So a team can use both: the titles with the whole word come first, and the other titles come below them.

The team takes these steps:

1. **Write the order in the specification of the search.** The designer does this. Also say that a space, the wide Japanese one too, divides the typed text, so that each part is searched by itself. A title comes first only when every part is a whole word in it.
2. **Build it where the search runs.** That is often the server, the computer that the search field sends the typed text to. The developer adds a segmenter there, and [normalization](normalization.md), because the same word can be stored in two ways. The test below does not show whether normalization works. The page on [full-width characters](full-width.md) has one that does, with カナ and ｶﾅ.
3. **Put four titles in a test list, in this order:** the Tokyo title, the Kyoto title, the Tokyo title again, and รองเท้าผู้หญิง ("women's shoes"). The table below says what to copy into the search. Nobody has to read or type Japanese or Thai for this.
4. **Ask somebody who reads each language** to type ten words from your product, and to say what is missing and what should not be there.

This test catches most searches that do not put whole words first. Only a reader can say whether it finds the right things:<sup>6</sup>

| Search for this | What has to come up, and nothing else |
| --- | --- |
| 京都 | The Kyoto title first, then both Tokyo titles |
| 美術 | All three museum titles |
| 京都　美術館, with a wide space | The Kyoto title first, then both Tokyo titles |
| รองเท้า ("shoes") | The Thai title |

### Common mistake

Splitting text at the spaces to count words or to prepare it for a search. The Japanese sentence 赤い靴を買いました ("I bought red shoes") then comes out as one long word. In our test, a segmenter found six words in it.<sup>5</sup> No error appears, so a team that only reads English does not notice.

### In practice

* **Ask a developer for a segmenter.** On the web, `Intl.Segmenter` does this, with the setting `granularity: "word"` for words. It works in Thai, Lao, Chinese and Japanese too.<sup>8</sup> [ICU](../internationalization-and-localization/icu.md), ready-made code for other programming languages, has dictionaries for the same four, and for Khmer and Burmese.<sup>9</sup>
* **In Thai, let the browser choose where a line ends,** without the CSS settings `word-break: break-all` and `line-break: anywhere`, which cut words in two in our test.<sup>10</sup> Then somebody who reads Thai checks that every line of a narrow paragraph ends with a whole word.
* **Do not search by whole words alone.** The same tool can keep a word whole when a person types it alone, and cut it in two inside a title, as Firefox did with รองเท้า.<sup>5</sup> Then only the search anywhere in the text finds that title.
* **Do not drop the parts that a tool does not call a word.** `Intl.Segmenter` marks which parts of a text are words, with `isWordLike`. In our test, Firefox did not mark รองเท้า, 京都 or くつ when each stood alone. A search that drops them finds nothing.<sup>5</sup> So ask a developer to drop only spaces and punctuation.
* **In Japanese, ask for the other spellings too.** くつ, クツ and 靴 can all mean "shoes". A person who types one may expect to find the others.<sup>11</sup> A segmenter does not do this. Ask the developer whether the search software does, and if not, somebody who reads Japanese lists the other spellings of your most important words. To test it, add a title with 靴 to the test list, and search for each spelling: all three have to find it.
* **For a reading time in Chinese or Japanese, ask for a count of characters.** Some tools count each character there as one word.<sup>12</sup> Then ask somebody to read one article, and compare the time.
* **Do not take the first sentence of a Thai text as its preview.** Thai usually has a space where English has a comma or a period,<sup>2</sup> so software can take several sentences for one. Ask the developer to cut the text at the end of a word, which a segmenter finds ([truncation](../internationalization-and-localization/truncation.md)). Somebody who reads Thai then looks at a few previews, and says whether the last word is whole.
* **If the reader misses a word,** a developer can add it to the dictionary of the search software, where it allows that,<sup>13</sup> or try another segmenter. Then do the whole test again, because the change can divide other titles in a new way.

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

<summary>To search, count or cut text: which unit fits the task? (7)</summary>

* [Character](character.md): the basic unit of text that software stores. Several can make up what a reader counts as one, so do not use them as the unit for a limit
* [Component](../../design-terms/component.md): a reusable piece of an interface. The specification of a search field has to say whether it finds whole words only, because in Japanese the two ways give different results
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there which unit each component uses, such as grapheme clusters for a limit
* [Full-width](full-width.md): a wide form of a letter or a digit, common in Japanese text. A segmenter does not make Ａ and "A" the same, so a search also has to normalize the text
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use this unit to limit or cut text. A search needs words, and the typed text anywhere as well
* [Normalization](normalization.md): rewriting text into one consistent form. It makes two ways of storing a word match, and segmentation finds the word, so a search can need both
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. To cut after a whole word, software has to find the end of that word first

</details>

<details>

<summary>To build it: who has solved this already? (2)</summary>

* [ICU](../internationalization-and-localization/icu.md): ready-made code for many languages. It finds words in Thai, Chinese and Japanese with a dictionary, so your developers do not have to write that
* [Unicode](unicode.md): the standard that gives every character a number. It also has default rules for dividing text, and says that they are not enough for words in a language without spaces

</details>

<details>

<summary>Backlinks: 18 pages that link to Segmentation</summary>

**Text encoding & character terms (4):** [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Unicode Standard](unicode-standard.md)

**Writing systems & script terms (7):** [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tsheg](../../language-terms/writing-systems-and-scripts/tsheg.md)

**Internationalization & localization terms (3):** [ICU](../internationalization-and-localization/icu.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (2):** [Reordering](../text-shaping-and-layout/reordering.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (2):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
* Foundations: [UAX #29: Unicode Text Segmentation](https://unicode.org/reports/tr29/)

## Cited sources

1. "person; people; human being", with the example คนไทย, "Thai people" - Wiktionary: คน [https://en.wiktionary.org/wiki/คน](https://en.wiktionary.org/wiki/%E0%B8%84%E0%B8%99)
2. "Thai words are not separated by spaces. Instead, text is laid out with spaces introduced at text segments where Western typography would typically make use of commas or periods" ... "Lao words are not separated by spaces. Use of spaces and Latin-based punctuation is very similar to that of Thai" - The Unicode Standard, Version 18.0, Core Specification, Chapter 16 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
3. "This annex describes guidelines for determining default segmentation boundaries between certain significant text elements: grapheme clusters ("user-perceived characters"), words, and sentences" - Unicode Standard Annex #29: Unicode Text Segmentation [https://unicode.org/reports/tr29/](https://unicode.org/reports/tr29/)
4. "reliable detection of word boundaries in languages such as Thai, Lao, Chinese, or Japanese requires the use of dictionary lookup or other mechanisms, analogous to English hyphenation" - Unicode Standard Annex #29: Unicode Text Segmentation, section 2 Conformance [https://unicode.org/reports/tr29/#Conformance](https://unicode.org/reports/tr29/#Conformance)
5. Our own test, December 2026, in Chrome 159 and Firefox 162, with `Intl.Segmenter` and `granularity: "word"`. รองเท้าผู้หญิง: Chrome gives รองเท้า, ผู้ and หญิง, and Firefox gives รอง, เท้า, ผู้ and หญิง. 赤い靴を買いました: six parts in both browsers, with one difference in where the last word is cut. With one word alone, Firefox gives `isWordLike: false` for รองเท้า, 京都 and くつ, and `true` for 靴. Chrome gives `true` for all four
6. Our own test, December 2026, in Chrome 159 and Firefox 162, with `includes()` for the first way, and with `Intl.Segmenter` for the second. Both browsers divide the titles into 歴史, ある, 京都, の, 美術館 and 東京, 都, の, 美術館. The table of tests: our own code, which turns the text into NFKC, divides it at the spaces, and shows titles with the whole word first. It gave these results in both browsers. Without the division at the space, 京都　美術館 finds no title. Without a segmenter, the Kyoto title did not come first in any of the six orders that we tried: oldest or newest first, A to Z by code point or by Japanese rules, shortest first, and earliest match first
7. "Fewer search omissions when using n-gram analysis" and "Less search noise when using morphological analysis". N-gram analysis compares short pieces of a text, and morphological analysis divides it into words with a dictionary - How to implement Japanese full-text search in Elasticsearch, Elastic [https://www.elastic.co/blog/how-to-implement-japanese-full-text-search-in-elasticsearch](https://www.elastic.co/blog/how-to-implement-japanese-full-text-search-in-elasticsearch)
8. "if the locale of the text does not use whitespaces between words (which is the case for Japanese, Chinese, Thai, Lao, Khmer, Myanmar, etc.)", followed by a Japanese example - Intl.Segmenter, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter). The same general rules are its starting point: "Boundary determination is implementation-dependent, but general default algorithms are specified in Unicode Standard Annex #29" - ECMAScript Internationalization API Specification (ECMA-402), Abstract Operations for Segmenter Objects [https://tc39.es/ecma402/](https://tc39.es/ecma402/)
9. "ICU provides dictionary support for word boundaries in Chinese, Japanese, Thai, Lao, Khmer and Burmese" - ICU User Guide: Boundary Analysis [https://unicode-org.github.io/icu/userguide/boundaryanalysis/](https://unicode-org.github.io/icu/userguide/boundaryanalysis/)
10. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: a Thai sentence of 131 characters in Thonburi at 16px, in 16 widths from 120 to 420 pixels, compared with the words of `Intl.Segmenter` in the same browser. By itself, no line ended inside a word. With `word-break: break-all` or `line-break: anywhere`, 44 of 58 lines did. Without spaces between words, "a lexical resource is needed to correctly identify soft wrap opportunities" - CSS Text Module Level 3, W3C [https://www.w3.org/TR/css-text-3/](https://www.w3.org/TR/css-text-3/)
11. "the user might expect that typing in a search term in hiragana would find the exact same word spelled out in katakana", with the note "this word is usually represented by kanji", about the word for "Japanese" - String Searching, W3C Group Note Draft, 20 November 2026 [https://www.w3.org/TR/string-search/](https://www.w3.org/TR/string-search/)
12. The code of reading-time, a free tool, has a list of characters, Chinese characters and hiragana among them, "where each character should be standalone words" [https://github.com/ngryman/reading-time/blob/master/src/reading-time.ts](https://github.com/ngryman/reading-time/blob/master/src/reading-time.ts)
13. The setting `user_dictionary_rules` of the Japanese segmenter in Elasticsearch, a search tool for servers - kuromoji_tokenizer, Elastic [https://www.elastic.co/docs/reference/elasticsearch/plugins/analysis-kuromoji-tokenizer](https://www.elastic.co/docs/reference/elasticsearch/plugins/analysis-kuromoji-tokenizer)
