---
term: Glyph
slug: glyph
aliases: []
level: foundational
depth: core
summary: A glyph is a visual shape that a font holds for one or more characters.
related:
  - character
  - font
  - code-point
  - ligature
child_of: font
status: voice-passed
updated: 2027-01-02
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

A glyph is a visual shape that a font holds for one or more characters.<sup>1</sup>

A [font](font.md) is the file that software takes these shapes from,<sup>2</sup> and a [character](../text-in-software/character.md) is one unit of text, such as a letter or a [digit](../../language-terms/writing-systems-and-scripts/digit.md). For example, here is the letter "a" in regular and in bold: a and **a**. It is one character, shown with two glyphs. The bold glyph usually comes from another font. In another [typeface](typeface.md), the same letter has another shape again.

A character is what software stores when people write a text. A glyph is what they see. So when a team changes the font, the glyphs change and the stored text stays the same. When software finds no font with a glyph for a character, it usually shows an empty box, called [tofu](tofu.md). The text itself can be right, so look at the fonts before you type the word again.

Inside one font, one character can have several glyphs, and one glyph can stand for several characters:<sup>3</sup>

* **One character, several glyphs.** In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), the shape of a letter depends on the letters beside it, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md). When you type the letter hāʾ ه three times, you see ههه on the screen: the same character with three different glyphs. A letter can have four such forms,<sup>4</sup> or more in Nastaliq, a way of writing that is preferred for Urdu.<sup>5</sup>
* **Several characters, one glyph.** In many fonts, "f" and "i" are shown as one merged shape. A glyph like this is called a [ligature](ligature.md).

The part of the software that picks the glyphs and places them is called a [shaping engine](../text-shaping-and-layout/shaping-engine.md),<sup>6</sup> and this step is called [text shaping](../text-shaping-and-layout/text-shaping.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a glyph is part of [typography](../../terms/typography.md), and is related to the fonts you choose and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because a font can have a glyph for every character of a language, and some of the shapes can still look wrong to the people who read it. So your team has to decide whether the glyphs in a font are the ones that readers of each language expect. Then people see their language written the way they know it.

Say your product is in Japanese, and it adds Simplified Chinese. Both languages use [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), and [Unicode](../text-in-software/unicode.md), the standard that aims to give every character a number, gives the character 骨 ("bone") one number for both. But some shapes of it are preferred in China, and some in Japan.<sup>7</sup> In the font Noto Sans JP, for Japanese, the small box at the top of the character is on the right. In Noto Sans SC, for Simplified Chinese, it is on the left.<sup>8</sup> Which shape you see on this page can depend on your browser and your device.

The font for Japanese has a glyph for 骨, so no empty box warns the team that the Chinese text has the Japanese shape. A person who reads Chinese can see it. Then the designer chooses a font made for Simplified Chinese. A developer gives the Chinese text its own [list of fonts](fallback-font.md), with that font before any Japanese one, and the right [language tag](../internationalization-and-localization/language-tag.md), the code for its language. In our test with a separate font for each language, the tag alone did not change the shape.<sup>8</sup> So Chinese needs its own font, and that is a signal: the typeface may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language).

So check the glyphs when your team changes a font or adds a language. The developer makes a test page with a paragraph from your product in each language, with its language tag and its list of fonts, once at the size of the product and once in large type, such as `4rem` (64 pixels). For Chinese, Japanese and Korean, add 骨. In the Noto fonts, its small box is on the left for Simplified Chinese, and on the right for the others. In Noto Sans TC, for Traditional Chinese, the two short lines at the bottom also slant.<sup>8</sup> If your product sets Japanese [in columns](../../terms/vertical-text.md), add a column with 「はい」と言う。 ("says yes"). The brackets have to be turned, and the full stop has to stand at the top right of its square.<sup>9</sup> The developer checks which font each text is in, as the page on [fallback fonts](fallback-font.md#in-practice) shows. Then show this page, the same text in the design tool, and later the finished product to a person who reads the language. Ask two questions: is a shape missing, and is a shape different from the one you expect?

If a shape is not the right one, the developer first checks that the text has the right language tag, because some fonts hold shapes for several languages, and use the tag to choose.<sup>10</sup> If the shape stays wrong, the designer looks for another font, and compares the two with the reader. For Chinese, Japanese and Korean, the [Noto fonts](noto-fonts.md) have a family for each language. If readers expect a whole other style, such as Nastaliq for Urdu, the page on Noto fonts has a font and a [CSS](../css.md) rule for Urdu. For other languages, the page on [SIL fonts](sil.md) says where to look, and what to ask.

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To tell the text from its shapes: which word do you mean? (6)</summary>

* [Character](../text-in-software/character.md): the unit of text that software stores. A new font changes the glyphs and not the characters
* [Code point](../text-in-software/code-point.md): the number of a character. For each number it covers, a font lists the glyph to start with
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. One symbol can have several glyphs, such as "e" in regular and in bold
* [Typeface](typeface.md): the design that the glyphs in a font share. An "a" looks different in a typeface with small finishing strokes and in one without them
* [Typography](../../terms/typography.md): the work of deciding how written text looks. A team chooses a typeface, and its glyphs come with it
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It numbers characters, and not the glyphs that a font can show for them

</details>

<details>

<summary>To find out why text looks wrong: is a glyph missing, or is it the wrong one? (8)</summary>

* [Design system](../../design-terms/design-system.md): has to be tested with real text in the tools the team uses, because the stored text does not show whether a glyph is missing
* [Fallback font](fallback-font.md): the font software uses when the main one has no glyph for a character, so one character can look different from the rest
* [Font coverage](font-coverage.md): the characters a font has glyphs for. Check it before you choose a font, because every font lacks some
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): Chinese, Japanese and Korean share characters, and readers of each language can expect another glyph. No box appears when the glyph is the wrong one
* [Language](../../language-terms/linguistics/language.md): two languages can share a character and expect different glyphs, so ask a reader of each one
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that picks the glyphs. When the font has the glyph you expect and another one appears, look at this software and at the instructions in the font
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks the glyphs and places them. A tool that skips it can leave out no character and still break the word
* [Tofu](tofu.md): the empty box people see when no available font has a glyph for a character

