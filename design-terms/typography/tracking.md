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
updated: 2026-12-28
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
license: CC-BY-4.0
tags:
  - typography
---

# Tracking

## Definition

In [typography](../../terms/typography.md), tracking is the adjustment of the space between all the characters in a piece of text by the same amount.<sup>1</sup>

For example, take the word SETTINGS on a button. With a little tracking, every gap between its letters opens by the same amount. With negative tracking, every gap gets smaller. Figma<sup>2</sup> and CSS, the code that styles web pages,<sup>3</sup> call this setting [letter spacing](letter-spacing.md).

Tracking is not [kerning](kerning.md), which adjusts one pair of glyphs, the shapes in a font, and leaves the others alone.<sup>4</sup> The two add up, because tracking comes on top of the kerning in the font.<sup>5</sup>

Tracking is usually counted in thousandths of an em,<sup>6</sup> and an em is a length equal to the font size.<sup>7</sup> So a tracking of 50 is 5 percent of the font size, and the space grows and shrinks with the text. The Letter spacing page shows how to type that number into CSS and Figma.

### Why it matters in design systems

Tracking is one of the text settings in the typography part of a [design system](../design-system.md). A team saves it once, in a [text style](../design-systems/text-style.md), and every label with that style gets the same space between its characters. But some ways of writing keep characters together, and the space can pull them apart. So look at it again when text is small or in capitals, and when the product adds a [language](../../language-terms/linguistics/language.md) in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used for writing.

Take the small label on a button. Some [fonts](../../programming-terms/fonts/font.md), especially at different sizes and when the weights are a little bit thicker, start to look very smushy, and you may be tempted to add some spacing between those letters so that it's easier to read. In capitals the letters look even tighter, because capitals are designed to sit beside lowercase letters.<sup>8</sup> So the team adds a tracking of 50 to the text style, and every button gets it. That may work if you're only working in English.

Then the product adds Hindi, which is written in the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) script. The symbols of a Hindi word hang from a line along the top, called the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md). The browser gives the Hindi label the same tracking as the English one, and the line breaks into pieces.<sup>9</sup> We tried it with the word नमस्ते (namaste), and gaps opened in its top line in both Chrome and Firefox (December 2026).<sup>10</sup>

So the team sets the tracking to zero for Hindi, and the word is whole again. When tracking is saved as a [design token](../design-token.md), a named design decision that tools and code share, a [theme](../theme.md) in the code can give it another value for one language, and the English labels keep their space. In a Figma text style, a typed percentage stays the same in every theme, so Hindi needs a text style of its own.

What the space does to a word depends on the script, and on the software. This glossary does not cover every script. Select a linked term to read more:

| Script | What it expects of the space between characters | Example |
| --- | --- | --- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) | Letters usually stand apart, so space can usually go between them. Words in capitals are the usual place to add some.<sup>11</sup> But space can split a [ligature](../../programming-terms/fonts/ligature.md), two or more letters drawn as one shape,<sup>12</sup> and the connected letters of a [handwriting style of typeface](script-typeface.md).<sup>13</sup> | SETTINGS |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Most letters in a word connect, a script rule called [joining](../../language-terms/writing-systems-and-scripts/joining.md). CSS says that a browser must not add space if that would break the connections.<sup>14</sup> In Chrome and Firefox our test word stayed whole, with no space inside it (December 2026).<sup>15</sup> Other software may pull the letters apart,<sup>16</sup> so set the tracking to zero. The CSS rule covers a few more scripts, such as [Mongolian](../../language-terms/writing-systems-and-scripts/mongolian-script.md) and N'Ko.<sup>17</sup> | كتب |
| Devanagari | Space goes after each written syllable, one or more symbols that belong together, and not after each symbol.<sup>18</sup> The line along the top still breaks there, so do not space out ordinary words. With `0.12em`, Chrome also split the syllable स्ते, and Firefox did not (December 2026).<sup>19</sup> | स्वा ग त म् |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) and [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), as used for Japanese | Characters are normally placed with no extra space.<sup>20</sup> Equal space between them is added for particular jobs, such as a heading with only a few characters.<sup>21</sup> | ひらがな ("hiragana") |

