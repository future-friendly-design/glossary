---
term: Figure styles
slug: figure-styles
aliases:
  - numeral styles
  - figures
  - tabular figures
  - tabular numbers
  - monospace figures
  - oldstyle figures
  - lining figures
  - proportional figures
keywords:
  - numeral styles
  - figures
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
  - x-height
  - typeface
status: voice-passed
updated: 2026-12-26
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

Figure styles are some of the designs a [typeface](../../programming-terms/fonts/typeface.md) can include. A typeface is the design of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) that makes the script in a writing system look and feel cohesive.<sup>2</sup>

"Figure" is the word typographers use for a digit.<sup>3</sup> A figure style is a set of [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) holds, for the same ten [characters](../../programming-terms/text-in-software/character.md), such as 0 to 9. Choosing a style changes how the digits look and how wide they are. It does not change which characters are in the text.<sup>4</sup>

The examples here use the digits 0 to 9, which are used with the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) and with a large variety of other [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md).<sup>5</sup> Many [scripts](../../language-terms/writing-systems-and-scripts/script.md) also have digits of their own,<sup>6</sup> such as the digits ٠ to ٩ used with the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), ० to ९ in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) and ๐ to ๙ in the [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md). Those are different characters. Choosing between them and 0 to 9 is a decision about a [language](../../language-terms/linguistics/language.md) and its readers, not a figure style.

### Why it matters in design systems

Look at a bank statement or a price list. The numbers line up in columns, digit under digit, so amounts are easy to compare. Now find a year in the middle of a sentence in a printed novel. There the digits often rise and dip like the lowercase letters around them. Those are two figure styles doing two jobs, and a [design system](../design-system.md) has to say which one each kind of text gets.

There are two separate choices. One is about the shape of the digits and the other is about their width. [OpenType](../../programming-terms/fonts/opentype.md) is a font file format. Each style has an [OpenType feature](../../programming-terms/fonts/opentype-features.md), which is a named instruction in a font file that tells software how to swap or place the font's glyphs, and a value of the CSS property `font-variant-numeric`. CSS is the code that styles web pages.

| Choice | Style        | What it is                                                                                                                                                         | OpenType feature and CSS value            |
| ------ | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| Shape  | Lining       | Digits that line up at the top and bottom, usually at the height of capital letters.<sup>7</sup> They fit text set in all capitals.<sup>8</sup>                     | `lnum`, `lining-nums`<sup>9</sup>         |
| Shape  | Oldstyle     | Digits designed to look more like lowercase letters. Some are short, some have a [descender](descender.md) that drops below the baseline and some have an [ascender](ascender.md) that rises above the others.<sup>10</sup> They fit running text.<sup>11</sup> | `onum`, `oldstyle-nums`<sup>12</sup>      |
| Width  | Tabular      | Every digit takes the same width.<sup>13</sup>                                                                                                                     | `tnum`, `tabular-nums`<sup>14</sup>       |
| Width  | Proportional | Each digit takes a width that suits its own shape.<sup>15</sup>                                                                                                    | `pnum`, `proportional-nums`<sup>16</sup>  |

The two choices do not depend on each other, so a font can hold all four combinations.<sup>17</sup> Tabular figures are what make numbers line up in columns. Proportional figures space more evenly in body text.<sup>18</sup>

Three things about fonts decide whether your choice has any effect.

* **Not every font has every style.** A type designer adds the alternate figures they expect to be useful, and a font may hold only one set.<sup>19</sup>
* **The default is different from font to font.** Tabular widths are usually the default, but not always.<sup>20</sup> So text that names no figure style can change its digits when the font changes.
* **A smaller copy of a font can lose them.** [Font subsetting](../../programming-terms/fonts/font-subsetting.md) makes a smaller copy of a font file by removing what a product is not expected to use. One widely used tool keeps a short list of features unless told otherwise, and the four figure features are not on it.<sup>21</sup>

