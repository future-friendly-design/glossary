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

For example, take the word SETTINGS on a button. With a little tracking, every gap between its letters opens by the same amount. Figma<sup>2</sup> and [CSS](../../programming-terms/css.md), the code that styles web pages,<sup>3</sup> call this setting [letter spacing](letter-spacing.md).

Tracking is not [kerning](kerning.md), which changes the space between one pair of [glyphs](../../programming-terms/fonts/glyph.md) and leaves the others alone.<sup>4</sup>

Tracking is usually counted in thousandths of an em.<sup>5</sup> One em is as long as the font size,<sup>6</sup> so a tracking of 50 is 5 percent of the font size.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), tracking is part of typography, and is related to your [text styles](../design-systems/text-style.md) and to the [scripts](../../language-terms/writing-systems-and-scripts/script.md) your [languages](../../language-terms/linguistics/language.md) are written in. It matters because one setting reaches every label with that style, in every language. The added space can make a label easier to read in English, and break up the words in a script whose [characters](../../programming-terms/text-in-software/character.md) are meant to touch.

Take the small label on a button. Some [fonts](../../programming-terms/fonts/font.md), especially at different sizes and when the [weights](../../programming-terms/fonts/font-weight.md) are a little bit thicker, start to look very smushy, and you may be tempted to add some spacing between those letters so that it's easier to read. Words in capitals can look even tighter, because capitals are designed to sit beside lowercase letters.<sup>7</sup> So your team adds a tracking of 50 to the text style, and every button gets it. That may work if you're only working in English.

Then your product adds Hindi, which is written in the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) script. The [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) of a Hindi word hang from a line along the top, called the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md). The new space breaks that line into pieces.<sup>8</sup> We saw it happen to the word नमस्ते (namaste) in Chrome and Firefox.<sup>9</sup>

So your team sets the tracking to zero for Hindi, and the line is whole again. If the tracking is saved as a [design token](../design-token.md), a [theme](../theme.md) in the code can give Hindi its own value.

Check the tracking again when you change the [typeface](../../programming-terms/fonts/typeface.md), and when you add a language in another script.

This glossary does not cover every script. Select a linked term to read more:

| Script | What it expects of the space between characters | Example |
| --- | --- | --- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) | Letters usually stand apart, so space can usually go between them. But space can split a [ligature](../../programming-terms/fonts/ligature.md), two or more letters drawn as one shape,<sup>10</sup> and the connected letters of a [handwriting style of typeface](script-typeface.md).<sup>11</sup> | SETTINGS |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Most letters in a word connect, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md). CSS says that a browser must not add space if that would break the connections.<sup>12</sup> In our test, Chrome and Firefox added none.<sup>13</sup> But MDN, a guide for web developers, warns that the text may look broken,<sup>14</sup> so set the tracking to zero. The same CSS rule covers a few more scripts, such as [Mongolian](../../language-terms/writing-systems-and-scripts/mongolian-script.md) and N'Ko.<sup>15</sup> | كتب |
| Devanagari | Do not space out ordinary words. When a word is spaced out on purpose, the space goes after each written syllable, which is one or more symbols that belong together.<sup>16</sup> When we raised the tracking to `0.12em`, a gap also opened inside the syllable स्ते in Chrome, but not in Firefox.<sup>17</sup> | स्वा ग त म् |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) and [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), as used for Japanese | Characters are normally placed with no extra space.<sup>18</sup> Equal space between them is added for particular jobs, such as a heading with only a few characters.<sup>19</sup> | ひらがな ("hiragana") |

### Do and don't

| Do | Don't |
| --- | --- |
| Decide the tracking for each language. Look for advice that was written for its [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md),<sup>20</sup> and ask somebody who reads it. | Copy the tracking of an English label into every language. |
| Add a little tracking to words in capitals, in a script that has them. Butterick's Practical Typography, a style guide, suggests `0.05em` to `0.12em`.<sup>21</sup> | Spread the letters so far that another letter would fit in the gap.<sup>22</sup> |
| Start with no tracking for lowercase text at reading sizes.<sup>23</sup> Typographers often add some below 9 point,<sup>24</sup> and take some away from headlines.<sup>25</sup> | Give every text style the same tracking. |
| Let buttons grow with their labels, because readers can add tracking too. WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard, requires that no content is lost when somebody sets it to 0.12 times the font size, together with [other text spacing](readability.md) (Level AA).<sup>26</sup> <sup>27</sup> Text in a script that does not use letter spacing is an exception.<sup>28</sup> | Give a button a fixed width that only fits your own tracking. |

### Common mistake

**Saying "kerning" when you mean tracking.**<sup>29</sup> A note such as "add some kerning to the labels" can send a developer to `font-kerning`. That CSS property controls whether the kerning stored in the font is used,<sup>30</sup> and it cannot space out a whole label. Say tracking or letter spacing, and give the value.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Letter spacing: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) and in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing), the code that styles web pages. It is often written in another unit, so it has [its own page](letter-spacing.md)
* Character spacing: another name in [Butterick's Practical Typography](https://practicaltypography.com/letterspacing.html), a style guide<sup>31</sup>

### Related terms and mentions

<details>

<summary>To set it for a language: do the symbols stand apart? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most letters in a word connect. Set tracking to zero, because some software may pull them apart, even if your browser does not
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the symbols hang from a line that can break where space is added, so do not space out ordinary words
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): in Japanese text, the characters are normally placed with no extra space between them
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): used beside Han characters in Japanese text. Extra space is kept for particular jobs, such as a short heading
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that connects symbols. Keep tracking at zero in a script with this rule, because space can break the joins
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): used for some of the words in Japanese text. Like the other Japanese characters, it is normally set with no extra space
* [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md): its letters connect, so CSS gives it the same rule for tracking as Arabic
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. It can break where space is added

