---
term: OpenType features
slug: opentype-features
aliases:
  - font features
  - feature tags
keywords:
  - font features
  - feature tags
level: intermediate
depth: deep
summary: "OpenType features are named groups of instructions inside a font file, each one telling software how to swap or place the font's glyphs for one purpose."
related:
  - opentype
  - gsub
  - gpos
  - ligature
child_of: opentype
status: voice-passed
updated: 2026-12-29
contributors:
  - sam-gordashko
further_reading:
  - title: OpenType fonts guide (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/OpenType_fonts
    type: code
  - title: Use OpenType features (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features
    type: design-tool
  - title: Feature Tags (Microsoft OpenType specification)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# OpenType features

## Definition

OpenType features are named groups of instructions inside a font file, each one telling software how to swap or place the font's glyphs for one purpose.<sup>1</sup>

OpenType features are one of the parts of a [font](font.md)<sup>2</sup> in the [OpenType](opentype.md) format, the most widely used one.<sup>3</sup> A font is the file that holds the shapes software uses to show text.

A [glyph](glyph.md) is the shape a font holds for a [character](../text-in-software/character.md). Each feature has a short name of four characters, called a tag, such as `liga` or `smcp`.<sup>4</sup> Some features are needed for text in a [script](../../language-terms/writing-systems-and-scripts/script.md) to be shown correctly, and others are style choices left to the designer.<sup>5</sup>

### Why it matters in design systems

Open the type settings in a design tool and you will find a list of switches with names like Ligatures, Small Caps and Stylistic Sets. Each switch turns one feature on or off. The list makes features look like a menu of extras, something to explore when a heading needs more personality.

Some of them are extras. Others are the reason a word in [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) can be read at all, and those are normally left out of the menu.

| Kind of feature      | Example                                                                                                                                    | Tag                    | Who switches it on                                                             |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------- | ------------------------------------------------------------------------------ |
| Required by a script | The Arabic letters kāf ك, tāʾ ت and bāʾ ب take their connected forms in the word كتب                                                       | `init`, `medi`, `fina` | The software. Tools are advised not to offer a switch.<sup>6</sup> |
| Required by a script | The Devanagari letters for "ka" and "ssa", with the vowel-removing [mark](../../language-terms/writing-systems-and-scripts/mark.md) between them, merge into क्ष                                       | `akhn`                 | The software. Tools are advised not to offer a switch.<sup>7</sup> |
| On to begin with     | `f` and `i` are shown as one "fi" glyph, a standard [ligature](ligature.md)                                                                | `liga`                 | The software, but you can switch it off.<sup>8</sup>                           |
| On to begin with     | [Kerning](../../design-terms/typography/kerning.md), where the gap between two particular glyphs is adjusted, so "T" and "o" sit closer in "To" | `kern`                 | The software, in most horizontal text, and you can switch it off.<sup>9</sup>  |
| Optional             | [Small caps](../../design-terms/typography/small-caps.md), where lowercase letters are shown as small capital letters                            | `smcp`                 | You. It starts off.<sup>10</sup>                                                |
| Optional             | [Tabular figures](../../design-terms/typography/figure-styles.md), where every digit takes the same width, so numbers line up in a column                                                          | `tnum`                 | You. It starts off.<sup>11</sup> In many fonts, the digits already share one width without it.<sup>12</sup>                                                |
| Optional             | Stylistic sets, which are groups of alternative glyphs the type designer has drawn                                                              | `ss01` to `ss20`       | You. They start off.<sup>13</sup>                                              |

A feature is only an instruction. The font holds it, and the software that picks and places the glyphs decides when to follow it.<sup>14</sup> For the required kind, that decision takes knowledge the font does not have. Nothing in the Arabic `init` feature says where a word begins, so the software has to work that out and then apply the feature to the right letter.<sup>15</sup> This software is called a [shaping engine](../text-shaping-and-layout/shaping-engine.md), and it is built into browsers, operating systems and design tools.

Inside the font, a feature points to instructions kept in one or both of two places. [GSUB](gsub.md) lists the glyphs to swap, and [GPOS](gpos.md) lists where to place them.<sup>16</sup> Those two entries explain how the swapping and placing work.

Designers meet features in two places. In a design tool they are the switches described above. In Figma, they are on the Details tab of the Type menu, and a feature the font does not have is greyed out.<sup>17</sup> On the web they are set in [CSS](../css.md), the code that styles web pages, and CSS offers two routes. One is a set of settings with plain names, such as `font-variant-numeric: tabular-nums` for tabular figures.<sup>18</sup> The other is `font-feature-settings`, which takes raw tags like `"tnum"` and is meant for the rare feature that has no plain-named setting.<sup>19</sup>

Whichever route you use, a feature can only do something if the font has it. Ask for tabular figures from a font without them and the web shows the text as if you had not asked. No error appears.<sup>20</sup> Small caps are one exception. When the font has none, a browser makes its own by shrinking capital letters.<sup>21</sup> A missing feature matters most in a product with several [languages](../../language-terms/linguistics/language.md), where each script is usually shown in a different font and each font has its own list of features. So prices that line up in one language may not line up in the next, and a team has to check the feature in every font it chooses.

### Common mistake

Treating every feature as a style choice. A guideline that says "OpenType features: off", or a piece of software that skips features to save time, is thinking of the optional kind. Applied to everything, the same rule takes away the connected forms of Arabic and the merged consonants of Devanagari, and the text is no longer shown correctly. The web guards against this. Browsers must keep the required and on-to-begin-with features running, even when a page sets nothing.<sup>22</sup> That rule is written for browsers. Software that shows text some other way, such as a chart, a game or an export to an image, may not follow it, so test it with real words. Write the guideline by kind. Optional features are yours to choose, and required features are not yours to switch off.

### In practice

* **Reach for the plain-named setting first.** The CSS rules ask authors to use the `font-variant` properties wherever they can and to keep `font-feature-settings` for special cases.<sup>23</sup> There is a practical reason as well. Each time you change one raw tag, you have to write out the whole list of tags again, so a feature set somewhere else is easy to drop without noticing.<sup>24</sup>
* **Check the feature in every font, not only the [brand](../../design-terms/design-tokens/brand.md) font.** A [design token](../../design-terms/design-token.md) is a named design decision that tools and code share. A token for tabular figures works in the font it was tested with. In a [fallback font](fallback-font.md), the font that software uses when your main font is not available or has no shape for a character, the token may do nothing, and nothing warns you. Test the tables and prices in each language you ship.
* **Know which scripts a feature is for.** Small caps exist for scripts that have capital and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Armenian](../../language-terms/writing-systems-and-scripts/armenian-script.md).<sup>25</sup> Arabic has no capital letters,<sup>26</sup> and neither does Devanagari,<sup>27</sup> so a "small caps" label style has nothing to work with there. Turn it off for those scripts. With the CSS value `all-small-caps`, Chrome 159 made Arabic and Hindi words smaller in our test, and Firefox 162 did not.<sup>28</sup> Then give such a style a second treatment for those scripts, and decide it on purpose.
* **Look at the normal shapes before you turn a set on.** In some fonts, a stylistic set makes the capital I and the lowercase l look alike.<sup>29</sup> The page on [legibility](../../design-terms/typography/legibility.md) explains what to check.

***

## References

**Parent:** [OpenType](opentype.md)

**Also called:**

* Font features: the name in [MDN's guide](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/OpenType_fonts) for people who build websites

### Related terms and mentions

<details>

<summary>To use a feature in a design: which does what? (5)</summary>

* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits. `tnum` makes every digit the same width, so prices line up in a column
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. The feature `kern` is usually on, but a browser may turn it off for small text
* [Legibility](../../design-terms/typography/legibility.md): how easily people can tell characters apart. A stylistic set can make the I and the l different in one font, and alike in another, so look at them first
* [Ligature](ligature.md): one glyph that stands for two or more characters. `liga` is for the standard ones, such as "fi", and you can switch it off
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters. `smcp` changes the lowercase letters, and capitals stay as they are

</details>

<details>

<summary>To add a language: which features must stay on, and which do nothing there? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its letters connect through features such as `init`, `medi` and `fina`. Leave those to the software, because the text is wrong without them
* [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md): it has capital and lowercase letters, so small caps can work, when the font has them
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): it has capital and lowercase letters. Check that the font has small caps for Cyrillic too, and not only for Latin
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): it needs features that merge consonants. It has no capital letters, so turn a small caps style off. With `all-small-caps`, Chrome 159 made the text smaller in our test
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): it has capital and lowercase letters. When the font has no small caps at all, a browser can imitate them. When it has them only for other scripts, the Greek letters may stay in lowercase
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a rule made for it, such as "features: off", breaks words in Arabic and Devanagari, so do not write one rule for every script
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Features that place marks, or that merge consonants because of a mark, have to stay on
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Some scripts need certain features to be written correctly

