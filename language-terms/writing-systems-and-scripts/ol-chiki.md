---
term: Ol Chiki script
slug: ol-chiki
aliases:
  - Ol Chemet
  - Ol Cemet'
  - Santali alphabet
keywords:
  - Ol Chemet
  - Ol Cemet'
  - Santali alphabet
level: advanced
depth: core
summary: Ol Chiki is a script used to write Santali, a Munda language of India.
related:
  - alphabet
  - brahmic-scripts
  - warang-citi
  - wancho-script
  - devanagari
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Ol Chiki (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Ol+Chiki
    type: design-tool
  - title: Unicode Ol Chiki code chart (U+1C50)
    url: https://www.unicode.org/charts/PDF/U1C50.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Ol Chiki script

## Definition

Ol Chiki is a [script](script.md) used to write Santali, a Munda language of India.<sup>1</sup> It is an [alphabet](alphabet.md), with a full letter for every vowel and consonant, and it is written left to right. It was created in the 1920s by Pandit Raghunath Murmu,<sup>2</sup> and is used primarily for the southern [dialect](../linguistics/dialect.md) of Santali spoken in the state of Odisha.<sup>3</sup>

For example, the script's own name ᱚᱞ ᱪᱤᱠᱤ ("Ol Chiki") is written left to right, each vowel and consonant its own full letter.

{% hint style="info" %}
This glossary doesn't cover every Ol Chiki property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Ol Chiki profile

These properties of Ol Chiki apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Ol Chiki                                                                                                  |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | ᱚᱞ ᱪᱤᱠᱤ                                                                                                   |
| Languages                            | Santali                                                                                                   |
| Letter case                          | None (no uppercase and lowercase)                                                                         |
| [Marks](mark.md)                     | Vowels are full letters, not dependent marks; a small set of modifier symbols is also encoded<sup>4</sup> |
| Numerals                             | Ol Chiki digits (U+1C50 to U+1C59), alongside common ASCII digits                                         |
| Script type                          | [Alphabet](alphabet.md)                                                                                   |
| [Symbols](symbol.md)                 | Full letters for consonants and vowels (30 letters)<sup>5</sup>                                           |

### Ol Chiki rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Ol Chiki, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Ol Chiki                                                                                                                                                                                                                                                                    | Design systems                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                               | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>6</sup>                                                                                                                                                         |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required: a linear alphabet, rendered directly (no [conjuncts](conjunct.md) or [reordering](../../programming-terms/text-shaping-and-layout/reordering.md))<sup>7</sup>                                                                                                                                                                                                 | So there is no reordering or contextual analysis; see the OpenType and Text shaping rows below                                                                                                                                                                                                                                                                                 |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Ol Chiki](https://fonts.google.com/noto/specimen/Noto+Sans+Ol+Chiki) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the typeface as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                         |
| Full vowel letters                                                                            | Every vowel is a full letter, not a [dependent vowel](matra.md) sign                                                                                                                                                                                                                                    | A Latin or [Devanagari](devanagari.md) font will not render Ol Chiki, so you need a [typeface](../../programming-terms/fonts/typeface.md) and [font](../../programming-terms/fonts/font.md) with Ol Chiki coverage                                                                                                                                                             |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md); no mandatory shaping features                                                              | Confirm the font includes any features your languages rely on, but no special shaping is required. See the Text shaping row below                                                                                                                                                                                                                                              |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)                                                                                                                                                                                                                                                           | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                               |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                                      | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                                                                                                           |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Ol Chiki, [U+1C50 to U+1C7F](https://www.unicode.org/charts/PDF/U1C50.pdf)                                                                                                                                                                                                                  | Santali is one of the scheduled languages of India with millions of speakers, and Ol Chiki has a real and growing digital footprint, so fonts, a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md), and rendering for it are a concrete deliverable; confirm [font coverage](../../programming-terms/fonts/font-coverage.md) |

### In practice

* **Cover the script and give people a way to type it:** confirm the font ships the Ol Chiki letters and digits, and pair it with a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) so the community can actually enter text. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a letter grid:** set a real Santali word and confirm the letters and any modifier symbols render cleanly at your text sizes.
* **Check the orthography, and which script the community uses:** Santali is written in Ol Chiki, Devanagari, [Bengali](bengali-assamese.md), Odia, and Latin in different places, so do not assume one script. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a use you support may not be in any library yet. Capture them with fluent speakers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Ol Cemet': another spelling of Ol Chemet, given in [chapter 13 of the Unicode Standard](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
* Ol Chemet: another name for the script, given on [Wikipedia](https://en.wikipedia.org/wiki/Ol_Chiki_script)
* Santali alphabet: names the script by its language, as on [Omniglot](https://www.omniglot.com/writing/olchiki.htm). Santali is written in other scripts too

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (11)</summary>

* [Alphabet](alphabet.md): the type of script Ol Chiki is. Not every alphabet has capital letters, and Ol Chiki has none, so do not use all capitals to make text stand out
* [Brahmic scripts](brahmic-scripts.md): a family of scripts in South and Southeast Asia. Most add vowel marks to consonants. Ol Chiki has a full letter for each vowel, so a test made for vowel marks does not fit it
* [Conjunct](conjunct.md): one combined shape for consonants with no vowel between them. Ol Chiki has none, so consonants that stand side by side are correct, and the font is not broken
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In Ol Chiki fonts ligatures are optional, so the text is not wrong when added letter spacing switches them off
* [Mark](mark.md): a symbol that changes or goes with another symbol. Ol Chiki has a small set of modifier symbols, which are easy to miss when you test only the letters
* [Matra](matra.md): a vowel mark that is added to a consonant in Brahmic scripts. Ol Chiki writes vowels as full letters, so there are no matras to place
* [Script](script.md): a set of symbols, marks and rules for writing. To support Ol Chiki, plan for a font, a keyboard layout and a test with real words
* [Script rules](script-rules.md): say how the symbols of a script behave. In Ol Chiki, a letter keeps its shape wherever it is in a word, so there are no joined forms to test
* [Symbol](symbol.md): one visual element of a script. Ol Chiki has 30 letters and its own digits, so check that numbers show correctly too
* [Wancho script](wancho-script.md): another alphabet from India with full letters for vowels. Wancho has tone marks to place, so a test that passes for Ol Chiki is not enough for Wancho
* [Warang Citi script](warang-citi.md): another alphabet from India with full letters for vowels. Warang Citi has capital and small letters, so it needs decisions about capitals that Ol Chiki does not

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (10)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. If a language menu offers a choice of scripts, show this one as ᱚᱞ ᱪᱤᱠᱤ
* [Bengali-Assamese script](bengali-assamese.md): another script that Santali is written in, in some places. Its vowel marks and conjuncts need testing that Ol Chiki does not
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up Santali early, because your product has to supply any format that is missing
* [Devanagari script](devanagari.md): another script that Santali is written in, in some places. A Devanagari font does not show Ol Chiki, so a product with both needs shapes for both
* [Dialect](../linguistics/dialect.md): a form of a language that one group of people uses. Ol Chiki is used mainly for the southern dialect of Santali, so do not assume that every Santali reader uses it
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when a person presses a key. Without a layout for Ol Chiki, people can read the script in your product but cannot type it
* [Language](../linguistics/language.md): Ol Chiki is a script, and Santali is the language. Santali is written in several scripts, so "supports Santali" does not say which one
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, used to look up things such as how numbers are written. Ol Chiki has its own digits, so ask which digits readers expect
* [Orthography](orthography.md): the rules one language has for using a script, such as spelling. For Ol Chiki, ask people who read and write Santali, and do not change a spelling to fit a font
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can show every letter of Ol Chiki, and the punctuation or numbers can still be wrong for Santali

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Ol Chiki, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols, often one file for each weight. If the bold file for Ol Chiki is not loaded, a browser makes a rough copy by thickening the regular shapes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Ol Chiki, check the digits and modifier symbols as well as the letters, or some may show as empty boxes
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A new font changes every glyph but not the stored text, so Ol Chiki text that shows as boxes can still be correct
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Ol Chiki covers this one, but ask people who read the script if they like to read it in that style
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A file in this format holds only the shapes somebody drew, so the name does not promise that Ol Chiki is included
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Ol Chiki has none that are required, but check any that the language relies on, because a web page shows no error when one is missing
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Your brand's Latin typeface may not include Ol Chiki, so choose a second typeface that does, and ask someone who reads the script to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. In Ol Chiki a vowel is a character of its own, so a character counter counts it separately from the consonant
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Ol Chiki is not one of them, so a tool without it can still show the text
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In Ol Chiki the vowels are letters in the line, so none has to move to the other side of a consonant
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Different tools can use different ones, so look at Ol Chiki text in every tool your team uses, not only the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. It has little to do for Ol Chiki, so if the text looks wrong, check the font first
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It does not supply shapes or a keyboard, so Ol Chiki can be in Unicode and still be missing from a device

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Kerning](../../design-terms/typography/kerning.md): adjusts the space between pairs of shapes. Good kerning in your brand font says nothing about the font that shows Ol Chiki, so look at that one too

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): an Arabic name keeps its own right-to-left direction inside a line of Ol Chiki, and its letters still have to join
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Ol Chiki text around them
* [Hebrew script](hebrew-script.md): Hebrew words keep their right-to-left direction inside a line of Ol Chiki, but a number among those words still runs left to right
* [Left-to-right](left-to-right.md): the direction Ol Chiki runs in, and the default on the web. That makes it easy to fix a layout to the left edge, which breaks in a right-to-left language
* [Right-to-left](right-to-left.md): the opposite direction to Ol Chiki. A language that runs this way needs the whole layout mirrored, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Ol Chiki runs the same way as Latin, so a layout made for Latin text needs fewer changes for Ol Chiki than for Arabic

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share decisions. Write down there what you learn about Ol Chiki, because the rules may not be in any library yet
* [Design token](../../design-terms/design-token.md): a design decision with a name and a value. Name it for its role, such as body text, so that it can hold one typeface for Latin and another for Ol Chiki
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Ol Chiki can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 36 pages that link to Ol Chiki script</summary>

