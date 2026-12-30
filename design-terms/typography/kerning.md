---
term: Kerning
slug: kerning
aliases: []
level: intermediate
depth: deep
summary: In typography, kerning is the adjustment of the space between specific glyphs, usually a pair, so that the gaps between them look even.
related:
  - tracking
  - typography
  - letter-spacing
status: voice-passed
updated: 2026-12-30
contributors:
  - sam-gordashko
further_reading:
  - title: font-kerning (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning
    type: code
  - title: Use OpenType features (Figma Learn)
    url: https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features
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

In [typography](../../terms/typography.md), kerning is the adjustment of the space between specific glyphs, usually a pair, so that the gaps between them look even.<sup>1</sup> A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), which is one unit of text, such as a letter.

For example, look at the word "To" in large type. Every glyph has some empty room on each side, which suits most of its neighbours.<sup>2</sup> But the arm of the T leaves a gap above the "o", so the pair tends to look loose.<sup>3</sup> Kerning moves the "o" closer:<sup>4</sup>

<figure><img src="../../.gitbook/assets/kerning-on-off.png" alt="The word To, twice in large type, with an orange line down from the right end of the arm of the T. With kerning off, the whole o stands to the right of the line, with a gap. With kerning on, the left side of the o crosses the line and stands under the arm of the T."><figcaption><p>The same word in Raleway, with kerning off and on. The line marks the end of the T. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Most kerning is already in the font. The type designer finds the pairs that sit badly together, often hundreds or thousands,<sup>5</sup> and stores how far to move each one. You choose the font, and you can switch its kerning on or off: in several design tools, and in [CSS](../../programming-terms/css.md), the code that styles web pages.<sup>6</sup> The switch changes nothing in a font with no kerning.<sup>7</sup>

Kerning is not [tracking](tracking.md), which changes the space between all the characters by one amount.<sup>8</sup> In Figma, a design tool, the field [Letter spacing](letter-spacing.md) is closer to tracking. Figma's help says not to confuse it with kerning.<sup>9</sup> Kerning has a setting of its own:

| Tool or code | Where kerning is |
| --- | --- |
| Figma | In the type settings, on the Details tab, under horizontal spacing<sup>10</sup> |
| Canva | Advanced settings, then More settings, then the Advanced tab. Kerning can be on or off<sup>11</sup> |
| Sketch | The Kern options in the Text menu<sup>12</sup> |
| Adobe InDesign and Illustrator | The kerning field. Metrics uses the kerning in the font, Optical goes by the shapes of the characters, and 0 is off<sup>13</sup> <sup>14</sup> |
| CSS | The property `font-kerning`: `normal` is on,<sup>15</sup> `none` is off, and with `auto` the browser decides<sup>16</sup> |

To see whether your font has kerning, try one of these:

* **In Figma,** open the type settings. Figma's help says that a feature the font does not have is grey.<sup>17</sup>
* **In a browser,** a developer shows the same word twice, with `font-kerning` set to `normal` and to `none`. For a font with Latin letters, use words such as "To" and "AVATAR". If nothing moves, the font has no kerning for those words that this property can turn on. "To" moved in nine of the ten fonts we tested.<sup>18</sup>

In an [OpenType](../../programming-terms/fonts/opentype.md) font, kerning is usually a [feature](../../programming-terms/fonts/opentype-features.md) named `kern`, in the part of the font that says where glyphs go, called [GPOS](../../programming-terms/fonts/gpos.md).<sup>19</sup> It can also move three or more glyphs together.<sup>20</sup>

The kerning in a font works only between its own glyphs. So in a browser, two letters in different fonts have no kerning between them.<sup>21</sup>

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md), such as the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) for English and French. A font can hold kerning for many scripts, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md)<sup>22</sup> and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md).<sup>23</sup> A font can hold kerning for Japanese too,<sup>24</sup> although its characters are designed in squares that stand side by side.<sup>25</sup> [Vertical text](../../terms/vertical-text.md) can have its own kerning.<sup>26</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), kerning is part of typography, and is related to the [typefaces](../../programming-terms/fonts/typeface.md) and fonts your product uses, and to its languages. It matters because most kerning comes with the font, so a new font can change how evenly your words are spaced on every screen, even when nobody touches a setting. So your team has to decide whether a font spaces real words evenly enough, in each language, before it says yes to that font. Then a word in a large headline looks like one word, with no gap that catches the eye.

Think of a large headline on your home page, with the word "To" in it. Then your [brand](../design-tokens/brand.md) changes its typeface from Raleway to Open Sans. In Raleway, the "o" moves a little closer to the "T". The Open Sans that we tested, from Google Fonts, had no kerning in its file, so the "o" stayed where it was.<sup>27</sup> The words and the size are the same as before, but now there can be a gap that catches the eye.

The gap can also open in the middle of a word, where one letter comes from another font, called a [fallback font](../../programming-terms/fonts/fallback-font.md). So also look at words with letters that your font may not have, such as the `ế` in `Tiếng Việt` ("Vietnamese").