A reader can change the tracking too. WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard, requires that no content is lost when somebody sets it to 0.12 times the font size, together with other text spacing (Level AA).<sup>22</sup> <sup>23</sup> Text in a script that does not use letter spacing is an exception.<sup>24</sup> More space makes a label longer, so its button needs room to grow. The [Readability](readability.md) page has the whole rule.

### Do and don't

| Do | Don't |
| --- | --- |
| Decide the tracking for each language. Look for advice that was written for its writing system,<sup>25</sup> and ask somebody who reads it. | Copy the tracking of an English label into every language. |
| Add a little tracking to words in capitals, in a script that has them. Butterick's Practical Typography, a style guide, suggests `0.05em` to `0.12em`, which is 5 to 12 percent of the font size.<sup>26</sup> | Spread the letters so far that another letter would fit in the gap.<sup>27</sup> |
| Start with no tracking for lowercase text at reading sizes, because it does not usually need any.<sup>28</sup> Typographers often add some below 9 point,<sup>29</sup> and take some away from headlines.<sup>30</sup> | Give every text style the same tracking. |

### Common mistake

**Saying "kerning" when you mean tracking.** Google Fonts Knowledge says that many people who are new to typography do this.<sup>31</sup> A note such as "add some kerning to the labels" can send a developer to `font-kerning`. That CSS property controls whether the kerning stored in the font is used,<sup>32</sup> and it cannot space out a whole label. Say tracking or letter spacing, and give the value.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Letter spacing: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) and in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing), the code that styles web pages. It is often written in another unit, so it has [its own page](letter-spacing.md)
* Character spacing: another name in [Butterick's Practical Typography](https://practicaltypography.com/letterspacing.html), a style guide<sup>33</sup>

### Related terms and mentions

<details>

<summary>To set it for a language: do the symbols stand apart? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most letters in a word connect. Set tracking to zero, because some software may pull them apart, even if your browser does not
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the symbols hang from a line that breaks wherever space is added, so do not space out ordinary words
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): in Japanese text, the characters are normally placed with no extra space between them
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): used beside Han characters in Japanese text. Extra space is kept for particular jobs, such as a short heading
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that connects symbols. Keep tracking at zero in a script with this rule, because space can break the joins
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): used for some of the words in Japanese text. Like the other Japanese characters, it is normally set with no extra space
* [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md): its letters connect, so CSS gives it the same rule for tracking as Arabic
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. It breaks wherever space is added

</details>

<details>

<summary>To plan for several languages: why can one value not serve them all? (5)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can bring a script with connected symbols, so decide the tracking again
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): letters usually stand apart, so tracking works. Advice about capitals and small text may hold only for Latin letters
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Check what a script allows between its symbols before you choose a style
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts, the symbols of a word are meant to touch
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): marks sit above and below the consonants, so test any tracking with real Thai words

</details>

<details>

<summary>To save it and use it again: where does the value live? (5)</summary>

* [Design system](../design-system.md): shares one text style across many labels, so one tracking value can reach every language in the product
* [Design token](../design-token.md): a named design decision that tools and code share. Save tracking as a share of the font size, and check that each tool reads it that way
* [Letter spacing](letter-spacing.md): the setting for tracking in Figma and CSS. A tracking of 50 is `0.05em` in CSS and `5%` in Figma
* [Text style](../design-systems/text-style.md): saves tracking together with the font, the weight, the size and the line height, so that every label gets the same
* [Theme](../theme.md): in the code, it can give the tracking token another value for one language, such as zero for Hindi or Arabic

</details>

<details>

<summary>To make text easy to read: when does more space help? (6)</summary>

* [Accessibility](../design-systems/accessibility.md): some people themselves add space between characters. Nothing may be lost when they do, up to 0.12 times the font size
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Some fonts look crowded at small sizes, and a little tracking can keep Latin letters apart
* [Ligature](../../programming-terms/fonts/ligature.md): two or more letters drawn as one shape, such as the ffi in office. Tracking takes an optional one apart, so the word can look different
* [Readability](readability.md): how comfortably a reader moves through a block of text. Lowercase text at reading sizes does not usually need tracking
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. When its letters connect, tracking pulls them apart, so keep it at zero
* [Small caps](small-caps.md): capitals in a smaller design. They need extra tracking, like words in capitals

