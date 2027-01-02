---
term: Faux bold
slug: faux-bold
aliases:
  - fake bold
  - synthetic bold
keywords:
  - fake bold
  - synthetic bold
level: intermediate
depth: deep
summary: >-
  Faux bold is an imitation of bold text that software makes by thickening the
  shapes of a regular font, because it has no bold font to use.
related:
  - faux-italic
  - font-weight
  - variable-font
child_of: font-weight
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-synthesis (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis
    type: code
  - title: Using b and i elements (W3C Internationalization)
    url: https://www.w3.org/International/questions/qa-b-and-i-tags
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Faux bold

## Definition

Faux bold is an imitation of bold text that software makes by thickening the shapes of a regular font, because it has no bold font to use.<sup>1</sup> <sup>2</sup>

For example, here is a word in the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), مستشفى ("hospital"), three times:

<figure><img src="../../.gitbook/assets/faux-bold-arabic.png" alt="The Arabic word مستشفى three times. In regular, the three dots above the letter ش stand apart. In faux bold, the strokes are thicker and the three dots touch. In the real bold, the strokes are thicker still and the dots stand apart."><figcaption><p>The same word in regular, faux bold and real bold, in Noto Sans Arabic. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Look at the letter with three dots, ش. In the faux bold, its dots run together. In the real bold, they stand apart. In Arabic, dots tell many letters apart.<sup>3</sup>

"Faux" is French for false, and the same thing is called fake bold or synthetic bold. A real bold is usually a separate [font](font.md), the file that holds the shapes software uses to show text. Faux bold is not drawn by anyone. The software may, for example, add a thin line around each regular shape.<sup>4</sup>

What you get depends on the [font weights](font-weight.md) that the product loads. A weight is how thick the strokes are:

| What is asked for | What the browser has | What the reader gets |
| --- | --- | --- |
| Bold | A bold font in the same family | Real bold |
| Bold | Only the regular font | Usually faux bold<sup>5</sup> |
| Bold, with faking switched off | Only the regular font | Regular, with no bold at all<sup>6</sup> |
| Medium | Only the regular font | Regular. In our test, browsers never faked a medium<sup>7</sup> |

Faux bold has only one thickness. In our test, 600, 700, 800 and 900 all looked the same, and usually lighter than the real bold.<sup>8</sup>

The web's font specification says that a faked style may be better than nothing, but is not as good as a font made for the purpose.<sup>9</sup> In Chinese, Japanese and Korean, a faked style can make text harder to read, or even change the meaning of the text.<sup>10</sup>

Figma, a design tool, does not make a faux bold, its support team said in January 2025.<sup>11</sup> Browsers do. So the design can look right, and the product can still have a fake in it.

A bold from a [variable font](variable-font.md), one file with a range of weights, is real when 700 is in its range. One mistake in the code can still cause a fake, and the page on variable fonts shows it.<sup>12</sup> [Faux italic](faux-italic.md) is the same kind of imitation. There, the software slants the shapes.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), faux bold is part of the code that shows your text, and is related to font weight and to [emphasis](../../design-terms/design-tokens/emphasis.md), what makes one part stand out. It matters because the browser fakes a bold without telling anybody, and in some [scripts](../../language-terms/writing-systems-and-scripts/script.md) the fake can be hard to read. A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). Bold may not suit every language, so the weight may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language). So your team has to decide for each language whether the browser may fake a bold, and what shows importance when it may not. Then people can read the words that matter most.

Say your product shows a warning in bold, and it adds Arabic. The developer loads only the regular font for Arabic. So the browser fakes the bold, and the dots in the warning run together. The team works in English, where the bold is real, so nobody sees it.

Bold is also not used in the same way in every language. Here are four examples:

| Language | Bold |
| --- | --- |
| [Chinese](../../language-terms/writing-systems-and-scripts/cjk.md) | Often used for headings<sup>13</sup> |
| [Hindi](../../language-terms/writing-systems-and-scripts/devanagari.md) | People disagree. In a discussion at W3C, a group wanted to discourage it, and others answered that it has long been used in print.<sup>14</sup> One guide to the script says that it is not a traditional way to make words stand out<sup>15</sup> |
| [Japanese](../../language-terms/writing-systems-and-scripts/cjk.md) | Writers may avoid it at small sizes, because many [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md) are complicated<sup>16</sup> |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) | In newspapers and magazines, common for emphasis and for names of things<sup>17</sup> |

