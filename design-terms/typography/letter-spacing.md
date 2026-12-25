---
term: Letter spacing
slug: letter-spacing
aliases: []
level: foundational
depth: deep
summary: Letter spacing is the design-tool and CSS control that adds or removes uniform space between the characters in a piece of text.
tool_names:
  figma: Letter spacing
  css: letter-spacing
related:
  - tracking
  - kerning
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: letter-spacing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing
    type: code
  - title: Explore text properties (Figma Learn)
    url: https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: "Understanding SC 1.4.12: Text Spacing (WCAG 2.2, W3C)"
    url: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Letter spacing

## Definition

Letter spacing is the design-tool and CSS control that adds or removes uniform space between the characters in a piece of text.<sup>1</sup>

Letter spacing is one of the controls that design tools and CSS give you for [typography](../../terms/typography.md), the work of deciding how written text looks.<sup>2</sup>

A positive value spreads the characters further apart, and a negative value brings them closer together.<sup>3</sup> A letter spacing of zero means you are not adding any additional space between the letters.<sup>4</sup> In CSS, the code that styles web pages, the property is written `letter-spacing`. Typographers call the idea behind the control [tracking](tracking.md).<sup>5</sup> Neither one is [kerning](kerning.md), which adjusts the space between one particular pair of characters.<sup>6</sup>

### Why it matters in design systems

Open a text [style](../design-systems/style.md) in a design tool and there are a handful of settings to fill in. The bare minimum to create a [text style](../design-systems/text-style.md) is a [font family](../../programming-terms/fonts/typeface.md), a [font weight](../../programming-terms/fonts/font-weight.md), a font size, a [line height](line-height.md) and letter spacing.

Letter spacing is supposed to be responsive to the font size. You set the font size, and then the letter spacing is a multiplier on that, negative or positive. In CSS the unit that does this is the em, which is equal to the font size of the text it is used on.<sup>7</sup> A value of `0.05em` is 0.8 pixels on 16 pixel text and 1.6 pixels on 32 pixel text, so the spacing keeps its look as the size changes. A value in pixels does not. `1px` is one pixel at every size, which is a lot on small text and almost nothing on a large heading.

The reason to touch it at all usually starts with a [font](../../programming-terms/fonts/font.md) that looks crowded. Some of them, especially at different sizes and when the weights are a little bit thicker, start to look very smushy, and you may be tempted to add some spacing between those letters so that it's easier to read. That may work if you're only working in English.

Space between letters assumes letters that stand apart, and not every [script](../../language-terms/writing-systems-and-scripts/script.md) is written that way. A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). In the Arabic script most [glyphs](../../programming-terms/fonts/glyph.md), the shapes a font holds for each [character](../../programming-terms/text-in-software/character.md), are meant to touch their neighbours. The script is connected even in print,<sup>8</sup> so zero additional letter spacing is a sound choice there.

This glossary does not cover every script. Here are some to explore, and you can select a linked term to open its glossary page.

| Script                                                                                                                                                                                                                                                             | What the script expects of the space between characters                                                                                                                                                                                             | Example    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md)                                                                                                                                                                                          | Letters stand apart, so space can go between any two of them. Words set in capitals are the usual place to add some.<sup>9</sup>                                                                                                                    | SETTINGS   |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md)                                                                                                                                                                                        | Most of the letters in a word connect, a script rule called [joining](../../language-terms/writing-systems-and-scripts/joining.md). Moving two joined letters apart or together gives a bad result.<sup>10</sup>                                              | كتب        |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md)                                                                                                                                                                                       | Space goes after each syllable and not after each letter.<sup>11</sup> The bar along the top of the word, the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md), breaks at each space.<sup>12</sup>                      | स्वा ग त म् |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) and [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), as used for Japanese | Characters are normally placed with no extra space, which is called solid setting.<sup>13</sup> Even space is added for particular jobs, such as a heading with only a few characters.<sup>14</sup>                                                 | ひらがな ("hiragana") |

Those are rules of each script. Software then has to respect them, and the CSS standard spells out how. For a connected script, a browser may stretch the connections between letters. If it cannot do that without breaking them, it must add no space between the letters of the word at all.<sup>15</sup> The scripts it treats this way are Arabic, Hanifi Rohingya, Mandaic, [Mongolian](../../language-terms/writing-systems-and-scripts/mongolian-script.md), N'Ko, Phags Pa and Syriac.<sup>16</sup> Devanagari is not on that list, so gaps are allowed there.<sup>17</sup> How a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md), a group of consonants written as one shape, behaves when it is spaced may depend on the font.<sup>18</sup> The standard's own advice to people who write CSS is to avoid letter spacing on connected scripts unless they can accept results that differ from one browser to the next.<sup>19</sup>

The font adds one more layer. Arabic fonts make letters join by letting neighbouring glyphs overlap,<sup>20</sup> and spreading space evenly between every letter breaks those joins.<sup>21</sup>

So one letter spacing value cannot serve every language a product is written in. Treat it as a decision made script by script, and treat zero as a real choice with a reason behind it.

### Examples

* **The same job in two tools.** In Figma, a small positive Letter spacing on an all-caps label spreads its characters apart evenly. On the web, `letter-spacing: 0.05em` does the same.
* **It sits on top of kerning.** Letter spacing does not replace the pair adjustments that come with a font. It is added to them.<sup>22</sup>
* **It can change which shapes appear.** A [ligature](../../programming-terms/fonts/ligature.md) is a single shape that stands for two or more characters, such as "f" and "i" shown as one. When letter spacing is anything but zero, a browser should stop using the optional ones, because a merged shape cannot be spaced evenly.<sup>23</sup>

