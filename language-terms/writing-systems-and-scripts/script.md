---
term: Script
slug: script
aliases: []
level: foundational
depth: deep
summary: >-
  A script is the set of visual symbols, marks, and rules used to write one or
  more languages.
related:
  - alphabet
  - abugida
  - abjad
  - syllabary
  - logographic
  - featural-alphabet
  - brahmic-scripts
  - font-coverage
  - writing-system
  - script-typeface
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Glossary: Script'
    url: https://www.unicode.org/glossary/#script
    type: authority
  - title: 'Material Design 3: Bidirectionality (RTL)'
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
contrasts_with:
  - script-typeface
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Script

{% hint style="info" %}
This is the writing-systems sense of "script." For the type-design classification, see [Script (typeface)](../../design-terms/typography/script-typeface.md); the computing sense (a program) is out of scope in this glossary. A script applied to one [language](../linguistics/language.md) with its spelling and punctuation rules is a [writing system](writing-system.md).
{% endhint %}

## Definition

A script is the set of visual [symbols](symbol.md), [marks](mark.md), and [rules](script-rules.md) used to write one or more languages.

When a community sets rules on how a script can be used to write their specific language it becomes an [orthography](orthography.md).

The combination of script and orthography is also known as the [writing system](writing-system.md) of a language.

Scripts are classified by what each symbol represents: [alphabets](alphabet.md), [abjads](abjad.md), [abugidas](abugida.md) (also called [alphasyllabaries](alphasyllabary.md)), [syllabaries](syllabary.md), [logographic](logographic.md) (more precisely, [logosyllabary](logosyllabary.md)), [ideographic](ideographic.md), [featural](featural-alphabet.md), and [pictographic](pictographic.md) systems. They are often grouped into families like [Brahmic scripts](brahmic-scripts.md) and [CJK](cjk.md) to help us understand the common properties across related scripts.

The same greeting in four scripts:

| Script               | Looks like | Direction                 | What makes it different         |
| -------------------- | :--------: | ------------------------- | ------------------------------- |
| Latin (alphabet)     |    Hello   | Left to right             | Mostly one shape per letter     |
| [Arabic](arabic-script.md) (abjad)       |    مرحبا   | Right to left             | Letters join into cursive forms |
| Devanagari (abugida) |   नमस्ते   | Left to right             | Marks reorder and stack         |
| Han (logographic)    |     你好     | Left to right or vertical | Thousands of characters         |

### Why it matters in design systems

The goal is to zoom out and realize the script is a part of the larger writing system you need to consider when working with text within a [design system](../../design-terms/design-system.md). This is especially important when you need to support multiple languages.

Script, language, and writing system are not the same thing. Requirements for a design system to support multiple languages are often thought of as language = script, for example, "We have already purchased this [font](../../programming-terms/fonts/font.md) for the website for English which is a [Latin script](latin-script.md), so adding French language support should be fast and easy because they use the same alphabet!"

While it's true that the script will drive the font design decisions for what typefaces you can use in a project, implementing a language in a design system by only thinking about its script is a recipe for poor user experience.

If the script defines the [typeface](../../programming-terms/fonts/typeface.md) choices, the script rules will help you decide the [text direction](text-direction.md) it runs in, and the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) and input it requires which influence layout behaviour of [components](../../design-terms/component.md) and patterns within your system.

Many of the other [typography](../../terms/typography.md) and font styling decisions are influenced by the language-specific application of the script within the writing system, so looking at the orthography is just as important.

You may discover that a language has more than one writing system, and instead of assuming by location, your site may need to provide a setting to enable a user to choose between different scripts!

#### Examples

English, French, Vietnamese, and Turkish are all written with the same script (Latin)<sup>1</sup><sup>2</sup> but are different languages. While you could use a typeface that has [font coverage](../../programming-terms/fonts/font-coverage.md) for all four, looking at each language's writing system would tell you that the quotation marks used for English are different from French.<sup>3</sup>\
\
Serbian can be written in both Cyrillic and Latin scripts.<sup>4</sup> They both share a script rule of left to right text direction, meaning the layout of the design system does not have to change when a user changes between the two script options.

Punjabi is one language written in two scripts: Gurmukhi in India, which runs left to right, and Shahmukhi, an Arabic-based script used in Pakistan, which runs right to left.<sup>5</sup><sup>6</sup> This would require a layout change based on which script was selected. While you could infer which script to load based on the location of the person using a website, providing a setting to choose between the two would be an ideal user experience.

### Common mistake

A product team decides to support a new language for their website, adds the content translations, picks a font with coverage for that language, and ships. But this approach is problematic, even if the new language uses the same script.

Languages that share a script can still have different orthography rules. French and English both use the Latin script, but French uses different quotation mark [characters](../../programming-terms/text-in-software/character.md). These are not translation problems. They are orthography requirements, and a design system that does not account for them will produce incorrect text within their interface even when the font and the translation are both correct.