</details>

<details>

<summary>To find out why a feature does nothing: where do you look? (7)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): a feature can work in the brand's font and be missing from the font for another script, so test both
* [CSS](../css.md): the code that styles web pages. A new list of raw tags, such as `"tnum"`, replaces the old list, so a feature in the old one can be lost
* [Design token](../../design-terms/design-token.md): a design decision with a name. A token can ask for a feature, and nothing warns you when the font does not have it
* [Fallback font](fallback-font.md): the font software uses when the main one is not available or has no shape for a character. It has features of its own, so digits may not line up there
* [Font](font.md): the file that holds the shapes and the features. When the font does not have a feature, Figma shows its switch in grey
* [Language](../../language-terms/linguistics/language.md): each language may be shown in another font, with another list of features. So test the tables and prices in each language
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that decides when to follow a feature. A tool that skips features can break Arabic text, even with a good font

</details>

<details>

<summary>To talk to a developer: what does a feature change? (4)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. A feature changes the shape that is shown, and the stored character stays the same
* [Glyph](glyph.md): the shape a font holds for a character. A feature swaps glyphs or moves them, and does not draw new ones
* [GPOS](gpos.md): the part of a font that says where glyphs go. A feature such as `kern` points to instructions there
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. A feature such as `liga` points to instructions there

