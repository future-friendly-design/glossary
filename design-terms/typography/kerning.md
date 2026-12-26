---
term: Kerning
slug: kerning
aliases: []
level: intermediate
depth: deep
summary: In typography, kerning is the adjustment of the space between specific glyphs, usually a pair, so that they look evenly spaced.
related:
  - tracking
  - leading
  - typography
  - letter-spacing
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: font-kerning (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning
    type: code
  - title: Explore text properties (Figma Learn)
    url: https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: Kerning (Butterick's Practical Typography)
    url: https://practicaltypography.com/kerning.html
    type: authority
child_of: typography
contrasts_with:
  - tracking
  - letter-spacing
license: CC-BY-4.0
tags:
  - typography
---

# Kerning

## Definition

In [typography](../../terms/typography.md), kerning is the adjustment of the space between specific glyphs, usually a pair, so that they look evenly spaced.<sup>1</sup> A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), such as a letter or a digit. A font can also adjust three or more glyphs together.<sup>2</sup>

The adjustment normally comes with the font, the file that holds the shapes software uses to show text. The type designer finds the pairs that sit badly together and records how far to move each one. Most fonts hold hundreds of these pairs, and some hold thousands.<sup>3</sup> Kerning is not the same as [tracking](tracking.md), which changes the space between all the letters in a piece of text by one amount, or [letter spacing](letter-spacing.md), the name that design tools and CSS, the code that styles web pages, give the control for tracking.<sup>4</sup>

### Why it matters in design systems

Set the word "To" at a large size and look at the gap between the two letters. In most fonts the "o" sits a little under the arm of the "T", closer than its own width would put it. That small move is kerning, and it is the example given in the specification for [OpenType](../../programming-terms/fonts/opentype.md), a font format.<sup>5</sup>

A [typeface](../../programming-terms/fonts/typeface.md), the design that a set of symbols and marks shares, has spacing built in, and that spacing is meant to look even whichever letters meet. A few combinations defeat it. Pairs such as LT, VA or To look gappy and loose, and kerning is the extra adjustment made to those pairs.<sup>6</sup>

It is easy to think of kerning as hand work that a designer does to every headline. Most of it is not. It helps to name who does what:

| Who          | What they do                                                                                                                                                                                                                                                                                                                                     |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| The font     | Holds the kerning. The font lists pairs of glyphs with an adjustment for each. In OpenType the list is a [feature](../../programming-terms/fonts/opentype-features.md), a named group of instructions in the font. This one is named `kern` and is kept in [GPOS](../../programming-terms/fonts/gpos.md), the part of the font that says where glyphs are placed.<sup>7</sup> |
| Software     | Chooses whether to use what the font holds. On the web, the CSS property `font-kerning` controls the kerning that comes from the font's own data,<sup>8</sup> so it changes nothing when the font holds no kerning.<sup>9</sup>                                                                              |
| The designer | Adjusts a pair by hand now and then, for the largest type. See In practice below.                                                                                                                                                                                                                                                                |

Kerning is not only for the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). A font can hold it for any [script](../../language-terms/writing-systems-and-scripts/script.md), which is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). Fonts for the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) use the same `kern` feature for pairs of glyphs that need adjusting,<sup>10</sup> and fonts for [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) use it to set the distance between a base letter and the parts placed before or after it.<sup>11</sup>

Two limits are worth knowing. The `kern` feature is for text set in horizontal lines, and [vertical text](../../terms/vertical-text.md) has a separate feature of its own.<sup>12</sup> Kerning is also not meant for glyphs that all share one width.<sup>13</sup> Japanese text is a common case. Its characters are designed in a square box and placed with no extra space between them.<sup>14</sup> Japanese typesetting has a tightened style too, and one form of it is worked out pair by pair from the shapes of the neighbouring characters.<sup>15</sup>

For a [design system](../design-system.md), this makes kerning a font decision more than a setting. You inherit the kerning of whichever font shows the text, and that includes a [fallback font](../../programming-terms/fonts/fallback-font.md), the font software uses when the first choice cannot show a character. Good kerning in the [brand](../design-tokens/brand.md) font tells you nothing about the font that shows your Arabic or Devanagari text.

### Examples

* **A capital and a lowercase letter.** In the word "Wave", the "Wa" can show a visible gap with kerning turned off. Kerning pulls the two letters closer so the spacing reads even.
* **A letter and punctuation.** Kerning pairs are not only pairs of letters. A lowercase "r" can leave an odd gap before a comma, a colon or a full stop.<sup>16</sup>
* **Switching it off to see it.** On a web page, `font-kerning: normal` applies the kerning stored in the font<sup>17</sup> and `font-kerning: none` switches it off.<sup>18</sup> Setting the same headline both ways shows what the font's kerning is doing for you.

