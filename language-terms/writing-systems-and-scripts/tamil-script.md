---
term: Tamil script
slug: tamil-script
aliases:
  - tamil
keywords:
  - tamil
level: intermediate
depth: core
summary: >-
  The Tamil script is used to write the Tamil language and minority languages
  such as Badaga, in India, Sri Lanka, Singapore, and Malaysia.
related:
  - abugida
  - brahmic-scripts
  - devanagari
  - matra
  - reordering
  - conjunct
status: voice-passed
version_added: 0.1
updated: 2026-07-04T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Tamil Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/tamil
    type: code
  - title: Noto Sans Tamil (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Tamil
    type: design-tool
  - title: Unicode Tamil code chart (U+0B80)
    url: https://www.unicode.org/charts/PDF/U0B80.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Tamil script

## Definition

The Tamil [script](script.md) is used to write the Tamil language and minority languages such as Badaga, in India, Sri Lanka, Singapore, and Malaysia.<sup>1</sup> It is an [abugida](abugida.md) in the [Brahmic](brahmic-scripts.md) family: each consonant carries an inherent vowel, which a visible dot called the pulli (the [virama](virama.md)) cancels where a consonant has no vowel.<sup>2</sup>

For example, தமிழ் ("Tamil") ends in ழ் carrying that pulli dot, showing the final consonant has no vowel, the way the script marks a bare consonant throughout.

{% hint style="info" %}
This glossary doesn't cover every Tamil script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Tamil script profile

These properties of the Tamil script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Tamil script                                                                                                                                                   |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | தமிழ் அரிச்சுவடி                                                                                                                                               |
| Languages                            | Tamil, Badaga, and others                                                                                                                                      |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                              |
| [Marks](mark.md)                     | Dependent vowels ([matra](matra.md), some written to the left of the consonant) and the pulli, the visible [virama](virama.md) that cancels the inherent vowel |
| Numerals                             | Common ASCII digits; traditional Tamil digits ௦ to ௯ and number symbols exist but are largely archaic                                                          |
| Script type                          | [Abugida](abugida.md)                                                                                                                                          |
| [Symbols](symbol.md)                 | Consonants carrying an inherent vowel, plus independent vowels                                                                                                 |

### Tamil script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Tamil script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Tamil script                                                                                                                                                                                                                                                      | Design systems                                                                                                                                                                                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Baseline](../../design-terms/typography/baseline.md)                                         | Symbols sit on a bottom (alphabetic) baseline, not hanging from a headstroke ([shirorekha](shirorekha.md))<sup>3</sup>                                                                                                                                                                | Tamil sits on a bottom baseline, so a line that mixes it with Latin shares one baseline                                                                                                                                                                                                                                                                            |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                         | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>4</sup>                                                                                                                                             |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                 | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support. Get it wrong and the text renders incorrectly, not just unstyled |
| [Conjuncts](conjunct.md)                                                                      | Tamil forms only a few consonant conjuncts, usually writing consonant clusters with a visible pulli instead<sup>5</sup>                                                                                                                                                                          | Consonant clusters stay as separate symbols marked with the pulli rather than fusing, so do not expect heavy conjunct behaviour                                                                                                                                                                                                                                    |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Tamil](https://fonts.google.com/noto/specimen/Noto+Sans+Tamil) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                             |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for the script's few consonant conjuncts and positioning of the pulli and the dependent-vowel marks<sup>6</sup>, beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution                                     | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs. See the Text shaping row below                                                                                                                                                                                        |
| [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md)                   | A left-side vowel mark is typed after its consonant but displays before it, and a two-part vowel mark is split to sit on both sides, so the renderer reorders and splits them<sup>7</sup>                                                                                             | A tool that does not shape the text places the vowel wrongly or leaves it unsplit, so test a left-side vowel and a two-part vowel; loose [letter spacing](../../design-terms/typography/letter-spacing.md) can also pull a vowel mark or the pulli away from its consonant                                                                                         |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>8</sup>                                                                                                                                                                                                                                         | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                   |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and reorders and splits the vowel signs and positions the pulli for correct display        | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                               |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Tamil, [U+0B80 to U+0BFF](https://www.unicode.org/charts/PDF/U0B80.pdf) (plus Tamil Supplement)                                                                                                                                                                                       | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block                                                                                                                                                                                                                                                   |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Tamil glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, not just the base consonants. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a glyph grid:** type a syllable with a left-side vowel mark and one with a two-part vowel and confirm they reorder and split; type தமிழ் and confirm the pulli shows on the final letter. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Check the orthography, not just the script, before reusing symbols across languages:** the Tamil script serves more than one language, and they can differ in which symbols they use and how. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Autonym](../linguistics/autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](conjunct.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Devanagari script](devanagari.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Hanging baseline](hanging-baseline.md) · [Hebrew script](hebrew-script.md) · [Language](../linguistics/language.md) · [Left-to-right](left-to-right.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Matra](matra.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Virama](virama.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Developing OpenType Fonts for Tamil Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/tamil)
* Design tools: [Noto Sans Tamil (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Tamil)
* Foundations: [Unicode Tamil code chart (U+0B80)](https://www.unicode.org/charts/PDF/U0B80.pdf)

### Sources

1. The Tamil script is used to write the Tamil language of the southern Indian state of Tamil Nadu, as well as minority languages like Badaga. Tamil is also used in Sri Lanka, Singapore and parts of Malaysia - Developing OpenType Fonts for Tamil Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/tamil](https://learn.microsoft.com/en-us/typography/script-development/tamil)
2. An abugida treats the basic consonants as containing an inherent vowel, which can be canceled by the use of a visible mark, called a virama in Sanskrit ... is normally displayed with explicit viramas, which are called puḷḷi in Tamil - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. Tamil uses the so-called 'alphabetic' baseline, which is the same as for Latin and many other scripts - Tamil (r12a script notes) [https://r12a.github.io/scripts/taml/ta.html](https://r12a.github.io/scripts/taml/ta.html)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. The Tamil script also avoids the use of conjunct consonant forms, although a few conventional conjuncts are used ... The conjuncts kssa and shrii are traditionally displayed by conjunct ligatures - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
6. Apply feature 'akhn' to substitute required akhand ligatures ... Apply feature 'abvm' to position above-base marks - Developing OpenType Fonts for Tamil Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/tamil](https://learn.microsoft.com/en-us/typography/script-development/tamil)
7. These are combining marks that are always typed and stored after the base consonant(s), ie. the codepoints follow the order in which the items are pronounced. The rendering process places the glyph before the base consonant without changing the code points ... Three vowels are produced by a single combining character with visually separate parts, that appear on opposite sides of the consonant onset - Tamil (r12a script notes) [https://r12a.github.io/scripts/taml/ta.html](https://r12a.github.io/scripts/taml/ta.html)
8. Tamil text runs left to right in horizontal lines - Tamil (r12a script notes) [https://r12a.github.io/scripts/taml/ta.html](https://r12a.github.io/scripts/taml/ta.html)
