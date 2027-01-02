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
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-numeric (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric
    type: code
  - title: Alternate figures (Butterick's Practical Typography)
    url: https://practicaltypography.com/alternate-figures.html
    type: authority
  - title: Improving the Typography of the iOS clock (Pimp my Type)
    url: https://pimpmytype.com/ios-clock/
    type: resource
child_of: typeface
license: CC-BY-4.0
tags:
  - typography
---

# Figure styles

## Definition

In [typography](../../terms/typography.md), figure styles are the different designs a font can hold for a whole set of digits, such as lining or oldstyle shapes and tabular or proportional widths.<sup>1</sup>

"Figure" is the word typographers use for a [digit](../../language-terms/writing-systems-and-scripts/digit.md).<sup>2</sup> Figure styles are some of the designs a [typeface](../../programming-terms/fonts/typeface.md) can include. The table explains these four styles, with the number 1867:

| Style | What it is | In the number 1867 | Good for |
| --- | --- | --- | --- |
| Lining, a shape | Digits that line up at the top and bottom, usually at the height of capital letters, the [cap height](cap-height.md).<sup>3</sup> The name is about height, and not about columns. | All four digits are about equally tall. | Text in all capitals, such as GATE 42<sup>4</sup> |
| Oldstyle, a shape | Digits designed to look more like lowercase letters.<sup>5</sup> | Usually, the 1 is short, the 8 and the 6 have an [ascender](ascender.md) that rises higher, and the 7 has a [descender](descender.md) that drops below the [baseline](baseline.md).<sup>6</sup> | The text of a paragraph<sup>7</sup> |
| Tabular, a width | Every digit takes the same width,<sup>8</sup> so the digits line up in a column. | The 1 takes as much room as the 8. | Columns of numbers<sup>9</sup> |
| Proportional, a width | Each digit takes a width that suits its own shape.<sup>10</sup> | The 1 usually takes less room than the 8. | The text of a paragraph, where it tends to look more even<sup>11</sup> |

Shape and width are separate choices, so a font can hold all four combinations.<sup>12</sup>

Each style is a set of [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) holds, for the same ten [characters](../../programming-terms/text-in-software/character.md), such as 0 to 9. Choosing a style changes how the digits look and how wide they are, but not the characters in the text.<sup>13</sup>

[OpenType](../../programming-terms/fonts/opentype.md) is a font file format. A font in that format can have a named instruction for each style it holds, called an [OpenType feature](../../programming-terms/fonts/opentype-features.md). It tells software which glyphs to use. On the web, you ask for a style with the property `font-variant-numeric` in [CSS](../../programming-terms/css.md), the code that styles web pages:

| Style | OpenType feature | Value in CSS |
| --- | --- | --- |
| Lining | `lnum` | `lining-nums`<sup>14</sup> |
| Oldstyle | `onum` | `oldstyle-nums`<sup>15</sup> |
| Tabular | `tnum` | `tabular-nums`<sup>16</sup> |
| Proportional | `pnum` | `proportional-nums`<sup>17</sup> |

You can ask for two styles at once, as in `font-variant-numeric: lining-nums tabular-nums`. Write them in one line: a second `font-variant-numeric` on one price, such as `slashed-zero` (a zero with a line through it), takes the equal widths away. Form fields and buttons need the line too, because they often do not take it from the page.<sup>18</sup> In Figma, open the type settings, in the right sidebar under Typography, then Details, then Numbers. Tabular is called Monospace there, and Figma's help calls lining "uppercase" and oldstyle "lowercase".<sup>19</sup>

In many fonts, the digits 0 to 9 have the same width from the start.<sup>20</sup> In others, you have to ask for tabular figures, and not every font has them.<sup>21</sup> When they are missing, a browser shows the ordinary digits of the font,<sup>22</sup> and nothing warns you.

[Kerning](kerning.md), an adjustment of the space between two glyphs, can also get in the way. In Arial, all ten digits have the same width, but kerning moves two 1s closer together. So 1,111.11 is narrower than 8,000.00, even when you ask for tabular figures.<sup>23</sup>

A typeface is the design of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) that makes the [script](../../language-terms/writing-systems-and-scripts/script.md) in a [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) look and feel cohesive.<sup>24</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). The digits 0 to 9 are used with the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), as in English and French, and in a large variety of writing systems.<sup>25</sup> Many scripts also have digits of their own,<sup>26</sup> such as the digits ٠ to ٩ used with the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), ० to ९ in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) and ๐ to ๙ in the [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md). Those are different characters. Choosing between them and 0 to 9 is a decision about a language and its readers, not a figure style. Software can choose the digits by the [locale](../../programming-terms/internationalization-and-localization/locale.md), a short code for a language and often a place.<sup>27</sup>

