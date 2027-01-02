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
updated: 2027-01-02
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

In [typography](../../terms/typography.md), kerning is the adjustment of the space between specific glyphs, usually a pair, so that the gaps between them look even.<sup>1</sup> Most fonts come with kerning, and you can switch it on or off. A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), which is one unit of text, such as a letter.

For example, look at the word "To" in large type. Every glyph has some empty room on each side, which suits most of its neighbours.<sup>2</sup> But the arm of the T leaves a gap above the "o", so the pair tends to look loose.<sup>3</sup> Kerning moves the "o" closer:<sup>4</sup>

<figure><img src="../../.gitbook/assets/kerning-on-off.png" alt="The word To, twice in large type, with an orange line down from the right end of the arm of the T. With kerning off, the whole o stands to the right of the line, with a gap. With kerning on, the left side of the o crosses the line and stands under the arm of the T."><figcaption><p>The same word in Raleway, with kerning off and on. The line marks the end of the T. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

The type designer finds the pairs that sit badly together, often hundreds or thousands,<sup>5</sup> and stores in the font how far to move each one. You can switch this kerning on or off in several design tools, and in [CSS](../../programming-terms/css.md), the code that styles web pages.<sup>6</sup>

Kerning is not [tracking](tracking.md), which changes the space between all the characters by one amount.<sup>7</sup> In Figma, a design tool, the field [Letter spacing](letter-spacing.md) is closer to tracking. Figma's help says not to confuse it with kerning.<sup>8</sup> Kerning has a setting of its own. This comes from the makers' own pages, and we tested only the one in CSS:

| Tool or code | Where kerning is |
| --- | --- |
| Figma | In the right sidebar, under Typography, open the type settings. Then the Details tab, under "Horizontal Spacing"<sup>9</sup> |
| Canva | Advanced settings, then More settings, then the Advanced tab. Kerning can be on or off<sup>10</sup> |
| Sketch | The Kern options in the Text menu.<sup>11</sup> Its help does not say what each one changes, so try them on one word |
| Adobe InDesign and Illustrator | The kerning field. Metrics uses the kerning in the font, Optical goes by the shapes of the characters, and 0 is off.<sup>12</sup> <sup>13</sup> The help of InDesign says that Optical is designed for Latin letters<sup>12</sup> |
| CSS | The property `font-kerning`: `normal` is on,<sup>14</sup> `none` is off, and with `auto` the browser decides<sup>15</sup> |

The design tool Penpot is not in the table. Its help calls letter spacing "also known as kerning", and we found no other setting for it there.<sup>16</sup> In SwiftUI, Apple's code for apps, `kerning` also changes the space between all the characters, as tracking does.<sup>17</sup>

To see what kerning does, look at a word with kerning on and off. [Alegreya](https://fonts.google.com/specimen/Alegreya) is a free font with kerning. The preview on its page cannot switch it off, so try this:<sup>18</sup>

1. On that page, select "Get font". If a tip opens, select "Get font" again. Then select "Download all", and open the zip file.
2. Drag `Alegreya-VariableFont_wght.ttf`, and not the file with Italic in its name, onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Tester", select the text, and type To AVATAR in its place.
4. Select the button beside `kern` twice, so that it says "Off". Some gaps grow, such as the one between the T and the o.

Then ask a developer for the font file that your website loads, and test it in the same way. Type several words from your product, in each language that the font is for. If a gap changes, the font has kerning for that pair, and maybe not for others: Raleway has it for To, and not for the Vietnamese Tế.<sup>19</sup> So set the button back to "Default", and look at the words with somebody who reads the language, also when no gap changed or there is no button. If they look evenly spaced, you can keep the font. If they do not, try another one. A font can also keep its kerning in another feature, a named instruction in the font, which stays on in this test, as some do for scripts such as [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), [Bengali](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) and Khmer (see "[Do and don't](#do-and-dont)").

In an [OpenType](../../programming-terms/fonts/opentype.md) font, kerning is usually a [feature](../../programming-terms/fonts/opentype-features.md) named `kern`, in the part of the font that says where glyphs go, called [GPOS](../../programming-terms/fonts/gpos.md).<sup>20</sup>

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md), such as the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). A font can hold kerning for many scripts, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md),<sup>21</sup> Devanagari<sup>22</sup> and those of Japanese.<sup>23</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), kerning is part of typography, and is related to the [typefaces](../../programming-terms/fonts/typeface.md) and fonts your product uses, and to its languages. It matters because most kerning comes with the font, so a new font can change how evenly your words are spaced on every screen. One typeface may not work for all your languages, so the typeface may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. Each typeface brings its own kerning, if it has any, and your team usually only saves whether it is on or off. So your team has to decide whether a font spaces real words evenly enough, in each language, before it says yes to that font. Then a word in a large headline looks like one word, with no gap that catches the eye.

