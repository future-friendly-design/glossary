---
term: Devanagari script
slug: devanagari
aliases:
  - Nagari
keywords:
  - Nagari
level: intermediate
depth: core
summary: >-
  Devanagari is a script used to write Hindi, Marathi, Sanskrit, Nepali, and
  many other South Asian languages.
related:
  - abugida
  - brahmic-scripts
  - bengali-assamese
  - matra
  - shirorekha
  - conjunct
child_of: abugida
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: code
  - title: Noto Sans Devanagari (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Devanagari
    type: design-tool
  - title: Unicode Devanagari code chart (U+0900)
    url: https://www.unicode.org/charts/PDF/U0900.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Devanagari script

## Definition

Devanagari is a [script](script.md) used to write Hindi, Marathi, Sanskrit, Nepali, and many other South Asian languages.<sup>1</sup> It is a [Brahmic](brahmic-scripts.md) [abugida](abugida.md): each consonant carries an inherent vowel that added marks can override.<sup>2</sup>

For example, हिन्दी ("Hindi") stacks two consonants into a conjunct (न्द) and reorders a left-side i-matra (ि) so it displays before its consonant, the way the script combines and reorders its marks throughout.

{% hint style="info" %}
This glossary doesn't cover every Devanagari property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Devanagari profile

These properties of Devanagari apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Devanagari                                                                                                                            |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | देवनागरी                                                                                                                              |
| Languages                            | Hindi, Marathi, Sanskrit, Nepali, and many others                                                                                     |
| Letter case                          | None (no uppercase and lowercase)                                                                                                     |
| [Marks](mark.md)                     | Dependent vowels ([matra](matra.md)), the [virama](virama.md), the [nukta](nukta.md), and nasalization marks (anusvara, chandrabindu) |
| Numerals                             | Devanagari [digits](digit.md) ० to ९ (alongside common ASCII digits)                                                                              |
| Script type                          | [Abugida](abugida.md)                                                                                                                 |
| [Symbols](symbol.md)                 | Consonants carrying an inherent vowel, plus independent vowels                                                                        |

### Devanagari rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Devanagari, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Devanagari                                                                                                                                                                                                                                                                      | Design systems                                                                                                                                                                                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                   | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup>                                                                                                                                             |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                           | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support. Get it wrong and the text renders incorrectly, not just unstyled |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Devanagari](https://fonts.google.com/noto/specimen/Noto+Sans+Devanagari) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                             |
| [Hanging baseline](hanging-baseline.md)                                                       | Symbols hang from the shirorekha, so that line matters as well as the bottom [baseline](../../design-terms/typography/baseline.md)<sup>4</sup>                                                                                                                                                                                                           | Do not align Devanagari by its bottom baseline alone; check the top line too                                                                                                                                                                                                                                                                                     |
| [Line height](../../design-terms/typography/line-height.md) | Devanagari ascenders and vowel marks reach slightly beyond Latin [ascenders](../../design-terms/typography/ascender.md) and [descenders](../../design-terms/typography/descender.md), especially when tone marks are added<sup>5</sup> | Test the line height with real text in each language that uses the script, because a value that just fits English may be too tight. If you use [vertical trim](../../design-terms/typography/vertical-trim.md), check that no marks end up outside the text box |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for conjunct and half-form composition, nukta composition, and positioning of the dependent-vowel and other marks above and below the base, beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution          | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs<sup>6</sup>. See the Text shaping row below                                                                                                                                                                                        |
| [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md)                   | A left-side i-matra (dependent vowel) is typed after its consonant but displays before it, so the renderer reorders it<sup>7</sup>                                                                                                                                                              | A tool that does not shape the text places the vowel in the wrong position, so test a word with a left-side [matra](matra.md)                                                                                                                                                                                                                                      |
| [Shirorekha](shirorekha.md)                                                                   | A headline stroke runs along the top of the symbols, joining them across a word<sup>8</sup>                                                                                                                                                                                                     | The headline has to join cleanly across a word, so you cannot add [letter spacing](../../design-terms/typography/letter-spacing.md) that breaks it                                                                                                                                                                                                                 |
| [Stacking](stacking-script.md)                                                                | Consonant clusters combine into [conjunct](conjunct.md) forms<sup>9</sup>                                                                                                                                                                                                                       | Confirm the font forms conjunct glyphs; if a full conjunct is unavailable the documented fallback is half-form glyphs, then a visible virama<sup>10</sup>                                                                                                                                                                                       |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>11</sup>                                                                                                                                                                                                                                                  | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                   |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and reorders the i-matra, forms the conjuncts, and positions the marks for correct display           | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                               |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Devanagari, [U+0900 to U+097F](https://www.unicode.org/charts/PDF/U0900.pdf) (plus Devanagari Extended)                                                                                                                                                                                         | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, including the conjunct and matra forms                                                                                                                                                                                                           |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Devanagari glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, not just the base symbols. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a glyph grid:** type a word with a conjunct and a left-side matra and confirm they form and reorder; tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Check the orthography, not just the script, before reusing symbols across languages:** two languages can share Devanagari and still differ in which symbols they use and how. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Parent:** [Abugida](abugida.md)

**Also called:**

* Nagari: a shorter name. The [ISO list of script codes](https://www.unicode.org/iso15924/iso15924-codes.html) has "Devanagari (Nagari)". Nagari is also the name of an [older script](https://r12a.github.io/scripts/deva/hi.html) that is closely related to Devanagari

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (13)</summary>

* [Abugida](abugida.md): the type of script Devanagari is. Each consonant comes with a built-in vowel, and a vowel mark can change it
* [Bengali-Assamese script](bengali-assamese.md): a related script, with a line along the top and conjuncts of its own. Test it separately from Devanagari
* [Brahmic scripts](brahmic-scripts.md): the family Devanagari belongs to. The scripts in it are related, but each one needs its own design decisions
* [Conjunct](conjunct.md): two or more consonants merged into one shape, with no vowel between them. In हिन्दी, two consonants merge into न्द
* [Mark](mark.md): a symbol that is added to another symbol. Devanagari has vowel marks, the virama, the nukta and marks for nasal sounds
* [Matra](matra.md): a mark that changes the vowel of a consonant. In Devanagari, the matra ि appears to the left of its consonant
* [Nukta](nukta.md): a dot added below a consonant to write another sound. In Devanagari, क (ka) with a nukta is क़ (qa)
* [Script](script.md): a set of symbols, marks and rules for writing. Devanagari is one, and many languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Devanagari consonants merge and which way Devanagari runs
* [Shirorekha](shirorekha.md): the line along the top of most Devanagari symbols, which joins them across a word. It is part of the symbols, not a separate mark
* [Stacking script](stacking-script.md): a script that arranges a group of consonants from top to bottom. Some Devanagari conjuncts can be drawn as a stack
* [Symbol](symbol.md): one visual element of a script. In Devanagari, the consonants, the independent vowels and the marks are its symbols
* [Virama](virama.md): a mark that removes the built-in vowel of a consonant. Between two Devanagari consonants, it asks software to join them into a conjunct

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (8)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. In Hindi, the script is called देवनागरी
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up each language you support that uses Devanagari
* [Digit](digit.md): a symbol for a whole number from zero to nine. Software writes numbers in Hindi with 0 to 9 and in Marathi with ० to ९, unless a developer names the set, so ask readers of each
* [Language](../linguistics/language.md): Devanagari is used to write many, such as Hindi, Marathi, Sanskrit and Nepali
* [Language family](../linguistics/language-family.md): languages that share an origin. English and Hindi are in one family, but Hindi needs a font for Devanagari, so do not choose fonts by language family
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. With it, software can look up what is usual for Hindi or for Nepali, which share Devanagari
* [Orthography](orthography.md): the rules one language has for using a script, so two languages that share Devanagari can have different rules
* [Writing system](writing-system.md): a script together with the orthography of one language. Devanagari can be part of more than one

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Devanagari, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Devanagari, it also needs instructions for forming conjuncts and placing marks
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for every language you support that uses Devanagari, not only for Hindi
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A font can have every single Devanagari consonant and still not have the merged shapes for conjuncts
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Devanagari has the characters of Devanagari, and the instructions they need
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The format does not tell you if a font has the shapes and instructions that Devanagari needs
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Some are a choice of style, but Devanagari is written wrongly without the ones that merge consonants
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has nothing to offer Devanagari text

</details>

<details>

<summary>To make words stand out: do bold and italic work in this script? (2)</summary>

* [Faux bold](../../programming-terms/fonts/faux-bold.md): an imitation of bold that software makes when there is no bold font. Sources differ on how traditional bold is in Hindi, so ask a reader
* [Faux italic](../../programming-terms/fonts/faux-italic.md): an imitation of italic that software makes by slanting the shapes. Italic is not a tradition in Devanagari. One guide puts Hindi titles in quotation marks

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (8)</summary>

* [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md): changing text to capitals or small letters. Devanagari has neither, so an uppercase setting does nothing to it. If an English label stands out only because of its capitals, choose weight, size or colour to do that job in Hindi and other languages written in Devanagari
* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The Devanagari syllable कि is two characters, a consonant and a vowel mark
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Devanagari is one of them, although it runs left to right like English
* [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md): a unit of writing that a reader sees as one, such as क्ष, which is stored as several characters. Count these units in a field with a length limit
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In कि, the vowel mark is stored after the consonant and appears before it
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It moves the left-side vowel mark, and uses the font's instructions to form Devanagari conjuncts
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Devanagari looks wrong even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. The main numbers for Devanagari run from `U+0900` to `U+097F`, written the way Unicode writes them

</details>

<details>

<summary>To space the text well: will one value work for every language? (7)</summary>

* [Ascender](../../design-terms/typography/ascender.md): the part of a letter that reaches up, such as the top of "b". Devanagari vowel marks can reach slightly higher than Latin ascenders
* [Baseline](../../design-terms/typography/baseline.md): the invisible line that symbols are lined up on. For Devanagari, check the top line as well as the bottom baseline
* [Descender](../../design-terms/typography/descender.md): the part of a letter that drops below the line the letters sit on, such as the tail of "g". Devanagari marks can reach slightly lower than Latin descenders
* [Hanging baseline](hanging-baseline.md): an invisible line at the top that symbols hang from. When Devanagari and Latin share a line, their tops do not line up by default
* [Letter spacing](../../design-terms/typography/letter-spacing.md): adds or removes space between characters. In Devanagari, adding space can break the line that joins the top of a word
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. A value that just fits English may be too tight for Devanagari vowel marks
* [Vertical trim](../../design-terms/typography/vertical-trim.md): removes the extra space above and below text, down to the top of the capitals. Devanagari has none, so leave its text untrimmed

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction, even inside a line of Devanagari text that runs left to right
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate text that a user types (set it apart in the code), so that it cannot change the order of the Devanagari text around it
* [Hebrew script](hebrew-script.md): runs right to left. Test Devanagari text with a Hebrew name and punctuation in it, because the punctuation can land in the wrong place
* [Left-to-right](left-to-right.md): the direction Devanagari runs in, so Devanagari text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Devanagari. If you add a language written this way, most of the layout has to be mirrored, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. It is left to right for every language written in Devanagari

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions, such as which typeface to use for Devanagari
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. Devanagari may need its own line height, because the one for English may be too tight
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Devanagari can bring its own typeface and line height, and set the letter spacing to zero, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 58 pages that link to Devanagari script</summary>

**Writing systems & script terms (18):** [Abugida](abugida.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Conjunct](conjunct.md) · [Digit](digit.md) · [Hanging baseline](hanging-baseline.md) · [Mark](mark.md) · [Matra](matra.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [Reph](reph.md) · [Script rules](script-rules.md) · [Shirorekha](shirorekha.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Virama](virama.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (4):** [Autonym](../linguistics/autonym.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [SILICON](../linguistics/silicon.md)

**Typography (11):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

**Font terms (11):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md)

**Internationalization & localization terms (2):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (8):** [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
* Design tools: [Noto Sans Devanagari (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Devanagari)
* Foundations: [Unicode Devanagari code chart (U+0900)](https://www.unicode.org/charts/PDF/U0900.pdf)

## Cited sources

1. The Devanagari script is used for writing classical Sanskrit and its modern historical derivative, Hindi. Extensions to the Sanskrit repertoire are used to write other related languages of India (such as Marathi) and of Nepal (Nepali). In addition, the Devanagari script is used to write the following languages: Awadhi, Bagheli - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
2. The writing systems that employ Devanagari and other Indic scripts constitute abugidas ... Consonant letters by themselves constitute a CV unit, where the V is an inherent vowel ... Explicit appearance of a dependent vowel in a syllable overrides the inherent vowel of a single consonant letter - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Devanagari has a so-called 'hanging' baseline ... the bottom edge of basic letters sits on the alphabetic baseline used by the Latin letters - Devanagari (r12a script notes) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
5. "ascenders and vowel signs, especially when accompanied by tone marks, push slightly beyond the Latin ascenders and descenders" - Hindi orthography notes, r12a [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
6. Apply feature 'nukt' to substitute nukta forms of consonants ... Apply feature 'half' to substitute half forms of pre-base consonants ... Apply feature 'cjct' to substitute conjunct forms ... Apply feature 'abvm' to position above-base marks (above-base consonant forms, matras, vowel modifiers or stress/tone marks) on base glyphs or post-base matra ... Apply feature 'blwm' to position below-base marks - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
7. Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. Glyphs 'hang' from a top bar (shiroreka) that runs across a word, and which can sometimes be treated as a baseline - Devanagari (r12a script notes) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
9. Under normal circumstances, a consonant cluster is depicted with a conjunct glyph if such a glyph is available in the current font - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
10. If the coded character sequence would normally render with a full conjunct, but such a conjunct is not available, the fallback rendering is to use half-forms. If those are not available, the fallback rendering should use an explicit (visible) virama - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
11. Devanagari text runs left to right in horizontal lines - Devanagari (r12a script notes) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
