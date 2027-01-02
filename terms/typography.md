---
term: Typography
slug: typography
aliases: []
level: foundational
depth: core
summary: Typography is the work of deciding how written text looks.
related:
  - typeface
  - font
  - legibility
  - readability
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "What is typography? (Butterick's Practical Typography)"
    url: https://practicaltypography.com/what-is-typography.html
    type: authority
  - title: Google Fonts Knowledge
    url: https://fonts.google.com/knowledge
    type: resource
license: CC-BY-4.0
tags:
  - typography
---

# Typography

## Definition

Typography is the work of deciding how written text looks.<sup>1</sup>

The same text can be shown in many ways, and typography is every choice about how it looks.<sup>2</sup> For example, take the word "Save" on a button. Somebody chooses its [typeface](../programming-terms/fonts/typeface.md), which is the design of the [symbols](../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../language-terms/writing-systems-and-scripts/mark.md), and also its [size](../design-terms/typography/font-size.md), its colour<sup>3</sup> and its spacing. So a [font](../programming-terms/fonts/font.md), a file that holds the typeface's shapes, is only one part of typography.<sup>4</sup>

These choices have two main goals. [Legibility](../design-terms/typography/legibility.md) is whether a reader can see and recognise [characters](../programming-terms/text-in-software/character.md), and tell one from another. [Readability](../design-terms/typography/readability.md) is whether they can move through the text comfortably.

These terms name more choices, and what people measure:

* **Styles a typeface can include.** [Small caps](../design-terms/typography/small-caps.md) and [figure styles](../design-terms/typography/figure-styles.md) are extra designs inside a typeface. A [script typeface](../design-terms/typography/script-typeface.md) is a whole typeface that looks like handwriting.
* **How large the text is.** [Font size](../design-terms/typography/font-size.md) is the number that sets it.
* **The space between characters.** [Letter spacing](../design-terms/typography/letter-spacing.md) is the space itself, and the name of the setting in Figma and in [CSS](../programming-terms/css.md), the code that styles web pages. [Tracking](../design-terms/typography/tracking.md) is changing that space by the same amount in a whole piece of text, with the same setting. [Kerning](../design-terms/typography/kerning.md) changes it only between specific [glyphs](../programming-terms/fonts/glyph.md), the shapes in a font, usually one pair.
* **The space between lines, and how long a line runs.** [Line height](../design-terms/typography/line-height.md) is how much space each line takes up, including the text. [Leading](../design-terms/typography/leading.md) is an older word for it. [Vertical trim](../design-terms/typography/vertical-trim.md) removes the extra space above and below the text in a text box. [Line length](../design-terms/typography/line-length.md) is how far a line runs, and [measure](../design-terms/typography/measure.md) is the typographer's word for it.
* **Lines and heights.** The [baseline](../design-terms/typography/baseline.md) is the line that heights are measured from. [Cap height](../design-terms/typography/cap-height.md) and [x-height](../design-terms/typography/x-height.md) are two measurements of a typeface. An [ascender](../design-terms/typography/ascender.md) is the part of a glyph that reaches higher than short symbols, for example the top of a lowercase b beside an x, and a [descender](../design-terms/typography/descender.md) is the part that drops below the baseline.

Typography works with type, which is a set of ready-made shapes that can be used again and again. A word that somebody draws by hand for one logo or one poster is called lettering, and that is a different craft.<sup>5</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-terms/design-system.md), typography is one of its parts, and is related to every [component](../design-terms/component.md) that holds text, to the [languages](../language-terms/linguistics/language.md) you support and to the code that shows the text. It matters because it helps decide how easily people can read your product: its legibility and its readability. One setting may not suit every language, so a setting such as the typeface or the line height may need to live in the language [theme](../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-terms/design-token.md) (named design decisions) that changes with the active language. So your team has to decide which [text styles](../design-terms/design-systems/text-style.md) the product has, and which of their settings need another value in another language. Then the same kind of text looks the same on every page, and people can read it in each language.

Open almost any screen of a product and a lot of what you see is text. Somebody decided how that text looks, or nobody did and the defaults decided for them.

