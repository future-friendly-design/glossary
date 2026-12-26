---
term: Armenian script
slug: armenian-script
aliases:
  - armenian
keywords:
  - armenian
level: intermediate
depth: core
summary: The Armenian script is used to write the Armenian language.
related:
  - alphabet
  - greek-script
  - georgian-script
  - font-coverage
  - punctuation-mark
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Standard Scripts (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/standard
    type: code
  - title: Noto Sans Armenian (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Armenian
    type: design-tool
  - title: Unicode Armenian code chart (U+0530)
    url: https://www.unicode.org/charts/PDF/U0530.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Armenian script

## Definition

The Armenian [script](script.md) is used to write the Armenian language. It is an [alphabet](alphabet.md) with its own distinctive letters for consonants and vowels.

For example, ծուխ ("smoke") is written in letters unique to Armenian.

The Armenian script was devised about 406 CE by Mesrop Mashtots to give Armenians access to Christian texts, which were previously available only in Greek and Syriac.<sup>1</sup>

{% hint style="info" %}
This glossary doesn't cover every Armenian script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Armenian script profile

These properties of the Armenian script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Armenian script                                                                                                                                                      |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | Հայոց այբուբեն                                                                                                                                                       |
| Languages                            | Armenian                                                                                                                                                             |
| Letter case                          | Bicameral (uppercase and lowercase)<sup>2</sup>                                                                                                                      |
| [Marks](mark.md)                     | No combining vowel or [tone marks](tone-mark.md); Armenian has its own [punctuation marks](punctuation-mark.md) for questions, exclamation, and emphasis, and the ligature և ("and") |
| Numerals                             | Common ASCII digits (Armenian letters also carry traditional numeric values)                                                                                         |
| Script type                          | [Alphabet](alphabet.md)                                                                                                                                              |
| [Symbols](symbol.md)                 | Separate letters for consonants and vowels, in uppercase and lowercase                                                                                               |

### Armenian script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Armenian script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Armenian script                                                                                                                                                                                                                                                         | Design systems                                                                                                                                                                                                         |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                               | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup> |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                                                | A standard left-to-right script, with no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping<sup>4</sup>. See the OpenType and Text shaping rows below                   |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Armenian](https://fonts.google.com/noto/specimen/Noto+Sans+Armenian) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                 |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional ligatures or localized forms; no mandatory shaping features                                           | Confirm the font includes any features your languages rely on ([accent](diacritic.md) composition, localized forms), but no special shaping is required. See the Text shaping row below                                                |
| [Punctuation mark](punctuation-mark.md)                                                       | Armenian uses its own marks; the question and emphasis marks sit above a word's stressed vowel rather than at the end of the sentence<sup>5</sup>                                                                                                                                           | Test [line-height](../../design-terms/typography/line-height.md) so the above-marks don't clip, and don't tighten [leading](../../design-terms/typography/leading.md) blindly                                          |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>6</sup>                                                                                                                                                                                                                                               | Left-aligned text as the default                                                                                                                                                                                       |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                                      | Any tool renders the script correctly as long as the font is present                                                                                                                                                   |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Armenian, [U+0530 to U+058F](https://www.unicode.org/charts/PDF/U0530.pdf)                                                                                                                                                                                                                  | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block                                                                                                       |

### In practice

* **Cover the script before you commit a typeface:** Armenian is a common gap in fonts built mainly for Latin or the other large scripts, so a font that looks complete may ship no Armenian glyphs at all. Confirm coverage explicitly, both cases. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Use Armenian's own punctuation, not ASCII substitutes:** the question, exclamation, and emphasis marks are distinct [characters](../../programming-terms/text-in-software/character.md) placed above a stressed vowel, not a trailing "?" or "!", and the ligature և stands for "and". Use the correct characters, and pull the conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **Confirm rendering with a reader, not just a glyph grid:** because the script serves essentially one community, check that letters, both cases, punctuation, and any [ligature](../../programming-terms/fonts/ligature.md) render correctly with people who read Armenian, not by eye alone.
* **If a rule above is not documented, you may be the source:** the conventions for a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (11)</summary>

* [Alphabet](alphabet.md): the type of script Armenian is. Consonants and vowels each have their own letters
* [Diacritic](diacritic.md): a small mark added to a symbol to change its sound or meaning. The Armenian question mark sits above a vowel, but it is punctuation, not a diacritic
* [Georgian script (Mkhedruli)](georgian-script.md): a different alphabet, used mainly for the Georgian language. Fonts built mainly for Latin often leave out both Georgian and Armenian
* [Greek script](greek-script.md): the script used to write Greek. Before Armenian had its own script, Armenians could read Christian texts only in Greek and Syriac
* [Ligature](../../programming-terms/fonts/ligature.md): two or more letters drawn as one shape. Armenian has և, which stands for "and", so check that the font shows it correctly
* [Mark](mark.md): a symbol that goes with another symbol. In Armenian, vowels are letters of their own, not marks added to a consonant
* [Punctuation mark](punctuation-mark.md): a symbol that structures text, such as a comma. In Armenian, the question mark sits above a vowel, not at the end of the sentence
* [Script](script.md): a set of symbols, marks and rules for writing. Armenian is one, and it is used for the Armenian language
* [Script rules](script-rules.md): say how the symbols of a script behave, such as which way Armenian runs and where its question mark sits
* [Symbol](symbol.md): one visual element of a script. In Armenian, the letters are symbols, and they come as capitals and small letters
* [Tone mark](tone-mark.md): shows the tone of a syllable in some languages. Armenian has none

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (6)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. In Armenian, the script is called Հայոց այբուբեն
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up Armenian there before you design those formats
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. The Armenian script is used for the Armenian language, so ask people who read it to check your text
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. With a code for Armenian, software can look up how dates and numbers are written
* [Orthography](orthography.md): the rules one language has for using a script, such as spelling and punctuation. Armenian has its own question mark, so do not copy the punctuation of English
* [Writing system](writing-system.md): a script together with the orthography of one language. Supporting Armenian takes both: the letters in the font, and the rules for spelling and punctuation

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Armenian, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. A font that looks complete can have no Armenian shapes at all
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for Armenian capitals, small letters and punctuation marks
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When a font has none for an Armenian character, software borrows one from another font or shows an empty box
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Load the one made for Armenian, Noto Sans Armenian, because no single Noto font covers every script
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The name tells you how the file is arranged, not whether it has Armenian letters
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. One of them gives small caps for Armenian, but software may fake them when the font has none
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Choose one for Armenian that sits well beside your Latin one, and ask somebody who reads Armenian to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The Armenian question mark is a character of its own, so do not type the Latin `?` in its place
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Armenian is not one of them, but its text still goes through shaping
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Armenian vowels are letters of their own, so they appear in the order they are stored
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It is built into each browser and design tool, so check Armenian text in every one your team uses
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Armenian letters do not change shape with their position in a word
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The Armenian ones are together in one block, so a developer can check that a font covers the whole block

</details>

<details>

<summary>To space the text well: will one value work for every language? (3)</summary>

* [Kerning](../../design-terms/typography/kerning.md): moves certain pairs of shapes so that the space between them looks even. On a web page, the setting for it changes nothing if the font has no kerning for Armenian letters
* [Leading](../../design-terms/typography/leading.md): an older word for the space between lines of text. It has two meanings, so say which one you mean when you give a number for Armenian
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. Test it with Armenian question marks, which sit above a vowel and can be cut off

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside an Armenian sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Armenian text around them
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Armenian runs in, so Armenian text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Armenian. A product that adds a language with this direction has to mirror its whole layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Armenian runs the same way as Latin, so adding it is less work than adding a right-to-left script

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Write down which punctuation marks Armenian uses, so that nobody puts a Latin `?` at the end of a question
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. The token for body text can hold another line height for Armenian, under the same name
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Armenian can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 37 pages that link to Armenian script</summary>

**Writing systems & script terms (14):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Punctuation mark](punctuation-mark.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (3):** [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (8):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans Armenian (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Armenian)
* Foundations: [Unicode Armenian code chart (U+0530)](https://www.unicode.org/charts/PDF/U0530.pdf)

## Cited sources

1. The Armenian script was devised about 406 CE by Mesrop Maštocʼ to give Armenians access to Christian scriptural and liturgical texts, which were otherwise available only in Greek and Syriac - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. Letters have an uppercase/lowercase distinction - Armenian (r12a script notes) [https://r12a.github.io/scripts/armn/hy.html](https://r12a.github.io/scripts/armn/hy.html)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Armenian is one of the standard (non-complex) scripts, which do not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
5. Armenian indicates questions, exclamations and emphasis by associating a modifier with a vowel in a sentence, rather than by using sentence-final punctuation ... ՞ is used for question, and is placed above and slightly to the right of the last vowel of the question word (usually the stressed vowel), rather than at the end of the sentence - Armenian (r12a script notes) [https://r12a.github.io/scripts/armn/hy.html](https://r12a.github.io/scripts/armn/hy.html)
6. Armenian text runs left to right in horizontal lines - Armenian (r12a script notes) [https://r12a.github.io/scripts/armn/hy.html](https://r12a.github.io/scripts/armn/hy.html)
