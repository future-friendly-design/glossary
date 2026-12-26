---
term: Hangul script
slug: hangul
aliases:
  - Hangeul
  - Korean alphabet
keywords:
  - Hangeul
  - Korean alphabet
level: intermediate
depth: core
summary: Hangul is a script used to write Korean.
related:
  - featural-alphabet
  - alphabet
  - syllabary
  - cjk
  - normalization
status: voice-passed
version_added: 0.1
updated: 2026-07-04T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Korean Hangul Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/hangul
    type: code
  - title: Noto Sans Korean (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+KR
    type: design-tool
  - title: Unicode Hangul Syllables code chart (U+AC00)
    url: https://www.unicode.org/charts/PDF/UAC00.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Hangul script

## Definition

Hangul is a [script](script.md) used to write Korean.<sup>1</sup> It is a [featural script](featural-alphabet.md): the [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md) says Hangul may be considered a featural syllabic script, its syllables formed from a set of alphabetic letters (jamo) in a regular way and grouped into square blocks.<sup>2</sup> What makes it featural, beyond that block grouping, is that the jamo shapes themselves are patterned on the sounds they represent, so related sounds share related shapes, rather than each letter being an arbitrary form. Hangul was developed under King Sejong, completed in 1443 and promulgated in the Hunminjeongeum in 1446.<sup>3</sup>

For example, 한글 ("Hangul") is two syllable blocks, 한 (han) and 글 (geul), each one built from letters stacked into a square rather than written in a line.

{% hint style="info" %}
This glossary doesn't cover every Hangul property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Hangul profile

These properties of Hangul apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Hangul                                                                                                      |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | 한글                                                                                                          |
| Languages                            | Korean                                                                                                      |
| Letter case                          | None (no uppercase and lowercase)                                                                           |
| [Marks](mark.md)                     | None in modern text (Hangul has no combining vowel marks; Old Korean uses two combining [tone marks](tone-mark.md), U+302E and U+302F); the jamo themselves compose the syllable                |
| Numerals                             | Common ASCII digits (Korean also has native and Sino-Korean number words)                                   |
| Script type                          | [Featural script](featural-alphabet.md)                                                                     |
| [Symbols](symbol.md)                 | Letters (jamo: an initial consonant, a vowel, and an optional final consonant) grouped into syllable blocks |

### Hangul rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Hangul, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Hangul                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Design systems                                                                                                                                                                                                                                                                                           |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Korean text runs left to right, or top to bottom when traditionally set vertically, but a line or column can still become bidirectional when [right-to-left](right-to-left.md) content, such as an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, is embedded in it                                                                                                                                                                                                                                                                                | The embedded right-to-left run then needs the Unicode bidirectional algorithm to reorder correctly<sup>4</sup>; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                                   |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required for precomposed Modern Hangul; Yes, shaping required to compose conjoining jamo (Old Hangul) into blocks<sup>5</sup> (see OpenType and Text shaping below)                                                                                                                                                                                                                                                                                                                                | Modern Korean stored as precomposed syllable blocks needs no shaping, but conjoining jamo and Old Hangul must be composed into square blocks at render time, so if your data uses them, the composition, not styling, is what has to be right, or the text renders incorrectly                           |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Korean](https://fonts.google.com/noto/specimen/Noto+Sans+KR) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)                                                                                                                                                                                                                    | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                   |
| [Normalization](../../programming-terms/text-in-software/normalization.md)                    | Unicode stores modern text either as precomposed blocks or as conjoining jamo, so the same syllable can be represented either way<sup>6</sup>                                                                                                                                                                                                                                                                                                                                                          | Comparing or searching Korean text needs normalization to remove the alternate representations and treat the two forms as equal,<sup>7</sup> or identical-looking text will fail to compare equal                                                                                                        |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | Precomposed Modern Hangul needs no shaping features, but composing conjoining jamo (Old Hangul) into syllable blocks requires the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for the leading, vowel, and trailing jamo (ljmo, vjmo, tjmo), beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution<sup>8</sup>                                                                                                                                                                           | A font can cover the jamo and still leave these composition features out, so if your data uses conjoining jamo, confirm the font actually ships them, not just the base letters. See the Text shaping row below                                                                                          |
| Syllable blocks                                                                               | Letters (jamo: an initial consonant, a vowel, and an optional final consonant) are composed into square syllable blocks<sup>9</sup>                                                                                                                                                                                                                                                                                                                                                                    | The syllable block, not the single letter, is the unit that has to sit consistently in its square; a font has to fit those components into a consistent square, which is a different problem from placing letters in a row                                                                               |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md); traditionally it could also be set in [vertical columns](../../terms/vertical-text.md)<sup>10</sup>                                                                                                                                                                                                                                                                                                                                                                 | Left-aligned text as the default; support vertical layout only if your text calls for it                                                                                                                                                                                                                 |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Precomposed Modern Hangul needs none: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per syllable block. Conjoining jamo and Old Hangul are the exception: the engine reads the font's jamo composition features (see OpenType above) and composes the leading, vowel, and trailing jamo into a square block; if a jamo sequence can form a Modern Hangul syllable, the engine applies no features and expects the precomposed block instead | A correct font is necessary but not sufficient for conjoining jamo: a tool or pipeline that places jamo without shaping shows a run of separate letters instead of composed blocks, even with a fully-featured font. Test with jamo data in the actual design tools your team uses, not just the browser |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Hangul Syllables, [U+AC00 to U+D7A3](https://www.unicode.org/charts/PDF/UAC00.pdf) (plus Hangul Jamo and Hangul Compatibility Jamo)                                                                                                                                                                                                                                                                                                                                                                    | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the blocks your data uses, including conjoining jamo if present                                                                                                                                   |

