---
term: Tracking
slug: tracking
aliases: []
level: foundational
depth: core
summary: Tracking is the adjustment of the space between all the characters in a piece of text by the same amount.
related:
  - kerning
  - leading
  - letter-spacing
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: "Tracking: the letter-spacing property (CSS Text Module Level 3, W3C)"
    url: https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property
    type: code
  - title: Letterspacing (Butterick's Practical Typography)
    url: https://practicaltypography.com/letterspacing.html
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Tracking

## Definition

Tracking is the adjustment of the space between all the characters in a piece of text by the same amount.<sup>1</sup>

Tracking is one of the spacing decisions in [typography](../../terms/typography.md), the work of deciding how written text looks.<sup>2</sup>

It is a typographer's word for making a piece of text looser or tighter all the way through, by adding the same small amount of space between its letters or taking the same amount away. It is not [kerning](kerning.md), which adjusts one pair of letters and leaves the others alone.<sup>3</sup> In design tools and in CSS, the code that styles web pages, the control that sets tracking is called [letter spacing](letter-spacing.md).<sup>4</sup>

### Why it matters in design systems

Look at a word in capital letters on a button or a shop sign. The letters usually stand a little further apart than they would inside a sentence, and somebody chose that. If kerning is tweezers for one letter pair, tracking is the volume knob for the whole line. Turn it up to open text out, down to pull it tighter.

It matters most in two places. The first is text in capitals. Capital letters are designed to sit beside lowercase letters, so a row of capitals on its own looks too tight.<sup>5</sup> The second is small text. Typographers often add space to lowercase text below 9 point to keep the gaps between letters clear,<sup>6</sup> and take space away from the same letters at headline sizes.<sup>7</sup>

Ordinary lowercase body text is the place to leave alone.<sup>8</sup> Even a small amount shows there. One test is to ask whether another letter would fit in the gap. If it would, the tracking has gone too far.<sup>9</sup>

All of that advice comes from the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and it does not carry over to every [script](../../language-terms/writing-systems-and-scripts/script.md), the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) a [language](../../language-terms/linguistics/language.md) is written with. Capital letters are the first limit. Latin letters come in uppercase and lowercase pairs,<sup>10</sup> and a rule about capitals has nothing to act on in a script that has none.

The larger limit is the idea of space between letters itself. What a script does with that space is a rule of the script, and it comes before any choice a designer makes:

* **Letters that connect.** In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) most of the letters in a word connect, a script rule called [joining](../../language-terms/writing-systems-and-scripts/joining.md). In كتب, three letters are written as one connected shape. Moving two joined letters apart or together gives a bad result,<sup>11</sup> so even space between every letter is not on offer. Arabic text is stretched another way, by lengthening the connection between joined letters, which is called kashida.<sup>12</sup> That stretch is usually not equal between all the letters,<sup>13</sup> so it is not tracking under another name.
* **Letters that group.** For Indian languages, with [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) as the script studied, spaced-out text puts the space after each syllable and not after each letter.<sup>14</sup>
* **Characters that sit in squares.** Japanese text starts from the opposite habit. Its [characters](../../programming-terms/text-in-software/character.md) are normally placed with no extra space at all, which is called solid setting.<sup>15</sup> Even spacing is kept for particular jobs, such as a heading with only a few characters.<sup>16</sup>

Tracking also has its own unit. It is usually counted in thousandths of an em,<sup>17</sup> and an em is a length equal to the size the text is set at.<sup>18</sup> A tracking value of 50 is 50 thousandths of the text size, which CSS writes as `0.05em`.<sup>19</sup> Because the value is a share of the text size, it keeps its look when the text gets bigger or smaller.

For a [design system](../design-system.md), settle tracking once as part of each text [style](../design-systems/style.md), or in the [design tokens](../design-token.md) behind it, and do not leave it to each designer. In Latin text, capitals and small labels usually want a small positive value and body text usually wants none. Then make the decision again for every other script the product uses, starting from what that script does with space. A value chosen for Latin capitals describes nothing in Arabic or Japanese.

### Example

An all-caps label like "SETTINGS" usually looks better with a touch of positive tracking, spreading every letter apart evenly so the caps don't feel jammed together. Butterick's Practical Typography, a guide to typography, gives a range of `0.05em` to `0.12em` for capitals.<sup>20</sup> That is one guide's advice and not a rule. On a 12 pixel label, `0.08em` comes to about 1 pixel between each pair of letters.

### Also called

Figma: Letter spacing · CSS: `letter-spacing`. Typographers also write letterspacing as one word, or say character spacing.<sup>21</sup> The control that design tools and CSS offer has its own entry, under letter spacing.

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Character](../../programming-terms/text-in-software/character.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Kerning](kerning.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Style](../design-systems/style.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Typography](../../terms/typography.md) · [Typography](./)

### Further reading

* Code & specs: [Tracking: the letter-spacing property (CSS Text Module Level 3, W3C)](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
* Foundations: [Letterspacing (Butterick's Practical Typography)](https://practicaltypography.com/letterspacing.html)

### Sources

1. "is the adjustment of the horizontal white space between the letters in a block of text" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "Unlike kerning, which affects only designated pairs of letters, letterspacing affects every pair" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
4. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
5. "Capital letters usually appear at the beginning of a word or sentence, so they’re designed to fit correctly next to lowercase letters. But when you use capital letters together, that spacing looks too tight" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
6. "typographers will often add letterspacing to lowercase text smaller than 9 point in order to keep the spaces between letters distinct" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
7. "typographers will often remove letterspacing from lowercase text used at larger sizes" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
8. "Lowercase letters don’t ordinarily need letterspacing" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
9. "If the spaces between letters are large enough to fit more letters, you’ve gone overboard" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
10. "Latin letters come in uppercase and lowercase pairs" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I, Latin [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
11. "Moving two joined characters closer to or further from each other creates undesirable results" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 4.3.7.1 Joining and Intra-Word Spaces [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_spacing](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_joining_and_spacing)
12. "Kashida refers to extending the horizontal connection between joined letters" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 7.2.5 Kashida [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_justification_kashida](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_justification_kashida)
13. "These instances do not correspond to letter-spacing in non-cursive scripts, however. Apart from the fact that the stretching is indicated by stretching the baseline between characters, the stretching is not usually equidistant between all characters in the stretched text" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 7.3 Text spacing [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_spacing](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/#h_spacing)
14. "in case of Indian language, the space needs to be introduced after each syllable for correct representation" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
15. "no extra spacing appears between their character frame. This is called solid setting" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
16. "Fixed inter-character spacing is used for the headings with few characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 2.1.3 Principles of Arrangement of Kanji and Kana Characters [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#principles_of_arrangement_of_kanji_and_kana_characters)
17. "Tracking describes the letter spacing process in the manual printing process and is usually represented in 1/1000em" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
18. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
19. "You can use this formula to convert tracking to letter spacing: letter spacing = tracking/1000" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
20. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
21. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