</details>

<details>

<summary>To count glyphs: why is it not one for each character? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): one letter can have up to four basic forms, and more in Nastaliq, a way of writing that is preferred for Urdu, so a font with one shape for each letter is not enough
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge, as in Devanagari. The merged shape can be one glyph for all of them
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. One digit can have several glyphs in a font, such as a narrow 1 and one as wide as the 0
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap, for example two glyphs for one merged glyph
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect. Some connect only to the letter before them and need two glyphs, and others need four
* [Ligature](ligature.md): one glyph that stands for two or more characters, such as the merged "fi"
* [Reordering](../text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one, so the first glyph on screen may not belong to the first stored character
* [Vertical text](../../terms/vertical-text.md): text in columns. In Japanese, a bracket needs a second glyph there, and a full stop too, so test a real column

</details>

<details>

<summary>To give one language other glyphs: what do you set? (5)</summary>

* [CSS](../css.md): the code that styles web pages. A rule there gives each language its own list of fonts, so readers get the glyphs that they expect
* [Language tag](../internationalization-and-localization/language-tag.md): a short code for the language of a text, such as `bg` for Bulgarian. In some fonts it brings out other glyphs for the same letters
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. For Chinese, Japanese and Korean it has separate families, each with the shapes that its readers expect
* [SIL fonts](sil.md): free fonts from SIL Global. Some hold several shapes for one character, for different languages, so look there when readers do not know the shapes in your font
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can give one language another font, when its readers expect other glyphs

</details>

<details>

<summary>To use another design of a letter or digit: does the font have the glyphs? (4)</summary>

* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits. Each one is a set of glyphs for the same ten digits
* [Legibility](../../design-terms/typography/legibility.md): how easily people can tell characters apart. If the glyphs for 0 and "O" look alike, look for a zero with a line through it
* [OpenType features](opentype-features.md): named instructions in a font that can swap one glyph for another. A feature does nothing in a font that does not have it
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters with glyphs of their own. When a font has none, a browser usually shrinks the capitals instead

</details>

<details>

<summary>Backlinks: 76 pages that link to Glyph</summary>

**Font terms (13):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Typeface](typeface.md)

**Writing systems & script terms (39):** [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md)

**Language & linguistic terms (2):** [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md)

**Typography (10):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [x-height](../../design-terms/typography/x-height.md)

**Text shaping & layout terms (4):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (6):** [Character](../text-in-software/character.md) · [Character encoding](../text-in-software/character-encoding.md) · [Code point](../text-in-software/code-point.md) · [Grapheme](../text-in-software/grapheme.md) · [Unicode](../text-in-software/unicode.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (2):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Glyph (Unicode Glossary)](https://www.unicode.org/glossary/#glyph)

## Cited sources

1. "glyphs appear on the screen or paper as particular representations of one or more characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
2. "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "Various relationships may exist between character and glyph: a single glyph may correspond to a single character or to a number of characters, or multiple glyphs may result from a single character" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "Arabic letters are displayed with different glyphs, depending on their position in a word; the glyphs in Figure 2-2 show independent, final, initial, and medial forms" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/). Our own test, December 2026: ههه in Noto Sans Arabic, Amiri and Noto Nastaliq Urdu, in Chrome 159 and Firefox 162 on a Mac. Each font showed three different glyphs
5. "The letter پ (“P” sound) in initial position (circled and in red) taking different shapes based on the next letter" - Why are there so few digital Nasta’liq Urdu fonts?, Google Fonts Blog [https://fonts.googleblog.com/2023/03/why-are-there-so-few-digital-nastaliq.html](https://fonts.googleblog.com/2023/03/why-are-there-so-few-digital-nastaliq.html) ; "the preferred Nasta'liq writing style of the Arabic writing system" - the same page
6. "In displaying Unicode character data, one or more glyphs may be selected to depict a particular character. These glyphs are selected by a rendering engine during composition and layout processing" - Unicode Glossary: Glyph [https://www.unicode.org/glossary/#glyph](https://www.unicode.org/glossary/#glyph)
7. "the well-known example of the CJK ideograph for “bone,” which shows significant shape differences from typeface to typeface, with some forms preferred in China and some in Japan. All of these forms are considered to be the same character, encoded at U+9AA8 in the Unicode Standard" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
8. Our own test, December 2026: 骨 (U+9AA8) in Noto Sans JP and in Noto Sans SC, in Chrome 159 and Firefox 162 on a Mac. With Noto Sans JP before Noto Sans SC in the list, or alone, text with the tag `zh-Hans` still got the shape for Japanese. With Noto Sans SC first, it got the shape for Simplified Chinese, also without a tag. One font that holds both shapes, Noto Sans CJK JP, did follow the tag. In January 2027, we also looked at Noto Sans TC, HK and KR in Chrome. The box was on the right in all three, and the two lines slanted only in Noto Sans TC
9. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Noto Sans JP and with a copy without its shapes for vertical text. In the copy, the full stop stood at the bottom left in both browsers. The brackets were not turned in Chrome, and Firefox turned them by itself
10. Our own test, December 2026, with Abyssinica SIL from Google Fonts, in Chrome 159 and Firefox 162 on a Mac: ኟ (U+129F) had one shape with the tag `guk`, for Gumuz, and another with the tag `sgw`, for Sebat Bet Gurage
