---
term: Warang Citi script
slug: warang-citi
aliases:
  - Varang Kshiti
  - Warang Kshiti
keywords:
  - Varang Kshiti
  - Warang Kshiti
level: advanced
depth: core
summary: >-
  Warang Citi is a script used to write the Ho language, a North Munda language
  of eastern India.
related:
  - alphabet
  - ol-chiki
  - wancho-script
  - devanagari
  - endangered-language
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Warang Citi (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Warang+Citi
    type: design-tool
  - title: Unicode Warang Citi code chart (U+118A0)
    url: https://www.unicode.org/charts/PDF/U118A0.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Warang Citi script

## Definition

Warang Citi is a [script](script.md) used to write the Ho language, a North Munda language of eastern India. It is a recently devised, left-to-right [alphabet](alphabet.md),<sup>1</sup> used for a [language](../linguistics/language.md) with an emergent literary tradition.<sup>2</sup> It was developed in the 1950s by Lako Bodra;<sup>3</sup> Bodra himself said he had found an alphabet created in the thirteenth century by a shaman, Dhawan Turi.<sup>4</sup>

For example, the script's own name 𑢹𑣗𑣁𑣜𑣊 𑣏𑣂𑣕𑣂 ("Warang Citi") is written left to right, each vowel and consonant its own full letter.

{% hint style="info" %}
This glossary doesn't cover every Warang Citi property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Warang Citi profile

These properties of Warang Citi apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Warang Citi                                                               |
| ------------------------------------ | ------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | 𑢹𑣗𑣁𑣜𑣊 𑣏𑣂𑣕𑣂                                                       |
| Languages                            | Ho                                                                        |
| Letter case                          | Bicameral (capital and small letters), unusual among the region's scripts |
| [Marks](mark.md)                     | Vowels are written as full letters, not dependent marks                   |
| Numerals                             | Warang Citi digits (U+118E0 to U+118E9), alongside common ASCII digits    |
| Script type                          | [Alphabet](alphabet.md)                                                   |
| [Symbols](symbol.md)                 | Full letters for consonants and vowels                                    |

### Warang Citi rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Warang Citi, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Warang Citi                                                                                                                                                                                                                                                                       | Design systems                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                     | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>5</sup>                                                                                                                                                                                  |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Little needed: a linear alphabet, rendered directly, with only a few [conjuncts](conjunct.md)<sup>6</sup> (no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md))                                                                                                                                                                                                                   | So there is no reordering, but confirm the few conjuncts your font offers; see the OpenType and Text shaping rows below                                                                                                                                                                                                                                                                                                          |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Warang Citi](https://fonts.google.com/noto/specimen/Noto+Sans+Warang+Citi) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                  |
| Letter case                                                                                   | It distinguishes capital and small letters (bicameral), unlike most scripts of the region<sup>7</sup>                                                                                                                                                                                             | Casing is real here, so confirm the font ships both the capital and small letters and that casing behaves as the community expects                                                                                                                                                                                                                                                                      |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md); no mandatory shaping features, since its few conjuncts are requested with a zero width joiner character                                                                    | Confirm the font includes any features your languages rely on, but no special shaping is required beyond the few conjuncts. See the Text shaping row below                                                                                                                                                                                                                                                                       |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)                                                                                                                                                                                                                                                                 | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                                                        |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Little needed: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places most glyphs directly and forms the few conjuncts; there are no positional forms, reordering, or mandatory mark positioning                                                                                            | Any tool renders most text correctly as long as the font is present, so test the few conjuncts                                                                                                                                                                                                                                                                                                                                    |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Warang Citi, [U+118A0 to U+118FF](https://www.unicode.org/charts/PDF/U118A0.pdf)                                                                                                                                                                                                                  | Ho has an emergent literary tradition and Warang Citi is a purpose-built community script, so fonts, a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md), and rendering for it are a concrete deliverable; a Latin or [Devanagari](devanagari.md) font will not render it, so confirm [font coverage](../../programming-terms/fonts/font-coverage.md) |

### In practice

* **Cover the script and give people a way to type it:** confirm the font ships the Warang Citi capital and small letters and digits, and pair it with a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) so the community can enter text. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Handle case, and test with a real word:** because the script is bicameral, confirm case behaves as the community expects, then set a real Ho word and confirm the letters render cleanly at your text sizes.
* **Check the orthography, and which script the community uses:** Ho is written in Warang Citi, Devanagari, Odia, and Latin in different places, so do not assume one script. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** for an [endangered](../linguistics/endangered-language.md) or under-resourced language the conventions may not be in any library yet. Capture them with fluent speakers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Varang Kshiti: another name for the script, given on [Writing Systems Technical Resources](https://writingsystems.info/scrlang/scripts/wara/) and [Omniglot](https://www.omniglot.com/writing/varangkshiti.htm)

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [Alphabet](alphabet.md): the type of script Warang Citi is. Its vowels are full letters, so a font test has to include them as well as the consonants
* [Conjunct](conjunct.md): one combined shape for consonants with no vowel between them. Warang Citi has only a few, which makes them easy to forget in a test
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In a Warang Citi font, look for the conjuncts first, because other ligatures are a style choice
* [Mark](mark.md): a symbol that changes or goes with another symbol. Warang Citi vowels are not marks, so there are no vowel marks to place above or below a letter
* [Ol Chiki script](ol-chiki.md): another alphabet from India with full letters for vowels. A style in all capitals can work in Warang Citi, but changes nothing in Ol Chiki, which has no capital letters
* [Script](script.md): a set of symbols, marks and rules for writing. Warang Citi is one, and it is used for the Ho language
* [Script rules](script-rules.md): say how the symbols of a script behave. Warang Citi has capital and small letters, unlike most scripts of its region, so check what happens when software changes the case
* [Symbol](symbol.md): one visual element of a script. Warang Citi has its own digits as well as letters, so check that numbers show correctly too
* [Wancho script](wancho-script.md): another alphabet from India with full letters for vowels. Wancho has tone marks to place, so a test that passes for Warang Citi is not enough for Wancho

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (9)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. If a language menu offers a choice of scripts, show this one as 𑢹𑣗𑣁𑣜𑣊 𑣏𑣂𑣕𑣂
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up Ho early, because your team has to write any format that is missing
* [Devanagari script](devanagari.md): another script that Ho is written in, in some places. A Devanagari font does not show Warang Citi, so a product with both needs shapes for both
* [Endangered language](../linguistics/endangered-language.md): a language at risk of falling out of use. Poor support on devices is a different problem, so a missing font for Warang Citi does not show that a language is at risk
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when a person presses a key. Check that people can type both the capital and the small letters of Warang Citi with it
* [Language](../linguistics/language.md): Warang Citi is a script, and Ho is the language. Ho is written in several scripts, so "supports Ho" does not say which one
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, used to look up things such as how numbers are written. Warang Citi has its own digits, so ask which digits readers expect
* [Orthography](orthography.md): the rules one language has for using a script, such as when to use a capital letter. Ask the Ho community, and do not copy the rules of English
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can show every letter of Warang Citi, and the punctuation or numbers can still be wrong for Ho

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Warang Citi, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols, often one file for each weight. If no bold file for Warang Citi is loaded, a browser makes a rough copy by thickening the regular shapes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Warang Citi, check the capital letters, the small letters and the digits, or some may show as empty boxes
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A new font changes every glyph but not the stored text, so Warang Citi text that shows as boxes can still be correct
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Warang Citi has the shapes this script needs. Show it to people who read Ho before you choose it
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A file in this format holds only the shapes somebody drew, so the name does not promise that Warang Citi is included
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Most Warang Citi text needs none, so a font can look complete and still not have the few conjuncts
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Your brand's Latin typeface may not include Warang Citi, so choose a second typeface that does, and ask someone who reads the script to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A Warang Citi conjunct is made with an extra character that nobody sees, so the text can hold more characters than a reader counts
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Warang Citi needs only a little, so ordinary words can look right while a conjunct is wrong
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In Warang Citi the vowels are letters in the line, so none has to move to the other side of a consonant
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Different tools can use different ones, so look at Warang Citi text in every tool your team uses, not only the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. For Warang Citi, test it with a word that has a conjunct, because most other text needs little shaping
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It does not supply shapes or a keyboard, so Warang Citi can be in Unicode and still be missing from a device

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Kerning](../../design-terms/typography/kerning.md): adjusts the space between pairs of shapes. Good kerning in your brand font says nothing about the font that shows Warang Citi, so look at that one too

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): an Arabic name keeps its own right-to-left direction inside a line of Warang Citi, and its letters still have to join
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Warang Citi text around them
* [Hebrew script](hebrew-script.md): Hebrew words keep their right-to-left direction inside a line of Warang Citi, but a number among those words still runs left to right
* [Left-to-right](left-to-right.md): the direction Warang Citi runs in, and the default on the web. That makes it easy to fix a layout to the left edge, which breaks in a right-to-left language
* [Right-to-left](right-to-left.md): the opposite direction to Warang Citi. A language that runs this way needs the whole layout mirrored, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Warang Citi runs the same way as Latin, so a layout made for Latin text needs fewer changes for Warang Citi than for Arabic

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share decisions. Write down there what you learn about Warang Citi, because the rules may not be in any library yet
* [Design token](../../design-terms/design-token.md): a design decision with a name and a value. Name it for its role, such as body text, so that it can hold one typeface for Latin and another for Warang Citi
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Warang Citi can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 35 pages that link to Warang Citi script</summary>

