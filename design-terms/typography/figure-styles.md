---
term: Figure styles
slug: figure-styles
aliases:
  - numeral styles
  - figures
  - alternate figures
  - tabular figures
  - tabular numbers
  - monospace figures
  - oldstyle figures
  - lining figures
  - proportional figures
keywords:
  - numeral styles
  - figures
  - alternate figures
  - tabular figures
  - tabular numbers
  - monospace figures
  - oldstyle figures
  - lining figures
  - proportional figures
level: advanced
depth: core
summary: In typography, figure styles are the different designs a font can hold for a whole set of digits, such as lining or oldstyle shapes and tabular or proportional widths.
related:
  - small-caps
  - cap-height
  - typeface
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-numeric (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric
    type: code
  - title: Alternate figures (Butterick's Practical Typography)
    url: https://practicaltypography.com/alternate-figures.html
    type: authority
child_of: typeface
license: CC-BY-4.0
tags:
  - typography
---

# Figure styles

## Definition

In [typography](../../terms/typography.md), figure styles are the different designs a font can hold for a whole set of digits, such as lining or oldstyle shapes and tabular or proportional widths.<sup>1</sup>

Figure styles are some of the designs a [typeface](../../programming-terms/fonts/typeface.md) can include. A typeface is the design of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) that makes the script in a writing system look and feel cohesive.<sup>2</sup> A script is a set of symbols used for writing.

"Figure" is the word typographers use for a digit.<sup>3</sup> A figure style is a set of [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) holds, for the same ten [characters](../../programming-terms/text-in-software/character.md), such as 0 to 9. Choosing a style changes how the digits look and how wide they are, but not which characters are in the text.<sup>4</sup>

The examples here use the digits 0 to 9, which are used with the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) and with a large variety of [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md).<sup>5</sup> Many [scripts](../../language-terms/writing-systems-and-scripts/script.md) also have digits of their own,<sup>6</sup> such as the digits ٠ to ٩ used with the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), ० to ९ in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) and ๐ to ๙ in the [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md). Those are different characters. Choosing between them and 0 to 9 is a decision about a [language](../../language-terms/linguistics/language.md) and its readers, not a figure style.

[OpenType](../../programming-terms/fonts/opentype.md) is a font file format. Each style has an [OpenType feature](../../programming-terms/fonts/opentype-features.md), which is a named instruction in a font file that tells software how to swap or place the font's glyphs, and a value of the CSS property `font-variant-numeric`. CSS is the code that styles web pages.

| Choice | Style        | What it is                                                                                                                                                         | OpenType feature and CSS value            |
| ------ | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| Shape  | Lining       | Digits that line up at the top and bottom, usually at the height of capital letters.<sup>7</sup> They fit text set in all capitals.<sup>8</sup>                     | `lnum`, `lining-nums`<sup>9</sup>         |
| Shape  | Oldstyle     | Digits designed to look more like lowercase letters. Some are short, some have a [descender](descender.md) that drops below the baseline and some have an [ascender](ascender.md) that rises above the others.<sup>10</sup> They fit running text.<sup>11</sup> | `onum`, `oldstyle-nums`<sup>12</sup>      |
| Width  | Tabular      | Every digit takes the same width.<sup>13</sup>                                                                                                                     | `tnum`, `tabular-nums`<sup>14</sup>       |
| Width  | Proportional | Each digit takes a width that suits its own shape.<sup>15</sup>                                                                                                    | `pnum`, `proportional-nums`<sup>16</sup>  |

The two choices do not depend on each other, so a font can hold all four combinations.<sup>17</sup> Proportional figures space more evenly in body text.<sup>18</sup>

Two other features are easy to mix up with figure styles. A slashed zero helps tell 0 from a capital O, which is a matter of [legibility](legibility.md).<sup>19</sup> [Full-width](../../programming-terms/text-in-software/full-width.md) forms fill one square cell in Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) text.<sup>20</sup>

### Why it matters in design systems

Look at a bank statement. The amounts are easy to compare, because every digit sits under another digit. That only works when all the digits have the same width. The amounts also have to line up on the right, with the same number of decimals.

The width of the digits belongs to the typography of a [design system](../design-system.md), and the font file in the code decides it. In some fonts all digits have the same width to begin with, and in others they do not.<sup>21</sup> That matters when numbers stand in a column, such as in a price list, or change while somebody watches, such as in a timer, where they can shift. It matters again when the font changes.

For tables, prices and timers, a team saves the figure style in the text [style](../design-systems/style.md), or in a separate [design token](../design-token.md), a named design decision that tools and code share. Then the digits do not depend on what one font does by default, as long as the font holds that style. Not every font does.<sup>22</sup> When the style is missing, a browser shows the digits as they are,<sup>23</sup> with no warning.

