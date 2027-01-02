---
term: Typeface
slug: typeface
aliases:
  - type family
  - font family
keywords:
  - type family
  - font family
level: foundational
depth: deep
summary: "A typeface is the design of symbols and marks that makes the script in a writing system look and feel cohesive."
related:
  - font
  - font-weight
  - variable-font
  - typography
child_of: typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-family (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family
    type: code
  - title: Explore text properties (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: Glossary (Monotype)
    url: https://support.monotype.com/en/articles/8949273-glossary
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Typeface

## Definition

A typeface is the design of symbols and marks that makes the script in a writing system look and feel cohesive.<sup>1</sup>

Choosing a typeface is one part of [typography](../../terms/typography.md), the work of deciding how written text looks. A [script](../../language-terms/writing-systems-and-scripts/script.md) here is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md), such as letters, used to write one or more [languages](../../language-terms/linguistics/language.md). For example, the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) is used for English and Vietnamese.

[Noto Sans](noto-fonts.md) and Noto Serif, for example, are two typefaces. The letters of Noto Serif have small finishing lines at the ends of their strokes, and those of Noto Sans have plain ends.<sup>2</sup>

The typeface provides the visual identity of written content, and its [fonts](font.md) are the files that carry a typeface into software.<sup>3</sup> Noto Sans Regular and Noto Sans Bold are two fonts of the typeface Noto Sans.<sup>4</sup>

While it's tempting to use the terms font and typeface interchangeably, they are different things that work together.

| Question | Typeface or fonts? |
| --- | --- |
| What should our product look like? | The typeface. |
| What do we hold a licence for? | The fonts. A licence is permission to use the font files.<sup>5</sup> |
| What does a page download? | The font files. |
| What does a [design token](../../design-terms/design-token.md), a named design decision such as `font-family-body`, hold? | The name of a typeface, or several names in order.<sup>6</sup> |
| Where are the shapes for each language? | In the fonts.<sup>7</sup> |

In Figma, a design tool, and in [CSS](../css.md), the code that styles web pages, you choose a typeface by its font family. Figma's help uses both words, and says that a font family is the collection of styles that make up a typeface.<sup>8</sup>

A typeface often comes in several [weights](font-weight.md), such as regular and bold, and in more than one style, such as upright and italic.<sup>9</sup> Each combination is usually a font of its own.

A typeface is drawn for particular scripts. Noto Sans has letters for Latin, and none for the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md).<sup>10</sup> Even in a script that it was drawn for, a symbol or a [mark](../../language-terms/writing-systems-and-scripts/mark.md) can be missing. Another typeface, Poppins, has every letter of English, but not the ễ that Vietnamese needs.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a typeface is part of typography, and is related to the scripts of the languages you support and to your [text styles](../../design-terms/design-systems/text-style.md). It matters because the typeface gives your words their look, and it may have no design for one of your scripts. One typeface may not suit every language, so it may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your design tokens that changes with the active language. So your team has to decide which typeface gives each script its look, and which languages need another typeface. Then people see a look that your team chose, in every language of your product.

Say your [brand](../../design-terms/design-tokens/brand.md) uses Poppins, and your product adds Arabic. Poppins has no Arabic letters,<sup>12</sup> so the browser would usually show them in another font, a [fallback font](fallback-font.md) that nobody chose. So a designer chooses one on purpose: a second typeface that sits well beside Poppins. Somebody who reads Arabic looks at real words in it, and says whether they are easy to read and fit the brand.

Then the designer gives a developer the name of the new typeface, with the weights that the design uses, and the developer adds its fonts to the product. The token `font-family-body` keeps its name. In the language theme, the designer gives it the new typeface for Arabic. French can keep Poppins, if Poppins has every symbol and mark that French needs, such as the ç. So you do not always need a language theme: a language that needs another value is the signal for it.

