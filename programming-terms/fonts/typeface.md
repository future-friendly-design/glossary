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
updated: 2026-12-26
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

Choosing a typeface is one part of [typography](../../terms/typography.md), the work of deciding how written text looks. The typeface provides the visual identity of written content, and its [fonts](font.md) are the files that carry a typeface into software.<sup>2</sup>

### Why it matters in design systems

When someone admires a poster and asks "what font is that?", the thing they are admiring is a typeface. Monotype, a type foundry, puts the whole difference in one line: "A font is what you use, and a typeface is what you see."<sup>3</sup>

While it's tempting to use the terms font and typeface interchangeably, they are different things that work together.

| Question                                                                                          | Typeface or fonts?                                                                               |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| What should our product look like?                                                                | The typeface.                                                                                    |
| What do we hold a licence for?                                                                    | The fonts. A licence is permission to use font software.<sup>4</sup>                             |
| What does a page download?                                                                        | The font files.                                                                   |
| What does a [design token](../../design-terms/design-token.md) such as `font-family-body` hold? | A typeface, by its family name. Software then has to match that name to a font file.<sup>5</sup> |
| Which [languages](../../language-terms/linguistics/language.md) can we show text in?                                                                      | The fonts, because the shapes are held in the files.<sup>6</sup>                                 |

A typeface normally comes as a family, the same design in several weights, widths and slants.<sup>7</sup> Each member is delivered as its own font, unless the family is built as a [variable font](variable-font.md), where one file holds a range. So "we use this typeface" does not yet say which weights, which styles or which files, and a [design system](../../design-terms/design-system.md) has to say all three.

The web has its own words for this. [CSS](../css.md), the styling language of the web, calls the family a font family, so a designer who writes "typeface" in a specification should expect to find it as `font-family` in the code.<sup>8</sup>

### Common mistake

Choosing a typeface in one script and assuming it will be there in the others. A typeface is drawn for particular scripts, and one drawn only for the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) has nothing to offer [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) or [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) text. Extending a design to another [script](../../language-terms/writing-systems-and-scripts/script.md) is new design work, and it needs someone who knows how that script is written and read.<sup>9</sup> Even the list of styles in a family does not carry across. Italic belongs to some traditions and not to others, and fonts for Chinese, Japanese and Korean almost always come without one,<sup>10</sup> so a rule such as "use italic for emphasis" usually has no real italic to use in those languages. A [brand](../../design-terms/design-tokens/brand.md) typeface is a decision for the scripts it was drawn for. Every other script the product uses needs a decision of its own.

### In practice

* **Choose a companion typeface for each script.** For every script your languages are written in, pick a typeface that sits well beside the one you already have, in weight and in tone, and have someone who reads that script judge it. A person who cannot read the script can only compare shapes, not how the text reads.
* **Name the tokens your designs use by role, not by typeface.** A token called `font-family-body` can stand for one typeface in Latin text and another in Arabic text. A token named after a single typeface cannot do that without becoming untrue.
* **Look at the family before you rely on it.** In Figma you choose the font family first, then a weight or style from the field directly beneath it.<sup>11</sup> That second menu shows the styles Figma has for the family, and every family has its own selection.<sup>12</sup> Then check the font files your product loads, because the two can differ. Where a [weight](font-weight.md) or an italic has no file in the product, software may fake it instead (see [faux bold](faux-bold.md) and [faux italic](faux-italic.md)).

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Font family: the name in CSS, the code that styles web pages, as in [`font-family`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Family: a short name for the same thing in [Monotype's glossary](https://support.monotype.com/en/articles/8949273-glossary)

### Related terms and mentions

<details>

<summary>To say what you mean: is it the design or the file? (4)</summary>

* [CSS](../css.md): the code that styles web pages. The code calls a typeface a font family, so look for the property `font-family`
* [Font](font.md): the file that carries the typeface into software. A licence is for the font files, and the look of a product comes from the typeface
* [Glyph](glyph.md): the shape a font holds for a character. The typeface is the design that these shapes share
* [Script (typeface)](../../design-terms/typography/script-typeface.md): a typeface that looks like handwriting. "Script" also means a set of symbols, such as Latin, so say which of the two you mean

</details>

<details>

<summary>To add a language: which typeface goes beside the one you have? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its letters connect, so ask somebody who reads it to judge a typeface by whole words
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. One character can need another shape in each language, so choose a typeface for each of the three
* [Language](../../language-terms/linguistics/language.md): list the scripts that your languages are written in, and choose a typeface for each script
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a typeface drawn only for Latin has no shapes for Thai or Arabic text
* [Noto fonts](noto-fonts.md): a free collection of fonts that are designed to look consistent across many scripts. Readers may still prefer another typeface for their script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Adding one to a typeface is new design work, for somebody who knows how that script is written
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): its marks can stack above the consonants, so check that a typeface for Thai still fits your line height

</details>

<details>

<summary>To check what a family has: is every weight and style you want in it? (6)</summary>

* [Faux bold](faux-bold.md): bold that software imitates when the family has no bold. Nobody drew it, so it is not part of the typeface
* [Faux italic](faux-italic.md): italic that software imitates by slanting the regular shapes. Some families have a real italic, and some have none
* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits, such as the ones that line up in a column of prices. Not every typeface has them
* [Font weight](font-weight.md): how thick the strokes are. One typeface may come in nine weights, and another in only one
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters, drawn to sit beside lowercase ones. Not every typeface has them
* [Variable font](variable-font.md): one file that holds a range of styles of a typeface. When weight is one of them, you may be able to use a weight between two named ones

</details>

<details>

<summary>To change the typeface: what do you look at again? (5)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. The new font has numbers of its own, so a label that looked centred may not
* [Legibility](../../design-terms/typography/legibility.md): how easily people can tell characters apart. The typeface decides whether l, I and 1 look alike, so check codes and passwords
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. The old value may be too tight for the new typeface
* [Measure](../../design-terms/typography/measure.md): the length of a line. The shapes can be wider or narrower in the new typeface, so the same column holds a different number of characters
* [x-height](../../design-terms/typography/x-height.md): the height of the short lowercase letters. A typeface with a large one looks bigger at the same font size

</details>

<details>

<summary>To save your choice: where does the typeface go in the system? (5)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): can have a typeface of its own. That typeface is a choice for the scripts it was drawn for, so choose one for each other script
* [Design system](../../design-terms/design-system.md): "we use this typeface" does not say which weights, styles and files, so write those down as well
* [Design token](../../design-terms/design-token.md): a design decision with a name. A token called `font-family-body` can stand for one typeface in Latin text and another in Arabic text
* [Text style](../../design-terms/design-systems/text-style.md): saves the typeface with its weight, size and line height. When the typeface changes, check the other three
* [Theme](../../design-terms/theme.md): can give one token another typeface for each language or brand