In one font, the widths can also differ from script to script. In our test of [Noto Sans Thai](../../programming-terms/fonts/noto-fonts.md), 0 and 1 were equally wide, but the Thai digit ๑ was narrower than ๐. In another font, Ayuthaya, all ten Thai digits were equally wide.<sup>28</sup>

Two other features are easy to mix up with figure styles. A slashed zero helps tell 0 from a capital O, which is a matter of [legibility](legibility.md).<sup>29</sup> [Full-width](../../programming-terms/text-in-software/full-width.md) forms fill the whole cell of one character in Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) text.<sup>30</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), figure styles are part of typography, and are related to the font files in the code and to [components](../component.md) that show numbers, such as a table of prices or a timer. They matter because people compare amounts by looking down a column, and that is easier when every digit sits right under another digit. So your team has to decide which kinds of text get digits of equal width, and check the font with the digits that each of your languages uses. Then the prices line up, and the numbers of a running timer do not jump from side to side.

Your team can save that choice in the [text style](../design-systems/text-style.md) for tables, prices and timers, or in a [design token](../design-token.md). The text style or the token can ask for tabular figures, but the font has to hold them.

Say your price table asks for tabular figures, and the font is Open Sans. The amounts 1,111.11 and 8,000.00 are equally wide, so their digits line up. Then your team changes the font to DM Sans. The file on Google Fonts has no tabular figures, and 8,000.00 is now almost twice as wide as 1,111.11.<sup>31</sup> The digits no longer sit under each other, so the prices are harder to compare.

So check the digits each time the font changes, even when somebody only makes a smaller copy of the font file. Making such a copy is called [font subsetting](../../programming-terms/fonts/font-subsetting.md), and one widely used tool for it leaves the feature for tabular figures out unless you ask for it.<sup>32</sup> The smaller copies of Figtree and Inter that Google Fonts sent to our test page still had it.<sup>33</sup> Check again when you add a language that has digits of its own, such as Thai. Also ask a developer to turn kerning off for the numbers with `font-kerning: none`, and to write both settings below any line that starts with `font:`, which switches them back.<sup>34</sup> Kerning is a problem here because in some fonts it moves only a few pairs closer together, such as two 1s in Arial or a 7 and a comma in Tahoma,<sup>35</sup> and that is easy to miss. If the digits still do not line up, ask for tabular figures alone, without lining, and look whether the digits are then equally wide and equally tall. If not, the table needs another font, or a copy of the font file that still holds the feature.

### Examples

1. **A column of prices.** Use tabular lining figures. Line the amounts up on the right, with the same number of decimals. To check a font, ask for the same styles as in the column, turn kerning off, and type 0000000 with 1111111 below it.<sup>36</sup> Then add a row of seven for each of the other digits, because in some fonts only one or two digits have another width.<sup>37</sup> If all ten rows are equally long, the figures are tabular. Keep kerning off in the column.
2. **A date inside a sentence.** The ordinary digits of the font are fine here, because they are meant to work well in many kinds of text.<sup>38</sup> If you want "in 2019" to blend in with the words around it, try oldstyle proportional figures.

#### Try it in a free font

