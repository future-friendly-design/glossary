---
term: Syloti Nagri script
slug: syloti-nagri
aliases:
  - Sylheti Nagri
  - Sylheti Nagari
keywords:
  - Sylheti Nagri
  - Sylheti Nagari
level: advanced
depth: core
summary: >-
  Syloti Nagri is a script used to write Sylheti, a language spoken in northeast
  Bangladesh and southeast Assam in India.
related:
  - abugida
  - brahmic-scripts
  - bengali-assamese
  - virama
  - conjunct
status: voice-passed
version_added: 0.1
updated: 2026-07-07T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Syloti Nagri (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Syloti+Nagri
    type: design-tool
  - title: Unicode Syloti Nagri code chart (U+A800)
    url: https://www.unicode.org/charts/PDF/UA800.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Syloti Nagri script

## Definition

Syloti Nagri is a [script](script.md) used to write Sylheti,<sup>1</sup> a language spoken in northeast Bangladesh and southeast Assam in India.<sup>2</sup> It is an [abugida](abugida.md) descended from the [Brahmic](brahmic-scripts.md) family: each of its 27 consonants carries an inherent vowel /o/ that [dependent vowel signs](matra.md) can change,<sup>3</sup> and it also has independent vowel letters.<sup>4</sup> It is a historical script of the Sylhet region, considered by some scholars a form of the Kaithi script though its exact origin is unknown,<sup>5</sup> and is the focus of modern revival.<sup>6</sup>

For example, the script's own name ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ ("Siloti Nagri") is written left to right, its vowel signs attached to the consonants.

{% hint style="info" %}
This glossary doesn't cover every Syloti Nagri property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Syloti Nagri profile

These properties of Syloti Nagri apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Syloti Nagri                                                               |
| ------------------------------------ | -------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ                                                                |
| Languages                            | Sylheti                                                                    |
| Letter case                          | None (no uppercase and lowercase)                                          |
| [Marks](mark.md)                     | Dependent vowel signs; a hasanta (like a [virama](virama.md)) and anusvara |
| Numerals                             | No digits of its own; Bengali digits are generally used<sup>7</sup> |
| Script type                          | [Abugida](abugida.md) (Brahmic)                                            |
| [Symbols](symbol.md)                 | Consonants carrying an inherent vowel /o/, plus independent vowels         |

### Syloti Nagri rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Syloti Nagri, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Syloti Nagri                                                                                                                                                                                                                                                                                 | Design systems                                                                                                                                                                                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>8</sup>                                                                                                                                                                                                    |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                                        | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support. Get it wrong and the text renders incorrectly, not just unstyled, and a [Bengali](bengali-assamese.md) or Latin font will not render it at all |
| Hasanta                                                                                       | A hasanta mark (like a [virama](virama.md)) suppresses the inherent vowel, marking a word-final consonant or forming a [conjunct](conjunct.md)<sup>9</sup>                                                                                                                                                   | Confirm the font marks word-final consonants and forms conjuncts with the hasanta                                                                                                                                                                                                                                                                                                                                         |
| Inherent vowel                                                                                | Each consonant carries an inherent vowel /o/; dependent vowel signs attach to change it (see [abugida](abugida.md))<sup>10</sup>                                                                                                                                                                              | Dependent vowel signs have to be positioned on the consonant, so test a syllable that changes the inherent vowel                                                                                                                                                                                                                                                                                                          |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Syloti Nagri](https://fonts.google.com/noto/specimen/Noto+Sans+Syloti+Nagri) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)          | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                                    |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for positioning the dependent vowel signs on the consonant and for forming conjuncts with the hasanta, beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution; its shaping is light but it is not a plain row of symbols | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs<sup>11</sup>. See the Text shaping row below                                                                                                                                                                                                                                               |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>12</sup>                                                                                                                                                                                                                                                               | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                                                                          |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and positions the vowel signs and forms the conjuncts for correct display                                         | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                                                                                      |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Syloti Nagri, [U+A800 to U+A82F](https://www.unicode.org/charts/PDF/UA800.pdf)                                                                                                                                                                                                                               | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block; pair it with a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) so people can type it                                                                                                                                                                |

### In practice

* **Cover the script and its shaping, and give people a way to type it:** confirm the font ships the Syloti Nagri glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, not just the base symbols. Pair it with a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md). See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a glyph grid:** set a word that uses a dependent vowel sign and a hasanta or conjunct, and confirm they position and form correctly. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Check the orthography, and which script the community uses:** Sylheti is written in Syloti Nagri, the Bengali-Assamese script, and [Latin](latin-script.md), so do not assume one script. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** for an [endangered](../linguistics/endangered-language.md) or under-resourced script the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Sylheti Nagari: another spelling, used by [Omniglot](https://www.omniglot.com/writing/syloti.htm) for its sample text
* Sylheti Nagri: another spelling, after the name of the language, Sylheti. [SIL](https://writingsystems.info/scrlang/scripts/sylo/) has "also called Sylheti Nagri"

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [Abugida](abugida.md): the type of script Syloti Nagri is. Each consonant comes with a built-in vowel, and a vowel mark can change it
* [Brahmic scripts](brahmic-scripts.md): the family Syloti Nagri belongs to. The scripts in it are related, but each one needs its own design decisions
* [Conjunct](conjunct.md): two or more consonants combined into one shape. Syloti Nagri can form them with a mark called the hasanta
* [Mark](mark.md): a symbol that is added to another symbol. Syloti Nagri has vowel marks, the hasanta and a mark called the anusvara
* [Matra](matra.md): a mark that changes the vowel of a consonant. In Syloti Nagri, it replaces the built-in vowel, which is the sound "o"
* [Script](script.md): a set of symbols, marks and rules for writing. Syloti Nagri is one, and it is used to write Sylheti
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Syloti Nagri marks attach and which way the script runs
* [Symbol](symbol.md): one visual element of a script. In Syloti Nagri, the 27 consonants, the independent vowels and the marks are its symbols
* [Virama](virama.md): a mark that removes the built-in vowel of a consonant. In Syloti Nagri, the hasanta does this, for example at the end of a word

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (10)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. For this script, it is ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ
* [Bengali-Assamese script](bengali-assamese.md): another script that Sylheti is written in. Syloti Nagri has no digits of its own and generally uses the Bengali ones, so test numbers too
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Check what it has for Sylheti, and in which script
* [Endangered language](../linguistics/endangered-language.md): a language at risk of falling out of use. A script can be at risk too, and its rules may not be written down yet, so ask fluent readers
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character each key types. Offer a layout for Syloti Nagri with the font, so that people can type the script
* [Language](../linguistics/language.md): Syloti Nagri is used to write Sylheti, which is spoken in northeast Bangladesh and in southeast Assam in India
* [Latin script](latin-script.md): another script that Sylheti is written in. Text in Latin letters can be Sylheti too, so do not guess the language from the script
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Sylheti is spoken in more than one country
* [Orthography](orthography.md): the rules one language has for using a script. For Sylheti, first find out which script the community uses
* [Writing system](writing-system.md): a script together with the orthography of one language. Sylheti can be written with Syloti Nagri, Bengali-Assamese or Latin

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Syloti Nagri, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Syloti Nagri, it also needs instructions for placing vowel marks and forming conjuncts
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A font made for Bengali does not show Syloti Nagri, although Sylheti is written in both scripts
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A font can have all the Syloti Nagri shapes and still not place the marks correctly
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Syloti Nagri has the characters of this script, and the instructions they need
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The format does not tell you if a font has the shapes and instructions that Syloti Nagri needs
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Some are a choice of style, but Syloti Nagri needs the ones that place vowel marks and form conjuncts
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has nothing to offer Syloti Nagri text

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A Syloti Nagri consonant and its vowel mark can look like one unit but are two characters, so test character limits
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in some scripts. Syloti Nagri needs it, because its symbols cannot simply be set side by side
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It reads the font's instructions, places the Syloti Nagri vowel marks and forms the conjuncts
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Syloti Nagri looks wrong even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. The numbers for Syloti Nagri run from `U+A800` to `U+A82F`, written the way Unicode writes them

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction, even inside a line of Syloti Nagri text that runs left to right
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate text that a user types (set it apart in the code), so that it cannot change the order of the Syloti Nagri text around it
* [Hebrew script](hebrew-script.md): runs right to left. Test Syloti Nagri text with a Hebrew name and punctuation in it, because the punctuation can land in the wrong place
* [Left-to-right](left-to-right.md): the direction Syloti Nagri runs in, so Syloti Nagri text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Syloti Nagri. If you add a language that runs this way, the whole layout has to be mirrored, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Sylheti can be written in Syloti Nagri, Bengali-Assamese or Latin, and all three run left to right

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions, such as the typeface for Syloti Nagri and the keyboard layout to offer with it
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. When fluent readers tell you a rule for Syloti Nagri, save the value in a token and write down the reason
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Syloti Nagri can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 33 pages that link to Syloti Nagri script</summary>

**Writing systems & script terms (15):** [Abugida](abugida.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Conjunct](conjunct.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Matra](matra.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Virama](virama.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (7):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Design tools: [Noto Sans Syloti Nagri (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Syloti+Nagri)
* Foundations: [Unicode Syloti Nagri code chart (U+A800)](https://www.unicode.org/charts/PDF/UA800.pdf)

## Cited sources

1. Syloti Nagri is a lesser-known Brahmi-derived script used for writing the Sylheti language - The Unicode Standard, Version 18.0, Chapter 15: South and Central Asia-IV [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
2. Sylheti is an Indo-European language spoken by some 5 million speakers in the Barak Valley region of northeast Bangladesh and southeast Assam in India - The Unicode Standard, Version 18.0, Chapter 15: South and Central Asia-IV [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
3. The Syloti Nagri script has 27 consonant letters with an inherent vowel of /o/ and 5 independent vowel letters. There are 5 dependent vowel signs that are attached to a consonant letter - The Unicode Standard, Version 18.0, Chapter 15: South and Central Asia-IV [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
4. 27 consonant letters with an inherent vowel of /o/ and 5 independent vowel letters - The Unicode Standard, Version 18.0, Chapter 15: South and Central Asia-IV [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
5. The exact origin of the Syloti Nagri script is unknown ... In the opinion of Qadir (1999) and of Professor Clifford Wright of SOAS (personal communication), Syloti Nagri is a form of Kaithi - Documentation in support of proposal for encoding Syloti Nagri in the BMP (L2/02-388) [https://www.unicode.org/L2/L2002/02388-syloti-proposal.pdf](https://www.unicode.org/L2/L2002/02388-syloti-proposal.pdf)
6. since 2009 there has been an increased interest in the use of the script - Syloti Nagri (r12a script notes) [https://r12a.github.io/scripts/sylo/syl.html](https://r12a.github.io/scripts/sylo/syl.html)
7. There are no unique Syloti Nagri digits. When digits do appear in Syloti Nagri texts, they are generally Bengali forms - The Unicode Standard, Version 18.0, Chapter 15: South and Central Asia-IV [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
8. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
9. More commonly, the hasanta is inserted between consonants to represent a conjunct. Occasionally, it indicates a word-final consonant whose vowel is silenced - The Unicode Standard, Version 18.0, Chapter 15: South and Central Asia-IV [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
10. The Syloti Nagri script is an abugida, ie. each consonant contains an inherent vowel sound ... Post-consonant vowels are written using 5 combining marks (vowel signs) - Syloti Nagri (r12a script notes) [https://r12a.github.io/scripts/sylo/syl.html](https://r12a.github.io/scripts/sylo/syl.html)
11. Syloti Nagri requires both context-sensitive shaping and positioning. Multiple combining marks can attach to a single base letter - Syloti Nagri (r12a script notes) [https://r12a.github.io/scripts/sylo/syl.html](https://r12a.github.io/scripts/sylo/syl.html)
12. Syloti Nagri text runs left to right in horizontal lines - Syloti Nagri (r12a script notes) [https://r12a.github.io/scripts/sylo/syl.html](https://r12a.github.io/scripts/sylo/syl.html)