Arabic letters often need more room than Latin ones, so the designer checks the [line height](../../design-terms/typography/line-height.md) of each text style. If Arabic needs another value, line height may need to live in the language theme too. Arabic also runs from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md), so most of the layout of an Arabic page is mirrored.

### Common mistake

**Choosing a typeface for one language, and assuming that it works for the others.** A typeface drawn only for the Latin script has nothing to offer [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) or Arabic text. Your team does not have to draw the missing symbols and marks: that is work for a type designer who knows how the script is written and read.<sup>13</sup>

Italic can be missing too. Many scripts have no tradition of it, and fonts for Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) almost always come without one.<sup>14</sup> So if your team uses italic for [emphasis](../../design-terms/design-tokens/emphasis.md), choose another way to show emphasis in those languages.

### In practice

* **Choose a typeface for each script.** When your main typeface does not have a script, look for a companion with strokes about as thick, symbols that look about as big, and the same feeling, such as friendly or serious. Have someone who reads the language judge it in real words, because a person who cannot read it can only compare shapes. Simplified Chinese, Traditional Chinese, Japanese and Korean share characters, but their readers expect small differences in the shapes, so choose a typeface for each of the four.
* **Then check it for each language.** If a symbol or a mark is missing, as the ễ for Vietnamese is in Poppins, choose another typeface for that language, or one that has them all for the whole product. [Font coverage](font-coverage.md) shows how to check, and what to do for single names.
* **Name the tokens your designs use by role, such as body text, and not by typeface.** `font-family-body` can keep its name when a theme gives it another typeface. The name `font-family-poppins` would then be wrong.
* **Check the weights and styles before you rely on them.** Every font family has its own,<sup>15</sup> and your product can have fewer than Figma shows. So ask a developer which font files it loads. Where a bold or an italic has no file, software may fake it (see [faux bold](faux-bold.md) and [faux italic](faux-italic.md)).

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Font family: the name in CSS, the code that styles web pages, as in [`font-family`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Family: a short name for the same thing in [Monotype's glossary](https://support.monotype.com/en/articles/8949273-glossary)

### Related terms and mentions

<details>

<summary>To say what you mean: is it the design or the file? (6)</summary>

* [CSS](../css.md): the code that styles web pages. The code calls a typeface a font family, so look for the property `font-family`
* [Font](font.md): the file that carries the typeface into software. A licence is for the font files, and the look of a product comes from the typeface
* [Glyph](glyph.md): the shape a font holds for a character. The typeface is the design that these shapes share
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A typeface can have every letter of English and still lack a letter with two marks, such as the ễ
* [Script (typeface)](../../design-terms/typography/script-typeface.md): a typeface that looks like handwriting. "Script" also means a set of symbols, such as Latin, or instructions for a computer, so say which one you mean
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as the letter "e". In this glossary, the word does not mean an icon or a logo. A typeface gives each symbol its look

</details>

<details>

<summary>To add a language: which typeface goes beside the one you have? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its letters connect, so ask somebody who reads it to judge a typeface by whole words
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. One character can need another shape in Simplified Chinese, Traditional Chinese, Japanese and Korean, so choose a typeface for each of the four
* [Font coverage](font-coverage.md): the characters a font has shapes for. A typeface drawn for Latin can still lack letters that Vietnamese needs, so check each language
* [Language](../../language-terms/linguistics/language.md): list the scripts that your languages are written in, and choose a typeface for each script
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a typeface drawn only for Latin has no shapes for Thai or Arabic text
* [Noto fonts](noto-fonts.md): a free collection of fonts that are designed to look consistent across many scripts. Readers may still prefer another typeface for their script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. When your typeface does not have one, look for a typeface that does. Drawing it is work for a type designer
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): its marks can stack above the consonants, so check that a typeface for Thai still fits your line height

</details>

<details>

<summary>To check what a family has: is every weight and style you want in it? (7)</summary>

* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. A typeface for another script may have no italic, so choose what takes its place there
* [Faux bold](faux-bold.md): bold that software imitates when the family has no bold. Nobody drew it, so it is not part of the typeface
* [Faux italic](faux-italic.md): italic that software imitates by slanting the regular shapes. Some families have a real italic, and some have none
* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits, such as the ones that line up in a column of prices. Not every typeface has them
* [Font weight](font-weight.md): how thick the strokes are. One typeface may come in nine weights, and another in only one
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters, drawn to sit beside lowercase ones. Not every typeface has them
* [Variable font](variable-font.md): one file that holds a range of styles of a typeface. When weight is one of them, you may be able to use a weight between two named ones

</details>

<details>

<summary>To change the typeface: what do you look at again? (8)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. The new font has numbers of its own, so a label that looked centred may not
* [Cap height](../../design-terms/typography/cap-height.md): the height of the capital letters. They can be taller or shorter in the new typeface, so an icon that looked level with a label may not
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. The new font brings its own kerning, or none, so look at your largest headlines again
* [Legibility](../../design-terms/typography/legibility.md): how easily people can tell characters apart. The typeface decides whether "l", "I" and 1 look alike, so check codes and passwords
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. The old value may be too tight for the new typeface
* [Line length](../../design-terms/typography/line-length.md): how far a line runs. The shapes can be wider or narrower in the new typeface, so the same column holds a different number of characters
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic. When the new typeface is for one of them, most of the layout is mirrored too
* [x-height](../../design-terms/typography/x-height.md): the height of the short lowercase letters. A typeface with a large one looks bigger at the same font size

</details>

<details>

<summary>To save your choice: where does the typeface go in the system? (6)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): can have a typeface of its own. That typeface is a choice for the scripts it was drawn for, so choose one for each other script
* [Design system](../../design-terms/design-system.md): "we use this typeface" does not say which weights, styles and files, so write those down as well
* [Design token](../../design-terms/design-token.md): a design decision with a name. A token called `font-family-body` can hold one typeface for English and another for Arabic, when a theme gives it a value for each
* [Fallback font](fallback-font.md): the font software uses when yours has no shape for a character. If you choose no typeface for a script, people see that script in a fallback
* [Text style](../../design-terms/design-systems/text-style.md): saves the typeface with its weight, size and line height. When the typeface changes, check the other three
* [Theme](../../design-terms/theme.md): can give one token another typeface for each language or brand

