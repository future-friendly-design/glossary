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
updated: 2027-01-01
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

A [glyph](glyph.md) is a shape that a [font](font.md) holds. Tabular figures are digits that all take the same width. For example, here are the same prices with the feature for tabular figures off and on:

<figure><img src="../../.gitbook/assets/opentype-features-tabular.png" alt="Three prices, 1,111.11 and 8,000.00 and 717.17, in two columns. With tabular figures off, the 1s are narrow, so the first price is much shorter than the second and the digits do not stand under each other. With tabular figures on, every digit stands under another digit."><figcaption><p>The same prices in Figtree, with tabular figures off and on. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Nobody typed other digits. The feature swapped their glyphs, and the stored [characters](../text-in-software/character.md) stayed the same.

Each feature has a short name of four characters, called a tag, such as `tnum` for tabular figures.<sup>2</sup> The instructions themselves are in two parts of an [OpenType](opentype.md) font: [GSUB](gsub.md) holds the swaps, and [GPOS](gpos.md) holds the places.<sup>3</sup> For example, `tnum` is the name, and the other digits are listed in GSUB.

Some features are needed to write a [script](../../language-terms/writing-systems-and-scripts/script.md) correctly, and others are a style choice.<sup>4</sup> A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md).

| Kind | Example | Tag | Before you change anything |
| --- | --- | --- | --- |
| Needed by a script | The letters of the [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) word كتب connect | `init`, `medi`, `fina` | On. Tools are told not to offer a switch<sup>5</sup> |
| Needed by a script | Two [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) consonants merge into क्ष | `akhn` | On. Tools are told not to offer a switch<sup>6</sup> |
| A style choice | "f" and "i" become one shape, a [ligature](ligature.md) | `liga` | On, and you can switch it off<sup>7</sup> |
| A style choice | [Kerning](../../design-terms/typography/kerning.md): the "o" in "To" moves closer to the "T" | `kern` | On in most text, and you can switch it off<sup>8</sup> |
| A style choice | [Small caps](../../design-terms/typography/small-caps.md): lowercase letters become small capitals | `smcp` | Off<sup>9</sup> |
| A style choice | Tabular figures, one of the [figure styles](../../design-terms/typography/figure-styles.md) | `tnum` | Off.<sup>10</sup> In some fonts, all digits have one width anyway |
| A style choice | Stylistic sets: groups of other shapes that the type designer drew | `ss01` to `ss20` | Off<sup>11</sup> |

The font holds a feature, and a [shaping engine](../text-shaping-and-layout/shaping-engine.md), a part of the software, decides when to follow it.<sup>12</sup>

