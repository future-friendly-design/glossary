---
term: Letter spacing
slug: letter-spacing
aliases:
  - letterspacing
  - character spacing
keywords:
  - letterspacing
  - character spacing
level: foundational
depth: deep
summary: In typography, letter spacing is the space between the characters in a piece of text.
tool_names:
  figma: Letter spacing
  css: letter-spacing
related:
  - tracking
  - kerning
  - typography
status: voice-passed
updated: 2027-01-02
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
child_of: typography
contrasts_with:
  - kerning
  - tracking
license: CC-BY-4.0
tags:
  - typography
---

# Letter spacing

## Definition

In [typography](../../terms/typography.md), letter spacing is the space between the characters in a piece of text.<sup>1</sup> A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter.

For example, in some [fonts](../../programming-terms/fonts/font.md), too little space can make the word "turn" look like "tum".<sup>2</sup>

Letter spacing affects [legibility](legibility.md), how easily a reader can recognise characters. In a study, letters closer together than normal made words slower to recognise.<sup>3</sup> In other studies, a little more space helped skilled adult readers with single words.<sup>4</sup>

Letter spacing also affects [readability](readability.md), how comfortably a reader moves through a block of text. Letters very far apart can stop looking like words,<sup>5</sup> and a little more space did not reliably help skilled adult readers with whole stories.<sup>6</sup>

Every font comes with its own letter spacing, usually chosen by the type designer.<sup>7</sup> In Figma<sup>8</sup> and in [CSS](../../programming-terms/css.md), the code that styles web pages, letter spacing is also a setting that adds or removes space.<sup>9</sup> Zero keeps the font's own spacing.<sup>10</sup> Typographers call adding or removing space [tracking](tracking.md).<sup>11</sup> It changes every gap, and [kerning](kerning.md) only certain pairs, such as "To".<sup>12</sup>

Write the value as a share of the [font size](font-size.md), so the space grows with the text. For example, 1 percent is `1%` in Figma,<sup>13</sup> <sup>14</sup> `0.01em` in CSS, where `1em` is the font size,<sup>15</sup> and "tracking 10" in some [brand](../design-tokens/brand.md) guidelines.<sup>16</sup> For apps, see [Tracking](tracking.md#definition).

How much space you can add depends on the [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). This glossary does not cover every script, so start at zero in one that is not in the table. Select a linked term to read more:

| What to do | Script | Why |
| --- | --- | --- |
| Always zero | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), used for Arabic, Persian and Urdu | Most letters of a word connect ([joining](../../language-terms/writing-systems-and-scripts/joining.md)), and added space can break them apart.<sup>17</sup> |
| Zero for ordinary words | [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), used for Hindi and Marathi, and [Bengali-Assamese](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) | [A line along the top](../../language-terms/writing-systems-and-scripts/shirorekha.md) joins most symbols of a word, and added space can break it.<sup>18</sup> <sup>19</sup> Some text is spaced out on purpose, for example in decorations.<sup>18</sup> First show somebody who reads the language your own words in your font, in Chrome,<sup>20</sup> at zero and with the space, and ask: "Which one would you use here?" Add space only if they choose it. |
| Normally zero | [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) | Added space can be uneven: the gap before the last part of น้ำ ("water") stayed as it was, while the gaps between other letters grew.<sup>21</sup> |
| Zero. For words in capitals, you can try the numbers for Latin | [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md), used for Russian, and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) | Letters usually stand apart.<sup>22</sup> A Russian design guide adds space to capitals, and never to lowercase.<sup>23</sup> We found no such advice for Greek, so ask somebody who reads it. |
| Normally zero | Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) | The characters normally get no extra space.<sup>24</sup> <sup>25</sup> <sup>26</sup> |
| Zero. Up to `0.04em` for crowded small text, and `0.05em` to `0.12em` for [words in capitals](tracking.md#do-and-dont) | [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), used for English | Letters usually stand apart. Use zero in a [typeface that looks like handwriting](script-typeface.md), where they can connect.<sup>27</sup> |

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), letter spacing is part of typography, and is related to legibility, readability and the languages you support. It matters because a [text style](../design-systems/text-style.md) sets the spacing of all its text, in every language. One setting does not work for every language, so letter spacing may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which text styles keep the font's own spacing, which ones get a little more, and which languages need another value. Then the characters in a small label can be easier to tell apart (legibility), a long text can stay comfortable to read (readability), and words stay whole.

