---
term: Tracking
slug: tracking
aliases:
  - character spacing
keywords:
  - character spacing
level: foundational
depth: deep
summary: In typography, tracking is the adjustment of the space between all the characters in a piece of text by the same amount.
related:
  - kerning
  - leading
  - letter-spacing
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Tracking: the letter-spacing property (CSS Text Module Level 3, W3C)"
    url: https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property
    type: code
  - title: Letterspacing (Butterick's Practical Typography)
    url: https://practicaltypography.com/letterspacing.html
    type: authority
child_of: typography
contrasts_with:
  - kerning
  - letter-spacing
license: CC-BY-4.0
tags:
  - typography
---

# Tracking

## Definition

In [typography](../../terms/typography.md), tracking is the adjustment of the space between all the characters in a piece of text by the same amount.<sup>1</sup>

The change can make text wider or tighter.<sup>2</sup> A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter. Tracking is not [kerning](kerning.md), which changes the space between one pair of [glyphs](../../programming-terms/fonts/glyph.md), the shapes in a [font](../../programming-terms/fonts/font.md).<sup>3</sup>

For example, take the word SETTINGS on a button. With a little tracking, every gap opens by the same amount, a little like S E T T I N G S, but with smaller gaps. This helps capitals, which are designed to sit beside lowercase letters and can look tight together.<sup>4</sup>

Figma<sup>5</sup> and [CSS](../../programming-terms/css.md), the code that styles web pages,<sup>6</sup> call this setting [letter spacing](letter-spacing.md). Letter spacing is also the name for the space that a font has before anybody changes it.<sup>7</sup>

Usually, a tracking of 50 is 5 percent of the [font size](font-size.md). The number counts thousandths of an em,<sup>8</sup> as in the design tool Adobe InDesign,<sup>9</sup> and one em is the font size.<sup>10</sup> In Figma, that is `5%`. For CSS, divide by 1000: `0.05em`.<sup>11</sup> In Android apps, the older `TextView` counts in ems,<sup>12</sup> and the newer Jetpack Compose takes ems or `sp`, a unit that also follows the text size that the reader chose.<sup>13</sup> In SwiftUI, Apple's code for apps, the number is in points, the unit that Apple uses for sizes on a screen.<sup>14</sup> So 5 percent is `0.8` for text at 16 points, and `1.6` at 32 points. Give a developer the percentage, the text size and the languages that stay at zero, and ask which number each language gets in the app.

In some [scripts](../../language-terms/writing-systems-and-scripts/script.md), added space between the characters can break a word into pieces. The table shows which ones. A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). This glossary does not cover every script. Select a linked term to read more:

| Script | What it expects of the space between characters | Example |
| --- | --- | --- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) | Letters usually stand apart, so space can usually go between them. But space can split a [ligature](../../programming-terms/fonts/ligature.md), two or more letters drawn as one shape,<sup>15</sup> and the connected letters of a [handwriting style of typeface](script-typeface.md).<sup>16</sup> | SETTINGS |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Most letters in a word connect, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md). Set the tracking to zero, because added space can break the connections.<sup>17</sup> CSS tells browsers not to open gaps there. They can make the connections longer, or add nothing.<sup>18</sup> Chrome and Firefox added nothing in our test,<sup>19</sup> but some browsers may open gaps.<sup>20</sup> <sup>21</sup> The CSS rule covers more scripts, such as [Mongolian](../../language-terms/writing-systems-and-scripts/mongolian-script.md) and N'Ko, but it does not name Adlam, where both browsers added space.<sup>22</sup> | "Books": كتب |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), used for Hindi | Most symbols of a word hang from a line along the top, called the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md). Start at zero for ordinary words, because space can break the line.<sup>23</sup> A tracking of 50 broke it in some of the fonts we tested.<sup>24</sup> When a word is spaced out on purpose, the space goes between written syllables, and not inside them. A written syllable is one or more symbols that belong together.<sup>25</sup> CSS does not always do this: Chrome 159 also put space inside a syllable, in three of the nine fonts we tested.<sup>26</sup> | स्वा ग त म् ("welcome", spaced out on purpose) |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), used for Chinese and Japanese, and [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) and [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), used for Japanese | Start with zero. Characters are normally placed with no extra space, in Japanese<sup>27</sup> and in Chinese.<sup>28</sup> Equal space is added for particular jobs, such as short Japanese headings.<sup>29</sup> | ひらがな ("hiragana") |