Is your language not here? Ask somebody who reads it, and do not take the answer from another language with the same script.

### Common mistake

**Checking bold only in the [brand](../../design-terms/design-tokens/brand.md) font.** Software chooses a font for each [character](../text-in-software/character.md),<sup>18</sup> so another script is often shown in another font. The brand [typeface](typeface.md) may have six weights, and the one for Thai only one. So one bold [text style](../../design-terms/design-systems/text-style.md) can be real in English and faked in Thai.

### In practice

* **Find the fakes, bold and italic.** This test is for web pages. We did not try it in phone apps.
  1. A developer makes a test page with the product's own [CSS](../css.md), the code that styles web pages. It shows each text style that is semibold, bold or heavier, or italic, with a sentence in each language, and the same sentence in regular below it. The developer copies the sentences from the product together with their language tags. If nothing is translated yet, the person who reads the language writes one. Two more words are there as a check, one in bold and one in italic, in a font that the page loads only in regular. Any font file that has only a regular weight, and no italic, will do, such as [Didact Gothic](https://fonts.google.com/specimen/Didact+Gothic). The developer gives both words `style="font-synthesis: weight style"`, so that an ordinary rule in your CSS does not stop the faking.
  2. The developer makes a second copy of the page, with this line added: `* { font-synthesis: none !important; }`. It stops the browser from faking.
  3. The designer opens the two pages side by side, in Chrome and in Firefox, on a computer that does not have the product's fonts installed. A Mac comes with many [Noto fonts](noto-fonts.md). So the developer checks in Chrome, under Rendered Fonts, where the font of each text comes from. The page on [fallback fonts](fallback-font.md#in-practice) shows where to look. If it says "Local file", the result is true only for this computer.
  4. The designer looks at the two check words first. For each word, there are three possible results:
     * **It changes.** The bold word is thinner on the second page, or the leaning word stands upright there. The test works for this style.
     * **It is plain on both pages:** not bold, or not leaning. The developer looks in your CSS for a rule with `!important` that forbids this fake. If there is one, the browser does not fake this style where the rule works. If the rule is only for the language of the check word, put the word in another language, and look again. If there is no such rule, the developer repairs the test page.
     * **It is bold or leans on both pages.** Either the line from step 2 does not work, for example because a rule with `!important` in your CSS is stronger, or the word is in a font that has a real bold or italic. The developer repairs the test.
  5. If a rule forbids both fakes for all text, there is nothing to find, and the test ends here. Otherwise the designer compares the other text, for each style whose check word changed:
      * **It changes.** Bold text is thinner on the second page, or leaning text stands upright there. It was faked.<sup>19</sup>
      * **It is bold or leans on both pages.** The developer looks whether the product loads this style for the font of that text, the one under Rendered Fonts. An italic for English does not count for Arabic. If the product loads it, the style is real. If it does not, and the text is not in a local file, the style was faked. Then a rule with `!important` in your CSS, often for one language, keeps the fake on the second page.
      * **It looks like the regular sentence below it, on both pages.** Then people cannot see the bold or the italic. There are two usual causes. A rule stops the faking, and the page loads no real bold or italic for this language. Or the rule that loads the font names a weight that its file does not have. The developer loads the real style, or the designer shows importance in another way, as the point "Then show importance in another way" below says.

  If no other text changes, the test found no fake in these texts on this computer. Text in a font that the device chose can still be faked on another device. The test also does not show a medium that became regular. The page on font weight has a test for that.
* **Then look for a real bold.** The designer looks for a bold in the font family of each script, and the developer loads that file. If the family has no bold, the designer looks for another font, with somebody who reads the language.
* **If there is no good bold, switch faking off for that language.** For Arabic, the developer writes `:lang(ar) { font-synthesis-weight: none; }`.<sup>20</sup> The rule works only where the text has the right [language tag](../internationalization-and-localization/language-tag.md), here `ar`, and where no stronger rule sets `font-synthesis`.
* **Then show importance in another way.** With faking off, the warning looks like ordinary text. So the designer chooses something else for that language, such as a colour, a larger size or an icon, together with somebody who reads it. Keep the name of the style, such as `strong`, because it says what the text is for. In the language theme, its [tokens](../../design-terms/design-token.md) (named design decisions) for weight and colour can hold other values for Arabic.
* **Look at the finished screen,** in Chrome and in Firefox, with somebody who reads the language. The designer asks two questions: can you read every word, and can you see which words matter most?