### Also called

Figma: Letter spacing · CSS: `letter-spacing`. The typographic term for the idea is tracking. Typographers also write letterspacing as one word, or say character spacing.<sup>24</sup>

### Common mistake

Reading the [accessibility](../design-systems/accessibility.md) rule as a letter spacing value to use. WCAG 2.2, the web accessibility standard, has a requirement at Level AA called Text Spacing, numbered 1.4.12. It names a letter spacing of at least 0.12 times the font size,<sup>25</sup> and it is easy to read that as an instruction to set `0.12em` everywhere. The requirement is about something else. Some readers change the spacing of text themselves to make it easier to read, and the requirement is that no content or function is lost when they do.<sup>26</sup> The criterion's own note says content is not required to use those values.<sup>27</sup> It also leaves room for scripts. A language and script that do not use one of the spacing properties can conform with only the properties that exist for them.<sup>28</sup> So the work is a test, not a setting. Apply the spacing values to a finished screen and look for text that is cut off or overlaps, which are the failures the W3C's guidance for this requirement shows.<sup>29</sup>

### In practice

* **Tokens: store the multiplier.** Keep base letter spacing values in em units, so each one follows the font size of the style it belongs to. Then check what each tool does with the number. Figma holds a letter spacing value in pixels or as a percentage,<sup>30</sup> and a number [variable](../figma-variable.md) applied to letter spacing is read as pixels, not as a percentage.<sup>31</sup> A pixel value stops following the font size, so look at what your [design tokens](../design-token.md) turn into in each tool before you rely on them.
* **Languages: decide script by script, and write down why.** Start each script from zero, and add space only where someone who reads that script says it helps. Record the reason beside the value, even when the value is zero, so the next person does not "fix" it. Then test real text in the tool and the browser you ship in.
* **Design tools: mind the selection.** In Figma, letter spacing can be set for an entire text layer or for a selection of text.<sup>32</sup> Set it on the text style when you mean the whole style, and change a selection only on purpose. When a brand guideline gives tracking as a whole number such as 50, divide it by 1000 to get the em value, `0.05em`.<sup>33</sup>

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Character](../../programming-terms/text-in-software/character.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Composite token](../design-tokens/composite-token.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Density](../design-tokens/density.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Kerning](kerning.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Line height](line-height.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Small caps](small-caps.md) · [Style](../design-systems/style.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [System](../systems-thinking/system.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text style](../design-systems/text-style.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tracking](tracking.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Typography](./)

### Further reading

* Code & specs: [letter-spacing (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding SC 1.4.12: Text Spacing (WCAG 2.2, W3C)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

### Sources

1. "Letter spacing lets you define the space between characters in a word, line, or paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "Positive values of letter-spacing spread characters further apart, while negative values of letter-spacing bring characters closer together" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
4. "No additional spacing is applied. Computes to zero" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
5. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
6. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
7. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
8. "The Arabic script is cursive, even in its printed form" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, Arabic [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
9. "Always add letterspacing to caps to make them easier to read" - All caps, Butterick's Practical Typography [https://practicaltypography.com/all-caps.html](https://practicaltypography.com/all-caps.html)
10. "Moving two joined characters closer to or further from each other creates undesirable results" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 4.3.7.1 Joining and Intra-Word Spaces [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_spacing](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_spacing)
11. "in case of Indian language, the space needs to be introduced after each syllable for correct representation" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
12. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
13. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
14. "Fixed inter-character spacing is used for the headings with few characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
15. "if the UA cannot expand text from a cursive script without breaking its cursive connections, it must not apply spacing between any pair of that script’s typographic letter units at all" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
16. "The following Unicode scripts are included: Arabic, Hanifi Rohingya, Mandaic, Mongolian, N’Ko, Phags Pa, Syriac" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, Appendix D: Scripts and Spacing [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script)
17. "Indic scripts with baseline connectors (such as Devanagari and Gujarati) are not considered cursive scripts, and do admit such gaps between typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, Appendix D: Scripts and Spacing [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script)
18. "the behavior of a conjunct consonant in a script such as Devanagari may depend on the font in use" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 1.4 Characters and Letters [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#characters](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#characters)
19. "Authors should avoid applying letter-spacing to cursive scripts unless they are prepared to accept non-interoperable results" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
20. "Arabic fonts achieve joining by overlapping letters" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 4.3.7.2 Transparency [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_transparency](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_transparency)
21. "Even distribution of space between each letter. Notice this breaks cursive joins" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
22. "Letter-spacing is applied after bidi reordering and is in addition to kerning and word-spacing" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
23. "user agents should not apply optional ligatures, i.e. those that are not defined as required for fundamentally correct glyph shaping" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
24. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
25. "Letter spacing (tracking) to at least 0.12 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
26. "no loss of content or functionality occurs by setting all of the following and by changing no other style property" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
27. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing, Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
28. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
29. "The following images show some types of failures when authors do not take into consideration that users may override spacing to the metrics specified in this success criterion" - Understanding SC 1.4.12: Text Spacing (advice, not the requirement), W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
30. "An object representing a number with a unit. This is similar to how you can set either 100% or 100px in a lot of CSS properties" - LetterSpacing, Figma Developer Docs [https://developers.figma.com/docs/plugins/api/LetterSpacing/](https://developers.figma.com/docs/plugins/api/LetterSpacing/)
31. "Letter spacing (interpreted as Px, not %)" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
32. "Adjust the letter spacing for an entire text layer, or a selection of text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
33. "You can use this formula to convert tracking to letter spacing: letter spacing = tracking/1000" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