Think of a large headline on your home page, with the word "To" in it. Then your [brand](../design-tokens/brand.md) changes its typeface from Raleway to Open Sans. In Raleway, the "o" moves a little closer to the "T". The Open Sans that we tested, from Google Fonts, had no kerning in its file, so the "o" stayed where it was.<sup>24</sup> Now there can be a gap that catches the eye.

The design and the website can also disagree, because each has its own kerning setting. So your team checks that they match:

1. **The designer writes the setting down.** Beside each [text style](../design-systems/text-style.md), write "kerning on" or "kerning off". Figma's help says that a text style can hold OpenType features, and kerning is one of them.<sup>25</sup>
2. **The developer sets the same in CSS,** for that text style: `font-kerning: normal` for on, or `none` for off. The line goes below `font` in the same rule, because the short property `font` sets kerning back to `auto`.<sup>26</sup>
3. **The designer reads the setting on the finished page,** alone, in Chrome or Firefox. Right-click a word in this text style, and select Inspect.<sup>27</sup> Open the tab Computed, and type `kern` in the search field below this tab. If nothing shows, tick "Show all" in Chrome, or "Browser styles" in Firefox. You see one or two lines:<sup>28</sup>

| What you see | What it means |
| --- | --- |
| `font-kerning` is `normal` | On |
| `font-kerning` is `none` | Off |
| `font-kerning` is `auto` | Nobody set it for this text, or `font` set it back. The browser decides, so ask the developer to set it |
| Also `font-feature-settings`, with `"kern"` in it | This line wins: `"kern"` is on, and `"kern" 0` is off |

The website can still load a file of the font without its kerning. So ask the developer to test that file too.

### Do and don't

| Do | Don't |
| --- | --- |
| Before you choose a font, look at real words at the sizes you use, in every language the product supports, with somebody who reads it. Ask: "Is there a gap in a word that should not be there?" If there is, try another font. | Judge every script by the on and off test. A font for a script such as Devanagari, Bengali or Khmer can keep its kerning in another feature, `dist`, which stays on.<sup>29</sup> |
| Keep kerning turned on. Butterick's Practical Typography, a style guide, says to always use it.<sup>30</sup> In a column of numbers, turn it off, because in some fonts it moves [digits](../../language-terms/writing-systems-and-scripts/digit.md) out of line.<sup>31</sup> See [figure styles](figure-styles.md). | Leave it to the browser. MDN, a guide for web developers, says that with `auto` some browsers turn it off for small text, because there it could make text harder to read. Chrome and Firefox did not in our test.<sup>32</sup> |
| After a change of font, look at your largest headlines again. Adjust a pair by hand when type is very large, such as in a logo or on a poster.<sup>33</sup> Use a tool with a kerning field, such as Adobe Illustrator. | Adjust paragraphs by hand. The kerning that comes with most well-designed fonts is fine for smaller text,<sup>34</sup> and a change by hand is not saved in the font. |

### Common mistake

**Using letter spacing to fix one ugly gap.** A designer selects the word and makes the letter spacing smaller. That changes every pair by the same amount,<sup>35</sup> so it fixes the one pair and wrecks the rest of the word. Check that kerning is on. If real words still look uneven, try another font.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose or change a font: does its kerning come with it? (7)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. A new brand typeface has its own kerning, so look at the largest headlines again
* [Design system](../design-system.md): a team that chooses its fonts also chooses the kerning, because the kerning is stored in them
* [Design token](../design-token.md): a named design decision that tools and code share. No token can add kerning to a font that has none
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font software uses when the main one cannot show the text. There is no kerning between its letters and those of your main font, so the gaps beside them can look uneven
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. It also holds the kerning pairs, if somebody added them
* [Theme](../theme.md): the styling decisions for one context, such as a language. It can give a language another typeface, with other kerning, so look at real words in that language
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. The gaps between the symbols are part of how it looks, so compare the gaps before you choose a typeface

