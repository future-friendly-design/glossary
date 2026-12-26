---
term: Language
slug: language
aliases: []
level: foundational
depth: deep
summary: >-
  A language is a system a community uses to communicate in speech or sign;
  writing is a separate layer added on top of it.
related:
  - language-family
  - dialect
  - macrolanguage
  - orthography
  - writing-system
  - script
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Language (Wikipedia)
    url: https://en.wikipedia.org/wiki/Language
    type: authority
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Language

## Definition

A language is a system a community uses to communicate in speech or sign; writing is a separate layer added on top of it.

### Why it matters in design systems

The most common category error in interface work is treating a language as if it were the same thing as its writing or its [script](../writing-systems-and-scripts/script.md). A language is spoken or signed, and writing is a technology layered on top of it: a language exists whether or not it is written, and the same language can be written in more than one script, each with its own [orthography](../writing-systems-and-scripts/orthography.md). This separation is what the whole writing-systems cluster depends on, and it drives concrete decisions: model language, script, and [writing system](../writing-systems-and-scripts/writing-system.md) as three separate axes rather than one dropdown, and pick [fonts](../../programming-terms/fonts/font.md) and [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) for the script, not the language. A language code is necessary but not sufficient to render text: knowing a string is Hindi tells you nothing about layout until you also know the script behind it. Language is also the root the other terms in this cluster hang from: a [language family](language-family.md) groups languages by shared ancestry, a [dialect](dialect.md) is a variety of one language, and a [macrolanguage](macrolanguage.md) is a cluster of closely related languages treated as one identity.

### Example

Serbian is one language written in two scripts: it is a rare case of synchronic digraphia, using both Cyrillic and Latin, so the language stays the same while the script changes.<sup>1</sup> Spoken Mandarin and spoken Cantonese run the other way: they are classified as separate individual languages, both grouped under the Chinese macrolanguage,<sup>2</sup> yet they have historically shared one written form.<sup>3</sup> Neither fact makes sense if "language" and "writing" are treated as the same thing.

### Common mistake

Treating a language as if it were a country or a [locale](../../programming-terms/internationalization-and-localization/locale.md). A single language crosses many borders (Spanish, Arabic, and Swahili each span several countries), a single country can hold dozens of languages, and many languages are primarily spoken with little or no standard written form. Wiring "languages supported" to a list of countries or locale codes breaks for exactly the multilingual users a product most wants to reach.

### In practice

* **Treat language, script, and writing system as three separate axes:** the language is what is spoken or signed, the script is how it is written down, and the writing system is a script applied to one language with its orthographic rules. Modeling them separately is what lets one product support a single language in two scripts, or one script across many languages.
* **Identify languages by stable codes, not names:** language names are ambiguous and contested, so use standardized identifiers such as [ISO 639-3](iso-639-3.md) and the catalogues that maintain them; which code applies to which variety is exactly the kind of judgment to verify with the language's own community.
* **List languages by their own name in pickers:** a language selector that shows each language by its [autonym](autonym.md), its own name, lets a speaker recognize their language at a glance instead of reading an outsider's label; pull the names from a maintained dataset rather than translating them by hand.

***

### Related terms and mentions

[Abjad](../writing-systems-and-scripts/abjad.md) · [Abugida](../writing-systems-and-scripts/abugida.md) · [Agglutinative language](agglutinative-language.md) · [Alphabet](../writing-systems-and-scripts/alphabet.md) · [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Autonym](autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](../writing-systems-and-scripts/cjk.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code unit](../../programming-terms/text-in-software/code-unit.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](../writing-systems-and-scripts/conjunct.md) · [Creole](creole.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Dialect](dialect.md) · [Endangered language](endangered-language.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Ethnologue](ethnologue.md) · [Exonym](exonym.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Featural script](../writing-systems-and-scripts/featural-alphabet.md) · [Figma variable](../../design-terms/figma-variable.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Glottolog](glottolog.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [ICU](../../programming-terms/internationalization-and-localization/icu.md) · [Ideographic](../writing-systems-and-scripts/ideographic.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [ISO 639-3](iso-639-3.md) · [Joining](../writing-systems-and-scripts/joining.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Kerning](../../design-terms/typography/kerning.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language family](language-family.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Leading](../../design-terms/typography/leading.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Lexifier](lexifier.md) · [Line height](../../design-terms/typography/line-height.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Logographic](../writing-systems-and-scripts/logographic.md) · [Macrolanguage](macrolanguage.md) · [Mark](../writing-systems-and-scripts/mark.md) · [Measure](../../design-terms/typography/measure.md) · [Mode](../../design-terms/design-systems/mode.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Nukta](../writing-systems-and-scripts/nukta.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Phoneme](phoneme.md) · [Pictographic](../writing-systems-and-scripts/pictographic.md) · [Pidgin](pidgin.md) · [Plane / Basic Multilingual Plane](../../programming-terms/text-in-software/plane-bmp.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Punctuation mark](../writing-systems-and-scripts/punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reference sources](../../terms/reference-sources.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Reph](../writing-systems-and-scripts/reph.md) · [Right-to-left](../writing-systems-and-scripts/right-to-left.md) · [Script](../writing-systems-and-scripts/script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](../writing-systems-and-scripts/script-rules.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](../writing-systems-and-scripts/shirorekha.md) · [Sign language](sign-language.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Stacking script](../writing-systems-and-scripts/stacking-script.md) · [Style](../../design-terms/design-systems/style.md) · [Syllabary](../writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../writing-systems-and-scripts/symbol.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Text direction](../writing-systems-and-scripts/text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Theme](../../design-terms/theme.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Tone mark](../writing-systems-and-scripts/tone-mark.md) · [Tracking](../../design-terms/typography/tracking.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-16](../../programming-terms/text-in-software/utf-16.md) · [Variable collection](../../design-terms/design-systems/variable-collection.md) · [Variable font](../../programming-terms/fonts/variable-font.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md) · [Writing system](../writing-systems-and-scripts/writing-system.md) · [Language & linguistics](./)

### Further reading

* Foundations: [Language (Wikipedia)](https://en.wikipedia.org/wiki/Language)

### Sources

1. "Serbian is a rare example of synchronic digraphia, using both Cyrillic and Latin scripts." [Serbian language (Wikipedia)](https://en.wikipedia.org/wiki/Serbian_language)
2. Chinese \[zho] is listed as a macrolanguage containing Mandarin Chinese \[cmn] and Yue Chinese (Cantonese) \[yue] as separate individual languages. [ISO 639-3: zho (SIL)](https://iso639-3.sil.org/code/zho)
3. "There is a common written form used for multiple closely-related languages. For instance, multiple Chinese languages share a common written form." [ISO 639-3: Scope of denotation (SIL)](https://iso639-3.sil.org/about/scope)