</details>

<details>

<summary>To plan for several languages: why can one value not serve them all? (6)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can bring a script with connected symbols, so decide the tracking again
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): letters usually stand apart, so tracking works. Advice about capitals and small text may hold only for Latin letters
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Check what a script allows between its symbols before you choose a style
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts, the symbols of a word are meant to touch
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): marks sit above and below the consonants, so test any tracking with real Thai words
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Look for advice about spacing that was written for it, because advice for English may not fit

</details>

<details>

<summary>To save it and use it again: where does the value live? (6)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. It calls tracking `letter-spacing`, and a value in `em` grows with the font size
* [Design system](../design-system.md): shares one text style across many labels, so one tracking value can reach every language in the product
* [Design token](../design-token.md): a named design decision that tools and code share. Save tracking as a share of the font size, and check that each tool reads it that way
* [Letter spacing](letter-spacing.md): the setting for tracking in Figma and CSS. A tracking of 50 is `0.05em` in CSS and `5%` in Figma
* [Text style](../design-systems/text-style.md): saves tracking together with the font, the weight, the size and the line height, so that every label gets the same
* [Theme](../theme.md): in the code, it can give the tracking token another value for one language, such as zero for Hindi or Arabic

</details>

<details>

<summary>To make text easy to read: when does more space help? (8)</summary>

* [Accessibility](../design-systems/accessibility.md): some people themselves add space between characters. Nothing may be lost when they do, up to 0.12 times the font size
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Some fonts look crowded at small sizes, and a little tracking can keep Latin letters apart
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Letters can start to look crowded in a thicker weight, so look at the tracking again when you change it
* [Ligature](../../programming-terms/fonts/ligature.md): two or more letters drawn as one shape, such as the ffi in office. Tracking takes an optional one apart, so the word can look different
* [Readability](readability.md): how comfortably a reader moves through a block of text. Lowercase text at reading sizes does not usually need tracking
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. When its letters connect, tracking can pull them apart, so keep it at zero
* [Small caps](small-caps.md): capitals in a smaller design. They usually need extra tracking, like words in capitals
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. The tracking that suited the old one may not suit a new one, so look at your small labels again

</details>

<details>

<summary>To talk about space in text: what moves, and what is it called? (4)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Tracking changes the space between them, and in some scripts they are meant to touch
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. To move only one pair of glyphs, use kerning and not tracking
* [Kerning](kerning.md): a change to the space between one pair of glyphs. Tracking is added on top of it, to every pair
* [Leading](leading.md): space between lines, and not between characters

</details>

<details>

<summary>Backlinks: 10 pages that link to Tracking</summary>

**Typography (6):** [Kerning](kerning.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Small caps](small-caps.md)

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
5. "Tracking describes the letter spacing process in the manual printing process and is usually represented in 1/1000em" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
7. "Capital letters usually appear at the beginning of a word or sentence, so they’re designed to fit correctly next to lowercase letters. But when you use capital letters together, that spacing looks too tight" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
8. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
9. Our own test, December 2026: नमस्ते in the font Noto Sans Devanagari, on a web page in Chrome 159 and Firefox 162 on a Mac, with `letter-spacing` at `0`, `0.05em` and `0.12em`. At `0` the top line had no gaps. A tracking of 50 is `0.05em`
10. "When the effective spacing between two characters is not zero (due to either justification or a non-zero value of letter-spacing), user agents should not apply optional ligatures" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
11. Our own test, December 2026: the word Welcome in the font Pacifico, in Chrome 159 and Firefox 162 on a Mac. With `letter-spacing: 0.05em` the letters still touched. With `0.12em` gaps opened between all of them
12. "if the UA cannot expand text from a cursive script without breaking its cursive connections, it must not apply spacing between any pair of that script’s typographic letter units at all" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
13. Our own test, December 2026: كتب in the font Noto Sans Arabic at 100px, in Chrome 159 and Firefox 162 on a Mac. It was 187.8 pixels wide with `letter-spacing` at `0`, `0.05em` and `0.12em`. As a check, SETTINGS in the font Inter did get wider each time
14. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
15. "The following Unicode scripts are included: Arabic, Hanifi Rohingya, Mandaic, Mongolian, N’Ko, Phags Pa, Syriac" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, Appendix D: Scripts and Spacing [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script)
16. "in case of Indian language, the space needs to be introduced after each syllable for correct representation" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
17. Our own test, December 2026: the same word, font and browsers as in the test with नमस्ते above. With `0.05em`, स्ते looked whole in both browsers. In Chrome the space was already there, hidden because the shapes overlap. With `0.12em`, a gap showed inside it in Chrome 159 and not in Firefox 162
18. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
19. "Fixed inter-character spacing is used for the headings with few characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
20. "Authors are encouraged to follow locally available guidance for improving readability and legibility of text in their writing system" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing, Note 2 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
21. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
22. "If the spaces between letters are large enough to fit more letters, you’ve gone overboard" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
23. "Lowercase letters don’t ordinarily need letterspacing" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
24. "typographers will often add letterspacing to lowercase text smaller than 9 point in order to keep the spaces between letters distinct" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
25. "typographers will often remove letterspacing from lowercase text used at larger sizes" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
26. "Letter spacing (tracking) to at least 0.12 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
27. "no loss of content or functionality occurs by setting all of the following and by changing no other style property" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
28. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
29. "Many novice typographers mistakenly talk about kerning when they actually mean tracking" - Tracking, or letter-spacing, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/tracking_letter_spacing](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing)
30. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
31. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
