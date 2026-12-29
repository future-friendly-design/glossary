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
child_of: font
status: voice-passed
updated: 2026-12-26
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

A font is a file that holds these shapes, with a list that matches characters to them.<sup>2</sup>

For example, the character `a` is one unit of text, but its glyph looks quite different in a serif [typeface](typeface.md), one with small finishing strokes, than in a sans-serif, one without them.

### Why it matters in design systems

This is the line between what text is and what text looks like. The character is the abstract unit a system stores; the glyph is the shape one font holds for it. Swap the font and every glyph from that font changes while the text itself stays identical, which is why changing the font does not correct a spelling, and correcting a spelling does not give the font a glyph it is missing.

The mapping between the two is not one to one in either direction. [Unicode](../text-in-software/unicode.md), the standard that aims to give every character a number, says that a single glyph may correspond to one character or to several, and that a single character may produce multiple glyphs.<sup>3</sup> The software picks them while it lays out the text.<sup>4</sup> The part that does the picking is called a [shaping engine](../text-shaping-and-layout/shaping-engine.md). Several characters collapsing into one glyph is what a [ligature](ligature.md) is. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) a single letter is shown with a different glyph depending on which letters sit beside it, the behaviour covered under [joining](../../language-terms/writing-systems-and-scripts/joining.md), so one character may correspond to four glyphs in the same font,<sup>5</sup> or more in some styles.<sup>6</sup>

So pay attention to glyphs when a [design system](../../design-terms/design-system.md) changes its font or adds a language. The stored text can be right, and the font may still not have the glyphs for it. Counting characters does not tell you what will be shown. Whether text shows correctly depends on whether the font has the glyphs it needs, which is its [font coverage](font-coverage.md), and on whether the software picks and places them properly, which is [text shaping](../text-shaping-and-layout/text-shaping.md). When no available font has a glyph for a character, software shows an empty box called [tofu](tofu.md). Coverage and shaping both have to be right, and neither is visible in the text itself, so both have to be tested by rendering real content in the real tools rather than inspected in a string.

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To tell the text from its shapes: which word do you mean? (5)</summary>

* [Character](../text-in-software/character.md): the unit of text that software stores. A new font changes the glyphs and not the characters, so it cannot fix a spelling
* [Code point](../text-in-software/code-point.md): the number of a character. For each number it covers, a font lists the glyph to start with
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as the letter e. One symbol can have several glyphs, such as `e` in regular and in bold
* [Typeface](typeface.md): the design that the glyphs in a font share. An `a` looks different in a typeface with small finishing strokes and in one without them
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It numbers characters, and not the glyphs that a font can show for them

</details>

<details>

<summary>To find out why text looks wrong: is a glyph missing, or is it the wrong one? (6)</summary>

* [Design system](../../design-terms/design-system.md): has to be tested with real text in the tools the team uses, because the stored text does not show whether a glyph is missing
* [Fallback font](fallback-font.md): the font software uses when the main one has no glyph for a character, so one character can look different from the rest
* [Font coverage](font-coverage.md): the characters a font has glyphs for. Check it before you choose a font, because every font lacks some
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that picks the glyphs. When the font has the glyph you expect and another one appears, look at this software and at the instructions in the font
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks the glyphs and places them. A tool that skips it can leave out no character and still break the word
* [Tofu](tofu.md): the empty box people see when no available font has a glyph for a character

</details>

<details>

<summary>To count glyphs: why is it not one for each character? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): one letter can have up to four basic forms, and more in some styles, so a font with one shape for each letter is not enough
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge, as in Devanagari. The merged shape can be one glyph for all of them
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap, for example two glyphs for one merged glyph
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect. Some connect only to the letter before them and need two glyphs, and others need four
* [Ligature](ligature.md): one glyph that stands for two or more characters, such as the merged "fi"
* [Reordering](../text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one, so the first glyph on screen may not belong to the first stored character

</details>

<details>

<summary>To use another design of a letter or digit: does the font have the glyphs? (4)</summary>

* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits. Each one is a set of glyphs for the same ten digits
* [Legibility](../../design-terms/typography/legibility.md): how easily people can tell characters apart. If the glyphs for 0 and O look alike, look for a zero with a line through it
* [OpenType features](opentype-features.md): named instructions in a font that can swap one glyph for another. A feature does nothing in a font that does not have it
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters with glyphs of their own. When a font has none, a browser usually shrinks the capitals instead

</details>

<details>

<summary>Backlinks: 76 pages that link to Glyph</summary>

**Font terms (14):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Typeface](typeface.md)

**Writing systems & script terms (39):** [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md)

**Language & linguistic terms (2):** [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md)

**Typography (9):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [x-height](../../design-terms/typography/x-height.md)

**Text shaping & layout terms (4):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (6):** [Character](../text-in-software/character.md) · [Character encoding](../text-in-software/character-encoding.md) · [Code point](../text-in-software/code-point.md) · [Grapheme](../text-in-software/grapheme.md) · [Unicode](../text-in-software/unicode.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (2):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Glyph (Unicode Glossary)](https://www.unicode.org/glossary/#glyph)

## Cited sources

1. "Glyphs represent the shapes that characters can have when they are rendered or displayed" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
2. "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "Various relationships may exist between character and glyph: a single glyph may correspond to a single character or to a number of characters, or multiple glyphs may result from a single character" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "In displaying Unicode character data, one or more glyphs may be selected to depict a particular character. These glyphs are selected by a rendering engine during composition and layout processing" - Unicode Glossary: Glyph [https://www.unicode.org/glossary/#glyph](https://www.unicode.org/glossary/#glyph)
5. "Arabic letters are displayed with different glyphs, depending on their position in a word; the glyphs in Figure 2-2 show independent, final, initial, and medial forms" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
6. "The letter پ (“P” sound) in initial position (circled and in red) taking different shapes based on the next letter" - Why are there so few digital Nasta’liq Urdu fonts?, Google Fonts Blog [https://fonts.googleblog.com/2023/03/why-are-there-so-few-digital-nastaliq.html](https://fonts.googleblog.com/2023/03/why-are-there-so-few-digital-nastaliq.html)
