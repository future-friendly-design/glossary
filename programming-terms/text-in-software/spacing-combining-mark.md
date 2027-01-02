---
term: Spacing combining mark
slug: spacing-combining-mark
aliases:
  - spacing mark
keywords:
  - spacing mark
level: advanced
depth: core
summary: A spacing combining mark is a character that attaches to a character before it and takes up its own width on the line, rather than sitting only above or below that character.
related:
  - combining-mark
  - mark
  - character
  - enclosing-mark
  - matra
  - grapheme-cluster
  - brahmic-scripts
  - devanagari
  - unicode
child_of: combining-mark
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Spacing Mark (Unicode Glossary)
    url: https://www.unicode.org/glossary/#spacing_mark
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Spacing combining mark

## Definition

A spacing combining mark is a [character](character.md) that attaches to a character before it and takes up its own width on the line, rather than sitting only above or below that character.

For example, in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the [script](../../language-terms/writing-systems-and-scripts/script.md) that Hindi is written in, the consonant क (ka) with the vowel [mark](../../language-terms/writing-systems-and-scripts/mark.md) for "aa" becomes का (kaa). This mark stands to the right of the consonant, and the text gets wider. The vowel mark for "i" stands to the left, as in कि (ki), although it is stored after the consonant.<sup>1</sup>

A spacing combining mark is one of the three kinds of [combining mark](combining-mark.md), a character that attaches to one before it. [Unicode](unicode.md), the standard that aims to give every character a number, gives this kind the short name `Mc`.<sup>2</sup> These are common in [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md), where many vowel marks ([matra](../../language-terms/writing-systems-and-scripts/matra.md)s) sit beside the consonant and occupy real horizontal space.

The other two kinds go somewhere else. A nonspacing mark, such as most [accents](../../language-terms/writing-systems-and-scripts/diacritic.md), usually sits above, below or through the character. An [enclosing mark](enclosing-mark.md) goes around it. Only the spacing kind has a width of its own.

A consonant and its spacing combining mark usually count as one [grapheme cluster](grapheme-cluster.md), roughly what a reader counts as one character.<sup>3</sup> So क counts as one and का counts as one, and का is wider.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a spacing combining mark is part of content, such as the text in your labels, and is related to the [components](../../design-terms/component.md) that hold that text, such as a table or a tag, and to the scripts that your product supports. It matters because two words can have the same number of units for a reader, and need different amounts of room. So your team has to decide how a component gets its width: from the text itself, measured in its [font](../fonts/font.md), and not from a count. Then the end of a name is not [cut off](../internationalization-and-localization/truncation.md).

Say your product shows a table of names. A developer gives the column room for a number of grapheme clusters, and tests it with the Hindi name नमन (Naman), which fits. Then दीपिका (Deepika) signs up. A reader counts three units in each name, but each unit of दीपिका has a vowel mark that takes up room. In our test with six Devanagari fonts, दीपिका was 46 to 70 percent wider than नमन. A single का was 34 to 48 percent wider than क.<sup>4</sup> So the end of the longer name is cut off.

The designer changes the specification of the table: "The column is as wide as the longest name, and each name stays whole, on one line. When the table is wider than the screen, it scrolls sideways in a box of its own." On a web page, a developer then takes away the fixed width, writes `white-space: nowrap` for the names, and puts the table in a box with `overflow-x: auto`. The browser measures the names by itself.<sup>5</sup> Some code has to know the width before the text is shown, for example in a chart. There the developer can ask the browser with `measureText()`, which gives back the width of a text in a font.<sup>6</sup> The font has to be loaded first.

Test the table with names that have these marks, such as दीपिका, and with a first and last name, such as दीपिका शर्मा (Deepika Sharma). Put a long sentence in the cell beside each name, and look at the page at a width of 320 pixels, as on a small phone. A developer can set this width in the browser's developer tools. Each name has to be whole and on one line, and you have to be able to reach the last column while the rest of the page stays in its place. With only short cells beside the names, a mistake can stay hidden. A name such as नमन has no such marks, so it does not show the problem. For more names, and for longer words, ask somebody who reads the [language](../../language-terms/linguistics/language.md).