In analytics, tracking means something else: recording what people do on a website or in an app.<sup>30</sup> So when you ask a web developer for this setting, say "letter spacing".

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), tracking (called letter spacing in Figma and CSS) is part of typography, and is related to your [text styles](../design-systems/text-style.md) and to the scripts your languages are written in. It matters because the tracking in a text style reaches every label with that style, in every language. The same space can make a small label easier to read in English, and break up the words in a script whose characters are meant to touch. One setting does not work for all languages, so tracking may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which languages keep the tracking of a text style, and which ones need another value. Then the characters in a small label can be easier to tell apart ([legibility](legibility.md)), and the words in every language stay whole.

Take a small label in capitals, such as SETTINGS on a button. Some fonts, especially at different sizes and when the [weights](../../programming-terms/fonts/font-weight.md) are a little bit thicker, start to look very smushy, and you may be tempted to add some spacing between those letters so that it's easier to read. So your team adds a tracking of 50 to the text style, as a letter spacing of `5%` in Figma, and every button gets it. That may work if you're only working in English.

Then your product adds Hindi, which is written in the Devanagari script. With the same tracking, the line along the top of a word such as नमस्ते (namaste) breaks into pieces in some fonts, and stays whole in others. So a test in one font does not tell your team that the next font is safe.

So your team sets the tracking to zero for Hindi, and the line stays whole. That is a signal that your tokens may need a language theme, with values for each language. In the code, English keeps the tracking of 50, and Hindi overrides it with zero. In Figma, a percentage that you type does not change with a theme, so each text style with tracking needs a second style for Hindi, at zero. A team without tokens can make that second text style too, and a developer sets the zero for Hindi in the CSS.

### Do and don't

| Do | Don't |
| --- | --- |
| Decide the tracking for each language: start from the table above, or at zero for a script that is not in it. Look for advice that was written for its [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md),<sup>31</sup> and ask somebody who reads the language: "Is every word still in one piece?" A browser can hide a mistake, so look on the finished page too: where the table says zero, `letter-spacing` has to be `normal` or `0px`, under Inspect, in the tab Computed. | Copy the tracking of an English label into every language. |
| Add a little tracking to words in capitals, in a script that has them. Butterick's Practical Typography, a style guide, suggests `0.05em` to `0.12em`.<sup>32</sup> | Spread the letters so far that another letter would fit in the gap.<sup>33</sup> |
| Start with no tracking for lowercase text in paragraphs.<sup>34</sup> Typographers often add some when the text is smaller than 9 point,<sup>35</sup> which is 12 pixels in CSS,<sup>36</sup> or `0.75rem`, and take some away from headlines.<sup>37</sup> So add it to small text only when that looks crowded, with the steps on [Letter spacing](letter-spacing.md#do-and-dont). A [`rem`](font-size.md#definition) is a unit based on the reader's base text size, which is usually 16 pixels. | Give every text style the same tracking. |
| Let buttons grow with their labels, because readers can add tracking too. WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard, requires that no content is lost when somebody sets the tracking to 0.12 times the font size, together with [other text spacing](readability.md) (Level AA).<sup>38</sup> <sup>39</sup> Some languages and scripts do not use all of these settings. For them, only the ones that they use count.<sup>40</sup> | Give a button a fixed width that only fits your own tracking. |

### Common mistake

**Saying "kerning" when you mean tracking.**<sup>41</sup> A note such as "add some kerning to the labels" can send a web developer to `font-kerning`. That CSS property controls whether the kerning stored in the font is used,<sup>42</sup> and it cannot space out a whole label. In SwiftUI, `kerning` does space out the whole label,<sup>43</sup> but `tracking` is the better one to ask for, because `kerning` can leave letters such as ffl together. So say that the space between all the characters changes, and give the value with its unit.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Letter spacing: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) and in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing), the code that styles web pages. It can also mean the space itself, so it has [its own page](letter-spacing.md)
* Character spacing: another name in [Butterick's Practical Typography](https://practicaltypography.com/letterspacing.html), a style guide<sup>44</sup>

### Related terms and mentions

<details>

<summary>To set it for a language: do the symbols stand apart? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most letters in a word connect. Set tracking to zero, because some software may pull them apart, even if your browser does not
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the symbols hang from a line that can break where space is added, so do not space out ordinary words
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): in Chinese and Japanese text, the characters are normally placed with no extra space between them
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): used beside Han characters in Japanese text. Extra space is kept for particular jobs, such as a short heading
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that connects symbols. Keep tracking at zero in a script with this rule, because space can break the joins
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): used for some of the words in Japanese text. Like the other Japanese characters, it is normally set with no extra space
* [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md): its letters connect, so CSS gives it the same rule for tracking as Arabic
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. It can break where space is added