</details>

<details>

<summary>To talk about space in text: which other words sound close? (2)</summary>

* [Kerning](kerning.md): a change to the space between one pair of glyphs. Tracking is added on top of it, to every pair
* [Leading](leading.md): space between lines, and not between characters

</details>

<details>

<summary>Backlinks: 9 pages that link to Tracking</summary>

**Typography (5):** [Kerning](kerning.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Small caps](small-caps.md)

**Writing systems & script terms (2):** [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md)

**Text shaping & layout terms (1):** [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Tracking: the letter-spacing property (CSS Text Module Level 3, W3C)](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
* Foundations: [Letterspacing (Butterick's Practical Typography)](https://practicaltypography.com/letterspacing.html)

## Cited sources

1. "is the adjustment of the horizontal white space between the letters in a block of text" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
2. "Letter spacing lets you define the space between characters in a word, line, or paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
3. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
4. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
5. "Letter-spacing is applied after bidi reordering and is in addition to kerning and word-spacing" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
6. "Tracking describes the letter spacing process in the manual printing process and is usually represented in 1/1000em" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
7. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
8. "Capital letters usually appear at the beginning of a word or sentence, so they’re designed to fit correctly next to lowercase letters. But when you use capital letters together, that spacing looks too tight" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
9. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
10. Our own test, December 2026: नमस्ते in the font Noto Sans Devanagari, on a web page in Chrome 159 and Firefox 162 on a Mac, with `letter-spacing` at `0`, `0.05em` and `0.12em`. At `0` the top line had no gaps. A tracking of 50 is `0.05em`
11. "Always add letterspacing to caps to make them easier to read" - All caps, Butterick's Practical Typography [https://practicaltypography.com/all-caps.html](https://practicaltypography.com/all-caps.html)
12. "When the effective spacing between two characters is not zero (due to either justification or a non-zero value of letter-spacing), user agents should not apply optional ligatures" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
13. Our own test, December 2026: the word Welcome in the font Pacifico, in Chrome 159 and Firefox 162 on a Mac. With `letter-spacing: 0.12em`, some of the connections between the letters broke
14. "if the UA cannot expand text from a cursive script without breaking its cursive connections, it must not apply spacing between any pair of that script’s typographic letter units at all" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
15. Our own test, December 2026: كتب in the font Noto Sans Arabic at 100px, in Chrome 159 and Firefox 162 on a Mac. It was 187.8 pixels wide with `letter-spacing` at `0`, `0.05em` and `0.12em`. As a check, SETTINGS in the font Inter did get wider each time
16. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
17. "The following Unicode scripts are included: Arabic, Hanifi Rohingya, Mandaic, Mongolian, N’Ko, Phags Pa, Syriac" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, Appendix D: Scripts and Spacing [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script)
18. "in case of Indian language, the space needs to be introduced after each syllable for correct representation" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
19. Our own test, December 2026: the same word, font and browsers as in source 10. With `0.05em`, स्ते looked whole in both browsers. With `0.12em`, a gap showed inside it in Chrome 159 and not in Firefox 162
20. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
21. "Fixed inter-character spacing is used for the headings with few characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
22. "Letter spacing (tracking) to at least 0.12 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
23. "no loss of content or functionality occurs by setting all of the following and by changing no other style property" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
24. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
25. "Authors are encouraged to follow locally available guidance for improving readability and legibility of text in their writing system" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing, Note 2 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
26. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
27. "If the spaces between letters are large enough to fit more letters, you’ve gone overboard" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
28. "Lowercase letters don’t ordinarily need letterspacing" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
29. "typographers will often add letterspacing to lowercase text smaller than 9 point in order to keep the spaces between letters distinct" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
30. "typographers will often remove letterspacing from lowercase text used at larger sizes" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
31. "Many novice typographers mistakenly talk about kerning when they actually mean tracking" - Tracking, or letter-spacing, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/tracking_letter_spacing](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing)
32. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
33. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