[Alegreya](https://fonts.google.com/specimen/Alegreya) is a free font that has all four styles. The preview on its page cannot switch them on, so try this:<sup>39</sup>

1. On that page, select "Get font". If a tip opens, select "Get font" again. Then select "Download all", and open the zip file.
2. Drag `Alegreya-VariableFont_wght.ttf`, and not the file with Italic in its name, onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Tester", select the text, and type 1,111.11 in its place. Press Enter, and type 8,000.00 on the next line. The first price is much shorter.
4. Select the button beside `tnum`. Both prices are now equally long. Then select the one beside `lnum` too, and the digits are also equally tall.

Then ask a developer for the font file that your website loads, and test it with the rows of seven digits from "A column of prices" above. Type them in each set of digits that your product shows, such as 0 to 9 or ० to ९, with a | at the end of each row. Select the button beside `kern` twice, so that it says "Off", and the ones beside `tnum` and `lnum` once, if they are there. If you see [boxes](../../programming-terms/fonts/tofu.md) in place of digits, the font does not have them, so test the font that your product uses for that language. The figures are tabular when all ten | stand under each other. If they do not, select `lnum` again, so that it says "Off". If they do now, and the digits are equally tall, ask for tabular figures alone in the CSS. If not, use another font for that column. Last, look at the finished page, in each set of digits: 1,111.11, 7,777.77 and 8,000.00 have to be equally long.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Alternate figures: in [Butterick's Practical Typography](https://practicaltypography.com/alternate-figures.html), a style guide
* Monospace figures: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) for one of the styles, tabular figures. Figma's help also calls lining figures "uppercase" and oldstyle figures "lowercase"

### Related terms and mentions

<details>

<summary>To line numbers up in a table: where do you set the style? (6)</summary>

* [Component](../component.md): a reusable part of an interface, such as a table or a timer. Ask for tabular figures in the ones that show amounts in a column
* [CSS](../../programming-terms/css.md): the code that styles web pages. `font-variant-numeric` asks for a figure style, and nothing warns you when the font does not hold it
* [Design system](../design-system.md): when it changes its font, the prices in a table can stop lining up, so check that the digits of the new font are equally wide
* [Design token](../design-token.md): a named design decision that tools and code share. Save the figure style in a token, and check that the font holds that style, because the token cannot add it
* [Kerning](kerning.md): an adjustment of the space between two glyphs. In some fonts, such as Arial, it moves two 1s closer together, so a column does not line up until kerning is turned off
* [Text style](../design-systems/text-style.md): saves the font, the size and the other settings of a text together. Save the figure style in the one for tables, prices and timers

</details>

<details>

<summary>To choose or change a font: does it hold the style you need? (6)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. It may have only one set of digits, and it decides which set is the default
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. It can remove the figure styles, so ask for them by name
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a collection of free fonts for many scripts. A font for a script does not always have tabular digits for it, so test the digits you use
* [OpenType](../../programming-terms/fonts/opentype.md): the font file format in which each figure style has a named feature
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. `tnum` turns on tabular figures, the ones that line up in columns
* [Tofu](../../programming-terms/fonts/tofu.md): the empty box people see when no available font has the shape. When you see one in place of a digit, choose another font for that language

</details>

<details>

<summary>To support another script: are its digits a style, or different characters? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): text in Arabic can use digits such as ٠ to ٩. They are other characters, so no figure style changes 0 to 9 into them
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): has digits of its own, ० to ९. Test whether they are equally wide in your font
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Many scripts have digits of their own, and a font can have tabular figures for 0 to 9 only
* [Language](../../language-terms/linguistics/language.md): which digits to use depends on the language and its readers. Settle that before any figure style
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): is used with the digits 0 to 9. The examples of figure styles on this page use those digits
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language, and often a place. Software can choose the digits by it: in our test, `ar-EG` gave the digits ٠ to ٩, and `ar` gave 0 to 9
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Many scripts have their own digits, and a font may not have figure styles for them
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): has digits of its own, ๐ to ๙. They are other characters, not a style of 0 to 9, and Thai text can use both. Test whether both line up
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. The digits 0 to 9 are used in many writing systems

</details>

<details>

<summary>To match digits with the text around them: which heights and shapes fit? (5)</summary>

* [Ascender](ascender.md): the part of a glyph that reaches higher than short symbols, for example the top of a lowercase b beside an x. Some oldstyle digits have one, so they blend in with lowercase text
* [Baseline](baseline.md): the invisible line that symbols are lined up on. Lining digits line up at the bottom, and some oldstyle digits drop below the baseline
* [Cap height](cap-height.md): the height of the capital letters. Lining digits usually come closest to it, so use them beside words in capitals
* [Descender](descender.md): the part of a glyph that drops below the baseline. Some oldstyle digits have one
* [Small caps](small-caps.md): shapes like capital letters, but shorter. Some fonts have digits that are made to sit beside them

</details>

<details>

<summary>To tell it apart from what looks similar: is this a figure style? (3)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Text in them can use full-width digits, and the setting for those is separate from the figure styles
* [Full-width](../../programming-terms/text-in-software/full-width.md): a character that fills one square cell in Chinese, Japanese or Korean text. Tabular digits share a width too, and it does not have to be a full cell
* [Legibility](legibility.md): how easily a reader can tell characters apart. A zero with a line through it helps with that, and it has a feature of its own, separate from the figure styles

</details>

<details>

<summary>To explain what they are: which words come up? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text. A figure style changes how a digit looks, and the character stays the same
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. One figure style is a set of glyphs for the same ten digits
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A typeface is a design for symbols and marks, and figure styles are the part for digits
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter or a digit. A figure style is one design for a whole set of digits
* [Typography](../../terms/typography.md): the work of deciding how text looks. Choosing a figure style is one of those decisions