</details>

<details>

<summary>To plan for several languages: why can one value not serve them all? (6)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can bring a script with connected symbols, so decide the tracking again
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): letters usually stand apart, so tracking works. Most advice about it is for Latin letters, so look at the result in another script with capitals, such as Cyrillic
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Check what a script allows between its symbols before you choose a style
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts, the symbols of a word are meant to touch
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): added space can come out uneven inside a word, so keep the tracking at zero
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Look for advice about spacing that was written for it, because advice for English may not fit

</details>

<details>

<summary>To save it and use it again: where does the value live? (7)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. It calls tracking `letter-spacing`, and a value in `em` grows with the font size
* [Design system](../design-system.md): shares one text style across many labels, so one tracking value can reach every language in the product
* [Design token](../design-token.md): a named design decision that tools and code share. Save tracking as a share of the font size, and check that each tool reads it that way
* [Font size](font-size.md): the number that sets how large text is. Save tracking as a share of it, so that the space grows with the text
* [Letter spacing](letter-spacing.md): the space itself, and the setting for tracking in Figma and CSS. A tracking of 50 is `0.05em` in CSS and `5%` in Figma
* [Text style](../design-systems/text-style.md): saves tracking together with the font, the weight, the size and the line height, so that every label gets the same
* [Theme](../theme.md): in the code, it can give the tracking token another value for one language, such as zero for Hindi or Arabic

</details>

<details>

<summary>To make text easy to read: when does more space help? (8)</summary>

* [Accessibility](../design-systems/accessibility.md): some people themselves add space between characters. No content is allowed to get lost when they do, up to 0.12 times the font size
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Some fonts look crowded at small sizes, and a little tracking can keep Latin letters apart
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Letters can start to look crowded in a thicker weight, so look at the tracking again when you change it
* [Legibility](legibility.md): how easily a reader can recognise characters. A little tracking can keep the letters of a small label apart
* [Readability](readability.md): how comfortably a reader moves through a block of text. Lowercase text at reading sizes does not usually need tracking
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. When its letters connect, tracking can pull them apart, so keep it at zero
* [Small caps](small-caps.md): shapes like capital letters, but shorter. They usually need extra tracking, like words in capitals
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. The tracking that suited the old one may not suit a new one, so look at your small labels again

</details>

<details>

<summary>To talk about space in text: what moves, and what is it called? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Tracking changes the space between them, and in some scripts they are meant to touch
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. To move only one pair of glyphs, use kerning and not tracking
* [Kerning](kerning.md): a change to the space between one pair of glyphs. Tracking is added on top of it, to every pair
* [Leading](leading.md): space between lines, and not between characters
* [Ligature](../../programming-terms/fonts/ligature.md): two or more letters drawn as one shape, such as the ffi in office. On a web page, tracking takes an optional one apart. In Figma it can stay whole, so switch Ligatures off there

</details>

<details>