The idea also has limits across scripts. Lining and oldstyle are described by comparing digits with capital and lowercase letters, so that choice comes from scripts that have two letter cases. The width choice has no such tie. The features themselves are not limited to any script. That holds for the two shape features<sup>22</sup> and for the two width features.<sup>23</sup> Whether a font holds tabular or lining forms for another script's digits depends on that font, so check each one.

Three neighbours are easy to mix up with figure styles. A slashed zero is a separate feature that helps tell 0 from a capital O, which is a matter of [legibility](legibility.md).<sup>24</sup> Text in Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) has a further width choice, [full-width](../../programming-terms/text-in-software/full-width.md) forms that fill one square cell, and that is a separate feature as well.<sup>25</sup> And [small caps](small-caps.md) can bring oldstyle figures with them when they are switched on.<sup>26</sup>

For your work, the safe habit is to name the figure style wherever numbers matter. Set it in the text [style](../design-systems/style.md) or the [design token](../design-token.md), a named design decision that tools and code share, for tables, prices and timers. Then the digits do not depend on what one font does by default.

### Examples

1. **A column of prices.** Use tabular lining figures, so the digits and decimal points sit under each other. Figma calls them monospace figures, and calls lining "uppercase".<sup>27</sup> To check whether a font's default figures are tabular, type a line of zeros above a line of ones. If the two lines are the same length, the figures are tabular.<sup>28</sup>
2. **A date inside a sentence.** The default figures of the font are fine here. If you want the year to blend in, try oldstyle proportional figures, so that "in 2019" sits in the line like the words around it.
3. **Numbers beside capitals.** Use lining figures. In a heading such as "GATE 42", lining figures come closest to the height of the capitals, which is the [cap height](cap-height.md).<sup>29</sup>

None of these is a rule you must follow. Butterick's Practical Typography says it is never wrong to use the default figures in a font, because they were put there to work across a range of contexts.<sup>30</sup> Change them when the text has a job the default does not do, and a column of numbers is the clearest case.

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Ascender](ascender.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Descender](descender.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Font](../../programming-terms/fonts/font.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Legibility](legibility.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Small caps](small-caps.md) · [Style](../design-systems/style.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [font-variant-numeric (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric)
* Foundations: [Alternate figures (Butterick's Practical Typography)](https://practicaltypography.com/alternate-figures.html)

### Sources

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
19. "Not every font has every set of alternate figures listed here. Alternate figures are added based on the type designer's impression of how the font will be used, and whether the alternates will be useful" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
20. 'tnum': "Tabular widths will generally, but not always, be the default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
21. "By default, 'calt', 'ccmp', 'clig', 'curs', 'dnom', 'frac', 'kern', 'liga', 'locl', 'mark', 'mkmk', 'numr', 'rclt', 'rlig', 'rvrn', and all features required for script shaping are preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
22. 'lnum' and 'onum', each: "Script/language sensitivity: None" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
23. 'pnum' and 'tnum', each: "Script/language sensitivity: None" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
24. 'zero': "it can be difficult to distinguish between 0 and O (zero and capital O) in any situation where capitals and lining figures might be arbitrarily mixed. This feature allows the user to change from the default 0 to a slashed form" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
25. "full-width Enables rendering of full-width variants (OpenType feature: fwid)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.10 East Asian text rendering: the font-variant-east-asian property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-east-asian-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-east-asian-prop)
26. 'smcp': "Forms related to small capitals, such as oldstyle figures, may be included" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
27. "Monospace figures, also known as tabular figures, have the same width regardless of the character being used" and "Both figures are offered in uppercase (also called lining style) or lowercase (also called old-style)" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
28. "To check if your font has tabular figures, type a line of zeroes above a line of ones. If they're the same length, then your font has tabular figures" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
29. "Lining figures are always preferred for all caps text because they come closest to cap height" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
30. "It's never wrong to use the default figures in your font" and "Those are put in the default position because they're intended to work well across a range of contexts" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