</details>

<details>

<summary>Backlinks: 85 pages that link to Typeface</summary>

**Font terms (13):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Noto fonts](noto-fonts.md) · [OpenType features](opentype-features.md) · [Variable font](variable-font.md)

**Writing systems & script terms (33):** [Abjad](../../language-terms/writing-systems-and-scripts/abjad.md) · [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Featural script](../../language-terms/writing-systems-and-scripts/featural-alphabet.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (3):** [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Typography (18):** [Ascender](../../design-terms/typography/ascender.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (6):** [Brand](../../design-terms/design-tokens/brand.md) · [Composite token](../../design-terms/design-tokens/composite-token.md) · [Design token](../../design-terms/design-token.md) · [Emphasis](../../design-terms/design-tokens/emphasis.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md) · [Token type](../../design-terms/design-tokens/token-type.md)

**Design systems (7):** [Figma variable](../../design-terms/figma-variable.md) · [Handoff](../../design-terms/design-systems/handoff.md) · [Platform](../../design-terms/design-systems/platform.md) · [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Theme](../../design-terms/theme.md) · [Variable collection](../../design-terms/design-systems/variable-collection.md)

**Systems thinking (2):** [System](../../design-terms/systems-thinking/system.md) · [Systems thinking](../../design-terms/systems-thinking/systems-thinking.md)

**Programming Terms (2):** [CSS](../css.md) · [Script (programming)](../script-programming.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-family (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Glossary (Monotype)](https://support.monotype.com/en/articles/8949273-glossary)

## Cited sources

1. "A typeface (or font family) is a design of letters, numbers and other symbols, to be used in printing or for electronic display" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
2. "Noto Serif is a modulated (“serif”) design" - Noto Serif, description in the Google Fonts repository [https://github.com/google/fonts/blob/main/ofl/notoserif/DESCRIPTION.en_us.html](https://github.com/google/fonts/blob/main/ofl/notoserif/DESCRIPTION.en_us.html) ; "Noto Sans is an unmodulated (“sans serif”) design" - Noto Sans, description in the Google Fonts repository [https://github.com/google/fonts/blob/main/ofl/notosans/DESCRIPTION.en_us.html](https://github.com/google/fonts/blob/main/ofl/notosans/DESCRIPTION.en_us.html) ; "glyphs that have finishing strokes, flared or tapering ends, or have actual serifed endings", about serif fonts, and "have stroke endings that are plain", about sans-serif fonts - CSS Fonts Module Level 3, W3C Recommendation: 3.1.1. Generic font families [https://www.w3.org/TR/css-fonts-3/#generic-font-families](https://www.w3.org/TR/css-fonts-3/#generic-font-families)
3. "font refers to the physical embodiment (whether it’s a case of metal pieces or a computer file) while typeface refers to the design (the way it looks)" - Glossary: Font, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
4. Our own check, December 2026: the files NotoSans-Regular.ttf and NotoSans-Bold.ttf, version 2.015, both have the family name "Noto Sans", and their full names are "Noto Sans Regular" and "Noto Sans Bold" [https://fonts.google.com/noto/specimen/Noto+Sans](https://fonts.google.com/noto/specimen/Noto+Sans)
5. "A font license (also known as EULA or end-user license agreement) is a legally binding document authorizing you to use font software under pre-defined conditions" - Glossary: Font license, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
6. "Represents a font name or an array of font names (ordered from most to least preferred)" - Design Tokens Format Module 2025.10, Design Tokens Community Group [https://www.designtokens.org/tr/2025.10/format/](https://www.designtokens.org/tr/2025.10/format/)
7. "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
8. "A typeface (or font family) is a design of letters, numbers and other symbols" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary) ; "Select the font name to browse a list of web fonts, fonts installed on your computer, and shared fonts to find a typeface or font family" and "A font family is the collection of styles that make up a typeface" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
9. "Within a family, the shape displayed for a given character can vary by stroke weight, slant or relative width, among others" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
10. Our own check, December 2026: the files NotoSans-Regular.ttf and NotoSans-Bold.ttf, version 2.015, have glyphs for the letters of English, and none for the 43 characters from U+0620 to U+064A, the basic Arabic letters and marks [https://fonts.google.com/noto/specimen/Noto+Sans](https://fonts.google.com/noto/specimen/Noto+Sans)
11. Our own check, December 2026: the font file of Poppins Regular on Google Fonts has a glyph for A to Z and a to z, and none for ễ (U+1EC5) [https://github.com/google/fonts/tree/main/ofl/poppins](https://github.com/google/fonts/tree/main/ofl/poppins)
12. Our own check, December 2026: the font files of Poppins on Google Fonts have no glyph from U+0620 to U+064A, the basic Arabic letters and marks, and the file that describes Poppins names only the subsets "devanagari", "latin" and "latin-ext" [https://github.com/google/fonts/blob/main/ofl/poppins/METADATA.pb](https://github.com/google/fonts/blob/main/ofl/poppins/METADATA.pb)
13. "Creating fonts that support multiple scripts is a difficult task; designers need to understand the cultural traditions surrounding the use of type in different scripts and come up with letterforms that somehow share a common theme" - CSS Fonts Module Level 3, W3C Recommendation: 2. Typography Background [https://www.w3.org/TR/css-fonts-3/#typography-background](https://www.w3.org/TR/css-fonts-3/#typography-background)
14. "Many scripts lack the tradition of mixing a cursive form within text rendered with a normal face. Chinese, Japanese and Korean fonts almost always lack italic or oblique faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
15. "Every font family will come with its own selection of styles" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