</details>

<details>

<summary>To add a language: is there kerning for its script? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): fonts can hold kerning for Arabic. Look at real Arabic words, because good kerning in Latin letters says nothing about them
* [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md): a font for it can keep its kerning in the feature `dist`, which stays on. So a test that switches kerning off can show no difference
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

<summary>To make the design and the website match: who sets the kerning, and where? (4)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. Its `font-kerning` property can turn the kerning named `kern` in a font on or off, and it cannot add kerning to a font that has none
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. In a column of digits, turn kerning off, because in some fonts it moves them out of line
* [Figure styles](figure-styles.md): different designs for digits. In a column of prices, turn kerning off in the design and in the code, because in some fonts it moves digits out of line
* [Text style](../design-systems/text-style.md): text settings with one name. Write down beside it whether kerning is on, so that the developer can set the same in the code

</details>

<details>

<summary>To fix the space between characters: one pair, or all of them? (2)</summary>

* [Letter spacing](letter-spacing.md): the space between all the characters, and the name of the setting for it in Figma and CSS. It is closer to tracking, so do not use it to fix one pair
* [Tracking](tracking.md): a change to the space between all the characters, by the same amount. It cannot fix one uneven pair without changing the others

</details>

<details>

<summary>Backlinks: 23 pages that link to Kerning</summary>

**Typography (4):** [Figure styles](figure-styles.md) · [Letter spacing](letter-spacing.md) · [Small caps](small-caps.md) · [Tracking](tracking.md)