</details>

<details>

<summary>Backlinks: 13 pages that link to Figure styles</summary>

**Typography (6):** [Ascender](ascender.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Kerning](kerning.md) · [Legibility](legibility.md) · [Small caps](small-caps.md)

**Writing systems & script terms (1):** [Digit](../../language-terms/writing-systems-and-scripts/digit.md)

**Font terms (4):** [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (1):** [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-variant-numeric (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric)
* Foundations: [Alternate figures (Butterick's Practical Typography)](https://practicaltypography.com/alternate-figures.html)
* Resource library: [Improving the Typography of the iOS clock (Pimp my Type)](https://pimpmytype.com/ios-clock/)

## Cited sources

1. "Type designers have met this challenge by devising sets of alternate figures, intended for different typographic contexts" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
2. "I can't explain why typographers adopted the term figures rather than the perfectly good numerals" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
3. "Lining figures are usually the same height as caps, but not always" and "Lining refers to the fact that figures "line up" at the top and bottom" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
4. 'lnum': "The user invokes this feature in order to get lining figures, which fit better with all-capital text" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
5. "oldstyle figures are designed to look more like lowercase letters" and "some are short, some descend below the baseline, and some ascend" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
6. "In most typefaces, the old-style figures 3, 4, 5, 7, 9 have descenders, while the 6 and 8 have ascenders" - Manual: Numerals, type.today [https://type.today/en/journal/numerals](https://type.today/en/journal/numerals). In our own test, December 2026, we measured the oldstyle digits in 23 font files. In 22 of them, the 1 was 1 to 1.2 times as tall as a lowercase x, and the 6 and the 8 were taller. In Public Sans, the 1 was as tall as the 8
7. 'onum': "The user invokes this feature to get oldstyle figures, which fit better into the flow of normal upper- and lowercase text" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
8. 'tnum': "Replaces figure glyphs set on proportional widths with corresponding glyphs set on uniform (tabular) widths" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
9. "tabular figures are essential for one purpose: vertically aligned columns, like you find in grids of numbers" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
10. 'pnum': "Replaces figure glyphs set on uniform (tabular) widths with corresponding glyphs set on glyph-specific (proportional) widths" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
11. "In body text, proportional figures are preferred because they tend to have more even spacing and a more consistent appearance" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
12. "whether figures are lining or oldstyle is separate from whether they're tabular or proportional. In fact, some fonts (like Concourse) have all four possible combinations" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
13. "Other font face distinctions for digits which do not have mathematical significance, such as the use of old style digits in running text, are not separately encoded" - The Unicode Standard, Version 18.0, Chapter 22: Symbols, section 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
14. "lining-nums Enables display of lining numerals (OpenType feature: lnum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
15. "oldstyle-nums Enables display of old-style numerals (OpenType feature: onum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
16. "tabular-nums Enables display of tabular numerals (OpenType feature: tnum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
17. "proportional-nums Enables display of proportional numerals (OpenType feature: pnum)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
18. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with the prices 1,111.11 and 8,000.00 in Figtree at 40px. With `tabular-nums` both were 167px wide. With `slashed-zero` on a part inside, they were 116 and 170px, and with `tabular-nums slashed-zero` there, 167px again. An `input` and a `button` did not take `tabular-nums` from the element around them
19. "Type settings are grouped under two tabs: Basics and Details", "Style options include proportional figures and monospace figures", "also known as tabular figures" and "Both figures are offered in uppercase (also called lining style) or lowercase (also called old-style)" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
20. 'tnum': "Tabular widths will generally, but not always, be the default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
21. "Not every font has every set of alternate figures listed here. Alternate figures are added based on the type designer's impression of how the font will be used, and whether the alternates will be useful" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
22. "When a font lacks support for a given underlying font feature, text is simply rendered as if that font feature was not enabled" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 7.2 Feature and variation precedence [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#feature-variation-precedence](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#feature-variation-precedence)
23. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, at a font size of 16px. In Arial, 8,000.00 was 62px wide and 1,111.11 was 59px, with and without `font-variant-numeric: tabular-nums`. With `font-kerning: none`, both were 62px. In the font file, all ten digits have the same width. The two amounts behaved in the same way in Times New Roman and Palatino. In Tahoma, 7,777.77 was 59px wide and 8,000.00 was 62px, because kerning moves a comma or a period closer to a 7. With `font-kerning: none`, both were 62px
24. "A typeface (or font family) is a design of letters, numbers and other symbols, to be used in printing or for electronic display" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
25. "The European digits are used with a large variety of writing systems" - The Unicode Standard, Version 18.0, Chapter 22: Symbols, section 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
26. "Many scripts also have their own decimal digits, which are separately encoded. Examples are the digits used with the Arabic script or those of the Indic scripts" - The Unicode Standard, Version 18.0, Chapter 22: Symbols, section 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
27. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with the number 1234.5 and `Intl.NumberFormat`, which writes numbers in a web page. `ar-EG` gave ١٬٢٣٤٫٥ and `ar` gave 1,234.5
28. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with Noto Sans Thai from Google Fonts at a font size of 100px. Four of the digit ๑ were 218px wide and four of the digit ๐ were 228px, with and without `font-variant-numeric: tabular-nums`. Four of the digit 1 and four of the digit 0 were both 228.8px wide. The list of features in the font file has no `tnum`. In Ayuthaya, a font that comes with the Mac, all ten Thai digits were 59.4px wide
29. 'zero': "it can be difficult to distinguish between 0 and O (zero and capital O) in any situation where capitals and lining figures might be arbitrarily mixed. This feature allows the user to change from the default 0 to a slashed form" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
30. "Characters of East Asian character sets whose glyph image extends across the entire character display cell" - Unicode Glossary: Fullwidth [https://www.unicode.org/glossary/#fullwidth](https://www.unicode.org/glossary/#fullwidth), and "full-width Enables rendering of full-width variants (OpenType feature: fwid)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.10 East Asian text rendering: the font-variant-east-asian property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-east-asian-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-east-asian-prop)
31. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with both fonts from Google Fonts, a font size of 16px and `font-variant-numeric: tabular-nums`. In Open Sans both amounts were 63px wide. In DM Sans 1,111.11 was 36px wide and 8,000.00 was 69px. We tried 13 fonts from Google Fonts. In ten of them the two amounts were equally wide, and in DM Sans, Playfair Display and Raleway they were not. The list of features in the DM Sans font file has no `tnum`. The file is at [https://github.com/google/fonts/tree/main/ofl/dmsans](https://github.com/google/fonts/tree/main/ofl/dmsans)
32. "By default, 'calt', 'ccmp', 'clig', 'curs', 'dnom', 'frac', 'kern', 'liga', 'locl', 'mark', 'mkmk', 'numr', 'rclt', 'rlig', 'rvrn', and all features required for script shaping are preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
33. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: seven 1s and seven 0s at 100px, in the files for Latin letters that the Google Fonts service sent to Chrome. With `tabular-nums` the two rows were equally wide, and without it they were not
34. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with both settings above `font:` and then below it, in the same rule. Above, 1,111.11 was 47px wide in Figtree at 16px and 8,000.00 was 68px. Below, both were 67px. In Hindi digits in Kohinoor Devanagari, the two prices also had different widths above it, and the same width below it
35. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: every pair of digits, commas and periods, with `font-kerning: normal` and then `none`. In Arial, only two 1s moved closer together. In Tahoma, only pairs with a comma or a period did
36. "To check if your font has tabular figures, type a line of zeroes above a line of ones. If they're the same length, then your font has tabular figures" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
37. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, at a font size of 16px, with `font-variant-numeric: tabular-nums` and `font-kerning: none`. In Geist Italic, a variable font, a line of seven 7s was 68px wide, and the same line of any other digit was 67px. In Vazirmatn, with `lining-nums tabular-nums` and a font size of 100px, seven 6s were 400px wide, seven 8s were 407px, and seven of any other digit were 393px. With `tabular-nums` alone, all ten were 393px
38. "It's never wrong to use the default figures in your font" and "Those are put in the default position because they're intended to work well across a range of contexts" - Alternate figures, Butterick's Practical Typography [https://practicaltypography.com/alternate-figures.html](https://practicaltypography.com/alternate-figures.html)
39. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Alegreya, version 2.009, and Wakamai Fondue. In the font file, the lining digits 0, 1 and 8 have the same height. Its page on Google Fonts has no switch for features. The licence of Alegreya is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/alegreya](https://github.com/google/fonts/tree/main/ofl/alegreya). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/). In the same way, we typed 0, 1, 7, ०, १ and ७ in Mukta, a font for Hindi. With `tnum` on, the | stood under each other for the first three, and not for the last three. In Vazirmatn, a font for Persian and Arabic, the rows of 0 to 9 were equally long with `tnum`. With `lnum` too, the rows of 6 and 8 were longer