**Writing systems & script terms (14):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Conjunct](conjunct.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Wancho script](wancho-script.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (1):** [Kerning](../../design-terms/typography/kerning.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (8):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Design tools: [Noto Sans Warang Citi (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Warang+Citi)
* Foundations: [Unicode Warang Citi code chart (U+118A0)](https://www.unicode.org/charts/PDF/U118A0.pdf)

## Cited sources

1. The Warang Citi script is a recently devised left-to-right alphabet - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
2. The script is used to write the Ho language, a North Munda language which has an emergent literary tradition - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
3. Among the Ho in the 1950s in Bihar, Lako Bodra, born into a wealthy family, studied in a Catholic school, became a catechist and devised a script called the Varang kshiti - Warang Citi, Atlas of Endangered Alphabets [https://www.endangeredalphabets.net/alphabets/warang-citi/](https://www.endangeredalphabets.net/alphabets/warang-citi/)
4. The Ho prophet claimed that the alphabet he found had been in fact created in the thirteenth century by a shaman named Dhawan Turi, whose visions he revisited in his own dreams - Warang Citi, Atlas of Endangered Alphabets [https://www.endangeredalphabets.net/alphabets/warang-citi/](https://www.endangeredalphabets.net/alphabets/warang-citi/)
5. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
6. Warang Citi has no regular system of conjuncts nor an explicit virama. However, a small number of conjunct forms are used; most of these represent doubled consonants - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
7. Warang Citi is a casing script, written from left to right - Michael Everson, Final proposal for encoding the Warang Citi script in the SMP of the UCS (L2/12-118, N4259) [https://www.unicode.org/L2/L2012/12118-n4259-warang-citi.pdf](https://www.unicode.org/L2/L2012/12118-n4259-warang-citi.pdf)