**Writing systems & script terms (15):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Conjunct](conjunct.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Matra](matra.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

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

* Design tools: [Noto Sans Ol Chiki (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Ol+Chiki)
* Foundations: [Unicode Ol Chiki code chart (U+1C50)](https://www.unicode.org/charts/PDF/U1C50.pdf)

## Cited sources

1. Ol Chiki is an alphabetic script invented in the 20th century to write Santali, a Munda language of India - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
2. was invented by Pandi Raghunath Murmu in the 1920s to provide Santali, spoken by around 6 million people, with a dedicated script - Ol Chiki orthography notes (r12a) [https://r12a.github.io/scripts/olck/sat.html](https://r12a.github.io/scripts/olck/sat.html)
3. It is used primarily for the southern dialect of Santali spoken in the state of Odisha - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
4. In addition to these, a number of modifier letters are used to indicate tone, nasalization, length, and deglottalization - Michael Everson, Final proposal to encode the Ol Chiki script in the UCS (L2/05-243R, N2984R) [https://www.unicode.org/L2/L2005/05243r-n2984-ol-chiki.pdf](https://www.unicode.org/L2/L2005/05243r-n2984-ol-chiki.pdf)
5. Characters are arranged in a 5 by 6 matrix, named in a conventional way as shown in the names list - Michael Everson, Final proposal to encode the Ol Chiki script in the UCS (L2/05-243R, N2984R) [https://www.unicode.org/L2/L2005/05243r-n2984-ol-chiki.pdf](https://www.unicode.org/L2/L2005/05243r-n2984-ol-chiki.pdf)
6. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
7. Ol Chiki is alphabetic, sharing none of the syllabic properties of the other Indic scripts ... Ol Chiki presents no implementation problems - Michael Everson, Final proposal to encode the Ol Chiki script in the UCS (L2/05-243R, N2984R) [https://www.unicode.org/L2/L2005/05243r-n2984-ol-chiki.pdf](https://www.unicode.org/L2/L2005/05243r-n2984-ol-chiki.pdf)
