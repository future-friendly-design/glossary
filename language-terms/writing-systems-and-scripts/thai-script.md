---
term: Thai script
slug: thai-script
aliases:
  - thai
keywords:
  - thai
level: intermediate
depth: core
summary: >-
  The Thai script is used to write Thai and several other languages of the
  region, including Kuy, Lanna Tai, and Pali.
related:
  - abugida
  - brahmic-scripts
  - tone-mark
  - segmentation
  - complex-text-layout
child_of: abugida
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Thai Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/thai
    type: code
  - title: Noto Sans Thai (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Thai
    type: design-tool
  - title: Unicode Thai code chart (U+0E00)
    url: https://www.unicode.org/charts/PDF/U0E00.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Thai script

## Definition

The Thai [script](script.md) is used to write Thai and several other languages of the region, including Kuy, Lanna Tai, and Pali.<sup>1</sup> It is an [abugida](abugida.md) descended from the [Brahmic](brahmic-scripts.md) family: each consonant carries an inherent vowel that vowel marks can change,<sup>2</sup> and marks above the consonant help set the tone.<sup>3</sup>

For example, ภาษาไทย ("phasa Thai", "Thai language") is written solid, with no spaces between the words, the way Thai runs throughout.

{% hint style="info" %}
This glossary doesn't cover every Thai script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Thai script profile

These properties of the Thai script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Thai script                                                                                                  |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| [Autonym](../linguistics/autonym.md) | อักษรไทย                                                                                                     |
| Languages                            | Thai, Kuy, Lanna Tai, Pali, and others                                                                       |
| Letter case                          | None (no uppercase and lowercase)                                                                            |
| [Marks](mark.md)                     | Vowel marks (written before, after, above, or below the consonant) and four [tone marks](tone-mark.md) above |
| Numerals                             | Thai [digits](digit.md) ๐ to ๙ (alongside common ASCII digits)                                                           |
| Script type                          | [Abugida](abugida.md)                                                                                        |
| [Symbols](symbol.md)                 | Consonants carrying an inherent vowel, plus vowel marks written around them                                  |

### Thai script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Thai script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Thai script                                                                                                                                                                                                                                                                                                                                        | Design systems                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                                                                          | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>4</sup>                                                                                                                                                                                                                             |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                                                                                                  | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support, and note that word breaking is separate (see Word segmentation below). Get it wrong and the text renders or wraps incorrectly, not just unstyled |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Thai](https://fonts.google.com/noto/specimen/Noto+Sans+Thai) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)                                                                                    | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                                                             |
| [Line height](../../design-terms/typography/line-height.md) | Thai marks and other extensions reach well beyond Latin [ascenders](../../design-terms/typography/ascender.md) and [descenders](../../design-terms/typography/descender.md), so Thai needs larger line spacing<sup>5</sup> | Set the line height for Thai from real Thai text, not from a value chosen for English. With too little room, marks can touch the next line or be cut off. If you use [vertical trim](../../design-terms/typography/vertical-trim.md), check that no marks end up outside the text box |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for positioning the vowel marks and tone marks above and below the consonant (including stacking a tone mark above an upper vowel mark) and for composing or decomposing certain vowel signs<sup>6</sup>, beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution; it needs almost no glyph [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) (the vowel ำ is an exception)<sup>7</sup> | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs. See the Text shaping row below                                                                                                                                                                                                                                                                        |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>8</sup>                                                                                                                                                                                                                                                                                                                          | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and positions the stacked vowel marks and tone marks for correct display                                                                                                    | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                                                                                                               |
| [Tone marks](tone-mark.md)                                                                    | Four tone marks sit above the consonant, stacking above an upper vowel mark when both are present<sup>9</sup>                                                                                                                                                                                                                                                          | Test a syllable with both an above-vowel and a tone mark so the marks stack in the right order; loose [letter spacing](../../design-terms/typography/letter-spacing.md) can collide with the stacked marks and does nothing to show word boundaries the text itself does not mark                                                                                                                                                                  |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Thai, [U+0E00 to U+0E7F](https://www.unicode.org/charts/PDF/U0E00.pdf)                                                                                                                                                                                                                                                                                                 | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block                                                                                                                                                                                                                                                                                                                                   |
| Vowel marks                                                                                   | A vowel mark can sit before, after, above, or below its consonant; the ones that appear to the left are stored in that visual order, so the renderer does not reorder them<sup>10</sup>                                                                                                                                                                                 | Thai stores its left-side vowels in visual order and does not reorder them, so do not apply reordering logic to them                                                                                                                                                                                                                                                                                                                          |
| [Word segmentation](../../programming-terms/text-in-software/segmentation.md)                 | Thai has no spaces between words, so line breaking relies on dictionary-based segmentation<sup>11</sup>; a zero-width space can mark an explicit break point<sup>12</sup>                                                                                                                                                                                                            | Do not split Thai on spaces or on individual characters; line breaking, search, and [truncation](../../programming-terms/internationalization-and-localization/truncation.md) need a segmenter such as [ICU](../../programming-terms/internationalization-and-localization/icu.md)                                                                                                                                                                 |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Thai glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, not just the base consonants. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real phrase, not a glyph grid:** type a syllable that has both an above-vowel and a tone mark and confirm they stack in the right order; then set a real Thai paragraph and confirm it wraps at word boundaries rather than mid-word. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Treat word breaking as a first-class problem, not just the script:** because Thai has no spaces, line breaking, search, and truncation all depend on dictionary-based [word segmentation](../../programming-terms/text-in-software/segmentation.md), which is language- and library-specific. Do not split Thai on spaces or on individual characters; use a segmenter such as [ICU](../../programming-terms/internationalization-and-localization/icu.md), and pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Parent:** [Abugida](abugida.md)

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (7)</summary>

* [Abugida](abugida.md): the type of script Thai is. Each consonant comes with a built-in vowel, and a vowel mark can change it
* [Brahmic scripts](brahmic-scripts.md): the family Thai belongs to. The scripts in it are related, but each one needs its own design decisions
* [Mark](mark.md): a symbol that is added to another symbol. A Thai vowel mark can sit before, after, above or below its consonant, so leave room above and below
* [Script](script.md): a set of symbols, marks and rules for writing. Thai is the name of a script and of a language, and other languages use the script too
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Thai marks stack and which way Thai runs
* [Symbol](symbol.md): one visual element of a script. Thai symbols have no uppercase or lowercase, so a label style that uses capitals changes nothing in Thai
* [Tone mark](tone-mark.md): helps show the tone of a syllable. Thai has four. A tone mark can sit above a vowel mark, so test a syllable that has both

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (7)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. In Thai, the script is called อักษรไทย. That is not the name of the language, so do not use it for Thai in a language menu
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up each language you support that uses the Thai script
* [Digit](digit.md): a symbol for a whole number from zero to nine. Software writes numbers in Thai with 0 to 9, unless a developer asks for ๐ to ๙, so ask readers which they expect
* [Language](../linguistics/language.md): the Thai script is used to write several, such as Thai, Kuy, Lanna Tai and Pali
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, such as `th-TH` for Thai in Thailand, so that software can look up what is usual there
* [Orthography](orthography.md): the rules one language has for using a script, so two languages that share the Thai script can have different rules
* [Writing system](writing-system.md): a script together with the orthography of one language. The Thai script can be part of more than one

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Thai, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Thai, it also needs instructions for placing the marks
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for every language you support that uses the Thai script, not only for Thai
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When a font has no shape for a Thai character, the character cannot be shown in that font
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Thai is one of them, and it has the instructions for placing Thai marks
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the instructions for placing Thai marks, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The ones to look for place Thai marks, and stack a tone mark above a vowel mark
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has nothing to offer Thai text

</details>

<details>

<summary>To make words stand out: do bold and italic work in this script? (2)</summary>

* [Faux bold](../../programming-terms/fonts/faux-bold.md): an imitation of bold that software makes when there is no bold font. Thai often uses bold for emphasis, so look for a Thai font with a real one
* [Faux italic](../../programming-terms/fonts/faux-italic.md): an imitation of italic that software makes by slanting the shapes. Thai uses italic for captions and quoted speech, and not for emphasis

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A Thai consonant and the tone mark above it are two characters
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it, such as Thai. Finding where Thai words end is a separate job, so test both
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. A Thai vowel written on the left is already stored first, so code must not move it again
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Design tools can differ in how well they do it, so test Thai in the ones your team uses
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Thai looks wrong even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The Thai ones are together in one block, so a developer can check that a font covers the whole block

</details>

<details>

<summary>To space the text well: will one value work for every language? (5)</summary>

* [Ascender](../../design-terms/typography/ascender.md): the part of a letter that reaches up, such as the top of "b". Thai marks can reach well above Latin ascenders
* [Descender](../../design-terms/typography/descender.md): the part of a letter that drops below the line the letters sit on, such as the tail of "g". Thai text can reach well below Latin descenders
* [Letter spacing](../../design-terms/typography/letter-spacing.md): adds or removes space between characters. In Thai, adding more does not show the reader where words end
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. Thai needs more than Latin, or its marks can touch the next line or be cut off
* [Vertical trim](../../design-terms/typography/vertical-trim.md): removes the extra space above and below text, down to the top of the capitals. Thai has none, so leave its text untrimmed

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Thai sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate text that people type (set it apart in the code), so that it cannot change the order of the Thai around it
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Thai runs in, so Thai text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Thai. A product that adds a language with this direction has to mirror most of its layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. For Thai, it is left to right

</details>

<details>

<summary>To wrap, search and shorten text: where can it be split? (3)</summary>

* [ICU](../../programming-terms/internationalization-and-localization/icu.md): ready-made code that products can use to find where Thai words begin and end
* [Segmentation](../../programming-terms/text-in-software/segmentation.md): dividing text into units such as words. Thai has no spaces between words, so software uses a dictionary to find them
* [Truncation](../../programming-terms/internationalization-and-localization/truncation.md): cutting text short to fit its space. To cut Thai at the end of a word, software first has to find where the word ends

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions, such as the typeface and the line height for Thai
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. One line height token can hold a taller value for Thai, so Thai does not need a token of its own
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Thai can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 36 pages that link to Thai script</summary>

**Writing systems & script terms (5):** [Abugida](abugida.md) · [Brahmic scripts](brahmic-scripts.md) · [Digit](digit.md) · [Mark](mark.md) · [Script rules](script-rules.md)

**Language & linguistic terms (2):** [L1 speakers (first language)](../linguistics/l1-speakers.md) · [Language](../linguistics/language.md)

**Typography (13):** [Ascender](../../design-terms/typography/ascender.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

**Font terms (6):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (1):** [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (4):** [Full-width](../../programming-terms/text-in-software/full-width.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Thai Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/thai)
* Design tools: [Noto Sans Thai (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Thai)
* Foundations: [Unicode Thai code chart (U+0E00)](https://www.unicode.org/charts/PDF/U0E00.pdf)

## Cited sources

1. The Thai script is used to write Thai and other Southeast Asian languages, such as Kuy, Lanna Tai, and Pali - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
2. In common with most Brahmi-derived scripts, each Thai consonant letter represents a syllable possessing an inherent vowel sound - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
3. The inherent vowel and tone of a syllable are then modified by addition of vowel signs and tone marks attached to the base consonant letter. Some of the vowel signs and all of the tone marks are rendered in the script as diacritics attached above or below the base consonant - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
6. Use the 'ccmp' feature to decompose the Sara Am for correct mark positioning ... Apply feature 'mark' to position diacritic glyphs to the base glyph. Mark to mark Apply feature 'mkmk' to position diacritic glyphs to other diacritic glyphs - Developing OpenType Fonts for Thai Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/thai](https://learn.microsoft.com/en-us/typography/script-development/thai)
7. "The AM character needs to be broken into two glyphs and some reordering might be required so that the ring is the base glyph" - Developing OpenType Fonts for Thai Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/thai](https://learn.microsoft.com/en-us/typography/script-development/thai)
8. As in all scripts of this family, the predominant writing direction is from left to right - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
9. For the purpose of rendering, the Thai combining marks above (U+0E31, U+0E34..U+0E37, U+0E47..U+0E4E) should be displayed outward from the base character they modify, in the order in which they appear in the text - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
10. In the Thai encoding, the letter-sized glyphs that are placed before (left of) the base consonant letter, in full or partial representation of a vowel sign, are, in fact, encoded as separate characters that are typed and stored before the base consonant character. This encoding for left-side Thai vowel sign glyphs (and similarly in Lao and in Tai Viet) differs from the conventions for all other Indic scripts, which uniformly encode all vowels after the base consonant - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
11. using dictionaries of words for languages that do not use spaces, such as Thai - Unicode Standard Annex #14: Unicode Line Breaking Algorithm [https://www.unicode.org/reports/tr14/](https://www.unicode.org/reports/tr14/)
12. Thai words are not separated by spaces ... If explicit word break or line break opportunities are desired ... the character U+200B ZERO WIDTH SPACE should be used to place invisible marks for such breaks - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