***

## References

**Parent:** [Combining mark](combining-mark.md)

**Also called:**

* Spacing mark: the name in the [Unicode glossary](https://www.unicode.org/glossary/#spacing_mark)

### Related terms and mentions

<details>

<summary>To make room for it: how much wider does the text get? (7)</summary>

* [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md): a family of scripts used across South and Southeast Asia. These marks are common in them, so test the width of a label with real words in each one you support
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. का takes more room than क, although both are one unit for a reader
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. An accent usually adds no width and this kind of mark does, so a test with é does not show the difference
* [Language](../../language-terms/linguistics/language.md): what a community speaks, signs or writes. Test the width with names and words from each language that you support, and ask somebody who reads it for long ones
* [Matra](../../language-terms/writing-systems-and-scripts/matra.md): the mark for a vowel in a Brahmic script. Many sit beside the consonant and need room there, and others sit above or below it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Many scripts of South and Southeast Asia have these marks, and the Latin script does not, so a test in English does not show the problem
* [Unicode](unicode.md): the standard that gives every character a number. It puts these marks in a class of their own, `Mc`, so ask a developer to measure text that has them, or a label can be too narrow

</details>

<details>

<summary>To write a specification: where does the width come from? (4)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. If it gets its width from a count, a name with these marks can be cut off
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there that a component measures its text, so that nobody has to decide it again for each language
* [Enclosing mark](enclosing-mark.md): goes around a character, and not beside it. Its shape can be bigger than the character, and a measured width can leave that out, so look at the text on the screen too
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The same word has another width in another font, so measure it in the font that the product loads

</details>

<details>

<summary>To count, cut or select text: what belongs together? (4)</summary>

* [Character](character.md): the basic unit of text that software stores. The mark is one of its own, so का counts as two in the code
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. It usually holds the consonant and its mark, so a cursor has to pass both in one step
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. When a cut leaves out a vowel mark, the reader sees another syllable
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. These marks make a name wider, so decide first whether that name may be cut at all

</details>

<details>

<summary>Backlinks: 5 pages that link to Spacing combining mark</summary>

**Text encoding & character terms (4):** [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Grapheme cluster](grapheme-cluster.md) · [UTF-16](utf-16.md)

**Writing systems & script terms (1):** [Mark](../../language-terms/writing-systems-and-scripts/mark.md)

</details>

### Further learning

* Foundations: [Spacing Mark (Unicode Glossary)](https://www.unicode.org/glossary/#spacing_mark)

## Cited sources

1. "Some Indic vowel signs are rendered to the left of a consonant letter or consonant cluster, even though their logical order in the Unicode encoding follows the consonant letter" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
2. Unicode's Mark category (M) is "Mn | Mc | Me": Mn is "a nonspacing combining mark (zero advance width)", Mc "a spacing combining mark (positive advance width)" and Me "an enclosing combining mark" - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
3. The rule "Do not break before SpacingMarks" applies to extended grapheme clusters, the default kind, and the definition of SpacingMark names some spacing marks that "are specifically excluded", such as U+102B MYANMAR VOWEL SIGN TALL AA - Unicode Standard Annex #29: Grapheme Cluster Boundary Rules [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundary\_Rules](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundary_Rules)
4. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with the fonts Noto Sans Devanagari, Kohinoor Devanagari, Devanagari MT, Devanagari Sangam MN, ITF Devanagari and Shree Devanagari 714. The letters of the two names differ too, so only part of the difference between the names comes from the marks
5. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: a table with seven names in five scripts, a long sentence and an email address, in a box of 700 and one of 320 pixels. With `white-space: nowrap`, each name stayed on one line, and in the narrow box the table scrolled. Without it, "Katherine Richardson" took two lines. With `overflow-wrap: anywhere`, दीपिका took three lines in the narrow box, and "Katherine" two lines in the wide one
6. "returns a TextMetrics object that contains information about the measured text (such as its width, for example)" - CanvasRenderingContext2D: measureText() method, MDN [https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/measureText](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/measureText)