When the new language uses a different script, the scope of work is larger. The script drives decisions that sit below the translation layer and can even impact more than typography, things like component layout, icon orientation, input behaviour, focus order, etc. These are architectural decisions. Discovering them after components are built and strings are translated is significantly more expensive than planning for them at the start.

### In practice

* **Do not assume Latin defaults:** spacing, capitalization, line breaking, and input all vary by script. What looks correct in English is not evidence the script is rendering correctly.
* **Check the script before committing to a font or layout:** which script a language uses is not always obvious, and some languages use more than one. Verify the script before selecting typefaces or making layout decisions. See [script rules](script-rules.md) for the properties each script defines.
* **Treat script selection as an architectural decision, not a typography one:** text direction, shaping requirements, and UI mirroring all follow from the script. These decisions affect components and layout, not just fonts. They are significantly cheaper to plan for at the start than to retrofit later.

***

### Related terms and mentions

[Abjad](abjad.md) · [Abugida](abugida.md) · [Alphabet](alphabet.md) · [Alphasyllabary](alphasyllabary.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Ascender](../../design-terms/typography/ascender.md) · [Autonym](../linguistics/autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](cjk.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Code unit](../../programming-terms/text-in-software/code-unit.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](../../design-terms/component.md) · [Conjunct](conjunct.md) · [Cyrillic script](cyrillic.md) · [Descender](../../design-terms/typography/descender.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](devanagari.md) · [Diacritic](diacritic.md) · [Emphasis](../../design-terms/design-tokens/emphasis.md) · [Endangered language](../linguistics/endangered-language.md) · [Ethiopic script](ethiopic-script.md) · [Ethnologue](../linguistics/ethnologue.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Featural script](featural-alphabet.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glottolog](../linguistics/glottolog.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Greek script](greek-script.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Harakat](harakat.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Ideographic](ideographic.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [ISO 639-3](../linguistics/iso-639-3.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Kerning](../../design-terms/typography/kerning.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Latin script](latin-script.md) · [Leading](../../design-terms/typography/leading.md) · [Left-to-right](left-to-right.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Line height](../../design-terms/typography/line-height.md) · [Logographic](logographic.md) · [Logosyllabary](logosyllabary.md) · [Macrolanguage](../linguistics/macrolanguage.md) · [Mark](mark.md) · [Matra](matra.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](mongolian-script.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Phoneme](../linguistics/phoneme.md) · [Pictographic](pictographic.md) · [Plane / Basic Multilingual Plane](../../programming-terms/text-in-software/plane-bmp.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Punctuation mark](punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reference sources](../../terms/reference-sources.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Reph](reph.md) · [Right-to-left](right-to-left.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](script-rules.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [SILICON](../linguistics/silicon.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Stacking script](stacking-script.md) · [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Tategaki](tategaki.md) · [Text direction](text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Tone mark](tone-mark.md) · [Tracking](../../design-terms/typography/tracking.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md) · [UTF-16](../../programming-terms/text-in-software/utf-16.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md) · [Variable font](../../programming-terms/fonts/variable-font.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Virama](virama.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./) · [x-height](../../design-terms/typography/x-height.md)

### Further reading

* Foundations: [Unicode Glossary: Script](https://www.unicode.org/glossary/#script)
* Resource library: [Material Design 3: Bidirectionality (RTL)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

### Sources

1. "The Latin script is used to write or transliterate texts in a wide variety of languages." ... "the Latin Extended-A block supports Afrikaans, Basque, Breton, Croatian, Czech, Esperanto, Estonian, French, Frisian, Greenlandic, Hungarian, Latin, Latvian, Lithuanian, Maltese, Polish, Provençal, Rhaeto-Romanic, Romanian, Romany, Sámi, Slovak, Slovenian, Sorbian, Turkish, Welsh, and many others." ... "comprises vowel letters of the modern Vietnamese alphabet (quốc ngữ)" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. "Subtag: en Description: English Added: 2005-10-16 Suppress-Script: Latn" - Language Subtag Registry (IANA) [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
3. "Dutch, English, Italian, Portuguese, Spanish, and Turkish use a left quotation mark and a right quotation mark for opening and closing quotations, respectively." ... "French, Greek, Russian, and Slovenian, among others, use the guillemets" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
4. "For example, Serbian is written in both Cyrillic and Latin script" - Unicode CLDR: Script Names [https://cldr.unicode.org/translation/displaynames/script-names](https://cldr.unicode.org/translation/displaynames/script-names)
5. "The Gurmukhi script ( ਗੁਰਮੁਖੀ ) is used in the Punjab in India, where it is the official script of the Punjabi language." ... "Muslim speakers of Punjabi in Pakistan use a Persian version of the Arabic script (called shahmukhi)." ... "Gurmukhi script runs left to right in horizontal lines." - Gurmukhi/Punjabi Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/guru/pa.html](https://r12a.github.io/scripts/guru/pa.html)
6. "The Arabic script is written from right to left." - The Unicode Standard, Version 18.0, Chapter 9: Middle East-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