Look again when you add a language in another script. Good kerning in your Latin letters tells you nothing about the font that shows your Arabic text. You cannot fix the kerning later with a [design token](../design-token.md), because no token can add kerning to a font that has none.

The design and the website can also disagree, because each has its own kerning setting. So your team checks that they match:

1. **The designer writes the setting down.** Beside each [text style](../design-systems/text-style.md), write "kerning on" or "kerning off". Figma's help says that a text style can hold OpenType features, and kerning is one of them.<sup>28</sup>
2. **The developer sets the same in CSS,** for that text style: `font-kerning: normal` for on, or `none` for off. The line goes below `font` in the same rule, because the short property `font` sets kerning back to `auto`.<sup>29</sup>
3. **The developer tests the finished page.** Show a word that moved in your test of the font, such as "To", in the text style. Beside it, show a copy with `font-kerning: none` added. When kerning is on, the two look different. When it is off, they look the same.
4. **The designer compares** this word with the design, in the same font and at the same size. If the gap is different, look at both settings and both font files.

### Do and don't

| Do | Don't |
| --- | --- |
| Look at the kerning before you choose a font. Set real words at the sizes you use, in every language the product supports, and ask somebody who reads that language. | Judge every script by the on and off test. A Devanagari font can keep its kerning in another feature, `dist`, which stays on.<sup>30</sup> |
| Keep kerning turned on. Butterick's Practical Typography, a style guide, says to always use it.<sup>31</sup> In a column of numbers, turn it off, because in some fonts it moves digits out of line.<sup>32</sup> The page on [figure styles](figure-styles.md) says how to test it. | Leave it to the browser. MDN, a guide for web developers, says that with `auto` some browsers turn kerning off for small text. In our test, Chrome and Firefox kept it on.<sup>33</sup> |
| After a change of font, look at your largest headlines again. Adjust a pair by hand when type is very large, such as in a logo or on a poster.<sup>34</sup> To find an uneven gap, flip the text upside down,<sup>35</sup> so that you see shapes and not words. | Adjust paragraphs by hand. The kerning that comes with most well-designed fonts is fine for smaller text,<sup>36</sup> and a change by hand is not saved in the font. |

### Common mistake

**Using letter spacing to fix one ugly gap.** A designer selects the word and makes the letter spacing smaller. That changes every pair by the same amount,<sup>37</sup> so it fixes the one pair and wrecks the rest of the word. First check that kerning is on. If it is on and real words still look uneven, try another font.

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
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Check the kerning with words from each language that the product supports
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

<summary>To make the design and the website match: who sets the kerning, and where? (3)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. Its `font-kerning` property can turn the kerning named `kern` in a font on or off, and it cannot add kerning to a font that has none
* [Figure styles](figure-styles.md): different designs for digits. In a column of prices, turn kerning off in the design and in the code, because in some fonts it moves digits out of line
* [Text style](../design-systems/text-style.md): text settings with one name. Write down beside it whether kerning is on, so that the developer can set the same in the code

</details>

<details>

<summary>To fix the space between characters: one pair, or all of them? (2)</summary>

* [Letter spacing](letter-spacing.md): the space between all the characters, and the name of the setting for it in Figma and CSS. It is closer to tracking, so do not use it to fix one pair
* [Tracking](tracking.md): a change to the space between all the characters, by the same amount. It cannot fix one uneven pair without changing the others

</details>

<details>

<summary>Backlinks: 20 pages that link to Kerning</summary>

**Typography (3):** [Figure styles](figure-styles.md) · [Letter spacing](letter-spacing.md) · [Tracking](tracking.md)

