---
term: Tibetan script
slug: tibetan-script
aliases:
  - tibetan
keywords:
  - tibetan
level: intermediate
depth: core
summary: >-
  The Tibetan script is used to write Tibetan, Dzongkha, and other languages of
  the Himalayas.
related:
  - abugida
  - brahmic-scripts
  - stacking-script
  - tsheg
  - complex-text-layout
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Tibetan Text Layout Requirements (W3C)
    url: https://www.w3.org/TR/tibt-lreq/
    type: code
  - title: Noto Serif Tibetan (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Serif+Tibetan
    type: design-tool
  - title: Unicode Tibetan code chart (U+0F00)
    url: https://www.unicode.org/charts/PDF/U0F00.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Tibetan script

## Definition

The Tibetan [script](script.md) is used to write Tibetan, Dzongkha, and other languages of the Himalayas.<sup>1</sup> It is a [Brahmic](brahmic-scripts.md) [abugida](abugida.md) of thirty consonants, each carrying an inherent vowel that vowel marks can change.<sup>2</sup>

For example, the Tibetan script's own name for itself, བོད་ཡིག ("Bod yig", "Tibetan writing"), places a dot called a tsheg between its two syllables, བོད and ཡིག, because Tibetan marks syllable boundaries with the tsheg rather than spacing between words.

{% hint style="info" %}
This glossary doesn't cover every Tibetan script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Tibetan script profile

These properties of the Tibetan script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Tibetan script                                                                                          |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | བོད་ཡིག                                                                                                 |
| Languages                            | Tibetan, Dzongkha, and others                                                                           |
| Letter case                          | None (no uppercase and lowercase)                                                                       |
| [Marks](mark.md)                     | Four vowel marks placed above and below the consonant, and subjoined consonant forms that build a stack |
| Numerals                             | Tibetan digits ༠ to ༩ (alongside common ASCII digits)                                                   |
| Script type                          | [Abugida](abugida.md)                                                                                   |
| [Symbols](symbol.md)                 | Thirty consonants carrying an inherent vowel, plus vowel marks                                          |

### Tibetan script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Tibetan script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Tibetan script                                                                                                                                                                                                                                                          | Design systems                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                               | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup>                                                                                                                                                                                                                                          |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                       | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support, and note that line breaking keys mainly on the tsheg rather than spaces (see Tsheg below). Get it wrong and the text renders or wraps incorrectly, not just unstyled |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Serif Tibetan](https://fonts.google.com/noto/specimen/Noto+Serif+Tibetan) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)   | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                                                                          |
| [Hanging baseline](hanging-baseline.md)                                                       | Tibetan uses a hanging baseline: the symbols align along a top line rather than sitting on a bottom [baseline](../../design-terms/typography/baseline.md)<sup>4</sup>                                                                                                                                                                    | Align Tibetan to its top line, not a bottom baseline; when Tibetan is mixed with text at other sizes, the letter-heads should align to the same height, so do not baseline-align it by eye                                                                                                                                                                                                                                                                      |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for building the vertical consonant stacks from subjoined (and superscript) forms and for positioning the vowel marks above and below the stack<sup>5</sup>, beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs. See the Text shaping row below                                                                                                                                                                                                                                                                                     |
| [Stacking](stacking-script.md)                                                                | Consonant clusters are built as vertical stacks: subjoined consonants pile below a root consonant, and a superscript consonant can sit above it<sup>6</sup>                                                                                                                                 | A stack can be several symbols tall, so [line height](../../design-terms/typography/line-height.md) has to clear the tallest stacks and you cannot break a line mid-stack                                                                                                                                                                                                                                                                                       |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>7</sup>                                                                                                                                                                                                                                               | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                                                                                                                |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and builds the consonant stacks and positions the vowel marks for correct display                | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                                                                                                                            |
| [Tsheg](tsheg.md)                                                                             | A dot (the tsheg) marks syllable boundaries; Tibetan spaces syllables rather than words, so line breaking keys mainly on the tsheg rather than on whitespace<sup>8</sup>                                                                                                                           | Break mainly on the tsheg and its syllable units, rather than on spaces or characters<sup>9</sup>, and use the same units for search and [truncation](../../programming-terms/internationalization-and-localization/truncation.md)                                                                                                                                                                                                                                            |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Tibetan, [U+0F00 to U+0FFF](https://www.unicode.org/charts/PDF/U0F00.pdf)                                                                                                                                                                                                                   | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, including the subjoined and superscript stack forms                                                                                                                                                                                                                                                                                           |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Tibetan glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that build the stacks and position the marks, not just the base consonants. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Give the line room and test real stacks:** because a stack can be several consonants tall, set line height from real stacked text, not from a single row of base symbols, and confirm the stacks build rather than sitting side by side. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Break on the tsheg, not on spaces or characters:** line breaking keys mainly on the tsheg and its syllable units, and search and truncation should too, so do not split Tibetan on spaces or mid-stack. Pull the conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Autonym](../linguistics/autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hanging baseline](hanging-baseline.md) · [Hebrew script](hebrew-script.md) · [Language](../linguistics/language.md) · [Left-to-right](left-to-right.md) · [Line height](../../design-terms/typography/line-height.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Stacking script](stacking-script.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Tsheg](tsheg.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Tibetan Text Layout Requirements (W3C)](https://www.w3.org/TR/tibt-lreq/)
* Design tools: [Noto Serif Tibetan (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Serif+Tibetan)
* Foundations: [Unicode Tibetan code chart (U+0F00)](https://www.unicode.org/charts/PDF/U0F00.pdf)

### Sources

1. The Tibetan script is used for writing Tibetan in several countries and regions throughout the Himalayas ... The Tibetan script is also used in Bhutan to write Dzongkha, the official language of that country - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
2. There are 30 consonants, and each consonant is represented by a discrete written character. There are five vowel sounds, only four of which are represented by written marks ... The absence of one of the four marks implies that the first vowel sound (like a short "ah" in English) is present - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Tibetan uses a hanging baseline, which tends to fall between the ascender and x-height of Latin text - Tibetan (r12a script notes) [https://r12a.github.io/scripts/tibt/bo.html](https://r12a.github.io/scripts/tibt/bo.html)
5. Apply feature 'abvs' to do any above-base substitutions required. Apply feature 'blws' to do any below-base substitutions required ... Apply feature 'abvm' to position above-base marks. Apply feature 'blwm' to position below-base marks - Creating and Supporting OpenType Fonts for Tibetan Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/tibetan](https://learn.microsoft.com/en-us/typography/script-development/tibetan)
6. The base consonant can be written singly or it can have other consonants added above or below it to make a vertically "stacked" letter - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
7. Tibetan text runs left to right in horizontal lines - Tibetan Text Layout Requirements (W3C) [https://www.w3.org/TR/tibt-lreq/](https://www.w3.org/TR/tibt-lreq/)
8. Tibetan script has only two break characters. The primary break character is the standard interword tsek (tsheg), which is encoded at U+0F0B. The second break character is the space - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
9. Tibetan never breaks inside a syllable, and has no hyphenation. Normally, lines break after ་, and don't break after spaces - Tibetan orthography notes (r12a) [https://r12a.github.io/scripts/tibt/bo.html](https://r12a.github.io/scripts/tibt/bo.html)