Take a price table that asks for tabular figures. In the font Open Sans, `1,111.11` and `8,000.00` are equally wide. Then the team changes the font to DM Sans. Its file on Google Fonts has no tabular figures, and `8,000.00` is almost twice as wide as `1,111.11`.<sup>24</sup> The digits no longer sit under each other, so the prices are harder to compare. Each time the font changes, the team checks that the digits are still equally wide. If they are not, the table needs another font.

A smaller copy of the same font can lose its figure styles. One widely used tool for [font subsetting](../../programming-terms/fonts/font-subsetting.md), which makes such copies, leaves the four figure features out unless told otherwise.<sup>25</sup>

A new language brings one more check. The features are not limited to any [script](../../language-terms/writing-systems-and-scripts/script.md).<sup>26</sup> <sup>27</sup> Whether a font holds them for another script's own digits depends on that font, so test it with those digits. In Noto Sans Thai, the digits 0 and 1 were equally wide, but ๑ was narrower than ๐. That font has no tabular figures.<sup>28</sup>

### Examples

1. **A column of prices.** Use tabular lining figures. To check a font, type a line of zeros above a line of ones. If the two lines are the same length, the figures are tabular.<sup>29</sup>
2. **A date inside a sentence.** The default figures of the font are fine here, because they were put there to work across a range of contexts.<sup>30</sup> If you want "in 2019" to blend in with the words around it, try oldstyle proportional figures.
3. **Numbers beside capitals.** In a heading such as "GATE 42", use lining figures. They come closest to the height of the capitals, the [cap height](cap-height.md).<sup>31</sup>

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Alternate figures: in [Butterick's Practical Typography](https://practicaltypography.com/alternate-figures.html), a style guide
* Monospace figures: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) for one of the styles, tabular figures. Figma also calls lining figures "uppercase" and oldstyle figures "lowercase"

### Related terms and mentions

<details>

<summary>To line numbers up in a table: where do you set the style? (3)</summary>

* [Design system](../design-system.md): when it changes its font, the prices in a table can stop lining up, so check that the digits of the new font are equally wide
* [Design token](../design-token.md): a named design decision that tools and code share. Save the figure style in a token, and check that the font holds that style, because the token cannot add it
* [Style](../design-systems/style.md): a set of design settings that is saved once and used again. Save the figure style in the text style for tables, prices and timers

</details>

<details>

<summary>To choose or change a font: does it hold the style you need? (4)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. It may have only one set of digits, and it decides which set is the default
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. It can remove the figure styles, so ask for them by name
* [OpenType](../../programming-terms/fonts/opentype.md): the font file format in which each figure style has a named feature
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. `tnum` turns on tabular figures, the ones that line up in columns

</details>

<details>

<summary>To support another script: are its digits a style, or different characters? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): text in Arabic can use digits such as ٠ to ٩. They are other characters, so no figure style changes 0 to 9 into them
* [Character](../../programming-terms/text-in-software/character.md): one unit of text. A figure style changes how a digit looks, and the character stays the same
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): has digits of its own, ० to ९. Test whether they are equally wide in your font
* [Language](../../language-terms/linguistics/language.md): which digits to use depends on the language and its readers. Settle that before any figure style
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): is used with the digits 0 to 9. The examples of figure styles on this page use those digits
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Many scripts have their own digits, and a font may not have figure styles for them
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): has digits of its own, ๐ to ๙. They are other characters, not a style of 0 to 9, and Thai text can use both. Test whether both line up
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. The digits 0 to 9 are used in many writing systems

</details>

<details>

<summary>To match digits with the text around them: which heights and shapes fit? (4)</summary>

* [Ascender](ascender.md): the part of a glyph that rises above the short letters. Some oldstyle digits have one, so they blend in with lowercase text
* [Cap height](cap-height.md): the height of the capital letters. Lining digits usually come closest to it, so use them beside words in capitals
* [Descender](descender.md): the part of a glyph that drops below the baseline. Some oldstyle digits have one
* [Small caps](small-caps.md): capitals in a smaller design. Some fonts have digits that are made to sit beside them

</details>

<details>

<summary>To tell it apart from what looks similar: is this a figure style? (3)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Text in them can use full-width digits, and the setting for those is separate from the figure styles
* [Full-width](../../programming-terms/text-in-software/full-width.md): a character that fills one square cell in Chinese, Japanese or Korean text. Tabular digits share a width too, and it does not have to be a full cell
* [Legibility](legibility.md): how easily a reader can tell characters apart. A zero with a line through it helps with that, and it has a feature of its own, separate from the figure styles

</details>

<details>

<summary>To explain what they are: which words come up? (4)</summary>

* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. One figure style is a set of glyphs for the same ten digits
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A typeface is a design for symbols and marks, and figure styles are the part for digits
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter or a digit. A figure style is one design for a whole set of digits
* [Typography](../../terms/typography.md): the work of deciding how text looks. Choosing a figure style is one of those decisions

</details>

<details>