***

## References

**Parent:** [Font weight](font-weight.md)

**Also called:**

* Fake, pseudo or synthesized: other words for "faux" in [Google Fonts Knowledge](https://fonts.google.com/knowledge/glossary/faux_fake_pseudo_synthesized)
* Synthesized bold: the name in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-4/#font-synthesis-weight)

### Related terms and mentions

<details>

<summary>To find out why bold looks wrong: is it a real one? (6)</summary>

* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. It may have no bold, although your main font does
* [Faux italic](faux-italic.md): the same kind of imitation for italic, made by slanting the regular shapes. A family with no bold file may have no italic file, so check both
* [Font](font.md): the file that holds the shapes. A real bold is usually a file of its own, so check that the product loads it
* [Font coverage](font-coverage.md): the characters a font has shapes for. A real bold file can cover fewer characters than the regular one, so part of a bold word can appear in a different font, although the rest is a real bold. Check the bold file too
* [Typeface](typeface.md): the design that a font carries. A family may have a real bold for one script and not cover another at all, so check its scripts as well as its weights
* [Variable font](variable-font.md): one file that can hold a range of weights. A bold inside that range is real, because it comes from the type designer's drawings

</details>

<details>

<summary>To use bold in every language: what can go wrong? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): faux bold can make the dots of a letter run together, and dots tell letters apart. CSS can switch it off for Arabic text only
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Some characters are too detailed for bold at small sizes, so test bold at the size that people will see
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the script of Hindi. People disagree on bold there, so ask a reader before you use it for importance
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used for Chinese and, in part, for Japanese and Korean. Writers of Japanese may avoid bold at small sizes, so ask somebody who reads the language
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Bold does not suit every script equally well
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. One with many strokes may not look good in bold at a small size, so test bold with real text
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): a font for Thai may have only one weight, so look at your bold style with Thai text

</details>

<details>

<summary>To test your bold: where can it be real in one place and faked in another? (4)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): a brand's font may have six weights, and the font for another script only one, so do not check bold only in the brand font
* [Character](../text-in-software/character.md): software chooses a font for each character, so one line can have real bold and faux bold
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. A Mac comes with many of them, so a bold can look real there although the product does not load it
* [Text style](../../design-terms/design-systems/text-style.md): a set of text settings that is saved and used again. One bold text style can show real bold in one script and faux bold in another

</details>

<details>

<summary>To set a rule for the system: what should happen when there is no bold? (7)</summary>

* [CSS](../css.md): the code that styles web pages. `font-synthesis-weight: none` stops a browser from imitating bold, so text whose font has no bold stays lighter
* [Design system](../../design-terms/design-system.md): list the font for each script, and check that it has the weights your styles use
* [Design token](../../design-terms/design-token.md): a design decision with a name. Name it for its meaning, such as strong, and its value can be different for each script
* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. Without a real bold, it can come from something else, such as colour or size
* [Language](../../language-terms/linguistics/language.md): bold is not the usual way to show importance in every language, so ask somebody who reads it
* [Language tag](../internationalization-and-localization/language-tag.md): a short code for the language of a text, such as `ar`. A rule that switches faux bold off for one language works only where the tag is right
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can give your strong text another colour in a language that has no good bold

</details>

<details>

<summary>Backlinks: 14 pages that link to Faux bold</summary>

