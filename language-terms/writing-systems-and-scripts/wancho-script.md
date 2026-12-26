---
term: Wancho script
slug: wancho-script
aliases: []
level: advanced
depth: core
summary: >-
  The Wancho script is used to write the Wancho language of Arunachal Pradesh,
  India.
related:
  - alphabet
  - ol-chiki
  - warang-citi
  - tone-mark
  - endangered-language
  - silicon
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Wancho (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Wancho
    type: design-tool
  - title: Unicode Wancho code chart (U+1E2C0)
    url: https://www.unicode.org/charts/PDF/U1E2C0.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Wancho script

## Definition

The Wancho [script](script.md) is used to write the Wancho language of Arunachal Pradesh, India. It is an [alphabet](alphabet.md) recently devised to write Wancho,<sup>1</sup> a Sino-Tibetan language used mainly in the southeast of Arunachal Pradesh, and also in Assam, Nagaland, Myanmar, and Bhutan.<sup>2</sup> It was devised between 2001 and 2012 by Banwang Losu, a teacher in Longding District, Arunachal Pradesh.<sup>3</sup>

For example, the Wancho word 𞋝𞋀𞋔 (ŋak, "banana leaf") is written left to right, each vowel and consonant its own full letter.

{% hint style="info" %}
This glossary doesn't cover every Wancho script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Wancho script profile

These properties of the Wancho script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Wancho script                                                                                                                                           |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | Not attested in the sources cited here; the script is referred to as "Wancho" in the Latin alphabet                                                     |
| Languages                            | Wancho                                                                                                                                                  |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                       |
| [Marks](mark.md)                     | [Tone marks](tone-mark.md) sit on vowel letters to write tone (Wancho is a tonal language); the vowels themselves are full letters, not dependent marks |
| Numerals                             | Wancho digits (U+1E2F0 to U+1E2F9), alongside common ASCII digits                                                                                       |
| Script type                          | [Alphabet](alphabet.md)                                                                                                                                 |
| [Symbols](symbol.md)                 | Full letters for consonants and vowels                                                                                                                  |

### Wancho script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Wancho script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Wancho script                                                                                                                                                                                                                                                             | Design systems                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                 | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>4</sup>                                                                                                                                                                                          |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required for ordering: no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping,<sup>5</sup> the one shaping job being tone-mark positioning                                                                                                                                                                   | So there is no reordering or contextual analysis; see the OpenType and Text shaping rows below for the tone-mark positioning                                                                                                                                                                                                                                                                                    |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Wancho](https://fonts.google.com/noto/specimen/Noto+Sans+Wancho) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping). A [project to make a new Wancho typeface](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/) is one of the 2027 projects supported by [SILICON](../linguistics/silicon.md) at Stanford University, and its designers plan to work with Banwang Losu and the Wancho community<sup>6</sup>       | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                          |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md), plus mark positioning to place the tone marks correctly over their vowel letters<sup>7</sup> | Confirm the font ships the mark-positioning feature, not just the base letters, so the tone marks land on the right vowels. See the Text shaping row below                                                                                                                                                                                                                                                      |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)                                                                                                                                                                                                                                                             | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                                                                |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping is limited to mark positioning: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and places the tone marks on their vowel letters; there are no positional forms or reordering         | A correct font is necessary but not sufficient: a tool that places glyphs without shaping can misplace the tone marks. Test in the actual design tools your team uses, not just the browser                                                                                                                                                                                                                     |
| [Tone marks](tone-mark.md)                                                                    | Wancho is a tonal language, and tone is written with tone marks placed on the vowel letters<sup>8</sup>                                                                                                                                                                                       | The font has to place the tone marks correctly on their vowel letters, so test mark placement, not just the base letters                                                                                                                                                                                                                                                                                        |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Wancho, [U+1E2C0 to U+1E2FF](https://www.unicode.org/charts/PDF/U1E2C0.pdf)                                                                                                                                                                                                                   | The Wancho script is a very recent, purpose-built community script for a small language community, so fonts, a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md), and rendering for it are a concrete deliverable; a Latin or [Devanagari](devanagari.md) font will not render it, so confirm [font coverage](../../programming-terms/fonts/font-coverage.md) |

### In practice

* **Cover the script, its tone marks, and a way to type it:** confirm the font ships the Wancho letters, tone marks, and digits, positions the tone marks correctly, and is paired with a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md). See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, tone marks included:** set a real Wancho word with its tone marks and confirm the marks sit on the right letters at your text sizes.
* **Check the orthography, and which script the community uses:** Wancho is written in the Wancho script, Devanagari, and Latin, so do not assume one script. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** for an [endangered](../linguistics/endangered-language.md) or under-resourced language the conventions may not be in any library yet. Capture them with fluent speakers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [Alphabet](alphabet.md): the type of script Wancho is. Not every alphabet has capital letters, and Wancho has none, so do not use all capitals to make text stand out
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In Wancho fonts ligatures are optional, so the text is not wrong when added letter spacing switches them off
* [Mark](mark.md): a symbol that changes or goes with another symbol. In Wancho the marks show tone, not vowels, because each vowel is a full letter
* [Ol Chiki script](ol-chiki.md): another alphabet from India with full letters for vowels. Ol Chiki has no marks that software must place, so a tool that shows Ol Chiki well can still get Wancho wrong
* [Script](script.md): a set of symbols, marks and rules for writing. This one was devised between 2001 and 2012, so do not expect every font or device to have it
* [Script rules](script-rules.md): say how the symbols of a script behave. In Wancho the letters keep their shape and order, so the placing of tone marks is the rule to test
* [Symbol](symbol.md): one visual element of a script. Wancho has its own digits as well as letters and tone marks, so check that numbers show correctly too
* [Tone mark](tone-mark.md): helps show the tone of a syllable. In Wancho it sits on a vowel letter, so test words that have tone marks, not only the plain letters
* [Warang Citi script](warang-citi.md): another alphabet from India with full letters for vowels. Warang Citi has capital and small letters, so it needs decisions about capitals that Wancho does not

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (9)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. The sources on this page give none for the script, so ask the community and do not guess
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up Wancho early, because your product has to supply any format that is missing
* [Devanagari script](devanagari.md): another script that the Wancho language is written in. A Devanagari font does not show the Wancho script, so a product with both needs shapes for both
* [Endangered language](../linguistics/endangered-language.md): a language at risk of falling out of use. Poor support on devices is a different problem, so a missing font for Wancho does not show that a language is at risk
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when a person presses a key. Check that people can type the Wancho tone marks with it, not only the letters
* [Language](../linguistics/language.md): Wancho is the name of a language and of a script. The language is written in Devanagari and Latin too, so "supports Wancho" does not say which script
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, used to look up things such as how numbers are written. Wancho has its own digits, so ask which digits readers expect
* [Orthography](orthography.md): the rules one language has for using a script, such as spelling. Ask Wancho readers how words are written, and do not leave out tone marks to fit a font
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can show every Wancho letter, and the punctuation or numbers can still be wrong for the language

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Wancho, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols, often one file for each weight. If no bold file for Wancho is loaded, a browser makes a rough copy by thickening the regular shapes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Wancho, check the tone marks and digits as well as the letters, or some may show as empty boxes
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A Wancho tone mark in the wrong place is not a missing glyph: the shape is there, but it was not placed correctly
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Wancho covers this one, but ask people who read the script if they like to read it in that style
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A file in this format holds only the shapes somebody drew, so the name does not promise that Wancho is included
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Wancho needs the one that places marks, and a font can have all the letters and leave it out
* [SILICON](../linguistics/silicon.md): a Stanford University initiative on languages and digital devices. It supports a project for a new Wancho typeface, and the project says that the existing fonts still have problems
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Your brand's Latin typeface may not include Wancho, so choose a second typeface that does, and ask someone who reads the script to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A Wancho vowel letter and its tone mark are two characters, but a reader may count one, so check your character counters
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Wancho needs only a small part, but without that part the tone marks can be misplaced
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In Wancho the vowels are letters in the line, so none has to move to the other side of a consonant
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Different tools can use different ones, so look at Wancho text in every tool your team uses, not only the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. A tool that skips it can put Wancho tone marks in the wrong place, even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It does not supply shapes or a keyboard, so Wancho can be in Unicode and still be missing from a device

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Kerning](../../design-terms/typography/kerning.md): adjusts the space between pairs of shapes. Good kerning in your brand font says nothing about the font that shows Wancho, so look at that one too

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): an Arabic name keeps its own right-to-left direction inside a line of Wancho, and its letters still have to join
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Wancho text around them
* [Hebrew script](hebrew-script.md): Hebrew words keep their right-to-left direction inside a line of Wancho, but a number among those words still runs left to right
* [Left-to-right](left-to-right.md): the direction Wancho runs in, and the default on the web. That makes it easy to fix a layout to the left edge, which breaks in a right-to-left language
* [Right-to-left](right-to-left.md): the opposite direction to Wancho. A language that runs this way needs the whole layout mirrored, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Wancho runs the same way as Latin, so a layout made for Latin text needs fewer changes for Wancho than for Arabic

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share decisions. Write down there what you learn about Wancho, because the rules may not be in any library yet
* [Design token](../../design-terms/design-token.md): a design decision with a name and a value. Name it for its role, such as body text, so that it can hold one typeface for Latin and another for Wancho
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Wancho can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 36 pages that link to Wancho script</summary>

