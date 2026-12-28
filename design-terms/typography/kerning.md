---
term: Kerning
slug: kerning
aliases: []
level: intermediate
depth: deep
summary: In typography, kerning is the adjustment of the space between specific glyphs, usually a pair, so that they look evenly spaced.
related:
  - tracking
  - typography
  - letter-spacing
status: voice-passed
updated: 2026-12-28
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

For example, look at the word "To" in large type. Without kerning, the pair tends to look gappy and loose.<sup>3</sup> With it, the "o" moves closer to the "T".<sup>4</sup>

Kerning is not [tracking](tracking.md), which changes the space between all the characters by one amount.<sup>5</sup> Tracking is a setting that somebody chooses. Most kerning is already in the font:

| Who | What they do |
| --- | --- |
| The type designer | Finds the pairs that sit badly together, and stores how far to move each one. Most fonts hold hundreds of these pairs, and some hold thousands.<sup>6</sup> In [OpenType](../../programming-terms/fonts/opentype.md), a font file format, they usually belong to a [feature](../../programming-terms/fonts/opentype-features.md) named `kern`, in [GPOS](../../programming-terms/fonts/gpos.md), the part of the font that says where glyphs go.<sup>7</sup> An older font can keep them in a separate table, also named `kern`.<sup>8</sup> |
| Software | Uses the pairs, or not. Some tools can work out spacing of their own instead, as Adobe InDesign does with its Optical setting.<sup>9</sup> In CSS, the code that styles web pages, the property is `font-kerning`.<sup>10</sup> It changes nothing in a font that holds no kerning.<sup>11</sup> |
| The designer | Chooses the font, and adjusts a pair by hand now and then in very large type. |

### Why it matters in design systems

In a [design system](../design-system.md), kerning is a part of the typeface, on the typography side. The type designer makes it together with the letters, and it reaches the code as data inside the font file. So a new font can change the kerning when nobody touched a setting. Pay attention to it when the [typeface](../../programming-terms/fonts/typeface.md) changes, when a second font shows part of the text, and when type is set large.

Think of an English headline on a home page. With good kerning, nobody notices the gaps between its letters. Then the [brand](../design-tokens/brand.md) changes its typeface from Raleway to Open Sans. In Raleway, the "o" of "To" moves about 7 pixels closer to the "T" when the text is 60 pixels in size. In December 2026, the Open Sans on Google Fonts had no kerning in its file, so there the "o" did not move.<sup>12</sup> The same headline can now have a gap that catches the eye. The size, the tracking and the words are the same as before.

The kerning can also change inside one page. When the main font has no shape for a character, software shows it in a [fallback font](../../programming-terms/fonts/fallback-font.md), and that font brings its own kerning. Kerning works between glyphs of the same font. So when the fallback font shows one letter inside a word, that letter has no kerning with the letters beside it.<sup>13</sup>

When a new [language](../../language-terms/linguistics/language.md) uses another script, check the kerning again. A font can hold kerning for many [scripts](../../language-terms/writing-systems-and-scripts/script.md), the sets of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) that languages are written with, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md)<sup>14</sup> and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md).<sup>15</sup> But good kerning in the [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) letters of a brand font tells you nothing about the font that shows your Arabic text. The space between characters can also start from another idea. Japanese characters, for example, are designed in a square box and normally placed with no extra space between them.<sup>16</sup> For [vertical text](../../terms/vertical-text.md), which runs from top to bottom, a font can hold a separate kerning feature.<sup>17</sup>

So a team chooses the kerning of its design system when it chooses the fonts. There is no [design token](../design-token.md), a named design decision that tools and code share, that can add pairs to a font that has none. A team looks at real words in each language before it says yes to a font, and looks at its largest headlines again after every change of font.

### Do and don't

| Do | Don't |
| --- | --- |
| Look at the kerning before you choose a font. Set real words at the sizes you use, in every language the product supports, and ask somebody who reads that language. | Judge a font by its Latin letters alone. |
| Keep kerning turned on. Butterick's Practical Typography, a style guide, says to always use it.<sup>18</sup> In CSS, `font-kerning: normal` applies the kerning in the font.<sup>19</sup> | Assume that it is on. With the `auto` setting the browser decides, and some browsers turn it off for small text.<sup>20</sup> |
| Adjust a pair by hand when type is very large, such as in a logo or on a poster.<sup>21</sup> To find an uneven gap, flip the text upside down,<sup>22</sup> so that you see shapes and not words. | Adjust paragraphs by hand. The kerning that comes with most well-designed fonts is fine for smaller text,<sup>23</sup> and a change by hand is not saved in the font. |

### Common mistake

**Fixing one ugly gap with the whole word selected.** Tracking changes every pair by the same amount,<sup>24</sup> so you fix the one pair and wreck the rest of the word. In Figma one field, Letter spacing, does both jobs, and the selection decides which. To adjust one pair, place the cursor between the two characters and then change the letter spacing.<sup>25</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose or change a font: does its kerning come with it? (6)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. A new brand typeface has its own kerning, so look at the largest headlines again
* [Design system](../design-system.md): a team that chooses its fonts also chooses the kerning, because the kerning is stored in them
* [Design token](../design-token.md): a named design decision that tools and code share. No token can add kerning to a font that has none
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font software uses when the main one cannot show the text. It brings its own kerning, so the gaps can look different
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. It also holds the kerning pairs, if somebody added them
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. The gaps between the symbols are part of how it looks, so compare the gaps before you choose a typeface