</details>

<details>

<summary>Backlinks: 72 pages that link to Typeface</summary>

**Font terms (11):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [Noto fonts](noto-fonts.md) · [SIL fonts](sil.md) · [Variable font](variable-font.md)

**Writing systems & script terms (32):** [Abjad](../../language-terms/writing-systems-and-scripts/abjad.md) · [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Featural script](../../language-terms/writing-systems-and-scripts/featural-alphabet.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (3):** [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Typography (15):** [Ascender](../../design-terms/typography/ascender.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Line height](../../design-terms/typography/line-height.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (4):** [Brand](../../design-terms/design-tokens/brand.md) · [Design token](../../design-terms/design-token.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md) · [Token type](../../design-terms/design-tokens/token-type.md)

**Design systems (6):** [Figma variable](../../design-terms/figma-variable.md) · [Platform](../../design-terms/design-systems/platform.md) · [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Theme](../../design-terms/theme.md) · [Variable collection](../../design-terms/design-systems/variable-collection.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-family (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Glossary (Monotype)](https://support.monotype.com/en/articles/8949273-glossary)

## Cited sources

1. "A typeface (or font family) is a design of letters, numbers and other symbols, to be used in printing or for electronic display" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
2. "font refers to the physical embodiment (whether it’s a case of metal pieces or a computer file) while typeface refers to the design (the way it looks)" - Glossary: Font, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
3. "A font is what you use, and a typeface is what you see" - Glossary: Font, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
4. "A font license (also known as EULA or end-user license agreement) is a legally binding document authorizing you to use font software under pre-defined conditions" - Glossary: Font license, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
5. "For a given range of text, CSS font properties are used to select a font family and a specific font face within that family to be used when rendering that text" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
6. "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
7. "Within a family, the shape displayed for a given character can vary by stroke weight, slant or relative width, among others" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
8. "Fonts sharing a common design style are commonly grouped into font families classified by a set of standard font properties" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
9. "Creating fonts that support multiple scripts is a difficult task; designers need to understand the cultural traditions surrounding the use of type in different scripts and come up with letterforms that somehow share a common theme" - CSS Fonts Module Level 3, W3C Recommendation: 2. Typography Background [https://www.w3.org/TR/css-fonts-3/#typography-background](https://www.w3.org/TR/css-fonts-3/#typography-background)
10. "Many scripts lack the tradition of mixing a cursive form within text rendered with a normal face. Chinese, Japanese and Korean fonts almost always lack italic or oblique faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
11. "Adjust the font-weight using the field directly below the font family" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
12. "Every font family will come with its own selection of styles" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