<summary>Backlinks: 11 pages that link to Tracking</summary>

**Typography (6):** [Kerning](kerning.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Small caps](small-caps.md)

**Writing systems & script terms (2):** [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md)

**Font terms (1):** [Font weight](../../programming-terms/fonts/font-weight.md)

**Text shaping & layout terms (1):** [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Tracking: the letter-spacing property (CSS Text Module Level 3, W3C)](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
* Foundations: [Letterspacing (Butterick's Practical Typography)](https://practicaltypography.com/letterspacing.html)

## Cited sources

1. "is the adjustment of the horizontal white space between the letters in a block of text" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
2. "Positive values of letter-spacing spread characters further apart, while negative values of letter-spacing bring characters closer together" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
3. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
4. "Capital letters usually appear at the beginning of a word or sentence, so they’re designed to fit correctly next to lowercase letters. But when you use capital letters together, that spacing looks too tight" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
5. "Letter spacing lets you define the space between characters in a word, line, or paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
7. "Letterspacing is the spacing between individual letterforms in a block of text" and "Typically, letterspacing is defined by the type designer" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
8. "Tracking describes the letter spacing process in the manual printing process and is usually represented in 1/1000em" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
9. "Kerning and tracking are measured in 1/1000 em, a unit relative to the current type size" - About kerning and tracking, Adobe InDesign help [https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html](https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html)
10. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
11. "You can use this formula to convert tracking to letter spacing: letter spacing = tracking/1000" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
12. "Sets text letter-spacing in em units" - TextView, Android Developers, read 2 January 2027 [https://developer.android.com/reference/android/widget/TextView](https://developer.android.com/reference/android/widget/TextView)
13. "amount of space (in SP or EM) to add between letters" - TextStyle, Jetpack Compose, Android Developers, read 2 January 2027 [https://developer.android.com/reference/kotlin/androidx/compose/ui/text/TextStyle](https://developer.android.com/reference/kotlin/androidx/compose/ui/text/TextStyle)
14. "Tracking adds space, measured in points, between the characters in the text view" - tracking(_:), SwiftUI, Apple Developer Documentation, read 2 January 2027 [https://developer.apple.com/documentation/swiftui/text/tracking%28_:%29](https://developer.apple.com/documentation/swiftui/text/tracking%28_:%29). In our own test, January 2027, in SwiftUI on a Mac, a tracking of 8 made SETTINGS 64 points wider, at 16 points and at 32 points. SwiftUI does not keep other languages at zero by itself: in the system font at 60 points, a tracking of 7.2 broke the top line of नमस्ते, and made سلام wider
15. "When the effective spacing between two characters is not zero (due to either justification or a non-zero value of letter-spacing), user agents should not apply optional ligatures" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
16. Our own test, December 2026: the word Welcome in ten fonts from Google Fonts that look like handwriting, in Chrome 159 and Firefox 162 on a Mac. With `letter-spacing: 0.12em` gaps opened or got wider in all ten. With `0.05em` the letters still touched in Pacifico and Lobster. The others were Dancing Script, Great Vibes, Sacramento, Allura, Satisfy, Yellowtail, Parisienne and Kaushan Script
17. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
18. A browser may turn the space "into some form of cursive elongation", and "if the UA cannot expand text from a cursive script without breaking its cursive connections, it must not apply spacing between any pair of that script’s typographic letter units at all" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
19. Our own test, December 2026: كتب and دار and مرحبا and سلام at 100px, in Chrome 159 and Firefox 162 on a Mac. Each word was as wide with `letter-spacing` at `0.05em` and `0.12em` as at `0`. The fonts were Noto Sans Arabic, Noto Naskh Arabic, Cairo, Tajawal, Amiri, Noto Nastaliq Urdu, Vazirmatn, Geeza Pro, Baghdad, Arial and Times New Roman. As a check, SETTINGS in the font Inter did get wider
20. "This suppresses letter-spacing for characters from cursive scripts, as required by the spec" - Bug 1342835, Bugzilla, Mozilla. It is marked as fixed in Firefox 148. Older versions could add the space [https://bugzilla.mozilla.org/show_bug.cgi?id=1342835](https://bugzilla.mozilla.org/show_bug.cgi?id=1342835)
21. "Letter spacing shouldn't break Arabic words" - Bug 195745, WebKit Bugzilla. WebKit is the part of Safari that shows web pages. The bug was open again in December 2026 [https://bugs.webkit.org/show_bug.cgi?id=195745](https://bugs.webkit.org/show_bug.cgi?id=195745)
22. "The following Unicode scripts are included: Arabic, Hanifi Rohingya, Mandaic, Mongolian, N’Ko, Phags Pa, Syriac" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, Appendix D: Scripts and Spacing [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script). In our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, a word of five letters in Noto Sans Adlam got the added space five times, and an Arabic word in Noto Sans Arabic not once
23. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
24. Our own test, December 2026: नमस्ते on a web page in Chrome 159 and Firefox 162 on a Mac, with `letter-spacing` at `0`, `0.05em` and `0.12em`. A tracking of 50 is `0.05em`. At `0` the top line had no gaps in any font. At `0.05em` it broke in Noto Sans Devanagari, Mukta, Devanagari Sangam MN and Devanagari MT, and not in Noto Serif Devanagari, Hind, Poppins, Tiro Devanagari Hindi, Baloo 2 and Kohinoor Devanagari. At `0.12em` it broke in all ten
25. "in case of Indian language, the space needs to be introduced after each syllable for correct representation" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
26. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: स्ते, one written syllable, with `letter-spacing: 10px`. Chrome added the space twice in Noto Sans Devanagari, Devanagari MT and Shree Devanagari 714, and once in Mukta, Hind, Tiro Devanagari Hindi, Kohinoor Devanagari, Devanagari Sangam MN and ITF Devanagari. Firefox added it once in all nine
27. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
28. "When composing a line with characters, in principle, no extra spacing appears between their character frames" - Requirements for Chinese Text Layout, W3C Group Note Draft, 6.3.1 Principles for arranging characters during Chinese composition [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
29. "Fixed inter-character spacing is used for the headings with few characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
30. "Event Tracking in Matomo goes beyond page views by showing what users actually do on your website or app" - Event Tracking, Matomo, a web analytics tool [https://matomo.org/guide/reports/event-tracking/](https://matomo.org/guide/reports/event-tracking/)
31. "Authors are encouraged to follow locally available guidance for improving readability and legibility of text in their writing system" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing, Note 2 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
32. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
33. "If the spaces between letters are large enough to fit more letters, you’ve gone overboard" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
34. "Lowercase letters don’t ordinarily need letterspacing" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
35. "typographers will often add letterspacing to lowercase text smaller than 9 point in order to keep the spaces between letters distinct" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
36. "1pt = 1/72nd of 1in" and "1px = 1/96th of 1in" - CSS Values and Units Module Level 4, W3C Working Draft, 6.2 Absolute lengths [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#absolute-lengths](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#absolute-lengths)
37. "typographers will often remove letterspacing from lowercase text used at larger sizes" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
38. "Letter spacing (tracking) to at least 0.12 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
39. "no loss of content or functionality occurs by setting all of the following and by changing no other style property" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
40. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
41. "Many novice typographers mistakenly talk about kerning when they actually mean tracking" - Tracking, or letter-spacing, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/tracking_letter_spacing](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing)
42. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
43. "Sets the spacing, or kerning, between characters" and "Use positive kerning to widen the spacing between characters" - kerning(_:), SwiftUI, Apple Developer Documentation, read 2 January 2027 [https://developer.apple.com/documentation/swiftui/text/kerning%28_:%29](https://developer.apple.com/documentation/swiftui/text/kerning%28_:%29). In our own test, January 2027, in SwiftUI on a Mac, a kerning of 8 and a tracking of 8 made SETTINGS equally wide. In "raffle" in Hoefler Text at 60 points, the ffl stayed one shape with a kerning of 3, and came apart with a tracking of 3
44. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
