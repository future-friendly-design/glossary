---
term: Character
slug: character
aliases:
  - abstract character
keywords:
  - abstract character
level: foundational
depth: core
summary: A character is the basic unit of text that software encodes and numbers.
related:
  - glyph
  - code-point
  - grapheme-cluster
  - unicode
status: voice-passed
version_added: 0.1
updated: 2026-08-04T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Character (Unicode Glossary)
    url: https://www.unicode.org/glossary/#character
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Character

## Definition

A character is the basic unit of text that software encodes and numbers.<sup>1</sup> [Unicode](unicode.md), the standard for representing the world's [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md) in software, gives each character a unique identification number, known as a [code point](code-point.md).

For example, the English letter `A`, the numeral digit `7`, and the Devanagari symbol `न` are each one character.

{% hint style="info" %}
To avoid confusion when working with multi-language [design systems](../../design-terms/design-system.md), you should know:

The word carries a second, older sense. Unicode records that _character_ is also the English name for the [ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) written elements of Chinese origin,<sup>2</sup> the [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) this glossary covers under [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md) and classifies as [logographic](../../language-terms/writing-systems-and-scripts/logographic.md).

When a Unicode specification or this glossary says "character" without qualification, it means the encoded unit, not that sense.
{% endhint %}

### Why it matters in design systems

Unicode also uses character to mean an abstract character,<sup>3</sup> which is a unit of information used for organizing, controlling, or representing text.<sup>4</sup> In software, when you change the [font](../fonts/font.md) used to visualize text in a particular [language](../../language-terms/linguistics/language.md), the [glyphs](../fonts/glyph.md) will change but the characters they represent remain the same.

For languages with a writing system that combines [marks](../../language-terms/writing-systems-and-scripts/mark.md) and symbols to change the meaning of a single character, a [grapheme cluster](grapheme-cluster.md) is what a reader counts as one character on screen, which is often several characters combined.

For example, `é` can be one character or two. A reader sees one either way, but stored as a single [precomposed character](precomposed-character.md) it is one, and stored as the letter `e` followed by a [combining acute accent mark](combining-mark.md) it is technically two.

This matters in search indexing and when your design system has form inputs with character counters. You need to be sure the software is counting the grapheme cluster as a single character `é` to match the mental model of the person filling in the form. In search it's important to use [normalization](normalization.md) to ensure search results are accurate regardless of whether the same name was typed as a precomposed `é` or as `e` plus an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md).<sup>5</sup>

***

### Related terms and mentions

[Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Ascender](../../design-terms/typography/ascender.md) · [Ascent and descent](../fonts/ascent-and-descent.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Case mapping](../internationalization-and-localization/case-mapping.md) · [Character encoding](character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CLDR](../internationalization-and-localization/cldr.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Collation](../internationalization-and-localization/collation.md) · [Combining mark](combining-mark.md) · [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](../../design-terms/typography/descender.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Enclosing mark](enclosing-mark.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Fallback font](../fonts/fallback-font.md) · [Faux bold](../fonts/faux-bold.md) · [Faux italic](../fonts/faux-italic.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Font subsetting](../fonts/font-subsetting.md) · [Font weight](../fonts/font-weight.md) · [Full-width](full-width.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [GSUB](../fonts/gsub.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [ICU](../internationalization-and-localization/icu.md) · [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) · [Input method editor (IME)](../internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Kerning](../../design-terms/typography/kerning.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Language](../../language-terms/linguistics/language.md) · [Language tag](../internationalization-and-localization/language-tag.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Ligature](../fonts/ligature.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Normalization](normalization.md) · [Noto fonts](../fonts/noto-fonts.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [OpenType](../fonts/opentype.md) · [OpenType features](../fonts/opentype-features.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Pseudolocalization](../internationalization-and-localization/pseudolocalization.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reference sources](../../terms/reference-sources.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Segmentation](segmentation.md) · [Separator](../../design-terms/design-tokens/separator.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [SIL fonts](../fonts/sil.md) · [SILICON](../../language-terms/linguistics/silicon.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Syntax](../../design-terms/design-tokens/syntax.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Text expansion](../internationalization-and-localization/text-expansion.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tofu](../fonts/tofu.md) · [Tracking](../../design-terms/typography/tracking.md) · [Truncation](../internationalization-and-localization/truncation.md) · [Typography](../../terms/typography.md) · [Unicode](unicode.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md) · [Variable font](../fonts/variable-font.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [x-height](../../design-terms/typography/x-height.md) · [Text encoding & character terms](./)

### Further reading

* Foundations: [Character (Unicode Glossary)](https://www.unicode.org/glossary/#character)

### Sources

1. "The basic unit of encoding for the Unicode character encoding" - Unicode Glossary: Character, sense 3 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
2. "The English name for the ideographic written elements of Chinese origin" - Unicode Glossary: Character, sense 4 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
3. "Synonym for abstract character" - Unicode Glossary: Character, sense 2 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
4. "A unit of information used for the organization, control, or representation of textual data" - Unicode Glossary: Abstract Character [https://www.unicode.org/glossary/#abstract\_character](https://www.unicode.org/glossary/#abstract_character)
5. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
