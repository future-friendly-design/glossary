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
  A grapheme cluster is roughly what a reader thinks of as one character, even
  if it is made of several code points.
related:
  - character
  - code-point
  - combining-mark
  - normalization
child_of: character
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
  - characters-encoding
---

# Grapheme cluster

## Definition

A grapheme cluster is roughly what a reader thinks of as one [character](character.md), even if it is made of several [code points](code-point.md).

For example, `e` followed by a combining acute [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) displays as `é`. A reader counts one thing. Underneath there are two characters, each with its own number in [Unicode](unicode.md)'s list, so that is one grapheme cluster made of two code points.

### Why it matters in design systems

Ask a person how many characters are in `é` and the answer is one. Ask the software and the answer may be two, because the accent can be stored as a character of its own. Neither answer is a mistake; the two are counting different things. A grapheme cluster is the unit in software that comes closest to what the reader counts.

In code, the word "character" can mean a single code point or an even smaller unit. A basic unit of a [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) can be made up of several code points, so Unicode calls what a reader counts a user-perceived character.<sup>1</sup> Grapheme clusters are how software finds those units. Unicode calls them a "best-effort approximation": the rules give a clear answer each time, and it is not always the answer a reader would give.<sup>2</sup> Unicode uses the word "cluster" because a [grapheme](grapheme.md) is something different: the unit a writing system itself treats as distinct.<sup>3</sup>

The boundary rules live in [Unicode Standard](unicode-standard.md) Annex #29. There are two versions of them, and the annex asks anyone citing the definition to say which one they mean.<sup>4</sup> This glossary means the **extended** grapheme cluster, which is the default and the one Unicode recommends, because it handles [spacing marks](spacing-combining-mark.md) and therefore gives better results for [scripts](../../language-terms/writing-systems-and-scripts/script.md) such as Devanagari and [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md) where the legacy version splits a written unit apart.<sup>5</sup>

Any product with a name field, a character limit, a [truncation](../internationalization-and-localization/truncation.md), or a text cursor is making a decision about what counts as one character, and a wrong decision can be seen. It looks like an accent cut off a person's name, an emoji broken into parts, or a limit that allows twice as much text in one script as in another.

Even the extended version does not treat every script the same way. Take the sound kṣa. It is written with two consonants and no vowel between them, a combination called a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md). In Devanagari it normally appears as one shape, क्ष,<sup>6</sup> and the rules count it as one grapheme cluster. In Tamil it is traditionally one shape too, க்ஷ, though today it is also written as two consonants with a dot over the first.<sup>7</sup> The rules count the Tamil form as two grapheme clusters either way. This is because one rule keeps conjuncts together, but only in the scripts Unicode lists for it, and Tamil is not on that list.<sup>8</sup> The rule came with Unicode 15.1, in 2023, so older software can still count the Devanagari shape as two.<sup>9</sup> And a character limit or a truncation can still split the Tamil shape in half.

### Common mistake

Counting "characters" by code points, or worse by [UTF-16](utf-16.md) [code units](code-unit.md), and calling that the length. A [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) with its marks, a Devanagari syllable, and a flag emoji can each be several code points, so a limit, a truncation, or a cursor step that counts those can split a single written unit apart. Unicode's guidance is direct: where you need to show users a character count, it should match the number of grapheme clusters.<sup>10</sup> The length your programming language reports is often a different number.

### In practice

* **Segment by grapheme cluster, not by code unit:** in JavaScript, `Intl.Segmenter` with `granularity: "grapheme"` goes through the text one grapheme cluster at a time, and it is the default granularity.<sup>11</sup> In another programming language, look for a [segmentation](segmentation.md) library that follows Annex #29. See [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter).
* **Truncation and limits:** when you cap a field at "N characters" or append an ellipsis, cut on grapheme cluster boundaries so you never take the accent off a letter or break an emoji into parts. Test the limit with a script that stacks [marks](../../language-terms/writing-systems-and-scripts/mark.md), not only with English.
* **Agree on the unit across the stack:** decide what "one character" means in your spec, then make the design, the front end, and the back end count the same way. A limit enforced in three places with three different units is three different limits. Give the database a separate and larger limit, in bytes, because a grapheme cluster has no greatest size.<sup>12</sup>

***

## References

**Parent:** [Character](character.md)

**Also called:**

