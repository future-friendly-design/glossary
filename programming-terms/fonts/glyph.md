---
term: Glyph
slug: glyph
aliases: []
level: foundational
depth: core
summary: A glyph is the specific visual shape a font holds for a character.
related:
  - character
  - font
  - code-point
  - ligature
status: voice-passed
version_added: 0.1
updated: 2026-10-14
contributors:
  - sam-gordashko
further_reading:
  - title: Glyph (Unicode Glossary)
    url: https://www.unicode.org/glossary/#glyph
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Glyph

## Definition

A glyph is the specific visual shape a [font](font.md) holds for a [character](../text-in-software/character.md).<sup>1</sup>

A glyph is one of the parts of a font, the file that holds the shapes software uses to show text.<sup>2</sup>

For example, the character `a` is one unit of text, but its glyph looks quite different in a serif [typeface](typeface.md), one with small finishing strokes, than in a sans-serif, one without them.

### Why it matters in design systems

This is the line between what text is and what text looks like. The character is the abstract unit a system stores; the glyph is the shape one font holds for it. Swap the font and every glyph on the page changes while the text itself stays identical, which is why a font change can never fix a spelling and a spelling change can never fix a rendering problem.

The mapping between the two is not one to one in either direction. [Unicode](../text-in-software/unicode.md), the standard that aims to give every character a number, says that a single glyph may correspond to one character or to several, and that a single character may produce multiple glyphs.<sup>3</sup> The software picks them while it lays out the text.<sup>4</sup> The part that does the picking is called a [shaping engine](../text-shaping-and-layout/shaping-engine.md). Several characters collapsing into one glyph is what a [ligature](ligature.md) is. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) a single letter is shown with a different glyph depending on which letters sit beside it, the behaviour covered under [joining](../../language-terms/writing-systems-and-scripts/joining.md), so one character may correspond to four glyphs in the same font.<sup>5</sup>

That has a practical consequence for a [design system](../../design-terms/design-system.md). Counting characters tells you nothing about what will be shown. Whether text shows correctly depends on whether the font has the glyphs it needs, which is its [font coverage](font-coverage.md), and on whether the software picks and places them properly, which is [text shaping](../text-shaping-and-layout/text-shaping.md). When no available font has a glyph for a character, software shows an empty box called [tofu](tofu.md). Both conditions have to hold, and neither is visible in the text itself, so both have to be tested by rendering real content in the real tools rather than inspected in a string.

***

### Related terms and mentions

[Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Ascender](../../design-terms/typography/ascender.md) · [Ascent and descent](ascent-and-descent.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Character](../text-in-software/character.md) · [Character encoding](../text-in-software/character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Code point](../text-in-software/code-point.md) · [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](../../design-terms/typography/descender.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Fallback font](fallback-font.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [GPOS](gpos.md) · [Grapheme](../text-in-software/grapheme.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [GSUB](gsub.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Kerning](../../design-terms/typography/kerning.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Ligature](ligature.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Noto fonts](noto-fonts.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [SIL fonts](sil.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tofu](tofu.md) · [Typeface](typeface.md) · [Typography](../../terms/typography.md) · [Unicode](../text-in-software/unicode.md) · [Unicode Standard](../text-in-software/unicode-standard.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [x-height](../../design-terms/typography/x-height.md) · [Font terms](./)

### Further reading

* Foundations: [Glyph (Unicode Glossary)](https://www.unicode.org/glossary/#glyph)

### Sources

1. "Glyphs represent the shapes that characters can have when they are rendered or displayed" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
2. "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "Various relationships may exist between character and glyph: a single glyph may correspond to a single character or to a number of characters, or multiple glyphs may result from a single character" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "In displaying Unicode character data, one or more glyphs may be selected to depict a particular character. These glyphs are selected by a rendering engine during composition and layout processing" - Unicode Glossary: Glyph [https://www.unicode.org/glossary/#glyph](https://www.unicode.org/glossary/#glyph)
5. "Arabic letters are displayed with different glyphs, depending on their position in a word; the glyphs in Figure 2-2 show independent, final, initial, and medial forms" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