</details>

<details>

<summary>To add a language: is there kerning for its script? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): fonts can hold kerning for Arabic. Look at real Arabic words, because good kerning in Latin letters says nothing about them
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): fonts can use kerning to set the distance between a base symbol and the parts before or after it
* [Language](../../language-terms/linguistics/language.md): text in a new language may be shown in another font, with other kerning
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): letters usually stand apart, so an uneven gap in a pair such as To is easy to see
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Check the kerning with words from each language that the product supports
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Kerning is there for the pairs of glyphs that sit badly together
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom. It has a separate feature for kerning in the font

</details>

<details>

<summary>To find it in a font or in code: what is it called there? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Kerning moves the shapes on the screen, and the characters in the text stay the same
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Kerning is stored for pairs of glyphs
* [GPOS](../../programming-terms/fonts/gpos.md): the part of a font that says where glyphs go. The kerning of an OpenType font can be kept there
* [OpenType](../../programming-terms/fonts/opentype.md): a font file format. It names its kerning feature `kern`
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. Kerning is one of them, and it is usually turned on

</details>

<details>

<summary>To fix the space between characters: one pair, or all of them? (2)</summary>

* [Letter spacing](letter-spacing.md): the field in Figma that also does kerning, when the cursor is between two characters
* [Tracking](tracking.md): a change to the space between all the characters, by the same amount. It cannot fix one uneven pair without changing the others

</details>

<details>

<summary>Backlinks: 19 pages that link to Kerning</summary>

**Typography (2):** [Letter spacing](letter-spacing.md) · [Tracking](tracking.md)

**Writing systems & script terms (11):** [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Font terms (4):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-kerning (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Kerning (Butterick's Practical Typography)](https://practicaltypography.com/kerning.html)

## Cited sources

1. "Kerning is the adjustment of specific pairs of letters to improve spacing and fit" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
2. "lookups for this feature can apply to runs of more than two glyphs" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
3. "The built-in spacing of a typeface is intended to produce an even texture in any letter combination. Certain combinations, like LT, VA or To tend to look gappy and loose with the default built-in spacing. Kerning is an additional adjustment to those problem pairs that corrects the excess or inadequate space" - Glossary: Kerning, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
4. "The o is shifted closer to the T in the combination" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
5. "It’s distinct from letterspacing, which affects all pairs" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
6. "Most fonts come with hundreds and sometimes thousands of kerning pairs inserted by the font designer" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
7. "The font adjusts metrics for pairs of glyphs (GPOS lookup type 2 or 8, xPlacement, xAdvance, yPlacement and yAdvance)" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
8. "If a 'kern' table present but no GPOS table is present in the font, then an OpenType Layout engine should apply the 'kern' table to the text" - Recommendations for OpenType fonts, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
9. "it applies a patented spacing algorithm that guesses what the width and kerning of every character should be" - Metrics vs. optical spacing, Butterick's Practical Typography [https://practicaltypography.com/metrics-vs-optical-spacing.html](https://practicaltypography.com/metrics-vs-optical-spacing.html)
10. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
11. "For fonts that do not include kerning data, this property will have no visible effect" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
12. Our own test, December 2026: the word To in Raleway and in Open Sans, both from Google Fonts, in Chrome 159 and Firefox 162 on a Mac. At 60px with `font-kerning: normal` and then `none`, Raleway was 65.6 and 72.3 pixels wide, and Open Sans was 69.1 both times. The Open Sans font file in the [Google Fonts repository](https://github.com/google/fonts/tree/main/ofl/opensans) has no `kern` feature and no `kern` table
13. Our own test, December 2026: a T in the font Inter beside an o in the font Lora, in Chrome 159 and Firefox 162 on a Mac. Together they were as wide as the two letters measured alone. With both letters in Inter, they moved closer together
14. "Apply feature 'kern' to provide pair kerning between base glyphs requiring adjustment for better typographical quality" - Developing OpenType Fonts for Arabic Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
15. "Apply feature 'kern' to adjust distances (e.g., to provide kerning between post- or pre-base elements and the base glyph)" - Developing OpenType Fonts for Devanagari Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
16. "In principle, characters in Japanese composition are designed in a square box and positioned without extra spacing, i.e. solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 1.4 The Structure of This Document [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#the_structure_of_this_document](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#the_structure_of_this_document)
17. "This feature is not intended for use in vertical text layout. See the 'vkrn' feature for vertical kerning" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
18. "Always use kerning" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
19. "Font kerning information stored in the font must be applied" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
20. "The browser determines whether font kerning should be used or not. For example, some browsers will disable kerning on small fonts" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
21. "you should always check and, if necessary, kern manually when you’re setting type at large sizes (such as for posters, wordmarks, headlines etc)" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
22. "Flip the text horizontally or vertically. This is a classic trick" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
23. "Most well-designed typefaces (especially those from foundries that spend time on spacing, like Pangram Pangram) include kerning pairs that cover common scenarios, and should be completely fine for smaller copy sizes" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
24. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
25. "To replicate kerning, place the cursor between two letters and adjust the letter spacing" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
