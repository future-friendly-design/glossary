---
term: Bengali-Assamese script
slug: bengali-assamese
aliases:
  - bengali
  - bangla
  - eastern nagari
keywords:
  - bengali
  - bangla
  - eastern nagari
level: intermediate
depth: core
summary: >-
  Bengali-Assamese is a script used to write Bengali (Bangla), Assamese, and
  other languages of eastern South Asia.
related:
  - abugida
  - brahmic-scripts
  - devanagari
  - conjunct
  - matra
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Bengali Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/bengali
    type: code
  - title: Noto Sans Bengali (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Bengali
    type: design-tool
  - title: Unicode Bengali code chart (U+0980)
    url: https://www.unicode.org/charts/PDF/U0980.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Bengali-Assamese script

## Definition

Bengali-Assamese is a [script](script.md) used to write Bengali (Bangla), Assamese, and other languages of eastern South Asia.<sup>1</sup> It is a [Brahmic](brahmic-scripts.md) [abugida](abugida.md) historically related to Devanagari: each consonant carries an inherent vowel that added marks can change.<sup>2</sup>

For example, বাংলা ("Bangla") is the name of the Bengali [language](../linguistics/language.md), written in this script.

{% hint style="info" %}
This glossary doesn't cover every Bengali-Assamese property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Bengali-Assamese profile

These properties of the Bengali-Assamese script apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Bengali-Assamese                                                                                                                                  |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | বাংলা লিপি                                                                                                                                        |
| Languages                            | Bengali (Bangla), Assamese, and others                                                                                                            |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                 |
| [Marks](mark.md)                     | Dependent vowels ([matra](matra.md), some written to the left), the hasant (the [virama](virama.md)) that forms conjuncts, and nasalization marks |
| Numerals                             | Bengali digits ০ to ৯ (alongside common ASCII digits)                                                                                             |
| Script type                          | [Abugida](abugida.md)                                                                                                                             |
| [Symbols](symbol.md)                 | Consonants carrying an inherent vowel, plus independent vowels                                                                                    |

### Bengali-Assamese rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Bengali-Assamese script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Bengali-Assamese script                                                                                                                                                                                                                                                     | Design systems                                                                                                                                                                                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                   | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup>                                                                                                                                             |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                           | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support. Get it wrong and the text renders incorrectly, not just unstyled |
| [Conjuncts](conjunct.md)                                                                      | Consonant clusters combine into conjunct forms using the hasant (the [virama](virama.md))<sup>4</sup>                                                                                                                                                                                           | Confirm the font forms conjunct [glyphs](../../programming-terms/fonts/glyph.md); if a full conjunct is unavailable the documented fallback is half-form glyphs, then a visible virama<sup>5</sup>                                                                                                                                                                                       |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Bengali](https://fonts.google.com/noto/specimen/Noto+Sans+Bengali) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping)       | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                             |
| [Hanging baseline](hanging-baseline.md)                                                       | Symbols join along a top line and hang from it<sup>6</sup>                                                                                                                                                                                                                                      | You cannot add spacing that breaks the top line joining the symbols                                                                                                                                                                                                                                                                                                |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for conjunct and half-form composition, below-base consonant forms, and positioning of the dependent-vowel and other marks above and below the base, beyond plain glyph substitution | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs<sup>7</sup>. See the Text shaping row below                                                                                                                                                                                        |
| [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md)                   | A left-side vowel mark (dependent vowel) is typed after its consonant but displays before it, so the renderer reorders it<sup>8</sup>                                                                                                                                                           | A tool that does not shape the text places the vowel in the wrong position, so test a word with a left-side vowel mark                                                                                                                                                                                                                                             |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>9</sup>                                                                                                                                                                                                                                                   | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                   |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and reorders the vowel signs, forms the conjuncts, and positions the marks for correct display       | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                               |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Bengali, [U+0980 to U+09FF](https://www.unicode.org/charts/PDF/U0980.pdf)                                                                                                                                                                                                                       | The block covers Bengali; Assamese uses letters Bengali does not, among them ৰ for "ra" and ৱ for "wa", so "supports Bengali" is not the same as "supports Assamese". Confirm [font coverage](../../programming-terms/fonts/font-coverage.md) of the Assamese letters too<sup>10</sup>                                                                             |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Bengali glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, plus the Assamese symbols such as ৰ and ৱ if you support Assamese, not just the base Bengali symbols. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a glyph grid:** type a word with a conjunct and a left-side vowel mark and confirm they form and reorder; if you support Assamese, test a word that uses ৰ and confirm the Assamese "ra" renders, since the Bengali র and Assamese ৰ are different [characters](../../programming-terms/text-in-software/character.md) that are easy to swap in data. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Check the orthography per language, not just the script:** Bengali and Assamese share the script and still differ in which symbols they use. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Autonym](../linguistics/autonym.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](conjunct.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Devanagari script](devanagari.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hanging baseline](hanging-baseline.md) · [Hebrew script](hebrew-script.md) · [Language](../linguistics/language.md) · [Left-to-right](left-to-right.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Matra](matra.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Virama](virama.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Developing OpenType Fonts for Bengali Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/bengali)
* Design tools: [Noto Sans Bengali (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Bengali)
* Foundations: [Unicode Bengali code chart (U+0980)](https://www.unicode.org/charts/PDF/U0980.pdf)

### Sources

1. The Bangla script is used for writing languages such as Bangla, Assamese, Bishnupriya Manipuri, Daphla, Garo, Hallam, Khasi, Mizo, Munda, Naga, Rian, and Santali - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
2. The Bangla script is a North Indian script historically related to Devanagari. ... [Of the scripts of South Asia:] They are all abugidas in which most symbols stand for a consonant plus an inherent vowel (usually the sound /a/). Word-initial vowels in many of these scripts have distinct symbols, and word-internal vowels are usually written by juxtaposing a vowel sign in the vicinity of the affected consonant - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Like other Brahmic scripts in the Unicode Standard, Bangla uses the hasant to form conjunct characters - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
5. If the coded character sequence would normally render with a full conjunct, but such a conjunct is not available, the fallback rendering is to use half-forms. If those are not available, the fallback rendering should use an explicit (visible) virama - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
6. It also has a 'hanging baseline', which may be used for text alignment in things such as initial letter highlighting. The hanging baseline is based on the top bar that joins the letters - Bengali (r12a script notes) [https://r12a.github.io/scripts/beng/bn.html](https://r12a.github.io/scripts/beng/bn.html)
7. Apply feature 'blwf' to substitute below-base forms (ba + ra phala). Apply feature 'half' to substitute half forms of pre-base consonants ... Apply feature 'cjct' to substitute conjunct forms ... Apply feature 'abvm' to position above-base marks (above-base consonant forms, matras, vowel modifiers or stress/tone marks) on base glyphs or post-base matra ... Apply feature 'blwm' to position below-base marks - Developing OpenType Fonts for Bengali Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/bengali](https://learn.microsoft.com/en-us/typography/script-development/bengali)
8. Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
9. The scripts of South Asia share so many common features that a side-by-side comparison of a few will often reveal structural similarities even in the modern letterforms. With minor historical exceptions, they are written from left to right - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
10. Assamese employs two letters not used for the Bangla language. The Assamese letter ra is represented in Unicode by U+09F0 ৰ BENGALI LETTER RA WITH MIDDLE DIAGONAL, and the Assamese letter wa is represented by U+09F1 ৱ BENGALI LETTER RA WITH LOWER DIAGONAL - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
