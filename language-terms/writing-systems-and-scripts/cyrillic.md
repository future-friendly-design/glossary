---
term: Cyrillic script
slug: cyrillic
aliases:
  - Cyrillic script
keywords:
  - Cyrillic script
level: foundational
depth: core
summary: >-
  Cyrillic is a script used to write Russian, Bulgarian, Serbian, and many other
  languages of Eastern Europe, the Caucasus, and northern and central Asia.
related:
  - alphabet
  - latin-script
  - greek-script
  - font-coverage
  - opentype
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Standard Scripts (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/standard
    type: code
  - title: Noto Sans (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans
    type: design-tool
  - title: Unicode Cyrillic code chart (U+0400)
    url: https://www.unicode.org/charts/PDF/U0400.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Cyrillic script

## Definition

Cyrillic is a [script](script.md) used to write Russian, Bulgarian, Serbian, and many other languages of Eastern Europe, the Caucasus, and northern and central Asia.<sup>1</sup> It is an [alphabet](alphabet.md) with separate letters for consonants and vowels, derived from the [Greek](greek-script.md) script. <sup>2</sup>

For example, the Russian word мир ("world") is written with Cyrillic letters, each one standing for a sound.

The term "Cyrillic" honours the Byzantine brothers Cyril and Methodius,<sup>3</sup> though the details of its early history have been lost.<sup>4</sup>

{% hint style="info" %}
This glossary doesn't cover every Cyrillic property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Cyrillic profile

These properties of Cyrillic apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Cyrillic                                                                                                                  |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | Кириллица                                                                                                                 |
| Languages                            | Russian, Ukrainian, Bulgarian, Serbian, Mongolian, and many others                                                        |
| Letter case                          | Bicameral (uppercase and lowercase)<sup>5</sup>                                                                           |
| [Marks](mark.md)                     | No combining vowel or [tone marks](tone-mark.md); an optional stress [accent](diacritic.md) (acute) appears mainly in dictionaries and learning materials |
| Numerals                             | Common ASCII digits (an archaic Cyrillic numeral system also exists)                                                      |
| Script type                          | [Alphabet](alphabet.md)                                                                                                   |
| [Symbols](symbol.md)                 | Separate letters for consonants and vowels, in uppercase and lowercase                                                    |

### Cyrillic rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Cyrillic, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Cyrillic                                                                                                                                                                                                                                                  | Design systems                                                                                                                                                                                                         |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                             | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>6</sup> |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                              | A standard left-to-right script, with no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping<sup>7</sup>. See the OpenType and Text shaping rows below                   |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                 |
| Localized forms                                                                               | Some letters take language-specific shapes,<sup>8</sup> which the [OpenType](../../programming-terms/fonts/opentype.md) localized-forms (`locl`) feature selects using the text's declared language<sup>9</sup>                                                           | "Supports Cyrillic" is not a single guarantee; declare each content language so Russian, Serbian, and Bulgarian get their own letterforms, or the text can read as foreign to a native reader                          |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and localized forms (see the Localized forms row above); no mandatory shaping features           | Confirm the font includes any features your languages rely on, but no special shaping is required. See the Text shaping row below                                                                                      |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>10</sup>                                                                                                                                                                                                                            | Left-aligned text as the default                                                                                                                                                                                       |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                    | Any tool renders the script correctly as long as the font is present                                                                                                                                                   |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Cyrillic, [U+0400 to U+04FF](https://www.unicode.org/charts/PDF/U0400.pdf) (plus Cyrillic Supplement and the Cyrillic Extended blocks)                                                                                                                                    | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, including the Supplement and Extended blocks                                                         |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships both cases AND the localized forms for the specific languages you support, since Russian, Serbian, and Bulgarian differ in both their letterforms and, for some languages, the specific letters they use. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Declare the language so the right letterforms appear:** the per-language shapes are selected from the text's language, so tag content with its language and use a font that carries the [OpenType](../../programming-terms/fonts/opentype.md) localized forms; do not assume one Cyrillic rendering fits Russian, Serbian, and Bulgarian alike. Pull the conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **Do not treat Cyrillic letters as Latin lookalikes:** а (Cyrillic) and a (Latin) are different [characters](../../programming-terms/text-in-software/character.md) with different [code points](../../programming-terms/text-in-software/code-point.md), even when they share a shape. Matching, sorting, or de-duplicating on the shape breaks, and mixing the two invites spoofed text, so validate and compare by script, not by appearance.
* **If a rule above is not documented, you may be the source:** the conventions for a language or a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [Alphabet](alphabet.md): the type of script Cyrillic is. Consonants and vowels each have their own letters
* [Diacritic](diacritic.md): a small mark added to a symbol. In Cyrillic, an accent can show the stress, mainly in dictionaries and learning materials
* [Greek script](greek-script.md): the script that Cyrillic comes from. Both are alphabets, with separate letters for consonants and vowels
* [Latin script](latin-script.md): another alphabet. Serbian can be written in Latin or Cyrillic, and some letters of the two scripts look the same
* [Mark](mark.md): a symbol that goes with another symbol. In Cyrillic, vowels are letters of their own, not marks added to a consonant
* [Script](script.md): a set of symbols, marks and rules for writing. Cyrillic is one, and many languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as which way Cyrillic runs. The direction is the same for Russian and Bulgarian, even where the letter shapes differ
* [Symbol](symbol.md): one visual element of a script. In Cyrillic, the letters are symbols, and they come as capitals and small letters
* [Tone mark](tone-mark.md): shows the tone of a syllable in some languages. Cyrillic has none

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (7)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. In a language picker, Serbian can appear twice, once for Cyrillic and once for Latin
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up each language you support that uses Cyrillic
* [Language](../linguistics/language.md): Cyrillic is used to write many, such as Russian, Ukrainian, Bulgarian, Serbian and Mongolian
* [Language family](../linguistics/language-family.md): languages that share an origin. English and Russian are in one family, but Russian needs a font for Cyrillic, so do not choose fonts by family
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Languages that share Cyrillic need different codes
* [Orthography](orthography.md): the rules one language has for using a script, so two languages that share Cyrillic can have different rules
* [Writing system](writing-system.md): a script together with the orthography of one language. Serbian has two, so let the reader choose Cyrillic or Latin

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Cyrillic, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. A label such as "supports Cyrillic" does not say whether it has the shapes that Serbian or Bulgarian readers expect
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for every language you support, because some use Cyrillic letters that others do not
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. One Cyrillic letter can have different shapes, and the wrong one can look foreign to a Bulgarian reader
* [Kerning](../../design-terms/typography/kerning.md): moves certain pairs of shapes so that the space between them looks even. On a web page, the setting for it changes nothing if the font has no kerning for Cyrillic letters
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. One of them, Noto Sans, covers Cyrillic as well as Latin, so one font can serve both
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still have no shapes made for Serbian or Bulgarian, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. One of them, `locl`, lists the Cyrillic shapes to swap in for a language such as Bulgarian
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Choose one for Cyrillic that sits well beside your Latin one, and ask somebody who reads Cyrillic to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. Cyrillic а and Latin a are two characters that look the same, and a false name can mix them to trick a reader
* [Code point](../../programming-terms/text-in-software/code-point.md): the number that Unicode gives a character. Cyrillic а and Latin a have different ones, so a search for one may not find the other
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Cyrillic is not one of them, but its text still goes through shaping
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Cyrillic vowels are letters of their own, so they appear in the order they are stored
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It is built into each browser and design tool, so check Serbian and Bulgarian text in every one your team uses
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. In code, mark which language Cyrillic text is in, so that this step can pick the right shapes
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. Cyrillic is in several blocks, so a font that covers only the main one can miss letters a language needs

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Cyrillic sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Cyrillic text around them
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Cyrillic runs in, so Cyrillic text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Cyrillic. A product that adds a language with this direction has to mirror its whole layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Cyrillic runs the same way as Latin, so adding it is less work than adding a right-to-left script

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. List the languages you support, not only "Cyrillic", because they can need different letters and shapes
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. Name it for its role, such as body text, so that Cyrillic can have its own typeface
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Cyrillic can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 46 pages that link to Cyrillic script</summary>

**Writing systems & script terms (15):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Greek script](greek-script.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Writing system](writing-system.md)

**Language & linguistic terms (2):** [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md)

**Typography (6):** [Ascender](../../design-terms/typography/ascender.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Small caps](../../design-terms/typography/small-caps.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (10):** [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (4):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans)
* Foundations: [Unicode Cyrillic code chart (U+0400)](https://www.unicode.org/charts/PDF/U0400.pdf)

## Cited sources

1. Cyrillic has traditionally been used for writing various Slavic languages, among which Russian is predominant ... In the nineteenth and early twentieth centuries, Cyrillic was extended to write the non-Slavic minority languages of Russia and neighboring countries ... These letters are used in alphabets for Turkic languages such as Azerbaijani, Bashkir, Kazakh, and Tatar; for Caucasian languages such as Abkhasian, Avar, and Chechen; and for Uralic languages such as Mari, Khanty, and Kildin Sami - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. The Cyrillic script is one of several scripts that were ultimately derived from the Greek script - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. The script is named in honor of the two Byzantine brothers, Saints Cyril and Methodius, who created the earlier Glagolitic alphabet. Modern scholars believe that Cyrillic was developed and formalized by early disciples of Cyril and Methodius - Cyrillic (r12a script notes) [https://r12a.github.io/scripts/cyrl/ru.html](https://r12a.github.io/scripts/cyrl/ru.html)
4. The details of the history of that development and of the relationship between early forms of writing systems for Slavic languages have been lost - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
5. Cyrillic letters have uppercase and lowercase pairs - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
6. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
7. Cyrillic is one of the standard (non-complex) scripts, which do not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
8. For example, several letters in the Bulgarian and Serbian alphabets have forms distinct from their Russian counterparts and from each other - Registered features, k-o (OpenType 1.9.1), Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl)
9. This feature enables localized forms of glyphs to be substituted for default forms ... Language tagging or similar metadata indicating the language of the text should be used to select the most appropriate language system table within the font's GPOS or GSUB table - Registered features, k-o (OpenType 1.9.1), Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl)
10. The Cyrillic script is written in linear sequence from left to right - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
