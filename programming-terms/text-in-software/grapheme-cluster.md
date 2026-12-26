---
term: Grapheme cluster
slug: grapheme-cluster
aliases:
  - user-perceived character
keywords:
  - user-perceived character
level: intermediate
depth: deep
summary: >-
  A grapheme cluster is what a reader thinks of as one character, even if it is
  made of several code points.
related:
  - character
  - code-point
  - combining-mark
  - normalization
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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
  - characters-encoding
---

# Grapheme cluster

## Definition

A grapheme cluster is what a reader thinks of as one [character](character.md), even if it is made of several [code points](code-point.md).

For example, `e` followed by a combining acute [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) displays as `é`. A reader counts one thing. Underneath there are two characters, each with its own number in [Unicode](unicode.md)'s list, so that is one grapheme cluster made of two code points.

### Why it matters in design systems

Ask a person how many characters are in `é` and the answer is one. Ask the software and the answer may be two, because the accent can be stored as a character of its own. Neither answer is a mistake; the two are counting different things. A grapheme cluster is the unit that counts the way the reader does.

Unicode introduced this term to escape the ambiguity of the word "character", which in code can mean a single code point or an even smaller unit. The standard's own reasoning is worth quoting: a basic unit of a [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) is often made up of several code points, so to avoid ambiguity it is useful to speak of a user-perceived character instead.<sup>1</sup> Grapheme clusters are how that idea is made computable, described as a best-effort approximation that can be determined programmatically and unambiguously.<sup>2</sup> Unicode uses the word "cluster" because a [grapheme](grapheme.md) is something different: the unit a writing system itself treats as distinct.<sup>3</sup>

The boundary rules live in [Unicode Standard](unicode-standard.md) Annex #29. There are two versions of them, and the annex asks anyone citing the definition to say which one they mean.<sup>4</sup> This glossary means the **extended** grapheme cluster, which is the default and the one Unicode recommends, because it handles [spacing marks](spacing-combining-mark.md) and therefore gives better results for [scripts](../../language-terms/writing-systems-and-scripts/script.md) such as Devanagari and [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md) where the legacy version splits a written unit apart.<sup>5</sup>

That distinction is the reason this term earns a page in a design glossary rather than an engineering one. Any product with a name field, a character limit, a [truncation](../internationalization-and-localization/truncation.md), or a text cursor is making a decision about what counts as one character, and getting it wrong is not a subtle bug. It looks like a person's name being cut in half, an emoji turning into rubble, or a limit that silently allows twice as much text in one [language](../../language-terms/linguistics/language.md) as another.

Even the extended version does not treat every script the same way. Take the sound kṣa. It is written with two consonants and no vowel between them, a combination called a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md). In Devanagari it normally appears as one shape, क्ष,<sup>6</sup> and the rules count it as one grapheme cluster. In Tamil it is traditionally one shape too, க்ஷ, though today it is also written as two consonants with a dot over the first.<sup>7</sup> The rules count the Tamil form as two grapheme clusters either way. This is because one rule keeps conjuncts together, but only in the scripts Unicode lists for it, and Tamil is not on that list.<sup>8</sup> So a character limit or a truncation can still split the Tamil shape in half.

### Common mistake

Counting "characters" by code points, or worse by [UTF-16](utf-16.md) [code units](code-unit.md), and calling that the length. An accented [symbol](../../language-terms/writing-systems-and-scripts/symbol.md), a Devanagari syllable, and a flag emoji can each be several code points, so naive length checks, truncation, and cursor steps end up splitting a single written unit apart. Unicode's guidance is direct: where you need to show users a character count, it should match the number of grapheme clusters.<sup>9</sup> The length your programming language reports is rarely that number.

### In practice

* **Segment by grapheme cluster, not by code unit:** in JavaScript, `Intl.Segmenter` with `granularity: "grapheme"` iterates user-perceived characters, and it is the default granularity.<sup>10</sup> Most other languages have a UAX #29 [segmentation](segmentation.md) library. See [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter).
* **Truncation and limits:** when you cap a field at "N characters" or append an ellipsis, cut on grapheme cluster boundaries so you never slice an accented symbol or an emoji in half. Test the limit with a script that stacks [marks](../../language-terms/writing-systems-and-scripts/mark.md), not only with English.
* **Agree on the unit across the stack:** decide what "one character" means in your spec, then make the design, the front end, the back end, and the database measure the same way. A limit enforced in three places with three different units is three different limits.

***

### Related terms and mentions

[Character](character.md) · [Character encoding](character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Enclosing mark](enclosing-mark.md) · [Grapheme](grapheme.md) · [Language](../../language-terms/linguistics/language.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Normalization](normalization.md) · [Precomposed character](precomposed-character.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Truncation](../internationalization-and-localization/truncation.md) · [Unicode](unicode.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Text encoding & character terms](./)

### Further reading

* Code & specs: [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
* Foundations: [UAX #29: Unicode Text Segmentation](https://unicode.org/reports/tr29/)

### Sources

1. "A single Unicode code point is often, but not always the same as a basic unit of a writing system for a language ... There are many cases where such a basic unit is made up of multiple Unicode code points. To avoid ambiguity with the term character as defined for encoding purposes, it can be useful to speak of a user-perceived character" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
2. "In implementations, the notion of user-perceived characters corresponds to the concept of grapheme clusters. They are a best-effort approximation that can be determined programmatically and unambiguously" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
3. "The term cluster is used to emphasize that the term grapheme is used differently in linguistics" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
4. "When citing the Unicode definition of grapheme clusters, it must be clear which of the two alternatives are being specified: extended versus legacy" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
5. "The extended grapheme clusters should be used in implementations in preference to legacy grapheme clusters, because they provide better results for Indic scripts such as Tamil or Devanagari in which editing by orthographic syllable is typically preferred" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
6. "would normally produce the full conjunct form क्ष" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
7. "The conjuncts kssa and shrii are traditionally displayed by conjunct ligatures, as illustrated for kssa in Figure 12-15, but nowadays tend to be displayed using an explicit puḷḷi as well" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. "Do not break within certain combinations with Indic_Conjunct_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 49, rule GB9c [https://www.unicode.org/reports/tr29/tr29-49.html](https://www.unicode.org/reports/tr29/tr29-49.html). The list is in the Unicode data, where a script is covered if its vowel-cancelling mark is marked Linker: "094D ; InCB; Linker # Mn DEVANAGARI SIGN VIRAMA" but "0BCD ; InCB; Extend # Mn TAMIL SIGN VIRAMA" - DerivedCoreProperties, Version 18.0.0 [https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt](https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt)
9. "In those relatively rare circumstances where programmers need to supply end users with user-perceived character counts, the counts should correspond to the number of segments delimited by grapheme cluster boundaries" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
10. ""grapheme" (default) Split the input into segments at grapheme cluster (user-perceived character) boundaries, as determined by the locale" - Intl.Segmenter() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Segmenter/Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/Segmenter)