* User-perceived character: the name in [Unicode's rules for dividing text](https://unicode.org/reports/tr29/), for the unit that a grapheme cluster comes close to

### Related terms and mentions

<details>

<summary>To set a limit or cut text: which unit does the code use? (7)</summary>

* [Code point](code-point.md): the number Unicode gives a character. A flag emoji has more than one, so a counter that counts numbers goes up by two or more for one flag
* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. The length that code reports is usually a count of these, so ask a developer which unit your limit uses
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. The script it is written in can change how much room a limit gives: counted in UTF-16 code units, Fulani in the Adlam script gets half as many letters as English
* [Normalization](normalization.md): rewriting text into one consistent form. It can change how many characters `é` has, and a reader still counts one, so count clusters in both cases
* [Segmentation](segmentation.md): dividing text into characters, words or sentences. This is the step in which software finds the clusters, so a developer can use a tool that exists
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. Cut only between clusters, so that a name does not lose its accent and an emoji does not fall apart
* [UTF-16](utf-16.md): an encoding that JavaScript uses inside. One emoji can have a length of two or more there, and is still one cluster

</details>

<details>

<summary>To test it with real writing: which text is hard to count? (7)</summary>

* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): consonants that join into one shape. In Devanagari, क्ष is one cluster under the current rules, so a cut between clusters keeps the shape whole
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. It can be stored as a character of its own, and it still belongs to the same cluster as its letter
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. A symbol can carry several, and nearly all of them stay in its cluster, so count the cluster and not each mark
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Plain English text hides a wrong count, so test a limit in each script you support
* [Spacing combining mark](spacing-combining-mark.md): a mark with a width of its own. The version of the rules called "legacy" can split it from its consonant, so ask for "extended" clusters
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. One with a mark, such as `का`, is one cluster and two characters, so a counter that shows two is not counting clusters
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): used to write Tamil and Badaga. The shape க்ஷ is counted as two clusters, so a limit can still cut it in half

</details>

<details>

<summary>To write it in a specification: which word is exact? (4)</summary>

* [Grapheme](grapheme.md): the unit that a writing system treats as different from any other. A cluster is what software can find, so write "grapheme cluster" for a limit in code
* [Unicode](unicode.md): the standard that gives every character a number. It says "cluster" because "grapheme" means something else in linguistics, so write both words in your specification
* [Unicode Standard](unicode-standard.md): the published specification. The rules are in Annex #29, in two versions, so say that you mean the extended one
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. It decides what counts as one unit for its readers, and the clusters only come close to that

</details>

<details>

<summary>Backlinks: 19 pages that link to Grapheme cluster</summary>

**Text encoding & character terms (14):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Grapheme](grapheme.md) · [Normalization](normalization.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md)

**Writing systems & script terms (1):** [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (2):** [Reordering](../text-shaping-and-layout/reordering.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
* Foundations: [UAX #29: Unicode Text Segmentation](https://unicode.org/reports/tr29/)

## Cited sources

1. "There are many cases where such a basic unit is made up of multiple Unicode code points. To avoid ambiguity with the term character as defined for encoding purposes, it can be useful to speak of a user-perceived character" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
2. "They are a best-effort approximation that can be determined programmatically and unambiguously" ... "it may not cover all potential types of user-perceived characters" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
3. "The term cluster is used to emphasize that the term grapheme is used differently in linguistics" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
4. "When citing the Unicode definition of grapheme clusters, it must be clear which of the two alternatives are being specified: extended versus legacy" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
5. "The extended grapheme clusters should be used in implementations in preference to legacy grapheme clusters, because they provide better results for Indic scripts such as Tamil or Devanagari in which editing by orthographic syllable is typically preferred" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
6. "would normally produce the full conjunct form क्ष" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
7. "The conjuncts kssa and shrii are traditionally displayed by conjunct ligatures, as illustrated for kssa in Figure 12-15, but nowadays tend to be displayed using an explicit puḷḷi as well" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. "Do not break within certain combinations with Indic_Conjunct_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 49, rule GB9c [https://www.unicode.org/reports/tr29/tr29-49.html](https://www.unicode.org/reports/tr29/tr29-49.html). The list is in the Unicode data, where a script is covered if its vowel-cancelling mark is marked Linker: "094D ; InCB; Linker # Mn DEVANAGARI SIGN VIRAMA" but "0BCD ; InCB; Extend # Mn TAMIL SIGN VIRAMA" - DerivedCoreProperties, Version 18.0.0 [https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt](https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt)
9. "Reissued for Unicode 15.1.0", dated 2023-08-16, is the first version with rule GB9c: "Do not break within certain combinations with Indic\_Conjunct\_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 43 [https://www.unicode.org/reports/tr29/tr29-43.html](https://www.unicode.org/reports/tr29/tr29-43.html). Revision 41, for Unicode 15.0, does not have it [https://www.unicode.org/reports/tr29/tr29-41.html](https://www.unicode.org/reports/tr29/tr29-41.html)
10. "In those relatively rare circumstances where programmers need to supply end users with user-perceived character counts, the counts should correspond to the number of segments delimited by grapheme cluster boundaries" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
11. ""grapheme" (default) Split the input into segments at grapheme cluster (user-perceived character) boundaries, as determined by the locale" - Intl.Segmenter() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Segmenter/Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/Segmenter)
12. "There is no limit on the size of a grapheme cluster as defined in this section. When limits on data size are desirable, they should be used together with word or character count limits" - Unicode Standard Annex #29, section 3 [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