<summary>Backlinks: 9 pages that link to Figure styles</summary>

**Typography (4):** [Ascender](ascender.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Small caps](small-caps.md)

**Font terms (4):** [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-variant-numeric (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric)
* Foundations: [Alternate figures (Butterick's Practical Typography)](https://practicaltypography.com/alternate-figures.html)

## Cited sources

1. "Type designers have met this challenge by devising sets of alternate figures, intended for different typographic contexts" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
2. "A typeface (or font family) is a design of letters, numbers and other symbols, to be used in printing or for electronic display" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
3. "I can't explain why typographers adopted the term figures rather than the perfectly good numerals" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
4. "Other font face distinctions for digits which do not have mathematical significance, such as the use of old style digits in running text, are not separately encoded" - The Unicode Standard, Version 18.0, Chapter 22: Symbols, section 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
5. "The European digits are used with a large variety of writing systems" - The Unicode Standard, Version 18.0, Chapter 22: Symbols, section 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
6. "Many scripts also have their own decimal digits, which are separately encoded. Examples are the digits used with the Arabic script or those of the Indic scripts" - The Unicode Standard, Version 18.0, Chapter 22: Symbols, section 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
7. "Lining figures are usually the same height as caps, but not always" and "Lining refers to the fact that figures "line up" at the top and bottom" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
8. 'lnum': "The user invokes this feature in order to get lining figures, which fit better with all-capital text" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
9. "lining-nums Enables display of lining numerals (OpenType feature: lnum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
10. "oldstyle figures are designed to look more like lowercase letters" and "some are short, some descend below the baseline, and some ascend" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
11. 'onum': "The user invokes this feature to get oldstyle figures, which fit better into the flow of normal upper- and lowercase text" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
12. "oldstyle-nums Enables display of old-style numerals (OpenType feature: onum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
13. 'tnum': "Replaces figure glyphs set on proportional widths with corresponding glyphs set on uniform (tabular) widths" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
14. "tabular-nums Enables display of tabular numerals (OpenType feature: tnum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
15. 'pnum': "Replaces figure glyphs set on uniform (tabular) widths with corresponding glyphs set on glyph-specific (proportional) widths" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
16. "proportional-nums Enables display of proportional numerals (OpenType feature: pnum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
17. "whether figures are lining or oldstyle is separate from whether they're tabular or proportional. In fact, some fonts (like Concourse) have all four possible combinations" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
18. "In body text, proportional figures are preferred because they tend to have more even spacing and a more consistent appearance. But tabular figures are essential for one purpose: vertically aligned columns, like you find in grids of numbers" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
19. 'zero': "it can be difficult to distinguish between 0 and O (zero and capital O) in any situation where capitals and lining figures might be arbitrarily mixed. This feature allows the user to change from the default 0 to a slashed form" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
20. "full-width Enables rendering of full-width variants (OpenType feature: fwid)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.10 East Asian text rendering: the font-variant-east-asian property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-east-asian-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-east-asian-prop)
21. 'tnum': "Tabular widths will generally, but not always, be the default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
22. "Not every font has every set of alternate figures listed here. Alternate figures are added based on the type designer's impression of how the font will be used, and whether the alternates will be useful" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
23. "When a font lacks support for a given underlying font feature, text is simply rendered as if that font feature was not enabled" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 7.2 Feature and variation precedence [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#feature-variation-precedence](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#feature-variation-precedence)
24. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with both fonts from Google Fonts, a font size of 16px and `font-variant-numeric: tabular-nums`. In Open Sans both amounts were 63px wide. In DM Sans `1,111.11` was 36px wide and `8,000.00` was 69px. The list of features in the DM Sans font file has no `tnum`. The file is at [https://github.com/google/fonts/tree/main/ofl/dmsans](https://github.com/google/fonts/tree/main/ofl/dmsans)
25. "By default, 'calt', 'ccmp', 'clig', 'curs', 'dnom', 'frac', 'kern', 'liga', 'locl', 'mark', 'mkmk', 'numr', 'rclt', 'rlig', 'rvrn', and all features required for script shaping are preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
26. 'lnum' and 'onum', each: "Script/language sensitivity: None" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
27. 'pnum' and 'tnum', each: "Script/language sensitivity: None" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
28. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with Noto Sans Thai from Google Fonts at a font size of 100px. Four of the digit ๑ were 218px wide and four of the digit ๐ were 228px, with and without `font-variant-numeric: tabular-nums`. Four of the digit 1 and four of the digit 0 were both 228.8px wide. The list of features in the font file has no `tnum`
29. "To check if your font has tabular figures, type a line of zeroes above a line of ones. If they're the same length, then your font has tabular figures" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
30. "It's never wrong to use the default figures in your font" and "Those are put in the default position because they're intended to work well across a range of contexts" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
31. "Lining figures are always preferred for all caps text because they come closest to cap height" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