**Writing systems & script terms (12):** [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Font terms (5):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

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
7. "It’s distinct from letterspacing, which affects all pairs" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
8. "This is not to be confused with kerning, which refers to the process of adjusting space between individual characters in a typeface" - Explore text properties, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
9. "Use horizontal spacing, like kerning and kerning pairs, to change the spacing between characters" - Use OpenType features, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
10. "Under Typography, toggle Kerning and Ligatures on or off" - Format text, Canva Help Center, read 30 December 2026 [https://www.canva.com/help/format-text/](https://www.canva.com/help/format-text/)
11. "Kern, Ligature and Baseline options" - Text, Sketch documentation, read 30 December 2026 [https://www.sketch.com/docs/designing/text/](https://www.sketch.com/docs/designing/text/)
12. "Metrics kerning uses kern pairs built into most fonts", "Optical kerning adjusts spacing based on the shape of adjacent characters rather than predefined font data", "Optical kerning, designed for Roman glyphs" and "To disable metrics kerning, set the kerning value to 0" - About kerning and tracking, Adobe InDesign help, read 2 January 2027 [https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html](https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html)
13. "Metrics kerning uses the font's built-in values", "Optical kerning adjusts spacing based on character shapes" and "To turn off kerning for selected characters, set the Kerning value to 0" - Adjust line and character spacing, Adobe Illustrator help, read 30 December 2026 [https://helpx.adobe.com/illustrator/desktop/design-with-text/edit-format-text/adjust-line-and-character-spacing.html](https://helpx.adobe.com/illustrator/desktop/design-with-text/edit-format-text/adjust-line-and-character-spacing.html)
14. "Font kerning information stored in the font must be applied" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
15. "The browser determines whether font kerning should be used or not. For example, some browsers will disable kerning on small fonts, since applying it could harm the readability of text" - font-kerning, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning)
16. "Letter Spacing, also known as kerning, defines the horizontal distance between individual characters" - Design Tokens, Penpot user guide, read 30 December 2026 [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
17. "Sets the spacing, or kerning, between characters" and "Use positive kerning to widen the spacing between characters" - kerning(_:), SwiftUI, Apple Developer Documentation, read 2 January 2027 [https://developer.apple.com/documentation/swiftui/text/kerning%28_:%29](https://developer.apple.com/documentation/swiftui/text/kerning%28_:%29). In our own test, January 2027, in SwiftUI on a Mac, a kerning of 8 and a tracking of 8 made SETTINGS equally wide. In "raffle" in Hoefler Text at 60 points, the ffl stayed one shape with a kerning of 3, and came apart with a tracking of 3
18. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Alegreya, version 2.009, and Wakamai Fondue. To AVATAR was 328.8px wide with the button at "Default" and at "On", and 342.8px at "Off". Its page on Google Fonts has no switch for features. The licence of Alegreya is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/alegreya](https://github.com/google/fonts/tree/main/ofl/alegreya). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/)
19. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, at 100px with `font-kerning: normal` and then `none`. To got narrower in Raleway, Lora, Arial, Times New Roman and Verdana, and Tế did not. In Inter, Roboto, EB Garamond, Source Sans 3, Vollkorn and Noto Sans, both got narrower
20. "The font adjusts metrics for pairs of glyphs (GPOS lookup type 2 or 8, xPlacement, xAdvance, yPlacement and yAdvance)" - Registered features, k-o: Tag 'kern' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#tag-kern)
21. "Apply feature 'kern' to provide pair kerning between base glyphs requiring adjustment for better typographical quality" - Developing OpenType Fonts for Arabic Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
22. "Apply feature 'kern' to adjust distances (e.g., to provide kerning between post- or pre-base elements and the base glyph)" - Developing OpenType Fonts for Devanagari Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
23. "the 'apkn' feature then shifts these glyphs closer together in the combination “アノ”" - Registered features, a-e: Tag 'apkn' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-apkn](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-apkn)
24. Our own test, December 2026: the word To in Raleway and in Open Sans, both from Google Fonts, in Chrome 159 and Firefox 162 on a Mac. At 60px with `font-kerning: normal` and then `none`, Raleway was 65.6 and 72.3 pixels wide, and Open Sans was 69.1 both times. The Open Sans font file in the [Google Fonts repository](https://github.com/google/fonts/tree/main/ofl/opensans) has no `kern` feature and no `kern` table
25. A table of the text properties that a text style can hold. It has a tick beside "OpenType features" - Create and apply text styles, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)
26. Our own test, December 2026: the word To in Raleway at 100px, in Chrome 159 and Firefox 162 on a Mac. With `font-kerning: none` below `font` in the same rule, it was 120.5px wide, so kerning was off. With the same line above `font`, or only on the element around it, it was 109.3px, so kerning was on
27. "right-click an element on a page and select Inspect" - Open Chrome DevTools, Chrome for Developers [https://developer.chrome.com/docs/devtools/open](https://developer.chrome.com/docs/devtools/open) ; "Typing in the search box performs a live filtering of the list" - Examine and edit CSS, Firefox Source Docs [https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html)
28. Our own test, 30 December 2026, in the inspectors of Chrome 159 and Firefox 162 on a Mac: nine versions of the word To in Verdana, with `kern` in the search field. Both showed the same values. With `"kern" 0` beside `font-kerning: normal`, the kerning was off, and with `"kern" 1` beside `none`, it was on. Letter spacing changed nothing in what they showed
29. "the feature ‘dist’ can be used in the same way as the ‘kern’ feature" and "it does not rely on the application to enable kerning" - Developing OpenType Fonts for Devanagari Script, Microsoft Learn [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari) ; "Used for Indic or other Brahmi-derived scripts" - Registered features, a-e: Tag 'dist' (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-dist](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-dist)
30. "Always use kerning" - Kerning, Butterick's Practical Typography [https://practicaltypography.com/kerning.html](https://practicaltypography.com/kerning.html)
31. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, at a font size of 16px. In Arial, 8,000.00 was 62px wide and 1,111.11 was 59px, with and without `font-variant-numeric: tabular-nums`. With `font-kerning: none`, both were 62px. In the font file, all ten digits have the same width. The two amounts behaved in the same way in Times New Roman and Palatino
32. Our own test, December 2026: the word To, ten times, in Raleway, in Chrome 159 and Firefox 162 on a Mac, at 8, 10, 12, 14, 16, 24 and 60px. With `font-kerning: auto` it was as wide as with `normal` at every size, and narrower than with `none`
33. "you should always check and, if necessary, kern manually when you’re setting type at large sizes (such as for posters, wordmarks, headlines etc)" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
34. "Most well-designed typefaces (especially those from foundries that spend time on spacing, like Pangram Pangram) include kerning pairs that cover common scenarios, and should be completely fine for smaller copy sizes" - Kerning Basics, Pangram Pangram Foundry [https://pangrampangram.com/blogs/journal/kerning-basics](https://pangrampangram.com/blogs/journal/kerning-basics)
35. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