**Writing systems & script terms (11):** [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Font terms (4):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-kerning (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
* Design tools: [Use OpenType features (Figma Learn)](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
* Foundations: [Kerning (Butterick's Practical Typography)](https://practicaltypography.com/kerning.html)

## Cited sources

1. "Kerning is the adjustment of specific pairs of letters to improve spacing and fit" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
2. "The built-in spacing of a typeface is intended to produce an even texture in any letter combination" and "Kerning is an additional adjustment to those problem pairs that corrects the excess or inadequate space" - Glossary: Kerning, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
3. "Certain combinations, like LT, VA or To tend to look gappy and loose with the default built-in spacing" - Glossary: Kerning, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
4. "The o is shifted closer to the T in the combination" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
5. "Most fonts come with hundreds and sometimes thousands of kerning pairs inserted by the font designer" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
6. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
7. "For fonts that do not include kerning data, this property will have no visible effect" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
8. "It’s distinct from letterspacing, which affects all pairs" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
9. "This is not to be confused with kerning, which refers to the process of adjusting space between individual characters in a typeface" - Explore text properties, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
10. "Use horizontal spacing, like kerning and kerning pairs, to change the spacing between characters" - Use OpenType features, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
11. "Under Typography, toggle Kerning and Ligatures on or off" - Format text, Canva Help Center, read 30 December 2026 [https://www.canva.com/help/format-text/](https://www.canva.com/help/format-text/)
12. "Kern, Ligature and Baseline options" - Text, Sketch documentation, read 30 December 2026 [https://www.sketch.com/docs/designing/text/](https://www.sketch.com/docs/designing/text/)
13. "Metrics kerning uses kern pairs built into most fonts", "Optical kerning adjusts spacing based on the shape of adjacent characters rather than predefined font data" and "To disable metrics kerning, set the kerning value to 0" - About kerning and tracking, Adobe InDesign help, read 30 December 2026 [https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html](https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html)
14. "Metrics kerning uses the font's built-in values", "Optical kerning adjusts spacing based on character shapes" and "To turn off kerning for selected characters, set the Kerning value to 0" - Adjust line and character spacing, Adobe Illustrator help, read 30 December 2026 [https://helpx.adobe.com/illustrator/desktop/design-with-text/edit-format-text/adjust-line-and-character-spacing.html](https://helpx.adobe.com/illustrator/desktop/design-with-text/edit-format-text/adjust-line-and-character-spacing.html)
15. "Font kerning information stored in the font must be applied" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
16. "The browser determines whether font kerning should be used or not. For example, some browsers will disable kerning on small fonts" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
17. "If a font doesn't support a specific OpenType feature, it will be greyed out in the menu" - Use OpenType features, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
18. Our own test, December 2026: the word To in ten fonts from Google Fonts, in Chrome 159 and Firefox 162 on a Mac, with `font-kerning: normal` and then `none`. It got wider with `none` in Raleway, Lato, Inter, Figtree, Playfair Display, Montserrat, Roboto, Lora and Nunito Sans, and stayed the same in Open Sans
19. "The font adjusts metrics for pairs of glyphs (GPOS lookup type 2 or 8, xPlacement, xAdvance, yPlacement and yAdvance)" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
20. "lookups for this feature can apply to runs of more than two glyphs" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
21. Our own test, December 2026: a T in one font beside an o in another, in Chrome 159 and Firefox 162 on a Mac. The pairs were Inter and Lora, Raleway and Lora, Arial and Georgia, Roboto and EB Garamond, and Lato and Times New Roman. Each pair was as wide as its two letters measured alone. With both letters in the first font, they moved closer together
22. "Apply feature 'kern' to provide pair kerning between base glyphs requiring adjustment for better typographical quality" - Developing OpenType Fonts for Arabic Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
23. "Apply feature 'kern' to adjust distances (e.g., to provide kerning between post- or pre-base elements and the base glyph)" - Developing OpenType Fonts for Devanagari Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
24. "the 'apkn' feature then shifts these glyphs closer together in the combination “アノ”" - Registered features, a-e: Tag 'apkn' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-apkn](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-apkn)
25. "In principle, characters in Japanese composition are designed in a square box and positioned without extra spacing, i.e. solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 1.4 The Structure of This Document [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#the_structure_of_this_document](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#the_structure_of_this_document)
26. "This feature is not intended for use in vertical text layout. See the 'vkrn' feature for vertical kerning" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
27. Our own test, December 2026: the word To in Raleway and in Open Sans, both from Google Fonts, in Chrome 159 and Firefox 162 on a Mac. At 60px with `font-kerning: normal` and then `none`, Raleway was 65.6 and 72.3 pixels wide, and Open Sans was 69.1 both times. The Open Sans font file in the [Google Fonts repository](https://github.com/google/fonts/tree/main/ofl/opensans) has no `kern` feature and no `kern` table
28. A table of the text properties that a text style can hold. It has a tick beside "OpenType features" - Create and apply text styles, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)
29. Our own test, December 2026: the word To in Raleway at 100px, in Chrome 159 and Firefox 162 on a Mac. With `font-kerning: none` below `font` in the same rule, it was 120.5px wide, so kerning was off. With the same line above `font`, or only on the element around it, it was 109.3px, so kerning was on
30. "the feature ‘dist’ can be used in the same way as the ‘kern’ feature" and "it does not rely on the application to enable kerning" - Developing OpenType Fonts for Devanagari Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
31. "Always use kerning" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
32. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, at a font size of 16px. In Arial, `8,000.00` was 62px wide and `1,111.11` was 59px, with and without `font-variant-numeric: tabular-nums`. With `font-kerning: none`, both were 62px. In the font file, all ten digits have the same width. The two amounts behaved in the same way in Times New Roman and Palatino
33. Our own test, December 2026: the word To, ten times, in Raleway, in Chrome 159 and Firefox 162 on a Mac, at 8, 10, 12, 14, 16, 24 and 60px. With `font-kerning: auto` it was as wide as with `normal` at every size, and narrower than with `none`
34. "you should always check and, if necessary, kern manually when you’re setting type at large sizes (such as for posters, wordmarks, headlines etc)" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
35. "Flip the text horizontally or vertically. This is a classic trick" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
36. "Most well-designed typefaces (especially those from foundries that spend time on spacing, like Pangram Pangram) include kerning pairs that cover common scenarios, and should be completely fine for smaller copy sizes" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
37. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
