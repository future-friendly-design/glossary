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
updated: 2026-12-26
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

Faux bold imitates a [font weight](font-weight.md), which is how thick the strokes of a [font](font.md) are. A font is the file that holds the shapes software uses to show text.

"Faux" is French for false, and the same thing is called fake bold or synthetic bold. A real bold is usually a separate font that a type designer drew. Faux bold is not drawn by anyone. The software may, for example, take each regular shape and add a thin extra outline around it.<sup>3</sup> Its partner, [faux italic](faux-italic.md), is made by leaning the shapes over instead of thickening them.

### Why it matters in design systems

Press the bold button and the text gets heavier. It feels like one action with one result. What happens next depends on which font files are there to use:

| What is asked for              | What the software has          | What the reader gets                                                 |
| ------------------------------ | ------------------------------ | -------------------------------------------------------------------- |
| Bold                           | A bold font in the same family | Real bold, the shapes a type designer drew for that [weight](font-weight.md)           |
| Bold                           | Only the regular font          | In a browser, often faux bold: the regular shapes, thickened by the software<sup>4</sup> |
| Bold, with faking switched off | Only the regular font          | The regular font, with no bold at all<sup>5</sup>                    |

The second row is the one nobody chooses. Nothing announces it, and at a glance the text does look bolder. The web's font specification calls it a fallback, perhaps better than nothing but below the quality of a font designed for the purpose.<sup>6</sup> It works like a [fallback font](fallback-font.md), something software uses when the thing it wanted is missing.

In English text the cost is appearance. The faked bold looks rougher than a drawn one. In Chinese, Japanese and Korean the cost can be the text itself: a faked style can make it harder to read, or even change what it says.<sup>7</sup> A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and rules used to write one or more [languages](../../language-terms/linguistics/language.md), and bold does not suit every script's shapes equally. Japanese authors may avoid both bold and italic, because characters such as 漢字 ("kanji", the Han characters used in Japanese) are too complicated to look good at small sizes with those effects.<sup>8</sup>

That points at an assumption worth noticing. Bold as the way to mark something important is a habit of some writing traditions, and it is not the preferred one everywhere.<sup>9</sup> East Asian documents traditionally mark emphasis with small dots or other symbols placed beside each character.<sup>10</sup>

A [design system](../../design-terms/design-system.md) can write this assumption down without meaning to. A [token](../../design-terms/design-token.md) called "strong" with the value "bold" says two things at once: that every font family the product uses has a bold, and that bold is how every script shows importance. A token is a named design decision that tools and code share. For a product in one language with one [font family](typeface.md), both may be true. For a product in several scripts, check the first and ask the second. Name the token for what it means, such as strong or [emphasis](../../design-terms/design-tokens/emphasis.md), and let its value differ by script. Use a real bold where the font family has one and the script uses it, and a different treatment where it does not.

### Common mistake

Checking bold only in the [brand](../../design-terms/design-tokens/brand.md) font. A product in several scripts often shows each one in a different font, because a font has shapes only for the scripts it was drawn for, and the font that steps in is chosen [character](../text-in-software/character.md) by character.<sup>11</sup> The brand family may have six weights. The font that appears for [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) or [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) text may have one. So the same "bold" style gives real bold in one script and faux bold in the next, on the same screen, and a review done in English never sees it.

### In practice

* **Supply a real bold for every script you ship.** List the fonts the product uses for each script, and check each one has the weights your [styles](../../design-terms/design-systems/style.md) ask for. A bold inside the range of a [variable font](variable-font.md), one file that can hold a range of weights, is real as well: it is worked out from the type designer's own drawings, and the CSS specification does not count it as faked.<sup>12</sup>
* **Switch faking off where it does harm.** On the web, this is set in [CSS](../css.md), the code that styles web pages: `font-synthesis-weight: none` tells the browser not to fake bold.<sup>13</sup> It can be set for one language only, so Arabic text, for example, never gets a faked bold.<sup>14</sup> Remember what the third row of the table shows: the text then appears in the regular font, so the emphasis needs another way to be seen.
* **Look for it at a large size.** Set one word in the bold style, as large as the screen allows, beside the same word in a font you know has a real bold. Side by side, the difference between drawn and faked is much easier to see than it is in running text. Do this once for each script, in the browser and in each design tool your team uses.

***

## References

**Parent:** [Font weight](font-weight.md)

**Also called:**