Say the "rn" in a small form label, "Return date", looks like an "m". The label has to stay small, so a designer adds a little letter spacing to its text style. The paragraphs keep the font's own spacing. Later the font or its [weight](../../programming-terms/fonts/font-weight.md), the thickness of the strokes, changes. The new one has its own spacing, so the designer looks at all text again.

Then the product adds Arabic, where most letters of a word connect,<sup>17</sup> so the value has to be zero. That is a signal that your tokens may need a language theme.

### Do and don't

| Do | Don't |
| --- | --- |
| Start with zero, and keep it for paragraphs. If lowercase labels look crowded, use the next larger size. If they have to stay small, add `0.01em` (`1%` in Figma) at a time, and stop at `0.04em`. [Legibility](legibility.md#do-and-dont) says what to look for. | Look for one right number for small labels. No value suits every font.<sup>28</sup> At about 12 pixels, three design systems add 0 to about 4 percent, each for its own [typeface](../../programming-terms/fonts/typeface.md).<sup>29</sup> <sup>30</sup> <sup>31</sup> |
| Give a language its own value. In CSS, `.label:lang(ar), .label:lang(hi) { letter-spacing: 0 }` sets labels to zero in text with the [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) for [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or Hindi.<sup>32</sup> Add your other languages that start at zero, such as `fa` for Persian and `mr` for Marathi. Do the same for other text with added space. In a label in capitals, Russian and Greek can keep the space, so leave them out of the rule. In Figma, make [text styles](../design-systems/text-style.md) for these languages, at `0%`. | Use the English value for every language. |
| Check the finished page: right-click the text, and select Inspect. In Arabic, and in every other language that you set to zero, `letter-spacing` has to be `normal` or `0px` in the tab Computed. A label in Russian capitals has to show its space, such as `0.8px` for `0.05em` at 16px. | Trust what you see. Chrome and Firefox leave added space out of Arabic words,<sup>33</sup> and another browser may not.<sup>34</sup> |
| When you add space to English text, switch off [Ligatures](../../programming-terms/fonts/ligature.md#why-it-matters-in-design-systems), letters drawn as one shape, in its Figma text style. The ffi in "office" can stay together there,<sup>35</sup> and a browser usually separates it by itself.<sup>36</sup> | Add space to icons that are made with ligatures. In some icon fonts, the icon then disappears. Load the icons with the CSS that comes with the font, because it keeps their space at zero.<sup>37</sup> |
| In Figma, type a percentage into the text style. For a token, ask a developer whether your tool takes `em`, because the [shared format](../design-tokens/design-tokens-community-group.md) has none.<sup>38</sup> | Save it in a [Figma variable](../figma-variable.md), a named value. Figma reads its number as fixed pixels.<sup>39</sup> |

### Common mistake

**Setting `em` on a box around the text.** The browser works out the `em` from the font size of the box. Larger text inside gets the same few pixels,<sup>40</sup> <sup>41</sup> which is less than you meant. Set it on the text itself.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `letter-spacing`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing), the code that styles web pages
* Letterspacing, or character spacing: in [Butterick's Practical Typography](https://practicaltypography.com/letterspacing.html), a style guide
* Tracking: the word that [Google Fonts Knowledge](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing) uses for the setting. It is always a change to the space, so it has [its own page](tracking.md)

### Related terms and mentions

<details>

<summary>To decide on more space: does the text need it? (8)</summary>

* [Accessibility](../design-systems/accessibility.md): some people add space between characters themselves. The WCAG 2.2 standard requires that nothing gets lost when they do, up to 0.12 times the font size (Level AA). It does not require your team to add space
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Letter spacing changes the space between characters, and in some scripts they are meant to touch
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. It comes with its own letter spacing, and zero keeps that
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. In some fonts, the letters of a bolder label look more crowded
* [Legibility](legibility.md): how easily a reader can recognise each character. Too little space can make an r and an n look like an m
* [Readability](readability.md): how comfortably a reader moves through a block of text. In a paragraph, start with the space that the font already has
* [Small caps](small-caps.md): capitals drawn about as tall as lowercase letters. One style guide starts them between `0.05em` and `0.12em`
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Three design systems add different amounts to small labels, each for its own

</details>

<details>

<summary>To set it for a script: can the symbols stand apart? (10)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most letters in a word connect. Keep the value at zero, because some software may pull them apart
* [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md): a line along the top joins the symbols, as in Devanagari. Start at zero for ordinary words, because space can break that line. Some Bengali text is spaced out on purpose, so ask somebody who reads it before you add any
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Their characters are normally placed with no extra space, so start with zero
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): used for Russian. Letters usually stand apart, so words in capitals can get a little space. Start lowercase at zero
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the symbols of a word hang from a line along the top. It can stay whole in one font and break in another, so keep the value at zero for ordinary words
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): letters usually stand apart, so space does not break a word. Ask somebody who reads Greek before you add any to capitals
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that connects symbols. When a script has this rule, keep the value at zero
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. When its letters connect, added space can pull them apart, so keep the value at zero
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. Added space can break it
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): the letters stand apart, but added space can come out uneven, so keep the value at zero

