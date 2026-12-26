---
term: Canadian Aboriginal Syllabics script
slug: canadian-aboriginal-syllabics
aliases:
  - CAS
  - UCAS
  - Cree syllabics
keywords:
  - CAS
  - UCAS
  - Cree syllabics
level: advanced
depth: core
summary: >-
  Canadian Aboriginal Syllabics is a script used to write several Indigenous
  languages of Canada.
related:
  - syllabary
  - abugida
  - featural-alphabet
  - hangul
  - endangered-language
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Canadian Aboriginal (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Canadian+Aboriginal
    type: design-tool
  - title: Unicode Unified Canadian Aboriginal Syllabics code chart (U+1400)
    url: https://www.unicode.org/charts/PDF/U1400.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Canadian Aboriginal Syllabics script

## Definition

Canadian Aboriginal Syllabics is a [script](script.md) used to write several Indigenous languages of Canada. It is a [syllabary](syllabary.md) that unifies the local syllabaries of those [languages](../linguistics/language.md) into a single repertoire,<sup>1</sup> and its distinctive feature is orientation: a consonant's symbol points a different way for each following vowel, down for /e/, up for /i/, right for /o/, and left for /a/.<sup>2</sup> Because the orientation of a symbol systematically encodes the vowel, it is often described as [featural](featural-alphabet.md), and it works much like an [abugida](abugida.md). The syllabics were invented in the late 1830s by the missionary James Evans for the Algonquian languages,<sup>3</sup> and the communities who use them have carried and extended the script since.

For example, the consonant p is a chevron: ᐱ (pi) points up, ᐯ (pe) points down, ᐸ (pa) points left, and ᐳ (po) points right.

{% hint style="info" %}
This glossary doesn't cover every Canadian Aboriginal Syllabics property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Canadian Aboriginal Syllabics profile

These properties of Canadian Aboriginal Syllabics apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Canadian Aboriginal Syllabics                                                                                                                                                |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | No single autonym: the script is shared across many languages, each with its own name for it                                                                                 |
| Languages                            | Cree, Ojibwe, Inuktitut, and other Algonquian, Inuit, and Athabaskan (Dene) languages                                                                                        |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                                            |
| [Marks](mark.md)                     | None (vowel-modified forms are separate symbols, not a base plus a combining mark)                                                                                           |
| Numerals                             | Common ASCII digits                                                                                                                                                          |
| Script type                          | [Syllabary](syllabary.md) (often described as a featural syllabary or featural [abugida](abugida.md))                                                                        |
| [Symbols](symbol.md)                 | Syllabic symbols, each a consonant plus a vowel (or a standalone vowel), where the symbol's orientation shows the vowel; separate final and standalone-consonant symbols too |

### Canadian Aboriginal Syllabics rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Canadian Aboriginal Syllabics, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Canadian Aboriginal Syllabics                                                                                                                                                                                                                                                                     | Design systems                                                                                                                                                                                                                                                                      |
| --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                     | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>4</sup>                                                              |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required: each syllable is its own precomposed symbol, not a base plus a [combining mark](../../programming-terms/text-in-software/combining-mark.md)<sup>5</sup>                                                                                                                                             | So there is no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping; see the OpenType and Text shaping rows below                                                                                                                                                                                       |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Canadian Aboriginal](https://fonts.google.com/noto/specimen/Noto+Sans+Canadian+Aboriginal) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                              |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md); no mandatory shaping features                                                                                    | Confirm the font includes any features your languages rely on, but no special shaping is required. See the Text shaping row below                                                                                                                                                   |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)                                                                                                                                                                                                                                                                                 | Left-aligned text as the default                                                                                                                                                                                                                                                    |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                                                            | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Unified Canadian Aboriginal Syllabics, [U+1400 to U+167F](https://www.unicode.org/charts/PDF/U1400.pdf) (plus Extended and Extended-A)                                                                                                                                                                            | The primary user community spans several Indigenous groups across Canada,<sup>6</sup> and the symbols spread across a base block and extensions, so confirm [font coverage](../../programming-terms/fonts/font-coverage.md) for the specific language, not just the common Cree set |
| Vowel by orientation                                                                          | A consonant's symbol rotates or reflects to show the following vowel (down for /e/, up for /i/, right for /o/, left for /a/); each resulting syllable is a separate symbol                                                                                                                                        | Orientation carries meaning, so never rotate, flip, or mirror these glyphs for effect: a mirrored ᐱ (pi) is not a styled p, it is ᐯ (pe), a different syllable                                                                                                                      |

### In practice

* **Cover the specific language, not "syllabics" in general:** confirm the font carries the symbols that language uses across the base and Extended blocks, not just the common Cree set. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Never rotate or mirror the glyphs for style:** orientation encodes the vowel, so a flipped or turned symbol becomes a different syllable. Test with a real word and confirm each symbol points the right way.
* **Check the orthography, and which writing system a community uses:** several of these languages are also written in the [Latin script](latin-script.md), and each has its own conventions, so do not assume one system or one language's symbols. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes, and defer to the community.
* **If a rule above is not documented, you may be the source:** for an [endangered](../linguistics/endangered-language.md) or under-resourced language the conventions may not be in any library yet. Capture them with fluent speakers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Cree syllabics: the name for the script when it is used to write Cree, as in [Omniglot's page on Cree](https://www.omniglot.com/writing/cree.htm). The script is used for other languages too
* UCAS: short for Unified Canadian Aboriginal Syllabics, the name in Unicode. Typotheque uses it in its [guidelines for syllabics](https://www.typotheque.com/research/syllabics-typographic-guidelines)

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [Abugida](abugida.md): a type of script where added marks change a consonant's vowel. Canadian Aboriginal Syllabics works much like one, but shows the vowel by turning the symbol, so check that each symbol points the right way
* [Featural script](featural-alphabet.md): a type of script whose shapes show something about the sounds. Canadian Aboriginal Syllabics is often called one, because turning a symbol changes its vowel in a regular way
* [Hangul script](hangul.md): the script for Korean, and the most cited featural script. Canadian Aboriginal Syllabics is often called featural too, but its symbols are not grouped into blocks like Korean letters
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In Canadian Aboriginal Syllabics fonts ligatures are optional, so the text is not wrong when added letter spacing switches them off
* [Mark](mark.md): a symbol that goes with another symbol. In Canadian Aboriginal Syllabics the vowel is not a mark but part of the symbol, so no vowel mark can land in the wrong place
* [Script](script.md): a set of symbols, marks and rules for writing. Several Indigenous languages of Canada share this one, so supporting the script is not the same as supporting them all
* [Script rules](script-rules.md): say how the symbols of a script behave. In Canadian Aboriginal Syllabics the way a symbol points is its vowel, so an effect that turns or mirrors text changes the word
* [Syllabary](syllabary.md): the type of script Canadian Aboriginal Syllabics is. A symbol usually stands for a whole syllable, so check a font for the whole set, not for a short list of letters
* [Symbol](symbol.md): one visual element of a script. Canadian Aboriginal Syllabics has separate symbols for a consonant with no vowel after it, so test real words, not only syllables

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (9)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. Canadian Aboriginal Syllabics has no single one, so ask each community which name to show
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. If a language you support is not there, your product has to supply its formats
* [Endangered language](../linguistics/endangered-language.md): a language at risk of falling out of use. Poor support on devices is a different problem, so a missing font for Canadian Aboriginal Syllabics does not show that a language is at risk
* [Language](../linguistics/language.md): Cree, Ojibwe and Inuktitut are three that use Canadian Aboriginal Syllabics. Name the language in your plan, because each one can need different symbols
* [Latin script](latin-script.md): several languages that use Canadian Aboriginal Syllabics are written in Latin too. Ask which script a community uses, because the name of the language does not tell you
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. The place alone is a poor guide here, because several languages of Canada share Canadian Aboriginal Syllabics, so let readers choose
* [Macrolanguage](../linguistics/macrolanguage.md): a group of close languages that also counts as one. Its languages can differ in script: Inuktitut can use Canadian Aboriginal Syllabics, and Inuinnaqtun uses Latin
* [Orthography](orthography.md): the rules one language has for using a script. Do not copy them from Cree to another language that shares Canadian Aboriginal Syllabics
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can show every symbol of Canadian Aboriginal Syllabics, and the numbers or punctuation can still be wrong for a language

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Canadian Aboriginal Syllabics, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols, often one file for each weight. If the bold file for Canadian Aboriginal Syllabics is not loaded, a browser makes a rough copy by thickening the regular shapes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for every language you support that uses Canadian Aboriginal Syllabics, because a font can have the common Cree set and miss the rest
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. If one is missing, change the font. Do not flip another: ᐱ (pi) turned over is ᐯ (pe), a different syllable
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Canadian Aboriginal covers this one, but ask people who read the script if they like to read it in that style
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A file in this format holds only the shapes somebody drew, so the name does not promise that Canadian Aboriginal Syllabics is included
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Canadian Aboriginal Syllabics has none that are required, but check any that your languages rely on, because a web page shows no error when one is missing
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Your brand's Latin typeface may not include Canadian Aboriginal Syllabics, so choose a second typeface that does, and ask someone who reads the script to judge it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A syllable such as ᐱ (pi) is one character, so a character counter does not count its two sounds separately
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. Do not expect one for the vowel in Canadian Aboriginal Syllabics, because each syllable is stored whole
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Canadian Aboriginal Syllabics is not one of them, so a tool without it can still show the text
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In Canadian Aboriginal Syllabics the vowel is inside the symbol, so there is nothing to move
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Different tools can use different ones, so look at Canadian Aboriginal Syllabics text in every tool your team uses, not only the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. It has little to do for Canadian Aboriginal Syllabics, so if the text looks wrong, check the font first
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It keeps Canadian Aboriginal Syllabics in one main group and two extra ones, so a font can have the first and miss the others

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Kerning](../../design-terms/typography/kerning.md): adjusts the space between pairs of shapes. Good kerning in your brand font says nothing about the font that shows Canadian Aboriginal Syllabics, so look at that one too

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): an Arabic name keeps its own right-to-left direction inside a line of Canadian Aboriginal Syllabics, and its letters still have to join
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Canadian Aboriginal Syllabics text around them
* [Hebrew script](hebrew-script.md): Hebrew words keep their right-to-left direction inside a line of Canadian Aboriginal Syllabics, but a number among those words still runs left to right
* [Left-to-right](left-to-right.md): the direction Canadian Aboriginal Syllabics runs in, and the default on the web. That makes it easy to fix a layout to the left edge, which breaks in a right-to-left language
* [Right-to-left](right-to-left.md): the opposite direction to Canadian Aboriginal Syllabics. A language that runs this way needs the whole layout mirrored, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Canadian Aboriginal Syllabics runs the same way as Latin, so a layout made for Latin text needs fewer changes for Canadian Aboriginal Syllabics than for Arabic

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share decisions. Write down there what you learn about Canadian Aboriginal Syllabics, because the rules may not be in any library yet
* [Design token](../../design-terms/design-token.md): a design decision with a name and a value. Name it for its role, such as body text, so that it can hold one typeface for Latin and another for Canadian Aboriginal Syllabics
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Canadian Aboriginal Syllabics can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 36 pages that link to Canadian Aboriginal Syllabics script</summary>

**Writing systems & script terms (13):** [Abugida](abugida.md) · [Bidirectional text](bidirectional-text.md) · [Featural script](featural-alphabet.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Writing system](writing-system.md)

**Language & linguistic terms (2):** [Language](../linguistics/language.md) · [Macrolanguage](../linguistics/macrolanguage.md)

**Typography (1):** [Kerning](../../design-terms/typography/kerning.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (9):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (2):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Character](../../programming-terms/text-in-software/character.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Design tools: [Noto Sans Canadian Aboriginal (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Canadian+Aboriginal)
* Foundations: [Unicode Unified Canadian Aboriginal Syllabics code chart (U+1400)](https://www.unicode.org/charts/PDF/U1400.pdf)

## Cited sources

1. The characters in the Unified Canadian Aboriginal Syllabics block are a unification of various local syllabaries of Canada into a single repertoire based on character appearance - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
2. Typically the shape points down when the consonant is combined with the vowel /e/, up when combined with the vowel /i/, right when combined with the vowel /o/, and left when combined with the vowel /a/ - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
3. The syllabics were invented in the late 1830s by James Evans for Algonquian languages - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. Vowel length and labialization modify the character series through the addition of various marks (for example, U+143E ᐾ CANADIAN SYLLABICS PWII). Such modified characters are considered unique syllables. They are not decomposed into base characters and one or more diacritics - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
6. The primary user community for this script consists of several aboriginal groups throughout Canada, including Algonquian, Inuktitut, and Athapascan language families - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