</details>

<details>

<summary>Backlinks: 39 pages that link to OpenType features</summary>

**Font terms (7):** [Fallback font](fallback-font.md) · [Font](font.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [OpenType](opentype.md)

**Writing systems & script terms (24):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (4):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Design systems (1):** [Text style](../../design-terms/design-systems/text-style.md)

**Text shaping & layout terms (2):** [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Full-width](../text-in-software/full-width.md)

</details>

### Further learning

* Code & specs: [OpenType fonts guide (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/OpenType_fonts)
* Design tools: [Use OpenType features (Figma Learn)](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
* Foundations: [Feature Tags (Microsoft OpenType specification)](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)

## Cited sources

1. "Features provide information about how to use the glyphs in a font to layout text for a script or language" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
2. "For example, an Arabic font might have a feature for substituting initial glyph forms, and a Kanji font might have a feature for positioning glyphs vertically" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
3. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
4. "All tags are four-character strings composed of a limited set of ASCII characters" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
5. "Many features expose optional capabilities that authors and typographers can choose to use at their discretion; for example, small cap forms, or kerning. But many other features are used to activate capabilities that are required for correct display of text; for example, required ligatures for Arabic script, or positioning of mark glyphs" - OpenType specification overview (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/overview](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
6. 'init': "this feature triggers substitutions that are required for correct display of cursively-connecting scripts", and "UI suggestion: Control of the feature should not generally be exposed to the user" - Registered features, f-j, OpenType specification (Microsoft); the 'fina' entry on the same page and the 'medi' entry on the k-o page use the same wording [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_fj](https://learn.microsoft.com/en-us/typography/opentype/spec/features_fj)
7. 'akhn': "the sequence Ka, Halant, Ssa should always produce the ligature Kssa", and "UI suggestion: Control of the feature should not generally be exposed to the user" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
8. 'liga': "Discretionary feature: can be applied to glyph runs based on document markup, user control or other application criteria", and "UI suggestion: This feature serves a critical function in some contexts and should be active by default" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
9. 'kern': "In most horizontal text layout, this feature should be active by default", and "when activated by default for a text run, it should be possible for users to disable it for that run" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
10. 'smcp': "This feature turns glyphs for lowercase characters into small capitals", and "UI suggestion: This feature should be off by default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
11. 'tnum': "Replaces figure glyphs set on proportional widths with corresponding glyphs set on uniform (tabular) widths", and "UI suggestion: This feature should be off by default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
12. 'tnum': "Tabular widths will generally, but not always, be the default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
13. 'ss01' to 'ss20': "Selects typographic alternatives for a set of glyphs", and "UI suggestion: These features should be off by default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
14. "In all cases, the text-processing client is responsible for applying, combining, and arbitrating among features and rendering the result" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
15. "the function of the 'init' feature is to provide initial glyph forms. Nothing in the feature’s lookup tables indicates when or where to apply this feature during text processing" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
16. "All OpenType Layout features define data for glyph substitution, glyph positioning, or both" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
17. "Click to open the Type menu and select the Details tab", and "If a font doesn't support a specific OpenType feature, it will be greyed out in the menu" - Use OpenType features (Figma Learn) [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
18. "tabular-nums Enables display of tabular numerals (OpenType feature: tnum)" - CSS Fonts Module Level 3, W3C Recommendation, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/css-fonts-3/#font-variant-numeric-prop](https://www.w3.org/TR/css-fonts-3/#font-variant-numeric-prop)
19. "It is intended as a way of providing access to font features that are not widely used but are needed for a particular use case" - CSS Fonts Module Level 3, W3C Recommendation, 6.10 Low-level font feature settings control: the font-feature-settings property [https://www.w3.org/TR/css-fonts-3/#font-feature-settings-prop](https://www.w3.org/TR/css-fonts-3/#font-feature-settings-prop)
20. "When a font lacks support for a given underlying font feature, text is simply rendered as if that font feature was not enabled" - CSS Fonts Module Level 3, W3C Recommendation, 7.2 Feature precedence [https://www.w3.org/TR/css-fonts-3/#feature-precedence](https://www.w3.org/TR/css-fonts-3/#feature-precedence)
21. "if ‘small-caps’ or ‘all-small-caps’ is specified but small-caps glyphs are not available for a given font, user agents should simulate a small-caps font" - CSS Fonts Module Level 3, W3C Recommendation, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/css-fonts-3/#font-variant-caps-prop](https://www.w3.org/TR/css-fonts-3/#font-variant-caps-prop)
22. "For OpenType fonts, user agents must enable the default features defined in the OpenType documentation for a given script and writing mode" - CSS Fonts Module Level 3, W3C Recommendation, 7.1 Default features [https://www.w3.org/TR/css-fonts-3/#default-features](https://www.w3.org/TR/css-fonts-3/#default-features)
23. "Authors should generally use ‘font-variant’ and its related subproperties whenever possible and only use this property for special cases" - CSS Fonts Module Level 3, W3C Recommendation, 6.10 Low-level font feature settings control: the font-feature-settings property [https://www.w3.org/TR/css-fonts-3/#font-feature-settings-prop](https://www.w3.org/TR/css-fonts-3/#font-feature-settings-prop)
24. "every time you want to change one of the individual features, you have to redefine the entire string" - OpenType fonts guide, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/OpenType\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/OpenType_fonts)
25. 'smcp': "Script/language sensitivity: Used for bicameral scripts (i.e. those with case differences), such as Latin, Greek, Cyrillic, and Armenian" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
26. "Arabic has no case distinction" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
27. "There is no case distinction" - Hindi orthography notes (Devanagari), Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
28. Our own test, December 2026, on a Mac. The Arabic word أخبار was 182.5px wide at a font size of 100px in Noto Sans Arabic. With `font-variant-caps: all-small-caps` it was 127.8px wide in Chrome 159 and still 182.5px in Firefox 162. The Hindi word समाचार in Noto Sans Devanagari shrank in the same way. A word in Hebrew, Thai, Chinese and Japanese gave the same result. With `font-synthesis-small-caps: none`, or with `small-caps` as the value, all the words kept their size
29. Our own test, December 2026: the full files of 19 fonts from the [Google Fonts repository](https://github.com/google/fonts), in Chrome 159 and Firefox 162 on a Mac. In Noto Sans, Nunito Sans, Public Sans, Raleway and Work Sans, the normal I and l were different, and a stylistic set made them alike, such as `"ss05"` in Raleway
