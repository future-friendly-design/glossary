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
updated: 2027-01-02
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

For example, the letter "n" followed by a combining tilde, the wavy line on top, displays as ñ. Not every combining mark is an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md). The vowel mark of कि, used in Hindi, is a combining mark too, and so is the box of the keycap 1️⃣, an emoji that looks like a key.

A combining mark is not meant to stand on its own. The character that it attaches to is called the base, and one base can carry several marks. A base and its combining marks usually count as one [grapheme cluster](grapheme-cluster.md), roughly what a reader counts as one character.<sup>1</sup>

[Unicode](unicode.md), the standard that aims to give every character a number, sorts combining marks into three kinds:<sup>2</sup>

| Kind | Where it goes | Does it have a width of its own? | Example |
| --- | --- | --- | --- |
| Nonspacing mark | Usually above, below or through the base<sup>3</sup> | No | The tilde of ñ, when it is stored separately |
| [Spacing combining mark](spacing-combining-mark.md) | Often beside the base | Yes | The vowel mark of का, used in Hindi |
| [Enclosing mark](enclosing-mark.md) | Around the base | No, but its shape can need room | The box of 1️⃣ |

"Combining mark" says how text is stored. What a reader sees is an accent or another [mark](../../language-terms/writing-systems-and-scripts/mark.md), and nobody can see on the screen how it is stored. Many accented letters can be stored in two ways: as a base and a combining mark, or as one [precomposed character](precomposed-character.md).<sup>4</sup> [Normalization](normalization.md) rewrites both in the same way, so that they match.<sup>5</sup> Other letters have no single character. One is the Yoruba letter ẹ́, which has a dot below, and above it an accent for the tone. At least one of these two marks is stored as a combining mark.<sup>6</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a combining mark is part of content, the text that your product shows, and is related to the [font](../fonts/font.md) and to [line height](../../design-terms/typography/line-height.md), the space that one line of text takes up. It matters because a font can have a character and lack its mark, or have both, and the mark can still stand in the wrong place. A font that suits English may lack a mark of Yoruba, so the font may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../../design-terms/design-token.md) (named design decisions) that changes with the active language. So your team has to decide, for each language, which characters with combining marks it tests a font with, before you choose the font. Then people see their words with every mark where it belongs.

Say your product adds Yoruba, and ẹ́ is one of its letters. A designer compares three fonts, and types ẹ́ in each one, in a browser. This is what we saw in Chrome 159 on a Mac (December 2026):

| Font | What the font has | What the designer sees |
| --- | --- | --- |
| [Noto Sans](../fonts/noto-fonts.md) | The letter ẹ and the combining accent | The accent stands above the letter |
| Rockwell | The letter ẹ and the combining accent | The accent stands too far to the right, beside the letter |
| Superclarendon | The letter ẹ, and no combining accent | The whole letter in another font, called a [fallback font](../fonts/fallback-font.md).<sup>7</sup> Firefox 162 can take only the accent from it<sup>8</sup> |

So a list of the characters in a font, its [font coverage](../fonts/font-coverage.md), is not enough. The team takes five steps:

1. **List the letters.** Somebody who reads Yoruba writes down every letter with a mark, small and capital, because a font can pass with ẹ́ and fail with ṣ or Ẹ́.<sup>9</sup> A developer turns the list into NFC, one of the forms of normalization, so that the test finds more of the fonts that fail.
2. **Test each font with the whole list,** in Chrome and in Firefox, in regular, bold and italic if the product uses them. For a font that is not on the computer, the developer loads its files on a test page. The developer checks that every letter comes whole from that font, in the browser's developer tools: under Rendered Fonts in Chrome,<sup>10</sup> as the page on fallback fonts shows, and in the Fonts tab in Firefox.<sup>11</sup> The designer looks at the letters, large, and checks that every mark stands in the right place. A font passes when both are true. Of the three fonts in the table, only Noto Sans passes.
3. **Use a font that passes.** Superclarendon can stay for English. For Yoruba text and for people's names, the developer makes another list of fonts, which starts with the font that passed, and loads that font on the page in every style that the product uses. In an English sentence, only the name uses that list. A list of fonts for one language is a signal that your tokens may need a language theme.
4. **Repeat step 2 on the finished screen,** on a computer that does not have the font installed. Type the whole list into a place that shows Yoruba text, and into one that shows a name. If a letter fails only here, the font may not have loaded, or its files may not have the whole letter. Then the developer loads one file that has the whole list. The designer also checks the line height with Ẹ́, because it has one mark above and one below. A button that was made for English may have to grow.
5. **Ask somebody who reads Yoruba** to look at whole words on that screen, and to say whether every letter is right.

***

## References

**Parent:** [Mark](../../language-terms/writing-systems-and-scripts/mark.md)

**Also called:**