</details>

<details>

<summary>To plan for several languages: why can one value not serve them all? (5)</summary>

* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A value that suits English can break the words of a language in another script, so decide it for each language
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code for the language of a text, such as `hi` for Hindi. CSS needs it on the page before it can give one language its own letter spacing. Check the result, because another rule can win
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): letters usually stand apart, so a little space is possible. A value that suits it can break the words of another script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. One value does not suit them all, so choose it again when a new language brings another script
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts the symbols of a word are meant to touch, so keep the value at zero there

</details>

<details>

<summary>To save the value: what does each tool do with the number? (9)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. Its guideline may give only a number, such as "tracking 50", so turn it into `em` or a percentage before you save it
* [CSS](../../programming-terms/css.md): the code that styles web pages. Write the value in `em` on the text itself, because a value in pixels stays the same when the text gets larger
* [Design system](../design-system.md): shares one text style across many labels, so one letter spacing value reaches all of them
* [Design token](../design-token.md): a named design decision that tools and code share. Check whether the number arrives as pixels or as a share of the font size in each tool
* [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md): the group that publishes a shared format for token files. A tool that follows it strictly may refuse a share of the font size
* [Figma variable](../figma-variable.md): a named value that you can use again in Figma. A number variable for letter spacing is read as pixels, so it does not follow the font size
* [Font size](font-size.md): the number that sets how large text is. Save letter spacing as a share of it, so that the space grows with the text
* [Text style](../design-systems/text-style.md): saves the letter spacing with the font, the size and the line height. In Figma, a percentage typed there follows the font size
* [Theme](../theme.md): the styling decisions for one context, such as a language. In the code, the theme for Arabic can set the space to zero, and English can keep the value of the brand

</details>

<details>

<summary>To repair a word that looks wrong: is it the spacing or the font? (2)</summary>

* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. Set the letter spacing to zero before you blame the font, because added space can pull connected letters apart
* [Ligature](../../programming-terms/fonts/ligature.md): two or more letters drawn as one shape. When you add space, switch optional ones off in Figma, so that the design matches the website

</details>

<details>

<summary>To name the change: all the characters, or one pair? (2)</summary>

* [Kerning](kerning.md): a change to the space between one pair of glyphs, the shapes in a font. Most kerning comes with the font, and it has a setting of its own in Figma and in CSS
* [Tracking](tracking.md): the change to letter spacing, often counted in thousandths of the font size. Its page has our tests of scripts, and advice for capitals and headlines

