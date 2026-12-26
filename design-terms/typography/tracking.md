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
updated: 2026-12-26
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

For example, take the word SETTINGS on a button. With a little tracking, every gap between its letters opens by the same amount. With negative tracking, every gap gets smaller. Figma and CSS, the code that styles web pages, call this setting [letter spacing](letter-spacing.md).<sup>2</sup>

Tracking is not [kerning](kerning.md), which adjusts one pair of letters and leaves the others alone.<sup>3</sup> The two add up, because tracking comes on top of the kerning in the font.<sup>4</sup>

Tracking is usually counted in thousandths of an em,<sup>5</sup> and an em is a length equal to the font size.<sup>6</sup> So a tracking of 50 is 5 percent of the font size, and the space grows and shrinks with the text. The Letter spacing page shows how to type that number into CSS and Figma.

### Why it matters in design systems

Tracking connects the rules of a script to a setting that a team saves once and uses in many places. Pay the most attention to it when the typeface changes, when text is small or in capitals, and when the product adds a [language](../../language-terms/linguistics/language.md) in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used for writing.

Take the small label on a button. Some [fonts](../../programming-terms/fonts/font.md), especially at different sizes and when the weights are a little bit thicker, start to look very smushy, and you may be tempted to add some spacing between those letters so that it's easier to read. In capitals the letters look even tighter, because capitals are designed to sit beside lowercase letters.<sup>7</sup> So the team adds a little tracking and saves it in the [text style](../design-systems/text-style.md), and every button gets it. That may work if you're only working in English.

Then the product adds Arabic. Space between letters assumes letters that stand apart, and in the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) most of the letters in a word connect, a script rule called [joining](../../language-terms/writing-systems-and-scripts/joining.md). Moving two joined letters apart gives a bad result.<sup>8</sup> The space that helped the English label can break the words on the Arabic one, although nobody changed the style.

Software may not catch it. CSS says that a browser may stretch the connections between the letters, and has to add no space at all if stretching would break them.<sup>9</sup> It still advises against letter spacing in connected scripts, because browsers can give different results.<sup>10</sup>

Each script expects something else. This glossary does not cover every script. Select a linked term to read more:

| Script | What it expects of the space between characters | Example |
| --- | --- | --- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) | Letters stand apart, so space can go between any two of them. Words in capitals are the usual place to add some.<sup>11</sup> | SETTINGS |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Most letters in a word connect. CSS has the same rule for a few more connected scripts, such as [Mongolian](../../language-terms/writing-systems-and-scripts/mongolian-script.md) and N'Ko.<sup>12</sup> | كتب |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) | Space goes after each syllable and not after each letter.<sup>13</sup> The bar along the top of the word, the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md), breaks at each space.<sup>14</sup> | स्वा ग त म् |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) and [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), as used for Japanese | Characters are normally placed with no extra space.<sup>15</sup> Even space is added for particular jobs, such as a heading with only a few characters.<sup>16</sup> | ひらがな ("hiragana") |

A reader can change the tracking too. WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard, requires that nothing is lost when somebody sets it to 0.12 times the font size, together with other text spacing (Level AA).<sup>17</sup><sup>18</sup> More space makes a label longer, so its button needs room to grow. The [Readability](readability.md) page has the whole rule.

So one value cannot serve every language. A team decides the tracking for each script, and zero is a real choice. A [theme](../theme.md) for the language can then give the same [design token](../design-token.md), a named design decision that tools and code share, another value.

### Do and don't

| Do | Don't |
| --- | --- |
| Add a little tracking to words in capitals, in a script that has them. Butterick's Practical Typography, a style guide, suggests `0.05em` to `0.12em`, which is 5 to 12 percent of the font size.<sup>19</sup> | Spread the letters so far that another letter would fit in the gap.<sup>20</sup> |
| Start with no tracking for lowercase text at reading sizes, because it does not usually need any.<sup>21</sup> Typographers often add some below 9 point,<sup>22</sup> and take some away from headlines.<sup>23</sup> | Give every text style the same tracking. |
| Decide the value for each script with somebody who reads it, and write down the reason, even when the value is zero. | Copy the value from English capitals into every language. |

### Common mistake

**Saying "kerning" when you mean tracking.** Google Fonts Knowledge says that many people who are new to typography do this.<sup>24</sup> A note such as "add some kerning to the labels" can send a developer to `font-kerning`. That CSS property controls the kerning stored in the font,<sup>25</sup> and it cannot space out a whole label. Say tracking or letter spacing, and give the value.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Letter spacing: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) and in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing), the code that styles web pages. It is often written in another unit, so it has [its own page](letter-spacing.md)
* Character spacing: another name in [Butterick's Practical Typography](https://practicaltypography.com/letterspacing.html), a style guide<sup>26</sup>

### Related terms and mentions

<details>

<summary>To set it for a language: do the letters stand apart? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most letters in a word connect, so space between them can break the word
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): when text is spread out, the space goes after each syllable and not after each letter
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): in Japanese text, the characters are normally placed with no extra space between them
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): used beside Han characters in Japanese text. Extra space is kept for particular jobs, such as a short heading
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that connects letters. Tracking has to stay at zero in a script with this rule, or the joins break
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): used for some of the words in Japanese text. Like the other Japanese characters, it is normally set with no extra space
* [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md): its letters connect, so CSS gives it the same rule for tracking as Arabic
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. It breaks wherever space is added