In a design system, typography is a [composite design decision](../design-terms/design-tokens/composite-token.md). It has lots of different parts in it. The bare minimum to create a text style is a [font family](../programming-terms/fonts/typeface.md), a [font weight](../programming-terms/fonts/font-weight.md), a font size, a line height and letter spacing. It is always a composite because those things have to work in harmony. A colour is one value. A text style is several values that only make sense together, so changing one of them, such as the typeface, means checking the others again. For a new typeface, go in this order: [every symbol](../programming-terms/fonts/font-coverage.md#in-practice) that you need, [font size](../design-terms/typography/font-size.md#check-a-size-with-people-who-read-the-language), [line height and line length](../design-terms/typography/readability.md#do-and-dont), [letter spacing](../design-terms/typography/letter-spacing.md#do-and-dont), [look-alike characters](../design-terms/typography/legibility.md#when-two-characters-look-alike), [digits](../design-terms/typography/figure-styles.md#why-it-matters-in-design-systems), and [icons beside text](../design-terms/typography/cap-height.md#do-and-dont).

Those decisions are used on every screen, so they are worth making on purpose. They only reach the screen when the code uses the same font and the same values as the design. To check this, the designer reads the size, the weight, the line height and the letter spacing of one heading and one paragraph in each language on the finished page, and the name of the font that was really used, as the page on [fallback fonts](../programming-terms/fonts/fallback-font.md#in-practice) shows, and compares them with the text style for that language. The page on [kerning](../design-terms/typography/kerning.md#why-it-matters-in-design-systems) has the steps: type `font-size`, `font-weight`, `line-height` or `letter-spacing` in place of `kern`. To compare a line height or a letter spacing in pixels with a percentage, divide it by the font size: 27 ÷ 16 is about 1.69, or `169%`, and 0.8 ÷ 16 is 0.05, or `5%`. A letter spacing of `normal` is zero. Then do [the test with larger text](../design-terms/typography/font-size.md#test-a-finished-page-with-larger-text), because fixed pixels pass too. Where the two differ, the designer and the developer decide which one is right, and change the other.

But the decisions do not always carry over from one [script](../language-terms/writing-systems-and-scripts/script.md) to another. A script is a set of symbols used to write one or more languages. One example is the [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md), which is used for English and French. When a product adds a language, look at each part of its [writing system](../language-terms/writing-systems-and-scripts/writing-system.md), such as the marks above its letters, and identify which typography properties it maps to, such as line height. Then decide those again.

Ask these questions with somebody who reads the language:

* Does your [font have every symbol](../programming-terms/fonts/font-coverage.md#in-practice) that the language needs?
* Which [direction](../language-terms/writing-systems-and-scripts/text-direction.md) does the text run in?
* Are there marks above or below the symbols? That can change the [line height](../design-terms/typography/line-height.md#why-it-matters-in-design-systems).
* Do the symbols of a word [connect](../language-terms/writing-systems-and-scripts/joining.md), as in [Arabic](../language-terms/writing-systems-and-scripts/arabic-script.md), or [hang from a line](../language-terms/writing-systems-and-scripts/hanging-baseline.md), as in Hindi? Added space can break such words, so start every language at zero, and see on [Letter spacing](../design-terms/typography/letter-spacing.md#definition) which ones can get more.
* Which [digits](../language-terms/writing-systems-and-scripts/digit.md) do readers expect? Hindi can use 0 to 9 or ० to ९, so check that your font has the set that they choose.
* Does the script have capital letters? If not, [small caps](../design-terms/typography/small-caps.md) do not work.
* Is there a space after each word? In [Thai](../language-terms/writing-systems-and-scripts/thai-script.md) and Chinese there is not, so software cannot find a word by looking for spaces. The page on [segmentation](../programming-terms/text-in-software/segmentation.md) says what to test.

Then show the finished page to that person, and ask which words look wrong.

Two languages that share a script can need different values too. A line height tuned for English can be too tight for Vietnamese, which uses the same Latin script with marks stacked above its letters. So your team raises the line height for Vietnamese, such as from `1.5` to `1.69`, and the buttons and rows that hold the text may need to grow. That is a signal that your tokens may need a language theme, which gives Vietnamese another value in the code. In Figma, a line height typed as a percentage ignores the theme, so Vietnamese needs a second text style. A team without tokens makes that style too, and sets the value in code.

***

## References

### Related terms and mentions

<details>

<summary>To choose the look of text: what are you choosing? (7)</summary>

* [Fallback font](../programming-terms/fonts/fallback-font.md): the font that is used when yours has no shape for a character. It can change the look of a language without a warning, so check which font was used
* [Font](../programming-terms/fonts/font.md): the file that holds the shapes. A new font can change how tall the symbols are, how they are spaced and how the digits look
* [Font coverage](../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. Check it for each language before you choose a font
* [Font size](../design-terms/typography/font-size.md): the number that sets how large text is. Two typefaces can look different at the same number, so choose it again when the typeface changes
* [Font weight](../programming-terms/fonts/font-weight.md): how thick the strokes are. Not every font has every weight, so check before you use one in a text style
* [Script (typeface)](../design-terms/typography/script-typeface.md): a typeface that looks like handwriting. It suits some brands, and it is usually less legible in labels and passwords
* [Typeface](../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Choosing one is a part of typography, and it is the part that people notice most

</details>

<details>

<summary>To set the space around text: which setting do you need? (8)</summary>

* [Kerning](../design-terms/typography/kerning.md): a change to the space between one pair of glyphs. Most kerning is already in the font
* [Leading](../design-terms/typography/leading.md): an older word for line height, which can also mean only the extra space between lines
* [Letter spacing](../design-terms/typography/letter-spacing.md): the space between characters, and the setting for it in Figma and CSS. Start with zero, and choose it again for a new font, language or script
* [Line height](../design-terms/typography/line-height.md): how much space each line takes up. It may have to change when you add a language
* [Line length](../design-terms/typography/line-length.md): how far a line runs. Lines that are too long make the next one hard to find, so set a maximum
* [Measure](../design-terms/typography/measure.md): the typographer's word for line length. You may meet it in a guideline
* [Tracking](../design-terms/typography/tracking.md): a change to the space between all the characters of a text, by the same amount. In a script with connected letters, some software may pull them apart
* [Vertical trim](../design-terms/typography/vertical-trim.md): removes the extra space above and below the text, so that a label can look centred in a button

</details>

<details>

<summary>To judge the result: can people read it? (3)</summary>

* [Character](../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. Good typography makes each one easy to recognise
* [Legibility](../design-terms/typography/legibility.md): how easily a reader can tell characters apart. The typeface, the size and the contrast change it
* [Readability](../design-terms/typography/readability.md): how comfortably a reader moves through a block of text. It depends on the size, the spacing and the length of the lines together

</details>

<details>

<summary>To add a language: which decisions do you make again? (13)</summary>

* [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md): most letters of a word connect, so keep the tracking at zero
* [Digit](../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Some languages can use more than one set, so ask readers which one they expect
* [Hanging baseline](../language-terms/writing-systems-and-scripts/hanging-baseline.md): a top line that the symbols of some scripts hang from. Alignment that was chosen for Latin text may look wrong with them
* [Joining](../language-terms/writing-systems-and-scripts/joining.md): the rule that connects the letters of a word, as in Arabic. Added letter spacing can break the connections
* [Language](../language-terms/linguistics/language.md): two languages can need different typography, even when they share a script
* [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md): a lot of advice about typography is written for Latin letters. Check whether it holds for the script you are adding
* [Mark](../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. Marks can need more space between lines
* [Script](../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Its rules decide which typography settings still make sense
* [Segmentation](../programming-terms/text-in-software/segmentation.md): finding where a word or a sentence ends. In Thai and Chinese, software cannot use spaces for it, so test the search, and any text that code cuts short after a whole word
* [Symbol](../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Typography decides how the symbols look, not what they mean
* [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md): which way text runs, such as right to left in Arabic. It decides on which side each line starts
* [Thai script](../language-terms/writing-systems-and-scripts/thai-script.md): has no space after each word, so software cannot find the end of a word by looking for spaces
* [Writing system](../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Go through its parts one by one, and ask which typography setting each part affects

</details>

<details>

<summary>To save the decisions: where do they live? (8)</summary>

* [Component](../design-terms/component.md): a reusable part of an interface, such as a button. It may have to grow when the line height or the text gets bigger
* [Composite token](../design-terms/design-tokens/composite-token.md): a token with several values. A text style saved as a token is one, because the font, the size and the spacing have to work together
* [CSS](../programming-terms/css.md): the code that styles web pages. Check that the values in the CSS match the text style in the design file, because one can change without the other
* [Design system](../design-terms/design-system.md): shares typography decisions across teams, so one decision reaches almost every screen
* [Design token](../design-terms/design-token.md): a named design decision that tools and code share. Save each typography decision once, and use it everywhere
* [Style](../design-terms/design-systems/style.md): a set of design settings that is saved once in Figma and used again. For typography, it is a text style
* [Text style](../design-terms/design-systems/text-style.md): saves the font, the weight, the size, the line height and the letter spacing together. When you change one, check the others
* [Theme](../design-terms/theme.md): can give the same token another typeface or line height for a language

</details>

<details>

<summary>To measure type: which line or height does somebody mean? (6)</summary>

* [Ascender](../design-terms/typography/ascender.md): the part of a glyph that reaches higher than short symbols, for example the top of a lowercase b beside an x
* [Baseline](../design-terms/typography/baseline.md): the line that the other heights are measured from
* [Cap height](../design-terms/typography/cap-height.md): the height of the capital letters. A team can line up an icon with it
* [Descender](../design-terms/typography/descender.md): the part of a glyph that drops below the baseline, such as the tail of a p
* [Glyph](../programming-terms/fonts/glyph.md): the shape a font holds for a character. The heights of type are measured on these shapes
* [x-height](../design-terms/typography/x-height.md): the height of the short lowercase letters. It changes how big a typeface looks

</details>

<details>

<summary>To use the extra designs in a typeface: does the font hold them? (2)</summary>

* [Figure styles](../design-terms/typography/figure-styles.md): different designs for digits. The tabular ones line up in a column of prices
* [Small caps](../design-terms/typography/small-caps.md): shapes like capital letters, but shorter. They only work in a script that has capital letters

</details>

<details>

<summary>Backlinks: 51 pages that link to Typography</summary>

**Writing systems & script terms (9):** [Abjad](../language-terms/writing-systems-and-scripts/abjad.md) · [Joining](../language-terms/writing-systems-and-scripts/joining.md) · [Mark](../language-terms/writing-systems-and-scripts/mark.md) · [Orthography](../language-terms/writing-systems-and-scripts/orthography.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Writing system](../language-terms/writing-systems-and-scripts/writing-system.md)

**Typography (19):** [Ascender](../design-terms/typography/ascender.md) · [Baseline](../design-terms/typography/baseline.md) · [Cap height](../design-terms/typography/cap-height.md) · [Descender](../design-terms/typography/descender.md) · [Figure styles](../design-terms/typography/figure-styles.md) · [Font size](../design-terms/typography/font-size.md) · [Kerning](../design-terms/typography/kerning.md) · [Leading](../design-terms/typography/leading.md) · [Legibility](../design-terms/typography/legibility.md) · [Letter spacing](../design-terms/typography/letter-spacing.md) · [Line height](../design-terms/typography/line-height.md) · [Line length](../design-terms/typography/line-length.md) · [Measure](../design-terms/typography/measure.md) · [Readability](../design-terms/typography/readability.md) · [Script (typeface)](../design-terms/typography/script-typeface.md) · [Small caps](../design-terms/typography/small-caps.md) · [Tracking](../design-terms/typography/tracking.md) · [Vertical trim](../design-terms/typography/vertical-trim.md) · [x-height](../design-terms/typography/x-height.md)

**Design tokens (6):** [Brand](../design-terms/design-tokens/brand.md) · [Composite token](../design-terms/design-tokens/composite-token.md) · [Density](../design-terms/design-tokens/density.md) · [Scale](../design-terms/design-tokens/scale.md) · [Token type](../design-terms/design-tokens/token-type.md) · [White-label](../design-terms/design-tokens/white-label.md)

**Design systems (5):** [Breaking change](../design-terms/breaking-change.md) · [Component](../design-terms/component.md) · [Design system](../design-terms/design-system.md) · [Style](../design-terms/design-systems/style.md) · [Theme](../design-terms/theme.md)

**Systems thinking (1):** [System](../design-terms/systems-thinking/system.md)

**Font terms (11):** [Ascent and descent](../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../programming-terms/fonts/fallback-font.md) · [Font](../programming-terms/fonts/font.md) · [Font coverage](../programming-terms/fonts/font-coverage.md) · [Font weight](../programming-terms/fonts/font-weight.md) · [Glyph](../programming-terms/fonts/glyph.md) · [Ligature](../programming-terms/fonts/ligature.md) · [OpenType features](../programming-terms/fonts/opentype-features.md) · [Tofu](../programming-terms/fonts/tofu.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Variable font](../programming-terms/fonts/variable-font.md)

</details>

### Further learning

* Foundations: [What is typography? (Butterick's Practical Typography)](https://practicaltypography.com/what-is-typography.html)
* Resource library: [Google Fonts Knowledge](https://fonts.google.com/knowledge)

## Cited sources

1. "Typography is the visual component of the written word", and it "encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
2. "A text stays the same no matter how it's rendered" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "In typography, color is a term with two meanings", and "The second meaning is the usual one" - Color, Butterick's Practical Typography [https://practicaltypography.com/color.html](https://practicaltypography.com/color.html)
4. "Fonts are one part of that" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
5. "Lettering is the art of drawing letters rather than writing them, and is therefore distinct from handwriting, calligraphy, and typography" and "“true” lettering is created for a specific use case; i.e., a drawing of a particular word or phrase" - Lettering, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/lettering](https://fonts.google.com/knowledge/glossary/lettering)