You can ask for a feature in Figma, a design tool, and in [CSS](../css.md), the code that styles web pages. [In your tools and code](#in-your-tools-and-code) shows how. In Figma, a feature that the font does not have is grey.<sup>13</sup> If the font does not have the feature, a web page shows the text as if nobody had asked, and no error appears.<sup>14</sup> Small caps are an exception: a browser imitates them.<sup>15</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), OpenType features are part of [typography](../../terms/typography.md), and are related to your [text styles](../../design-terms/design-systems/text-style.md) and to the font for each script. They matter because a text style can ask for a feature in every language, and only some of the fonts may have it. So your team has to decide which optional features a text style switches on, and what happens where a font lacks them. Then prices line up in every language, and nobody loses a feature that their language needs.

Say your product has a text style for prices, with tabular figures on. In English, the prices line up. Then the product adds Hindi, and your team chooses the digits ० to ९ for its prices. The developer shows them on a test page in a browser, in two fonts that come with a Mac. In Kohinoor Devanagari, the prices line up, because the font has the feature. In Devanagari Sangam MN they do not, and the browser gives no warning.<sup>16</sup>

Your team can plan for this:

1. **Write down what each text style needs.** For most text styles the answer is nothing: they keep what the font does by itself. The designer lists only the features with a job, such as tabular figures for prices.
2. **Check every font that the style can use.** The designer looks in Figma whether the feature is grey, in the font of each script and in the [fallback fonts](fallback-font.md). Then the designer types the real digits or words, also where the feature is grey. A font can have digits of one width without the feature, and a font with the feature may not use it for every character. The page on figure styles has a test for digits, with kerning off.
3. **Decide what happens where it is missing.** For prices, look at the digits that you typed. If they line up, keep the font, also when the feature is grey. If they do not, choose another font for that script. Small caps are different: Arabic and Hindi have no capital letters,<sup>17</sup> <sup>18</sup> so small caps have nothing to change there. If small caps show that a line is a heading, use the size, the colour or the [weight](font-weight.md) there. Another font, or no small caps, for one language is a signal: that choice may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language).
4. **Save it.** The designer switches the feature on in the Figma text style. The developer does the same in CSS, for that style only, with the words under [In your tools and code](#in-your-tools-and-code). In a column of prices, the developer also turns kerning off. The page on figure styles says why.
5. **Look at the finished page** in each language, with real prices and real words. If a feature works in Figma and not there, [In your tools and code](#in-your-tools-and-code) has the two usual causes.

### In your tools and code

To switch a feature on:

* **In Figma:** open the type settings, then the Details tab.<sup>19</sup> For tabular figures, look under Numbers, then Style, where they are called Monospace. What you find there depends on the font.<sup>20</sup>
* **In CSS, with ordinary words,** such as `font-variant-numeric: tabular-nums`.<sup>21</sup>
* **In CSS, with the tag itself,** such as `font-feature-settings: "tnum"`. This is meant for features that CSS has no words for.<sup>22</sup> Use the words where they exist, because a second list of tags replaces the first one. When a price has `"ss03"` and the table around it has `"tnum"`, the price loses its tabular figures.<sup>23</sup> The words for digits replace each other too. When the table has `tabular-nums` and the price has only `lining-nums`, the same happens, so write both for the price: `font-variant-numeric: lining-nums tabular-nums`.<sup>24</sup>

To turn kerning off in CSS, as in a column of prices, the words are `font-kerning: none`.<sup>25</sup> In Figma, kerning is in the Details tab, under "Horizontal Spacing".<sup>26</sup>

In CSS, a line that starts with `font:` undoes all of these lines, so write them below it, in the same rule.<sup>27</sup> A part inside the text with a `font` of its own, such as a bold number, needs the lines too.<sup>28</sup>

If a feature works in Figma and not on the website, there are two usual causes. Another line with `font` has switched it off, or the website loads a smaller copy of the font, without the feature. The page on small caps shows a case, and what a developer can do.

### Common mistake

**Writing one rule for all features, such as "OpenType features: off".** The person who writes it is thinking of the style choices. In Arabic and Devanagari, the same rule takes away shapes that a word needs. Browsers have to keep the needed features on when a page sets nothing.<sup>29</sup> But software that makes an image or a PDF file may skip them, and a developer can switch them off with tags. When we set `"init"`, `"medi"` and `"fina"` to 0, the Arabic letters came apart.<sup>30</sup> So a rule has to name each feature that it switches off, and the needed ones are never on that list.

### In practice

* **Switch small caps off for scripts without capital letters.** If you do not, one browser made Arabic and Hindi words smaller in our test.<sup>31</sup> The page on small caps has the line of CSS for it.
* **Look at the shapes before you switch on a stylistic set.** In some fonts, a set makes the capital "I" and the lowercase "l" look alike.<sup>32</sup> That hurts [legibility](../../design-terms/typography/legibility.md), how easily people can tell characters apart.
* **Test images, PDF files and charts too,** with words that need features. The page on OpenType says who does it, and what to look for.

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
* [Legibility](../../design-terms/typography/legibility.md): how easily people can tell characters apart. A stylistic set can make the "I" and the "l" different in one font, and alike in another, so look at them first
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

<summary>To talk to a developer: what does a feature change? (5)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. A feature changes the shape that is shown, and the stored character stays the same
* [Glyph](glyph.md): the shape a font holds for a character. A feature swaps glyphs or moves them, and does not draw new ones
* [GPOS](gpos.md): the part of a font that says where glyphs go. A feature such as `kern` points to instructions there
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. A feature such as `liga` points to instructions there
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter or a digit. A feature can show the same symbol with another shape

</details>

<details>

<summary>To plan a text style: which features does it ask for? (5)</summary>

* [Design system](../../design-terms/design-system.md): a rule such as "features: off" in its guidelines can break Arabic and Hindi, so name the features that the rule is for
* [Font weight](font-weight.md): how thick the strokes are. It can mark a heading in a script that has no small caps
* [Text style](../../design-terms/design-systems/text-style.md): text settings with one name. It can hold features, but a font for another script may not have them
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can give one language another typeface, or switch small caps off there
* [Typography](../../terms/typography.md): the work of deciding how written text looks. Features are one of its tools, and the font decides which ones you have

</details>

<details>

<summary>Backlinks: 40 pages that link to OpenType features</summary>

**Font terms (8):** [Fallback font](fallback-font.md) · [Font](font.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [OpenType](opentype.md) · [SIL fonts](sil.md)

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
2. "All tags are four-character strings composed of a limited set of ASCII characters" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
3. "All OpenType Layout features define data for glyph substitution, glyph positioning, or both" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
4. "Many features expose optional capabilities that authors and typographers can choose to use at their discretion; for example, small cap forms, or kerning. But many other features are used to activate capabilities that are required for correct display of text; for example, required ligatures for Arabic script, or positioning of mark glyphs" - OpenType specification overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/overview](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
5. 'init': "this feature triggers substitutions that are required for correct display of cursively-connecting scripts", and "UI suggestion: Control of the feature should not generally be exposed to the user" - Registered features, f-j, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_fj](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_fj). The entries for 'fina' and 'medi' use the same words
6. 'akhn': "the sequence Ka, Halant, Ssa should always produce the ligature Kssa", and "UI suggestion: Control of the feature should not generally be exposed to the user" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae)
7. 'liga': "UI suggestion: This feature serves a critical function in some contexts and should be active by default", and "Discretionary feature: can be applied to glyph runs based on document markup, user control or other application criteria" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko)
8. 'kern': "In most horizontal text layout, this feature should be active by default", and "when activated by default for a text run, it should be possible for users to disable it for that run" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko)
9. 'smcp': "This feature turns glyphs for lowercase characters into small capitals", and "UI suggestion: This feature should be off by default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt)
10. 'tnum': "Replaces figure glyphs set on proportional widths with corresponding glyphs set on uniform (tabular) widths. Tabular widths will generally, but not always, be the default", and "UI suggestion: This feature should be off by default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt)
11. 'ss01' to 'ss20': "Selects typographic alternatives for a set of glyphs", and "UI suggestion: These features should be off by default" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt)
12. "In all cases, the text-processing client is responsible for applying, combining, and arbitrating among features and rendering the result" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
13. "If a font doesn't support a specific OpenType feature, it will be greyed out in the menu" - Use OpenType features (Figma Learn), read in December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
14. "When a font lacks support for a given underlying font feature, text is simply rendered as if that font feature was not enabled" - CSS Fonts Module Level 3, W3C Recommendation, 7.2 Feature precedence [https://www.w3.org/TR/css-fonts-3/#feature-precedence](https://www.w3.org/TR/css-fonts-3/#feature-precedence)
15. "if ‘small-caps’ or ‘all-small-caps’ is specified but small-caps glyphs are not available for a given font, user agents should simulate a small-caps font" - CSS Fonts Module Level 3, W3C Recommendation, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/css-fonts-3/#font-variant-caps-prop](https://www.w3.org/TR/css-fonts-3/#font-variant-caps-prop)
16. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with `tabular-nums` at 40px. In Kohinoor Devanagari, १११११११ and ८८८८८८८ were both 139px wide. In Devanagari Sangam MN they were 126px and 140px, as they were without the feature
17. "Arabic has no case distinction" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
18. "There is no case distinction" - Hindi orthography notes (Devanagari), Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
19. "Click to open the Type menu and select the Details tab" - Use OpenType features (Figma Learn), read in December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
20. "Adjust properties related to Numbers, such as style", and "Style options include proportional figures and monospace figures", and "Monospace figures, also known as tabular figures, have the same width regardless of the character being used", and "The properties in this section will depend on the font family you are using" - Explore text properties (Figma Learn), read in January 2027 [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties). We did not try it in Figma
21. "tabular-nums Enables display of tabular numerals (OpenType feature: tnum)" - CSS Fonts Module Level 3, W3C Recommendation, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/css-fonts-3/#font-variant-numeric-prop](https://www.w3.org/TR/css-fonts-3/#font-variant-numeric-prop)
22. "Authors should generally use ‘font-variant’ and its related subproperties whenever possible and only use this property for special cases" - CSS Fonts Module Level 3, W3C Recommendation, 6.10 Low-level font feature settings control: the font-feature-settings property [https://www.w3.org/TR/css-fonts-3/#font-feature-settings-prop](https://www.w3.org/TR/css-fonts-3/#font-feature-settings-prop)
23. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with the digits 1111111 at 40px in Figtree. They were 174px wide with tabular figures, and 116px without. Inside an element with its own `"ss03"`, they were 116px when the element around it asked for `"tnum"`, and 174px when it asked for `tabular-nums`
24. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with the digits 1111111 at 40px in Figtree, inside an element with `tabular-nums`. They were 174px wide, and 116px when they had `lining-nums` of their own. With `lining-nums tabular-nums`, they were 174px again
25. Our own test, December 2026: the word To in Raleway at 100px, in Chrome 159 and Firefox 162 on a Mac. With `font-kerning: none` below `font` in the same rule, it was 120.5px wide, so kerning was off. With the same line above `font`, or only on the element around it, it was 109.3px, so kerning was on
26. "Use horizontal spacing, like kerning and kerning pairs, to change the spacing between characters" - Use OpenType features (Figma Learn), read in January 2027 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features). We did not try it in Figma
27. "All subproperties of the ‘font’ property are first reset to their initial values, including those listed above plus ‘font-size-adjust’, ‘font-kerning’, all subproperties of ‘font-variant’, and ‘font-feature-settings’" - CSS Fonts Module Level 3, W3C Recommendation, 3.7 Shorthand font property: the font property [https://www.w3.org/TR/css-fonts-3/#font-prop](https://www.w3.org/TR/css-fonts-3/#font-prop)
28. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac. In Figtree, `font-variant-numeric: tabular-nums` worked below `font` in the same rule. It did not work above it, in a later rule that was less specific, or when only `font` was marked `!important`. A part inside with its own `font` lost the feature, until it had the words too
29. "For OpenType fonts, user agents must enable the default features defined in the OpenType documentation for a given script and writing mode" - CSS Fonts Module Level 3, W3C Recommendation, 7.1 Default features [https://www.w3.org/TR/css-fonts-3/#default-features](https://www.w3.org/TR/css-fonts-3/#default-features)
30. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with `font-feature-settings: "init" 0, "medi" 0, "fina" 0` in Noto Sans Arabic, Arial and three other fonts. Geeza Pro did not change, because it has no OpenType features
31. Our own test, December 2026, on a Mac. The Arabic word أخبار was 182.5px wide at a font size of 100px in Noto Sans Arabic. With `font-variant-caps: all-small-caps` it was 127.8px wide in Chrome 159 and still 182.5px in Firefox 162. The Hindi word समाचार in Noto Sans Devanagari shrank in the same way. A word in Hebrew, Thai, Chinese and Japanese gave the same result. With `font-synthesis-small-caps: none`, or with `small-caps` as the value, all the words kept their size
32. Our own test, December 2026: the full files of 19 fonts from the [Google Fonts repository](https://github.com/google/fonts), in Chrome 159 and Firefox 162 on a Mac. In Noto Sans, Nunito Sans, Public Sans, Raleway and Work Sans, the normal I and l were different, and a stylistic set made them alike, such as `"ss05"` in Raleway