### Common mistake

Reaching for the letter spacing field to fix one ugly gap, with the whole word selected. Letter spacing changes every pair by the same amount,<sup>19</sup> so you fix the one pair and quietly wreck the rest of the word. Kerning is the tool for one pair, and tracking is the tool for a whole piece of text. In Figma one field does both jobs, and the selection decides which. To imitate kerning there, place the cursor between the two letters and then change the letter spacing.<sup>20</sup>

### In practice

* **Choose fonts for their kerning, script by script.** Kerning arrives with the font, so there is no [design token](../design-token.md) to set for it. Look at real words at the sizes you use, in every script the product supports, and ask someone who reads that script to judge the spacing.
* **Keep kerning switched on.** Butterick's Practical Typography, a guide to typography, says to always use it.<sup>21</sup> On the web, the `auto` setting of `font-kerning` leaves the choice to the browser, and some browsers switch kerning off for small text.<sup>22</sup>
* **Kern by hand only where the type is big.** Check the spacing, and adjust it if needed, when type is set large, such as on a poster, a wordmark or a headline.<sup>23</sup> A quick check that anyone on the team can run is to flip the text, mirrored or upside down,<sup>24</sup> or blur your eyes until you stop reading words.<sup>25</sup> Your brain switches from reading to seeing shapes, and uneven spacing pops out. A hand adjustment stays where you made it. It is not in the font, so the same pair in the next headline is untouched, which is why hand kerning belongs on a logo and not on running text.

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Brand](../design-tokens/brand.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Character](../../programming-terms/text-in-software/character.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tracking](tracking.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Typography](./)

### Further reading

* Code & specs: [font-kerning (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Kerning (Butterick's Practical Typography)](https://practicaltypography.com/kerning.html)

### Sources

1. "Kerning is the adjustment of specific pairs of letters to improve spacing and fit" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
2. "lookups for this feature can apply to runs of more than two glyphs" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
3. "Most fonts come with hundreds and sometimes thousands of kerning pairs inserted by the font designer" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
4. "It’s distinct from letterspacing, which affects all pairs" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
5. "The o is shifted closer to the T in the combination" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
6. "The built-in spacing of a typeface is intended to produce an even texture in any letter combination. Certain combinations, like LT, VA or To tend to look gappy and loose with the default built-in spacing. Kerning is an additional adjustment to those problem pairs that corrects the excess or inadequate space" - Glossary: Kerning, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
7. "The font adjusts metrics for pairs of glyphs (GPOS lookup type 2 or 8, xPlacement, xAdvance, yPlacement and yAdvance)" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
8. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
9. "For fonts that do not include kerning data, this property will have no visible effect" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
10. "Apply feature 'kern' to provide pair kerning between base glyphs requiring adjustment for better typographical quality" - Developing OpenType Fonts for Arabic Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
11. "Apply feature 'kern' to adjust distances (e.g., to provide kerning between post- or pre-base elements and the base glyph)" - Developing OpenType Fonts for Devanagari Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
12. "This feature is not intended for use in vertical text layout. See the 'vkrn' feature for vertical kerning" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
13. "Kerning is the contextual adjustment of inter-glyph spacing of proportionally-spaced glyphs. It is not intended to apply to fixed-width glyphs, and to do so is an error" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
14. "In principle, characters in Japanese composition are designed in a square box and positioned without extra spacing, i.e. solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 1.4 The Structure of This Document [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#the_structure_of_this_document](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#the_structure_of_this_document)
15. "the other involves determining the amount of spacing to reduce based on the distance between the two letter faces of adjacent characters (face tsumegumi or letter face kerning, see Figure 10)" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
16. "can create odd gaps before commas, colons, and full stops" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
17. "Font kerning information stored in the font must be applied" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
18. "Font kerning information stored in the font is disabled" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
19. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
20. "To replicate kerning, place the cursor between two letters and adjust the letter spacing" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
21. "Always use kerning" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
22. "The browser determines whether font kerning should be used or not. For example, some browsers will disable kerning on small fonts" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
23. "you should always check and, if necessary, kern manually when you’re setting type at large sizes (such as for posters, wordmarks, headlines etc)" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
24. "Flip the text horizontally or vertically. This is a classic trick" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
25. "Let your eyes blur and suddenly you’re in a world of black and white shapes rather than letters" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