**Font terms (6):** [Fallback font](fallback-font.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font weight](font-weight.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (5):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Typography (1):** [Small caps](../../design-terms/typography/small-caps.md)

**Programming Terms (1):** [CSS](../css.md)

**Internationalization & localization terms (1):** [Case mapping](../internationalization-and-localization/case-mapping.md)

</details>

### Further learning

* Code & specs: [font-synthesis (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
* Foundations: [Using b and i elements (W3C Internationalization)](https://www.w3.org/International/questions/qa-b-and-i-tags)

## Cited sources

1. "bold faces are often synthesized by user agents for faces that lack actual bold faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
2. "Synthetic font faces are a fallback strategy to provide an approximation to the requested font when a font family lacks a suitable face" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
3. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html). Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: in Noto Sans Arabic, Noto Naskh Arabic and SF Arabic, the dots of ش touched in faux bold, all three of them in Chrome and at least two in Firefox. They stood apart in the real bold of Noto Sans Arabic
4. "synthesize a bold face by drawing a thin stroke around each glyph" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
5. "This property controls whether user agents are allowed to synthesize bold or oblique font faces when a font family lacks bold or italic faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.8. Controlling synthetic faces: the font-synthesis property [https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop](https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop)
6. "If ‘weight’ is not specified, user agents must not synthesize bold faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.8. Controlling synthetic faces: the font-synthesis property [https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop](https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop)
7. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: a family with one file, in each of Public Sans (Latin), Noto Sans Arabic, Noto Sans Thai, Noto Sans Devanagari and Noto Sans JP. With 500, the regular font was shown. With 600, 700, 800 and 900, a bold was faked, the same one each time
8. Our own test, as in the source above, counting the dark pixels. The faux bold had 16 to 28 percent more than the regular, and the real bold 42 to 70 percent more. In one other font, Noto Naskh Arabic, large faux bold in Chrome was as dark as the real bold
9. "Synthesis is a fallback strategy because the end result, while perhaps better than nothing at all, does not meet the level of quality of a face designed for the purpose" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
10. "Fonts used for Chinese, Japanese, Korean and other logographic scripts tend not to include these variants and synthesizing them might impede the legibility or change the meaning of the text" - font-synthesis, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
11. "At present, Figma does not support faux font weights." - Figma Community Support, Figma Forum, 17 January 2025 [https://forum.figma.com/suggest-a-feature-11/be-able-to-set-to-italic-with-the-blinker-font-8093/index2.html](https://forum.figma.com/suggest-a-feature-11/be-able-to-set-to-italic-with-the-blinker-font-8093/index2.html)
12. "Variable fonts, where the font designer has provided one or more axes of variation do not count as font synthesis and their use is not affected by the font-synthesis property" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro). Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: five variable fonts gave a faked bold when their `@font-face` rules named only 400, or only 400 and 500
13. "Both Hei or bold Song are usually used." (about typefaces for headings) - Requirements for Chinese Text Layout (CLREQ), W3C [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/)
14. "Discourage bold, italic for Devanagari as a font style" (notes of a meeting), and two answers: "Use of bold types, especially in titling, is a feature of the typography of Indian scripts dating back to the 19th Century" and "Bold has always been in use in printed text" - a discussion in W3C's project on Indic languages, October 2018. The people who answered are known to us only by their user names [https://github.com/w3c/iip/issues/27](https://github.com/w3c/iip/issues/27)
15. "Italicisation and bolding are not traditionally used for highlighting text in Devanagari." - Hindi orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
16. "Japanese authors may want to avoid both italicization and bolding, since their characters are too complicated to look good in small sizes with these effects" - Using b and i elements, W3C Internationalization [https://www.w3.org/International/questions/qa-b-and-i-tags](https://www.w3.org/International/questions/qa-b-and-i-tags)
17. "It’s common to see bold (or sometimes bold italic) used this way for inline emphasis and names of things" - Thai italics part 1: Usage, Ben Mitchell, Fontpad [https://www.fontpad.co.uk/thai-italics-1/](https://www.fontpad.co.uk/thai-italics-1/)
18. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation: 5. Font Matching Algorithm [https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm](https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm)
19. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: with this line, every faked bold and every faked slant went back to the shapes of the font, in five scripts, and no real bold or italic changed. By the CSS specification, the line also stops imitated small caps. A rule with `!important` for one language, `:lang(ar) { font-synthesis: style !important; }`, kept the faked slant of Arabic text on the second page
20. "using the :lang() pseudo-class, you can disable the browser from synthesizing bold and oblique characters for a language, in this case Arabic" - font-synthesis, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