</details>

<details>

<summary>To plan for several languages: why can one value not serve them all? (4)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can bring a script with connected letters, so decide the tracking again
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): letters stand apart, so tracking works here. Most advice about it is for Latin letters
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. What a script does with the space between letters comes before any choice of style
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts, the symbols of a word are meant to touch

</details>

<details>

<summary>To save it and use it again: where does the value live? (4)</summary>

* [Design token](../design-token.md): a named design decision that tools and code share. Save tracking as a share of the font size in it, so that the space grows with the text
* [Letter spacing](letter-spacing.md): the setting for tracking in Figma and CSS. A tracking of 50 is `0.05em` there, or `5%`
* [Text style](../design-systems/text-style.md): saves tracking together with the font, the size and the line height, so that every label gets the same
* [Theme](../theme.md): can give the same token another tracking for a language, such as zero for Arabic

</details>

<details>

<summary>To make text easy to read: when does more space help? (4)</summary>

* [Accessibility](../design-systems/accessibility.md): some people add space between letters themselves. Nothing may be lost when they do, up to 0.12 times the font size
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the letters. Some fonts look crowded at small sizes, and that is a common reason to add tracking
* [Readability](readability.md): how comfortably a reader moves through a block of text. Lowercase text at reading sizes does not usually need tracking
* [Small caps](small-caps.md): capitals in a smaller design. They need extra tracking, like words in capitals

</details>

<details>

<summary>To talk about space in text: which other words sound close? (2)</summary>

* [Kerning](kerning.md): the space between one pair of letters. Tracking is added on top of it, to every pair
* [Leading](leading.md): space between lines, and not between letters

</details>

<details>

<summary>Backlinks: 12 pages that link to Tracking</summary>

**Typography (5):** [Kerning](kerning.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Small caps](small-caps.md)

**Writing systems & script terms (2):** [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md)

**Design tokens (1):** [Design token](../design-token.md)

**Design systems (2):** [Design system](../design-system.md) · [Style](../design-systems/style.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Tracking: the letter-spacing property (CSS Text Module Level 3, W3C)](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
* Foundations: [Letterspacing (Butterick's Practical Typography)](https://practicaltypography.com/letterspacing.html)

## Cited sources

1. "is the adjustment of the horizontal white space between the letters in a block of text" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
2. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
3. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
4. "Letter-spacing is applied after bidi reordering and is in addition to kerning and word-spacing" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
5. "Tracking describes the letter spacing process in the manual printing process and is usually represented in 1/1000em" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
7. "Capital letters usually appear at the beginning of a word or sentence, so they’re designed to fit correctly next to lowercase letters. But when you use capital letters together, that spacing looks too tight" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
8. "Moving two joined characters closer to or further from each other creates undesirable results" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 4.3.7.1 Joining and Intra-Word Spaces [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_spacing](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_spacing)
9. "if the UA cannot expand text from a cursive script without breaking its cursive connections, it must not apply spacing between any pair of that script’s typographic letter units at all" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
10. "Authors should avoid applying letter-spacing to cursive scripts unless they are prepared to accept non-interoperable results" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2.1 Cursive Scripts [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-tracking)
11. "Always add letterspacing to caps to make them easier to read" - All caps, Butterick's Practical Typography [https://practicaltypography.com/all-caps.html](https://practicaltypography.com/all-caps.html)
12. "The following Unicode scripts are included: Arabic, Hanifi Rohingya, Mandaic, Mongolian, N’Ko, Phags Pa, Syriac" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, Appendix D: Scripts and Spacing [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#cursive-script)
13. "in case of Indian language, the space needs to be introduced after each syllable for correct representation" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
14. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
15. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
16. "Fixed inter-character spacing is used for the headings with few characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
17. "Letter spacing (tracking) to at least 0.12 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
18. "no loss of content or functionality occurs by setting all of the following and by changing no other style property" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
19. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
20. "If the spaces between letters are large enough to fit more letters, you’ve gone overboard" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
21. "Lowercase letters don’t ordinarily need letterspacing" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
22. "typographers will often add letterspacing to lowercase text smaller than 9 point in order to keep the spaces between letters distinct" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
23. "typographers will often remove letterspacing from lowercase text used at larger sizes" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
24. "Many novice typographers mistakenly talk about kerning when they actually mean tracking" - Tracking, or letter-spacing, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/tracking_letter_spacing](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing)
25. "This property controls metric kerning, kerning that utilizes adjustment data contained in the font" - CSS Fonts Module Level 4, W3C Working Draft, 6.3 Kerning: the font-kerning property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-kerning-prop)
26. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