* Combining character: the name in the [Unicode glossary](https://www.unicode.org/glossary/#combining_character)

### Related terms and mentions

<details>

<summary>To add a language: can the font draw the letter with its marks? (8)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Keep the list of letters that you test a font with there. Somebody who reads each language makes it, and your team uses it again for the next font
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. A token for the typeface can hold a list of fonts, so Yoruba can get a list that starts with the font that passed your test
* [Fallback font](../fonts/fallback-font.md): the font software uses when yours has no shape for a character. It can take over the letter together with its mark, or only the mark, which can then stand in the wrong place. So for a language with such letters, start the list of fonts with one that passes your test
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Test it with whole words, because it can have a letter and its mark, and still put the mark in the wrong place
* [Font coverage](../fonts/font-coverage.md): the set of characters that a font has glyphs for. That page has three choices for names. Its third one, a second font after the main font, can break a letter such as ẹ́ in Firefox, so test the letter there before you make that choice
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A letter with a mark above and one below needs room on both sides, so test with real words in the new language
* [Noto fonts](../fonts/noto-fonts.md): a free collection that aims to have a font for every script. Noto Sans passed our test with ẹ́, and each letter of your own languages still needs a test
* [Theme](../../design-terms/theme.md): the values of your tokens in one context. A theme for a language can switch the typeface there, and it does not reach a Yoruba name inside an English sentence

</details>

<details>

<summary>To count, cut or search text: what can go wrong with an accent? (5)</summary>

* [Character](character.md): the basic unit of text that software stores. A combining mark is a character too, so ñ can use up two places of a limit
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): the accent that a reader sees. It is a combining mark only when software stores it separately from its letter, and you cannot see that on the screen
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. It usually holds a base character and its marks, so cut text only between clusters, or a letter can lose its accent
* [Normalization](normalization.md): rewriting text into one consistent form. It makes a ñ in one piece match a ñ in two, so that a search finds both
* [Precomposed character](precomposed-character.md): one character that can also be stored as several. An é stored this way looks the same as an "e" with a combining mark, so one name can be in a list twice

</details>

<details>

<summary>To make room for a mark: does it make the text wider? (3)</summary>

* [Enclosing mark](enclosing-mark.md): a mark that goes around a character, such as the box of the keycap 1️⃣. Many fonts cannot draw such a shape around another character, so test a label that has one
* [Spacing combining mark](spacing-combining-mark.md): sits beside its consonant and has a width of its own, as many vowel marks in Hindi do. Test with real words, because it makes a label longer
* [Unicode](unicode.md): the standard that gives every character a number. It sorts these marks into three kinds. Nonspacing marks, such as most accents, usually add no width. Spacing and enclosing marks can make text wider

</details>

<details>

<summary>Backlinks: 20 pages that link to Combining mark</summary>

**Text encoding & character terms (5):** [Character](character.md) · [Enclosing mark](enclosing-mark.md) · [Normalization](normalization.md) · [Precomposed character](precomposed-character.md) · [Spacing combining mark](spacing-combining-mark.md)

**Writing systems & script terms (11):** [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Harakat](../../language-terms/writing-systems-and-scripts/harakat.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Nukta](../../language-terms/writing-systems-and-scripts/nukta.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md)

**Font terms (3):** [Fallback font](../fonts/fallback-font.md) · [GPOS](../fonts/gpos.md) · [GSUB](../fonts/gsub.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Combining Character (Unicode Glossary)](https://www.unicode.org/glossary/#combining_character)

## Cited sources

1. "A legacy grapheme cluster is defined as a base (such as A or カ) followed by zero or more continuing characters" ... "The continuing characters include nonspacing marks" ... "Extended grapheme clusters add prepending and spacing marks" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
2. Unicode's Mark category (M) is "Mn | Mc | Me": Mn is "a nonspacing combining mark (zero advance width)", Mc "a spacing combining mark (positive advance width)" and Me "an enclosing combining mark" - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
3. "Enclosing marks are a subclass of nonspacing marks that surround a base character, rather than merely being placed over, under, or through it" - Unicode Glossary: Enclosing Mark [https://www.unicode.org/glossary/#enclosing\_mark](https://www.unicode.org/glossary/#enclosing_mark)
4. "Canonical equivalence is a fundamental equivalency between characters or sequences of characters which represent the same abstract character, and which when correctly displayed should always have the same visual appearance and behavior" - Unicode Standard Annex #15: Unicode Normalization Forms, section 1.1 [https://www.unicode.org/reports/tr15/#Canon\_Compat\_Equivalence](https://www.unicode.org/reports/tr15/#Canon_Compat_Equivalence)
5. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
6. "{ẹ́}", in the list of characters commonly used to write Yoruba (`exemplarCharacters`), where the braces hold a letter that is stored as more than one character - Unicode CLDR, release 49.1, language data for Yoruba [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml)
7. "If all characters in the sequence b + c1 + c2 … are completely supported by the font, select this font for the sequence" - CSS Fonts Module Level 4, W3C, section 5.3 [https://www.w3.org/TR/css-fonts-4/#cluster-matching](https://www.w3.org/TR/css-fonts-4/#cluster-matching)
8. Our own test, December 2026, in Firefox 162 on a Mac, with Superclarendon first in the list and another font after it
9. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with 63 fonts in regular, bold and italic. The letters were the ones with a mark in the list for Yoruba from Unicode CLDR, release 49.1, and their capitals. With our copy of Open Sans, Firefox took ṣ from another font. In Avenir Next, the accent ran into the capital Ẹ́. Several fonts gave a whole letter only when it was stored in another form than NFC, and two, Copperplate and Krungthep, did the opposite in Firefox
10. "open Elements > Computed, scroll all the way down, and, under Rendered Fonts, discover that Chrome found Courier New in local files" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects)
11. "The top section of the Font Editor shows the fonts used by the currently inspected element" - Edit fonts, Firefox Source Docs [https://source.firefox.dev/docs/devtools-user/page\_inspector/how\_to/edit\_fonts/index.html](https://source.firefox.dev/docs/devtools-user/page_inspector/how_to/edit_fonts/index.html)
