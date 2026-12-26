---
term: Georgian script (Mkhedruli)
slug: georgian-script
aliases:
  - georgian
  - mkhedruli
  - Georgian script
keywords:
  - georgian
  - mkhedruli
  - Georgian script
level: intermediate
depth: core
summary: >-
  The Georgian script is used mainly to write the Georgian language, and also
  the Mingrelian and Svan languages of the Caucasus.
related:
  - alphabet
  - armenian-script
  - greek-script
  - small-caps
  - font-coverage
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Standard Scripts (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/standard
    type: code
  - title: Noto Sans Georgian (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Georgian
    type: design-tool
  - title: Unicode Georgian code chart (U+10A0)
    url: https://www.unicode.org/charts/PDF/U10A0.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Georgian script

## Definition

The Georgian [script](script.md) is used mainly to write the Georgian language, and also the Mingrelian and Svan languages of the Caucasus.<sup>1</sup> Its modern everyday form is called Mkhedruli, an [alphabet](alphabet.md) with its own letters for consonants and vowels;<sup>2</sup> everyday Georgian is written in this one set of letters, with no capital at the start of a word or a sentence.<sup>3</sup> A second set of letters, Mtavruli, is used for whole words in titles and for emphasis, and since Unicode 11.0 software treats Mtavruli as the uppercase of Mkhedruli.<sup>4</sup>

For example, ადამიანი ("person") is written in Mkhedruli letters, with no capital at the start.

The Georgian script was devised in the fifth century, under the influence of [Greek](greek-script.md).<sup>5</sup>

{% hint style="info" %}
This glossary doesn't cover every Georgian script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Georgian script profile

These properties of the Georgian script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Georgian script                                                                                                                                                                                                                                                    |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Autonym](../linguistics/autonym.md) | მხედრული                                                                                                                                                                                                                                                           |
| Languages                            | Georgian; also Mingrelian and Svan                                                                                                                                                                                                                                 |
| Letter case                          | One set of letters in everyday text, with no capital at the start of a word or a sentence. Since Unicode 11.0, each Mkhedruli letter (lowercase) is paired with a Mtavruli letter (uppercase); Mtavruli is used for whole words in titles and emphasis<sup>6</sup> |
| [Marks](mark.md)                     | No combining vowel or [tone marks](tone-mark.md); Georgian is written with base letters and uses essentially no [diacritics](diacritic.md)                                                                                                                                                         |
| Numerals                             | Common ASCII digits                                                                                                                                                                                                                                                |
| Script type                          | [Alphabet](alphabet.md)                                                                                                                                                                                                                                            |
| [Symbols](symbol.md)                 | Separate letters for consonants and vowels, a single set with no case                                                                                                                                                                                              |

### Georgian script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Georgian script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Georgian script                                                                                                                                                                                                                                                         | Design systems                                                                                                                                                                                                                                                                                                                                                           |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                               | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>7</sup>                                                                                                                                                   |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                                                | A standard left-to-right script, with no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping<sup>8</sup>. See the OpenType and Text shaping rows below                                                                                                                                                                     |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Georgian](https://fonts.google.com/noto/specimen/Noto+Sans+Georgian) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                   |
| Letter case                                                                                   | Everyday Mkhedruli uses one set of letters, with no capital at the start of a word or a sentence. In Unicode's character data each Mkhedruli letter has an uppercase partner in Mtavruli and no separate form for title casing<sup>9</sup>                                                  | Title casing and "capitalize each word" change nothing. An uppercase [text style](../../design-terms/design-systems/text-style.md) is different: by Unicode's rules it replaces the letters with Mtavruli, but in W3C's 2019 tests some browsers left the text unchanged<sup>10</sup>. Test it, and check that the font has Mtavruli shapes. See [case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) |
| Mtavruli                                                                                      | An all-caps style of Mkhedruli used for titles and emphasis, which behaves like all-caps rather than a sentence-initial capital<sup>11</sup>                                                                                                                                                | Reach for Mtavruli deliberately when you want an all-caps effect; don't fake capitals by scaling letters or forcing automatic title casing                                                                                                                                                                                                                               |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md) or localized forms; no mandatory shaping features                                           | Confirm the font includes any features your languages rely on (accent composition, localized forms), but no special shaping is required. See the Text shaping row below                                                                                                                                                                                                  |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>12</sup>                                                                                                                                                                                                                                              | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                         |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                                      | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                                                                                                     |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Georgian, [U+10A0 to U+10FF](https://www.unicode.org/charts/PDF/U10A0.pdf) (plus Georgian Extended for Mtavruli and Georgian Supplement)                                                                                                                                                    | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block; a less widely covered script, so a font built mainly for Latin or the other large scripts may carry no Georgian glyphs                                                                                                                                 |

### In practice

* **Cover the script before you commit a typeface:** a less widely covered script like Georgian is a common gap in fonts built mainly for Latin or the other large scripts, so a font that looks complete may ship no Georgian glyphs. Confirm coverage explicitly. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Do not rely on case-based styling:** title casing and "capitalize each word" change nothing in Mkhedruli, because Georgian does not put a capital at the start of a word or a sentence. An uppercase text [style](../../design-terms/design-systems/style.md) is different: by Unicode's rules it replaces the letters with Mtavruli, but in W3C's 2019 tests some browsers left the text unchanged, so test it and check that the font has Mtavruli shapes (see [case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md)). When you want an all-caps effect for a heading or emphasis, reach for Mtavruli deliberately rather than scaling letters or faking capitals.
* **Confirm rendering with a reader, not just a glyph grid:** because relatively few fonts cover Georgian, check that the letters and any Mtavruli emphasis render and read correctly with people who read it. Pull the conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Mkhedruli: the name of the modern everyday form of the script. The [Unicode Standard](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/) says it is used for nearly all modern Georgian writing

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (10)</summary>

* [Alphabet](alphabet.md): the type of script Georgian is. Consonants and vowels each have their own letters
* [Armenian script](armenian-script.md): a different alphabet, used for the Armenian language. Fonts built mainly for Latin often leave out both Armenian and Georgian
* [Diacritic](diacritic.md): a small mark added to a symbol to change its sound or meaning. Georgian uses almost none
* [Greek script](greek-script.md): the script used to write Greek. It influenced the Georgian script, which was devised in the fifth century
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In Georgian, a ligature is optional, so text is still correct without it
* [Mark](mark.md): a symbol that goes with another symbol. In Georgian, vowels are letters of their own, not marks added to a consonant
* [Script](script.md): a set of symbols, marks and rules for writing. Georgian is one, and several languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as which way Georgian runs and when Mtavruli letters are used
* [Symbol](symbol.md): one visual element of a script. In Georgian, the consonants and the vowels are its symbols
* [Tone mark](tone-mark.md): shows the tone of a syllable in some languages. Georgian has none

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (7)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. In Georgian, the everyday form of the script is called მხედრული
* [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md): changing text to capitals or small letters. Software can change everyday Georgian letters to Mtavruli, but some browsers have left them unchanged, so test it
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up each language you support that uses the Georgian script
* [Language](../linguistics/language.md): the Georgian script is used to write several, such as Georgian, Mingrelian and Svan
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. With a code for Georgian, software can look up how dates and numbers are written
* [Orthography](orthography.md): the rules one language has for using a script. In Georgian, a word or a sentence does not start with a capital
* [Writing system](writing-system.md): a script together with the orthography of one language. Georgian and Svan share a script, so check the rules of each language you support

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Georgian, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. A font that looks complete can have no Georgian shapes at all
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for the everyday Georgian letters, and for Mtavruli if you use capitals
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When a font has none for a Georgian character, software borrows one from another font or shows an empty box
* [Kerning](../../design-terms/typography/kerning.md): moves certain pairs of shapes so that the space between them looks even. On a web page, the setting for it changes nothing if the font has no kerning for Georgian letters
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Load the one made for Georgian, Noto Sans Georgian, because no single Noto font covers every script
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The name tells you how the file is arranged, not whether it has Georgian letters
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Georgian can be written correctly without special ones, and a font can offer some as a choice, such as ligatures
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Choose one for Georgian that sits well beside your Latin one, and ask somebody who reads Georgian to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. An everyday Georgian letter and its Mtavruli capital are two characters, so a font can have one and not the other
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Georgian is not one of them, but its text still goes through shaping
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Georgian vowels are letters of their own, so they appear in the order they are stored
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It is built into each browser and design tool, so check Georgian text in every one your team uses
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Georgian letters do not change shape with their position in a word
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. Mtavruli letters are in a different block from the everyday letters, so check the font for both if you use Mtavruli

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Georgian sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Georgian text around them
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Georgian runs in, so Georgian text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Georgian. A product that adds a language with this direction has to mirror its whole layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Georgian runs the same way as Latin, so adding it is less work than adding a right-to-left script

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (5)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Write down when to use Mtavruli, because Georgian does not start a sentence with a capital
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. Name it for its role, such as body text, so that Georgian can have its own typeface
* [Style](../../design-terms/design-systems/style.md): a set of settings saved under one name in Figma. Do not make one that enlarges Georgian letters to imitate capitals
* [Text style](../../design-terms/design-systems/text-style.md): saves the settings for text together, such as the font and the letter case. Before you use one with all capitals, check that the font has Mtavruli letters
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Georgian can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 37 pages that link to Georgian script (Mkhedruli)</summary>

**Writing systems & script terms (13):** [Alphabet](alphabet.md) · [Armenian script](armenian-script.md) · [Bidirectional text](bidirectional-text.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (2):** [Kerning](../../design-terms/typography/kerning.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (3):** [Design system](../../design-terms/design-system.md) · [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md)

**Font terms (8):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans Georgian (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Georgian)
* Foundations: [Unicode Georgian code chart (U+10A0)](https://www.unicode.org/charts/PDF/U10A0.pdf)

## Cited sources

1. The Georgian script is used primarily for writing the Georgian language and its dialects. It is also used for the Svan and Mingrelian languages and in the past was used for Abkhaz and other languages of the Caucasus - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. replaced, through a history now uncertain, by an alphabet called Mkhedruli (military), which is the form used for nearly all modern Georgian writing - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. "The Georgian Mkhedruli alphabet has been fundamentally caseless since its development" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
4. "For most of modern Mkhedruli writing, Mtavruli has been used as an emphatic or headline style. In Version 11.0 of the Unicode Standard, that usage was broadened to define formal case pair mappings between these forms, with Mkhedruli serving as lowercase and Mtavruli serving as uppercase" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
5. The Georgian and Armenian scripts were devised in the fifth century and are influenced by Greek - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
6. “These Mtavruli letters have a casing relationship defined with Mkhedruli letters: the Mtavruli letters are the uppercase forms of the Mkhedruli letters, which now are considered lowercase forms” ... “Mtavruli has been used as an emphatic or headline style” - The Unicode Standard, Version 18.0, Chapter 7: Europe-I, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
7. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
8. Georgian is one of the standard (non-complex) scripts, which do not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
9. "Georgian casing established in Version 11.0 does not extend to title casing, as the Georgian script does not have title casing for individual words or sentences" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
10. "These tests check whether mkedruli characters are converted to mtavruli characters (new in Unicode v11) when text-transform:uppercase is applied to the former", with results recorded in March 2019 of fail for Firefox and for Chrome and pass for Safari - Summarized test results: case conversion, W3C Internationalization [https://www.w3.org/International/i18n-tests/results/case-conversion](https://www.w3.org/International/i18n-tests/results/case-conversion)
11. These characters in Unicode are classed as uppercase versions of the mkedruli, however in modern text they are normally used like all-caps rather than at the beginning of a sentence or proper noun, etc. They are typically used to emphasise words or for headings - Georgian (r12a script notes) [https://r12a.github.io/scripts/geor/ka.html](https://r12a.github.io/scripts/geor/ka.html)
12. Georgian text runs left to right in horizontal lines - Georgian (r12a script notes) [https://r12a.github.io/scripts/geor/ka.html](https://r12a.github.io/scripts/geor/ka.html)