* Fake, pseudo or synthesized: other words for "faux" in [Google Fonts Knowledge](https://fonts.google.com/knowledge/glossary/faux_fake_pseudo_synthesized)
* Synthesized bold: the name in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-4/#font-synthesis-weight)

### Related terms and mentions

<details>

<summary>To find out why bold looks rough: is it a real one? (7)</summary>

* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. It may have no bold, although your main font does
* [Faux italic](faux-italic.md): the same kind of imitation for italic, made by slanting the regular shapes. A family with no bold file may have no italic file, so check both
* [Font](font.md): the file that holds the shapes. A real bold is usually a file of its own, so check that the product loads it
* [Font coverage](font-coverage.md): the characters a font has shapes for. A real bold file can cover fewer characters than the regular one, so part of a bold word can appear in a different font, although the rest is a real bold. Check the bold file too
* [Style](../../design-terms/design-systems/style.md): a set of design settings that is saved and used again. One bold text style can show real bold in one script and faux bold in another
* [Typeface](typeface.md): the design that a font carries. A family may have a real bold for one script and not cover another at all, so check its scripts as well as its weights
* [Variable font](variable-font.md): one file that can hold a range of weights. A bold inside that range is real, because it comes from the type designer's drawings

</details>

<details>

<summary>To use bold in every language: what can go wrong? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): CSS can switch faux bold off for Arabic text only. That text then needs another way to show importance
* [Brand](../../design-terms/design-tokens/brand.md): a brand's font may have six weights, and the font for another script only one, so do not check bold only in the brand font
* [Character](../text-in-software/character.md): software chooses a font for each character, so one line can have real bold and faux bold
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Some characters are too detailed for bold at small sizes, and dots beside them can show emphasis instead
* [Language](../../language-terms/linguistics/language.md): bold is not the usual way to show importance in every language, so ask somebody who reads it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Bold does not suit every script equally well
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. One with many strokes may not look good in bold at a small size, so test bold with real text
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): a font for Thai may have only one weight, so look at your bold style with Thai text

</details>

<details>

<summary>To set a rule for the system: what should happen when there is no bold? (4)</summary>

* [CSS](../css.md): the code that styles web pages. `font-synthesis-weight: none` stops a browser from imitating bold, so text whose font has no bold stays regular
* [Design system](../../design-terms/design-system.md): list the font for each script, and check that it has the weights your styles use
* [Design token](../../design-terms/design-token.md): a design decision with a name. Name it for its meaning, such as strong, and its value can be different for each script
* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. Without a real bold, it can come from something else, such as colour or size

</details>

<details>

<summary>Backlinks: 8 pages that link to Faux bold</summary>

**Font terms (6):** [Fallback font](fallback-font.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font weight](font-weight.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (1):** [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md)

**Typography (1):** [Small caps](../../design-terms/typography/small-caps.md)

</details>

### Further learning

* Code & specs: [font-synthesis (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
* Foundations: [Using b and i elements (W3C Internationalization)](https://www.w3.org/International/questions/qa-b-and-i-tags)

## Cited sources

1. "bold faces are often synthesized by user agents for faces that lack actual bold faces" - CSS Fonts Module Level 3, W3C Recommendation, 3.2 Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
2. "Synthetic font faces are a fallback strategy to provide an approximation to the requested font when a font family lacks a suitable face" - CSS Fonts Module Level 4, W3C Working Draft, 2.8 Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
3. "synthesize a bold face by drawing a thin stroke around each glyph" - CSS Fonts Module Level 4, W3C Working Draft, 2.8 Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
4. "This property controls whether user agents are allowed to synthesize bold or oblique font faces when a font family lacks bold or italic faces" - CSS Fonts Module Level 3, W3C Recommendation, 3.8 Controlling synthetic faces: the font-synthesis property [https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop](https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop)
5. "If ‘weight’ is not specified, user agents must not synthesize bold faces" - CSS Fonts Module Level 3, W3C Recommendation, 3.8 Controlling synthetic faces: the font-synthesis property [https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop](https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop)
6. "Synthesis is a fallback strategy because the end result, while perhaps better than nothing at all, does not meet the level of quality of a face designed for the purpose" - CSS Fonts Module Level 4, W3C Working Draft, 2.8 Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
7. "Fonts used for Chinese, Japanese, Korean and other logographic scripts tend not to include these variants and synthesizing them might impede the legibility or change the meaning of the text" - font-synthesis, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
8. "Japanese authors may want to avoid both italicization and bolding, since their characters are too complicated to look good in small sizes with these effects" - Using b and i elements, W3C Internationalization [https://www.w3.org/International/questions/qa-b-and-i-tags](https://www.w3.org/International/questions/qa-b-and-i-tags)
9. "You should also bear in mind that bold and italic may not be the preferred style for content in certain languages" - Using b and i elements, W3C Internationalization [https://www.w3.org/International/questions/qa-b-and-i-tags](https://www.w3.org/International/questions/qa-b-and-i-tags)
10. "East Asian documents traditionally use small symbols next to each glyph to emphasize a run of text" - CSS Text Decoration Module Level 3, W3C Candidate Recommendation Draft, 3 Emphasis Marks [https://www.w3.org/TR/css-text-decor-3/#emphasis-marks](https://www.w3.org/TR/css-text-decor-3/#emphasis-marks)
11. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation, 5 Font Matching Algorithm [https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm](https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm)
12. "Variable fonts, where the font designer has provided one or more axes of variation do not count as font synthesis and their use is not affected by the font-synthesis property" - CSS Fonts Module Level 4, W3C Working Draft, 2.8 Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
13. font-synthesis-weight: "none Synthesis of bold faces is not allowed" - CSS Fonts Module Level 4, W3C Working Draft, 2.8.1 Controlling synthesized bold: The font-synthesis-weight property [https://www.w3.org/TR/css-fonts-4/#font-synthesis-weight](https://www.w3.org/TR/css-fonts-4/#font-synthesis-weight)
14. "using the :lang() pseudo-class, you can disable the browser from synthesizing bold and oblique characters for a language, in this case Arabic" - font-synthesis, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