</details>

<details>

<summary>Backlinks: 30 pages that link to Letter spacing</summary>

**Typography (7):** [Font size](font-size.md) · [Kerning](kerning.md) · [Legibility](legibility.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Small caps](small-caps.md) · [Tracking](tracking.md)

**Writing systems & script terms (8):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Design tokens (2):** [Composite token](../design-tokens/composite-token.md) · [Density](../design-tokens/density.md)

**Design systems (4):** [Figma variable](../figma-variable.md) · [Style](../design-systems/style.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md)

**Systems thinking (1):** [System](../systems-thinking/system.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Font terms (3):** [Font coverage](../../programming-terms/fonts/font-coverage.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md)

**Text shaping & layout terms (2):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md)

**Text encoding & character terms (1):** [Full-width](../../programming-terms/text-in-software/full-width.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [letter-spacing (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding SC 1.4.12: Text Spacing (WCAG 2.2, W3C)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

## Cited sources

1. "Letterspacing is the spacing between individual letterforms in a block of text" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
2. Our own test, December 2026: the letters rn in 14 fonts, in Chrome 159 and Firefox 162 on a Mac. With a letter spacing of `-0.05em`, the gap between them closed in Arial, Georgia, Lora and EB Garamond. It stayed open in Inter, Open Sans, Roboto, Lato, Montserrat, Source Sans 3, Raleway, Merriweather, Poppins and DM Sans
3. "Identification in the decreased spacing condition was slower than identification of normally spaced strings" - The effect of decreased interletter spacing on orthographic processing, by Montani, Facoetti and Zorzi, Psychonomic Bulletin & Review, 2015, summary [https://doi.org/10.3758/s13423-014-0728-9](https://doi.org/10.3758/s13423-014-0728-9)
4. "in skilled adult readers, a small increase in interletter spacing speeds up the process of visual word recognition relative to the default settings" - Does Extra Interletter Spacing Help Text Reading in Skilled Adult Readers?, by Perea, Giner, Marcet and Gomez, The Spanish Journal of Psychology, 2016, summary [https://doi.org/10.1017/sjp.2016.28](https://doi.org/10.1017/sjp.2016.28)
5. "For text styled with a very large positive value, the letters will be so far apart that the word(s) will appear like a series of individual, unconnected letters" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
6. "at least for skilled adult readers, interletter spacing does not seem to play a consistently facilitative role during text reading" - Does Extra Interletter Spacing Help Text Reading in Skilled Adult Readers?, by Perea, Giner, Marcet and Gomez, The Spanish Journal of Psychology, 2016, summary [https://doi.org/10.1017/sjp.2016.28](https://doi.org/10.1017/sjp.2016.28)
7. "Typically, letterspacing is defined by the type designer" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
8. "Letter spacing lets you define the space between characters in a word, line, or paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
9. "Positive values of letter-spacing spread characters further apart, while negative values of letter-spacing bring characters closer together" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
10. "No additional spacing is applied. Computes to zero" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
11. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
12. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
13. "An object representing a number with a unit. This is similar to how you can set either 100% or 100px in a lot of CSS properties" - LetterSpacing, Figma Developer Docs [https://developers.figma.com/docs/plugins/api/LetterSpacing/](https://developers.figma.com/docs/plugins/api/LetterSpacing/)
14. Our own test, December 2026: a text layer in Figma at 12 pixels, with a letter spacing of `2%`. The CSS that Figma writes for it is `letter-spacing: 0.24px`, which is 2 percent of 12
15. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
16. "You can use this formula to convert tracking to letter spacing: letter spacing = tracking/1000" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
17. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
18. "Inter-character spacing is sometimes applied to Hindi text, despite the fact that the top bar is usually joined up. When spacing is applied, the top bar appears broken. Such spacing may appear in decorative text in banners, newspapers, etc." - Hindi orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html). "Letter spacing in Indian Languages is used . In some of the languages like Bengali it is more prevalent" - Indic Layout Requirements, W3C Working Draft, 29 May 2020, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
19. Our own test, January 2027: কলম ("pen") in Noto Sans Bengali, Bangla MN, Bangla Sangam MN and Kohinoor Bangla, in Chrome 159 and Firefox 162 on a Mac. At `0` the top line had no gaps. With a letter spacing of `0.05em`, it broke in the first three. With `0.12em`, it broke in all four
20. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: स्ते, one written syllable, with `letter-spacing: 10px`. In three of nine fonts, Chrome also put space inside it. Firefox did not
21. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: น้ำนา in Noto Sans Thai at 40px. With `letter-spacing: 0.1em`, two of the three gaps grew by 4 pixels, and the gap inside ำ did not. Software for Thai is expected to open that gap as well: "it is necessary to add the space between the circle and the remainder" - Thai orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
22. "Letters have an uppercase/lowercase distinction" and "The visual forms of letters don't usually interact" - Russian orthography notes [https://r12a.github.io/scripts/cyrl/ru.html](https://r12a.github.io/scripts/cyrl/ru.html) and Greek orthography notes [https://r12a.github.io/scripts/grek/el.html](https://r12a.github.io/scripts/grek/el.html), Richard Ishida (r12a). In our own test, January 2027, in Noto Sans, in Chrome 159 and Firefox 162 on a Mac, the letters of НАСТРОЙКИ and ΡΥΘΜΙΣΕΙΣ ("settings" in Russian and Greek) stayed whole and apart at `0.05em` and `0.12em`
23. "Loose tracking must always apply to the text set in all caps" - § 142, Mandership, by Artemy Lebedev, 8 October 2007 [https://www.artlebedev.com/mandership/142/](https://www.artlebedev.com/mandership/142/). The same sentence rules it out for lowercase. The Russian original shows both with Russian words [https://www.artlebedev.ru/kovodstvo/sections/142/](https://www.artlebedev.ru/kovodstvo/sections/142/)
24. "When composing a line with characters, in principle, no extra spacing appears between their character frames" - Requirements for Chinese Text Layout, W3C Group Note Draft, 6.3.1 Principles for arranging characters during Chinese composition [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
25. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
26. "Characters like Hangul, Hanja, or Kana have zero space between characters by default" - Requirements for Hangul Text Layout and Typography, W3C Group Note Draft, 7.3.1 Inter-Character Spacing for Hangul, Hanja, Kana, etc [https://www.w3.org/TR/2026/DNOTE-klreq-20260321/](https://www.w3.org/TR/2026/DNOTE-klreq-20260321/)
27. Our own test, December 2026: the word Welcome in ten fonts from Google Fonts that look like handwriting, in Chrome 159 and Firefox 162 on a Mac. With `letter-spacing: 0.12em` gaps opened or got wider in all ten. With `0.05em` the letters still touched in Pacifico and Lobster. The others were Dancing Script, Great Vibes, Sacramento, Allura, Satisfy, Yellowtail, Parisienne and Kaushan Script
28. "There is no one value that can ensure all font families automatically maintain their legibility" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
29. "12", "0", in the table for SF Pro on iOS: size in points, tracking in thousandths of an em - Typography, Apple Human Interface Guidelines, read 29 December 2026 [https://developer.apple.com/design/human-interface-guidelines/typography](https://developer.apple.com/design/human-interface-guidelines/typography)
30. `label-01`: "Type: IBM Plex Sans", "Size: 12px / .75rem", "Letter spacing: .32px" - Type sets, Carbon Design System, read 29 December 2026 [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
31. `label-medium-size` is `0.75rem` and `label-medium-tracking` is `0.03125rem`, for Roboto - the code of Material Web, Google's Material 3 components, tokens version 0.192, read 29 December 2026 [https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-typescale.scss](https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-typescale.scss)
32. Our own test, December 2026: labels with a letter spacing of `0.05em` and the rule `.label:lang(ar), .label:lang(hi) { letter-spacing: 0 }`, in Chrome 159 and Firefox 162 on a Mac. The spacing was zero in Arabic and Hindi, and stayed in English. For Hindi, it also worked with `lang` on an element around the label. The shorter `:lang(ar, hi)` did nothing in Chrome 159. In January 2027, the same rule also gave zero in both browsers with `fa`, `ur`, `mr`, `th`, `zh`, `ja` and `ko`, and `zh` worked for `zh-Hans` too
33. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: سلام and كتب in Noto Sans Arabic and Amiri, with `letter-spacing: 0.1em`. The words were as wide as at zero, and the browsers still gave the added space as the computed value
34. "Letter spacing shouldn't break Arabic words" - Bug 195745, WebKit Bugzilla, about the part of Safari that shows web pages [https://bugs.webkit.org/show_bug.cgi?id=195745](https://bugs.webkit.org/show_bug.cgi?id=195745)
35. "when I type the word “Office”, the letter spacing is not showing the way I set after each lowercase “f”", and "Turning the ligatures off fixed the problem!" - two posts in the Figma Forum, 15 April 2025 [https://forum.figma.com/report-a-problem-6/can-t-adjust-letter-spacing-between-2-lowercase-f-39560](https://forum.figma.com/report-a-problem-6/can-t-adjust-letter-spacing-between-2-lowercase-f-39560). We did not try it in Figma ourselves. Ligatures are on there unless somebody switches them off: "CLIG and LIGA are on by default" - openTypeFeatures, Figma Developer Docs [https://developers.figma.com/docs/plugins/api/properties/TextNode-opentypefeatures/](https://developers.figma.com/docs/plugins/api/properties/TextNode-opentypefeatures/)
36. "user agents should not apply optional ligatures, i.e. those that are not defined as required for fundamentally correct glyph shaping", about text with letter spacing - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property). In our test, January 2027, "office" came apart in Newsreader and Alegreya with `0.05em`, in Chrome 159 and Firefox 162 on a Mac. With `font-feature-settings: "liga"` as well, it stayed together
37. "letter-spacing: normal;", in the rule for `.material-icons` - Google Fonts, the CSS for Material Icons, read 2 January 2027 [https://fonts.googleapis.com/icon?family=Material+Icons](https://fonts.googleapis.com/icon?family=Material+Icons). Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with `letter-spacing: 0.05em` on the text around the icon. With the CSS of its maker, the icon stayed in Material Icons, Material Symbols, Framework7 Icons and Phosphor. With the font file and without that CSS, it disappeared in Framework7 Icons and in Material Icons 3.0.1, a package from 2016. It stayed in the other three, with a little space after it
38. "letterSpacing: The horizontal spacing between characters. The value of this property MUST be a valid dimension value or a reference to a dimension token", and for a dimension, "$value.unit may only be "px" or "rem"" - Design Tokens Format Module 2025.10, 8.2 Dimension [https://www.designtokens.org/tr/2025.10/format/#dimension](https://www.designtokens.org/tr/2025.10/format/#dimension)
39. "Letter spacing (interpreted as Px, not %)" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
40. "Percentages inherit intact, and are resolved against the used font-size of the current element (and thus represent a size relative to the size of the text to which they apply), unlike em units which are resolved against the computed font-size of the element from which they inherit, as an absolute length" - CSS Text Module Level 4, W3C Working Draft, the letter-spacing property [https://www.w3.org/TR/2026/WD-css-text-4-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/WD-css-text-4-20260814/#letter-spacing-property)
41. Our own test, December 2026: text of 48 pixels inside a box with text of 16 pixels, in Chrome 159 and Firefox 162 on a Mac. With `letter-spacing: 0.05em` on the box, the large text got 0.8 pixels. With `0.05em` on the large text itself, it got 2.4 pixels. With `5%` on the box, the large text was as wide as with 2.4 pixels
