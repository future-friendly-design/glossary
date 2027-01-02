---
term: Grapheme
slug: grapheme
aliases: []
level: intermediate
depth: core
summary: >-
  A grapheme is the smallest unit of writing that a particular writing system
  treats as different from any other.
related:
  - grapheme-cluster
  - glyph
  - character
  - code-point
  - phoneme
  - writing-system
child_of: writing-system
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Grapheme (Unicode Glossary)
    url: https://www.unicode.org/glossary/#grapheme
    type: authority
contrasts_with:
  - phoneme
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Grapheme

## Definition

A grapheme is the smallest unit of writing that a particular [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) treats as different from any other.<sup>1</sup>

For example, "b" and "d" are two graphemes in English writing, because "big" and "dig" are different words. An upright "a" and a slanted "a" are the same grapheme, because no word changes with the slant.<sup>2</sup>

A grapheme belongs to writing, and not to software. The people who write a [language](../../language-terms/linguistics/language.md) decide over time which differences between shapes count. In speech, the matching unit is the [phoneme](../../language-terms/linguistics/phoneme.md), the smallest unit of sound that can change one word into another.

Sometimes a language treats two letters as one unit. In the Slovak [alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md), "ch" has a place of its own, after "h".<sup>3</sup> Software does not know this by itself. Here is how each term sees the Slovak "ch":

| Term | What it is | The Slovak "ch" |
| --- | --- | --- |
| Grapheme | A unit of writing. The people who write the language decide what counts as one | Can count as one |
| [Grapheme cluster](grapheme-cluster.md) | Roughly what a reader counts as one character. Software finds it with general rules | Two: "c" and "h"<sup>4</sup> |
| [Character](character.md) | The unit of text that software stores. Each one has a number, its [code point](code-point.md) | Two, with two numbers |
| [Glyph](../fonts/glyph.md) | A shape in a [font](../fonts/font.md) | Usually two shapes |

The work of dividing a text into units, such as grapheme clusters or words, is called [segmentation](segmentation.md).

The first two are easy to mix up, because software people often say "grapheme" when they mean a grapheme cluster. In JavaScript, the setting that finds grapheme clusters is called `"grapheme"`.<sup>5</sup> The glossary of [Unicode](unicode.md), the standard that aims to give every character a number, has both meanings.<sup>6</sup> So when you mean the unit that software counts, write "grapheme cluster" in your specification. When a developer says "grapheme", ask which of the two they mean.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a grapheme is part of content, the words that people read and type in your product, and is related to the writing system of each language and to the [components](../../design-terms/component.md) that sort names, such as a list of contacts. It matters because software can divide a name in another way than the people who read it. So your team has to decide who can say, in each language, what counts as one unit of writing. That has to be somebody who reads the language, because the general rules of the software do not know. Then people find a name where they look for it.

Say your product has a list of contacts, with a heading for each letter, and it adds Slovak. A developer sorts the names by Slovak rules, so Chovanec comes after Horváth. But the component still takes each heading from the first character of the name. So the headings are now C, H, C and I:<sup>7</sup>

| Name | Heading from the first character | Heading in Slovak |
| --- | --- | --- |
| Cibula | C | C |
| Horváth | H | H |
| Chovanec | C, for the second time | CH |
| Ivanov | I | I |

Two headings have the same letter. So the team takes these steps:

1. **Take the headings from the language whose order the list follows.**<sup>8</sup> That is the one that the person has chosen in your product, and without a choice, the one of their phone or browser ([collation](../internationalization-and-localization/collation.md)).<sup>9</sup> [CLDR](../internationalization-and-localization/cldr.md), a public collection of data about languages, has the headings for many languages. The Slovak ones have CH between H and I. If the order mixes the names under two headings, keep only the heading that comes first. For Slovak, leave out Ď, Ľ and Ť, which CLDR also has: its Slovak order mixes them with D, L and T.<sup>3</sup> A developer can use [ICU](../internationalization-and-localization/icu.md), ready-made code that can build a list with these headings.<sup>10</sup> The same language has to decide the order of the names, and the order decides the heading: Čapek stands under Č in Slovak, and under C in English.
2. **Show the headings to somebody who reads Slovak,** and ask which graphemes need a heading of their own. That can be the person who translates your product. If this person does not agree with CLDR, or CLDR does not have the language, the person writes down the headings and their order. A developer then sorts the names in that order too.
3. **Write the answer in the specification of the list.** The designer also decides where to put a name that fits no heading, such as Андрей in a Slovak list.
4. **Test it with these names, entered in this order:** Dvorák, Ivanov, Čapek, Chovanec, Ľubomír, Ďuriš, Cibula, Horváth, Lukáč, Dudáš, Андрей. The result is in the table below. Андрей stands where step 3 says.
5. **Ask the person who reads Slovak** to look for ten names in the finished list.

| Language whose order the list follows | The headings, each with its names, in this order<sup>7</sup> |
| --- | --- |
| Slovak | C: Cibula. Č: Čapek. D: Dudáš, Ďuriš, Dvorák. H: Horváth. CH: Chovanec. I: Ivanov. L: Ľubomír, Lukáč |
| English | C: Čapek, Chovanec, Cibula. D: Dudáš, Ďuriš, Dvorák. H: Horváth. I: Ivanov. L: Ľubomír, Lukáč |

If the person in step 2 asked for a heading Ď or Ľ, the Slovak list has Ďuriš or Ľubomír under it, after the names under D or L. This test shows whether the headings and the order agree. Only the reader can say whether they are right.

Do the same for each language you add. A list in Japanese also needs the pronunciation of each name, as the page on collation explains for Chinese characters.

For a limit on the length of a name, or a place to cut it ([truncation](../internationalization-and-localization/truncation.md)), use grapheme clusters.

