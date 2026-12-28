---
term: Combining mark
slug: combining-mark
aliases:
  - combining character
keywords:
  - combining character
level: intermediate
depth: core
summary: >-
  A combining mark is a character that attaches to a character before it, such
  as an accent.
related:
  - mark
  - diacritic
  - character
  - precomposed-character
  - normalization
  - grapheme-cluster
  - spacing-combining-mark
  - enclosing-mark
  - unicode
child_of: mark
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: Combining Character (Unicode Glossary)
    url: https://www.unicode.org/glossary/#combining_character
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Combining mark

## Definition

A combining mark is a [character](character.md) that attaches to a character before it, such as an accent.

For example, the letter `n` followed by a combining tilde displays as `ñ`.

### Why it matters in design systems

Writing all over the world builds one written unit out of a base plus something added to it: the tilde over `ñ`, the accent over `é`, a vowel mark placed beside a consonant. A computer often has two ways to store a unit like that. It can treat the whole thing as a single character. Or it can store two characters, the base and the added piece, and rely on them being read together.

A combining mark is that second, added piece. It is a character that is not meant to stand on its own: it exists to attach to a character before it, called the base, and one base can carry several. What a reader sees as a [diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md), a [mark](../../language-terms/writing-systems-and-scripts/mark.md) added to a symbol, the computer may be holding as a base character followed by a combining mark.

[Unicode](unicode.md) sorts these attaching characters into three kinds: nonspacing marks, which sit above, below, or on the base without a width of their own (most accents); [spacing combining marks](spacing-combining-mark.md), which do have one (many vowel marks in scripts such as Devanagari); and [enclosing marks](enclosing-mark.md), which wrap around the base.<sup>1</sup>

Many accented letters can be stored either way, as one [precomposed character](precomposed-character.md) or as a base letter plus a combining mark, so `ñ` can exist in two forms that look identical on screen and are not identical underneath.<sup>2</sup> A base plus its combining marks usually counts as one [grapheme cluster](grapheme-cluster.md), one unit as far as a reader is concerned, even though it is several characters underneath.<sup>3</sup> [Normalization](normalization.md), rewriting text so that both storage forms come out the same way, is what makes them compare as equal.<sup>4</sup>

When a product adds Yoruba, its text can bring in ẹ́, the letter ẹ with an accent for its tone. No single character holds the letter with both marks, so at least one of them is stored as a combining mark.<sup>5</sup> The [font](../fonts/font.md) then has to support the letter and every combining mark stored with it. If it does not, a browser may look for another font that supports them all, called a [fallback font](../fonts/fallback-font.md).<sup>6</sup> In our test in Chrome 159 on a Mac (December 2026), the font Superclarendon had ẹ but not the combining accent, so the whole ẹ́ in the middle of a word was drawn in another font. So a designer chooses a fallback font that looks right beside the main one, or another main font, and then checks the [line height](../../design-terms/typography/line-height.md) with that letter, because it has one mark above and one below. A button that was made for English may have to grow.

***

## References

**Parent:** [Mark](../../language-terms/writing-systems-and-scripts/mark.md)

**Also called:**

* Combining character: the name in the [Unicode glossary](https://www.unicode.org/glossary/#combining_character)

### Related terms and mentions

<details>

<summary>To add a language: can the font draw the letter with its marks? (3)</summary>

* [Fallback font](../fonts/fallback-font.md): the font software uses when yours has no shape for a character. It can take over the letter together with its mark, so one letter in a word can look different from the rest
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Test it with whole words, because it can have the letter é and still not have ẹ́
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A letter with a mark above and one below needs room on both sides, so test with real words in the new language

</details>

<details>

<summary>To count, cut or search text: what can go wrong with an accent? (5)</summary>

* [Character](character.md): the basic unit of text that software stores. The mark is one too, so `ñ` can use up two places of a limit
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): the accent that a reader sees. It is a combining mark only when software stores it separately from its letter, and you cannot see that on the screen
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. It usually holds a base character and its marks, so cut text only between clusters, or a letter can lose its accent
* [Normalization](normalization.md): rewriting text into one consistent form. It makes a `ñ` in one piece match a `ñ` in two, so that a search finds both
* [Precomposed character](precomposed-character.md): one character that can also be stored as several. An `é` stored this way looks the same as an `e` with a combining mark, so one name can be in a list twice

</details>

<details>

<summary>To make room for a mark: does it make the text wider? (3)</summary>

* [Enclosing mark](enclosing-mark.md): is shown as a shape around the character it is attached to, such as the box of the keycap 1️⃣. The box can be wider than the digit alone, so test a label that has one
* [Spacing combining mark](spacing-combining-mark.md): sits beside its consonant and has a width of its own, as many vowel marks in Hindi do. Test with real words, because it makes a label longer
* [Unicode](unicode.md): the standard that gives every character a number. It sorts these marks into three kinds. Most accents add no width, and the other two kinds can make text wider

</details>

<details>

<summary>Backlinks: 18 pages that link to Combining mark</summary>

**Text encoding & character terms (5):** [Character](character.md) · [Enclosing mark](enclosing-mark.md) · [Normalization](normalization.md) · [Precomposed character](precomposed-character.md) · [Spacing combining mark](spacing-combining-mark.md)

**Writing systems & script terms (11):** [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Harakat](../../language-terms/writing-systems-and-scripts/harakat.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Nukta](../../language-terms/writing-systems-and-scripts/nukta.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md)

**Font terms (1):** [Fallback font](../fonts/fallback-font.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Combining Character (Unicode Glossary)](https://www.unicode.org/glossary/#combining_character)

## Cited sources

1. Unicode's Mark category (M) is "Mn | Mc | Me": Mn is "a nonspacing combining mark (zero advance width)", Mc "a spacing combining mark (positive advance width)" and Me "an enclosing combining mark" - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
2. "Canonical equivalence is a fundamental equivalency between characters or sequences of characters which represent the same abstract character, and which when correctly displayed should always have the same visual appearance and behavior" - Unicode Standard Annex #15: Unicode Normalization Forms, section 1.1 [https://www.unicode.org/reports/tr15/#Canon\_Compat\_Equivalence](https://www.unicode.org/reports/tr15/#Canon_Compat_Equivalence)
3. "A legacy grapheme cluster is defined as a base (such as A or カ) followed by zero or more continuing characters" ... "The continuing characters include nonspacing marks" ... "Extended grapheme clusters add prepending and spacing marks" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
4. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
5. "{ẹ́}", in the list of characters commonly used to write Yoruba (`exemplarCharacters`), where the braces hold a letter that is stored as more than one character - Unicode CLDR, release 49.1, language data for Yoruba [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml)
6. "If all characters in the sequence b + c1 + c2 … are completely supported by the font, select this font for the sequence" - CSS Fonts Module Level 4, W3C, section 5.3 [https://www.w3.org/TR/css-fonts-4/#cluster-matching](https://www.w3.org/TR/css-fonts-4/#cluster-matching)