### In practice

* **Cover the script before you commit a typeface:** confirm the font renders the syllable blocks cleanly (and composes conjoining jamo, if your data uses them), not just isolated letters. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with real text, not a letter grid:** set real Korean and confirm the blocks compose and sit evenly; if any of your data is stored as conjoining jamo, confirm it composes into blocks rather than showing a run of separate letters. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Normalize before you compare, search, or de-duplicate:** the same Korean word can be stored as precomposed syllables or as separate jamo, so apply [normalization](../../programming-terms/text-in-software/normalization.md) (composing to blocks) before matching, or identical-looking text will fail to compare equal. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a language or a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Hangeul: another spelling of the name in English letters, used by [Omniglot](https://www.omniglot.com/writing/korean.htm)
* Korean alphabet: an English name, used by [Omniglot](https://www.omniglot.com/writing/korean.htm). This glossary calls Hangul a featural script

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (10)</summary>

* [Alphabet](alphabet.md): a type of script with separate letters for consonants and vowels. Hangul has both kinds of letter, but groups them into square blocks
* [CJK](cjk.md): a name for the writing systems of China, Japan and Korea taken together. Hangul is one of the scripts in it, used for Korean
* [Featural script](featural-alphabet.md): the type of script Hangul is. The shapes of its letters are based on sounds, so related sounds have related shapes
* [Mark](mark.md): a symbol that changes or goes with another symbol. Modern Hangul has no vowel marks, because its vowels are letters
* [Script](script.md): a set of symbols, marks and rules for writing. Hangul is one, used to write Korean
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Hangul letters are grouped into square blocks
* [Syllabary](syllabary.md): a type of script where each symbol stands for a whole syllable. A Hangul block stands for a syllable, but it is built from letters
* [Symbol](symbol.md): one visual element of a script. In Hangul, the symbols are letters, grouped into blocks such as 한 (han)
* [Tone mark](tone-mark.md): shows the tone of a syllable. Modern Korean text has none, but Old Korean uses two
* [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md): the published document that defines Unicode. It describes Hangul as syllables that are built from letters in a regular way

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (6)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. For Hangul, it is 한글
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. If a rule for Korean is missing there, people who use the language can propose it
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Korean is written in Hangul, so test with real Korean text and not with single letters
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Use the one for Korean with text in Hangul
* [Orthography](orthography.md): the rules one language has for using a script. Take the ones for Korean from people who read it, and do not copy them from English
* [Writing system](writing-system.md): the symbols and rules for writing one language. The writing system for Korean uses Hangul and, in part, Han characters

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Hangul, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Hangul, the letters of each block have to fit into an even square
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for whole Hangul blocks, and for separate letters if your text is stored that way
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Modern Hangul uses one for each whole block, not one for each letter
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Korean is one that covers Hangul
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font in this format can have the separate Hangul letters and still leave out the instructions that build blocks
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. If your text has Old Hangul, look for the ones that fit first, middle and last letters into a block
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Judge it with whole Hangul blocks in real Korean text, not with single letters

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A Hangul block can be stored as one character, or as a separate character for each letter
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Modern Hangul stored as whole blocks does not need it, but Old Hangul does
* [Normalization](../../programming-terms/text-in-software/normalization.md): rewrites text into one form. Without it, a search can miss a Hangul word, because a block can be stored whole or as separate letters
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. If your text has Hangul stored as separate letters, test it in the design tools your team uses, not only in a browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Hangul stored as separate letters shows as a row of letters, even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. Whole Hangul blocks and separate letters are in different sets, so check that your font has the sets your text uses

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (7)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Korean sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Korean around them
* [Hebrew script](hebrew-script.md): runs right to left, as Arabic does. A team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Hangul runs in, so Korean text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to horizontal Hangul. A product that adds a language with this direction has to mirror its whole layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. For Hangul, it is left to right, and traditionally also top to bottom in columns
* [Vertical text](../../terms/vertical-text.md): text set in columns that run from top to bottom. Hangul could traditionally be set this way, so support it only if your text needs it

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions, such as whether your product supports vertical Korean text
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. The token for body text can hold another typeface for Korean, under the same name
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for Korean can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 40 pages that link to Hangul script</summary>

**Writing systems & script terms (18):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [CJK](cjk.md) · [Featural script](featural-alphabet.md) · [Han characters script](han-characters.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (1):** [Baseline](../../design-terms/typography/baseline.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (7):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (5):** [Character](../../programming-terms/text-in-software/character.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Korean Hangul Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/hangul)
* Design tools: [Noto Sans Korean (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+KR)
* Foundations: [Unicode Hangul Syllables code chart (U+AC00)](https://www.unicode.org/charts/PDF/UAC00.pdf)

## Cited sources

1. In Korea, Chinese ideographs were originally used to write Korean, for which they are also ill suited. The Koreans developed an alphabetic system, Hangul - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. Korean Hangul may be considered a featural syllabic script. As opposed to many other syllabic scripts, the syllables are formed from a set of alphabetic components in a regular fashion. These alphabetic components are called jamo ... visually combined into square display cells to form entire syllable blocks - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. The manuscript published in the ninth lunar month of 1446, contains the promulgation by Sejong the Great, the fourth king of the Choson Dynasty (reigned 1418-1450), of the Korean alphabet of the same name, now called han-gul, the development of which he completed in 1443 - UNESCO Memory of the World: Hunminjeongum Manuscript [https://www.unesco.org/en/memory-world/hunminjeongum-manuscript](https://www.unesco.org/en/memory-world/hunminjeongum-manuscript)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. 'Old Hangul' syllables can be composed from the individual Hangul Jamos encoded in the Unicode Hangul Jamo block (U+1100 through U+11FF) ... It is important to note that if any of the Jamo sequences being analyzed is capable of forming a Modern Hangul Syllable, the shaping engine does not apply OpenType features to shape them - Developing OpenType Fonts for Korean Hangul Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/hangul](https://learn.microsoft.com/en-us/typography/script-development/hangul)
6. The Unicode Standard contains both the complete set of precomposed modern Hangul syllable blocks and a set of conjoining Hangul jamo. The conjoining Hangul jamo can be used to represent all of the modern Hangul syllable blocks - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
7. A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
8. To compose Old Hangul syllables, these Jamo glyphs are then substituted to the appropriate form using the 'ljmo', 'vjmo' and 'tjmo' features - Developing OpenType Fonts for Korean Hangul Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/hangul](https://learn.microsoft.com/en-us/typography/script-development/hangul)
9. consists of individual consonant and vowel letters (jamo) that are visually combined into square display cells to form entire syllable blocks. ... Modern Hangul syllable blocks can be expressed with either two or three jamo, either in the form consonant + vowel or in the form consonant + vowel + consonant - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
10. In all these East Asian scripts, the characters (Chinese ideographs, Japanese kana, Korean Hangul syllables, and Yi syllables) are written within uniformly sized rectangles, usually squares. Traditionally, the basic writing direction followed the conventions of Chinese handwriting, in top-down vertical lines arranged from right to left across the page. Under the influence of Western printing technologies, a horizontal, left-to-right directionality has become common - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