***

## References

**Parent:** [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md)

### Related terms and mentions

<details>

<summary>To sort or list names: who says what counts as one unit? (7)</summary>

* [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md): a type of script with letters for consonants and vowels. Two languages can share its letters and count the units in another way, as Slovak does with "ch", so ask for each language
* [CLDR](../internationalization-and-localization/cldr.md): a public collection of data about languages. For many of them it lists the headings of a sorted list, so a developer does not have to take the first character of each name
* [Collation](../internationalization-and-localization/collation.md): the rules for putting text in order. With Slovak rules, "ch" comes after "h", so the headings of the list have to follow the same rules
* [Component](../../design-terms/component.md): a reusable piece of an interface. A list that takes its headings from the first character can show the same letter twice, so write in its specification where the headings come from
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there who was asked about each language, so that the next team does not have to guess
* [ICU](../internationalization-and-localization/icu.md): ready-made code for many languages. It can build a sorted list with the headings of a language, so ask a developer about it before somebody types the headings by hand
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Ask people who read it what counts as one unit, because two languages can give two answers for the same letters

</details>

<details>

<summary>To count or cut text: what does the software use? (4)</summary>

* [Character](character.md): the basic unit of text that software stores. One grapheme can be stored as several, so a form that counts characters can refuse a name that is short for its owner
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character, found by software. It is the closest that software comes to a grapheme, so use it for limits
* [Segmentation](segmentation.md): dividing text into units. Its general rules do not know that "ch" can be one unit in Slovak, so a language can need rules of its own
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. A cut that counts characters can stop in the middle of a grapheme, and then a name looks misspelled

</details>

<details>

<summary>To choose the right word: is it writing, sound, shape or number? (5)</summary>

* [Code point](code-point.md): the number Unicode gives a character. One grapheme can have one number or several, so do not use the two words for the same thing
* [Font](../fonts/font.md): a file with the shapes of text. A new font changes the shapes, and the graphemes stay the same, so a reader still reads the same word
* [Glyph](../fonts/glyph.md): the shape a font holds. An upright "a" and a slanted "a" are two glyphs and one grapheme in English
* [Phoneme](../../language-terms/linguistics/phoneme.md): the smallest unit of sound that can change one word into another. Sounds and graphemes do not always match: "read" is spelled in one way and said in two
* [Unicode](unicode.md): the standard that gives every character a number. Its glossary gives "grapheme" two meanings, so a developer who has read it can mean the other one

</details>

<details>

<summary>Backlinks: 7 pages that link to Grapheme</summary>

**Text encoding & character terms (1):** [Grapheme cluster](grapheme-cluster.md)

**Writing systems & script terms (2):** [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md)

**Language & linguistic terms (1):** [Phoneme](../../language-terms/linguistics/phoneme.md)

**Internationalization & localization terms (3):** [CLDR](../internationalization-and-localization/cldr.md) · [Collation](../internationalization-and-localization/collation.md) · [ICU](../internationalization-and-localization/icu.md)

</details>

### Further learning

* Foundations: [Grapheme (Unicode Glossary)](https://www.unicode.org/glossary/#grapheme)

## Cited sources

1. "A minimally distinctive unit of writing in the context of a particular writing system" - Unicode Glossary: Grapheme, sense 1 [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
2. "‹b› and ‹d› are distinct graphemes in English writing systems because there exist distinct words like big and dig. Conversely, a lowercase italiform letter a and a lowercase Roman letter a are not distinct graphemes because no word is distinguished on the basis of these two different forms" - Unicode Glossary: Grapheme [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
3. The list of headings for Slovak has "G H {CH} I J" - Unicode CLDR, release 49.1, language data for Slovak, the characters of the type "index" [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/sk.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/sk.xml). The sorting rules for Slovak have `&H<ch<<<cH<<<Ch<<<CH`, which puts "ch" after "h" [https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/sk.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/sk.xml). They have no rule for ď, ľ or ť, so names with these are mixed with D, L and T. The file names a printed Slovak and English dictionary as its source
4. "For example, “ch” may be considered a grapheme cluster in Slovak, for processes such as collation", about rules made for one language, and not the default ones - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/). In our own test, December 2026, `Intl.Segmenter` found two in Chrome 159 and Firefox 162, also when the language was set to Slovak
5. ""grapheme" (default) Split the input into segments at grapheme cluster (user-perceived character) boundaries, as determined by the locale" - Intl.Segmenter() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Segmenter/Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/Segmenter)
6. "What a user thinks of as a character" - Unicode Glossary: Grapheme, sense 2 [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
7. Our own test, December 2026, in Chrome 159 and Firefox 162: the four names sorted with `new Intl.Collator("sk").compare` come out as Cibula, Horváth, Chovanec, Ivanov. With `"en"`, Chovanec comes first. Андрей comes after Ivanov in Slovak and in English. The names of step 4 come out as in the table, with the headings of CLDR without Ď, Ľ and Ť
8. "The index characters need to be used in conjunction with a collation for the locale, which will determine the order of the characters" - Unicode Technical Standard #35, version 49, Part 5: Collation, Index Characters [https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html)
9. "the sort order SHOULD be tailored according to the most appropriate locale for the specific user in that application; thus the presentation order may differ from user to user" - Internationalization Best Practices for Spec Developers, W3C, section 6.8.2, best practice for people who write specifications [https://www.w3.org/TR/international-specs/](https://www.w3.org/TR/international-specs/)
10. The class AlphabeticIndex, with "buckets" that each have a label - ICU, API documentation [https://unicode-org.github.io/icu-docs/apidoc/released/icu4c/classicu\_1\_1AlphabeticIndex.html](https://unicode-org.github.io/icu-docs/apidoc/released/icu4c/classicu_1_1AlphabeticIndex.html)