**Writing systems & script terms (14):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

**Language & linguistic terms (2):** [Language](../linguistics/language.md) · [SILICON](../linguistics/silicon.md)

**Typography (1):** [Kerning](../../design-terms/typography/kerning.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (8):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Design tools: [Noto Sans Wancho (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Wancho)
* Foundations: [Unicode Wancho code chart (U+1E2C0)](https://www.unicode.org/charts/PDF/U1E2C0.pdf)

## Cited sources

1. The Wancho script is an alphabet recently devised to write the Wancho language - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
2. Wancho is a Sino-Tibetan language used mainly in the southeast of Arunachal Pradesh, as well as in Assam, Nagaland, Myanmar, and Bhutan - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
3. The script was devised between 2001 and 2012 by Banwang Losu, a teacher at a government middle school in his home village in Longding District, Arunachal Pradesh - Michael Everson, Proposal to encode the Wancho script in the UCS (L2/17-067R2, N4787R2) [https://www.unicode.org/L2/L2017/17067r2-n4787r2-wancho.pdf](https://www.unicode.org/L2/L2017/17067r2-n4787r2-wancho.pdf)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. The following features are not found in this orthography. Cursive/joined up text (eg. like Arabic). Context-based shaping (letters do not interact) - Wancho orthography notes (r12a) [https://r12a.github.io/scripts/wcho/nnp.html](https://r12a.github.io/scripts/wcho/nnp.html)
6. we are committed to travelling to the Wancho community to observe the script in daily use, and to collaborating directly with Mr. Losu himself - Wancho Typeface project, 2027 Dr. Chan Yeh Practitioners, SILICON, Stanford University [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
7. Relative positions of the four diacritical marks over the vowels of Wancho. Generally they are centred over the chief curve at the top of the character - Michael Everson, Proposal to encode the Wancho script in the UCS (L2/17-067R2, N4787R2) [https://www.unicode.org/L2/L2017/17067r2-n4787r2-wancho.pdf](https://www.unicode.org/L2/L2017/17067r2-n4787r2-wancho.pdf)
8. Diacritical marks are used on vowel letters to indicate tone - Michael Everson, Proposal to encode the Wancho script in the UCS (L2/17-067R2, N4787R2) [https://www.unicode.org/L2/L2017/17067r2-n4787r2-wancho.pdf](https://www.unicode.org/L2/L2017/17067r2-n4787r2-wancho.pdf)
