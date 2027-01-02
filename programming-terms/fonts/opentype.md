---
term: OpenType
slug: opentype
aliases:
  - OTF
  - OpenType font format
keywords:
  - OTF
  - OpenType font format
level: foundational
depth: core
summary: OpenType is a font file format, and it is the most widely used one.
related:
  - opentype-features
  - gsub
  - gpos
  - glyph
  - font
child_of: font
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: OpenType specification overview (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/overview
    type: code
  - title: Use OpenType features (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features
    type: design-tool
license: CC-BY-4.0
tags:
  - shaping-layout
---

# OpenType

## Definition

OpenType is a font file format, and it is the most widely used one.<sup>1</sup>

A [font](font.md) is a file that holds the shapes software uses to show text. A file format is an agreed way to arrange what is inside a file. Software that knows the format can open the file and find each part. For example, Open Sans is an OpenType font, so a browser can use it, and so can a design tool.

The end of the file name tells you a little:

| The file name ends in | What it can be |
| --- | --- |
| `.ttf` or `.otf` | An OpenType font<sup>2</sup> |
| `.ttc` or `.otc` | Several OpenType fonts in one file<sup>3</sup> |
| `.woff2` | The same kind of font, packed into a smaller file for websites, with nothing taken out.<sup>4</sup> In 2025, about 65 percent of the fonts that web pages asked for were in this form<sup>5</sup> |

This is what an OpenType font can hold:

| Part | What it is for |
| --- | --- |
| [Glyphs](glyph.md) | The shapes that software shows on the screen<sup>6</sup> |
| A list that matches characters to glyphs | Text is stored as [characters](../text-in-software/character.md), such as letters and digits. The list says which glyph belongs to each character<sup>7</sup> |
| [GSUB](gsub.md) | A list of glyphs to swap for other glyphs. For example, most [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters change their shape inside a word<sup>8</sup> |
| [GPOS](gpos.md) | Measurements that say where to place glyphs, such as a [mark](../../language-terms/writing-systems-and-scripts/mark.md) above a letter<sup>9</sup> |
| A range of [weights](font-weight.md) or widths | A font with such a range is called a [variable font](variable-font.md)<sup>10</sup> |

The word "can" is important. The format can support every character in [Unicode](../text-in-software/unicode.md), the standard that aims to give every character a number.<sup>11</sup> But each font has only the glyphs and instructions that its makers put in. For example, the Open Sans that we tested has [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) letters, and no Arabic letters.<sup>12</sup> So "it is an OpenType font" does not tell you which [scripts](../../language-terms/writing-systems-and-scripts/script.md) the font has. A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md).

People also say "OpenType" when they mean [OpenType features](opentype-features.md).<sup>13</sup> Those are named groups of instructions in the font, such as the one that makes all [digits equally wide](../../design-terms/typography/figure-styles.md). Design tools show some of them as settings.

A font is a file, so it does nothing by itself. A [shaping engine](../text-shaping-and-layout/shaping-engine.md), a part of the software, reads the font and follows its instructions.<sup>14</sup> Two more jobs belong to the software:

* **Changing the order of symbols.** In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the script of Hindi, one [vowel mark](../../language-terms/writing-systems-and-scripts/matra.md) is stored after its consonant and shown before it. The shaping engine does this, and people who make fonts are told to leave it out.<sup>15</sup>
* **Working out the direction of a line.** Another part of the software does this. It follows rules that Unicode publishes, for text that runs from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md), and for a line that [mixes two directions](../../language-terms/writing-systems-and-scripts/bidirectional-text.md).<sup>16</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), OpenType is part of the font files that your product loads, and is related to the fonts you choose and to the scripts of your languages. It matters because most fonts are OpenType fonts, and the name does not say what a font can do. So your team has to decide which questions to ask about a font before you choose it. Then people can read their language in the font that your team chose.

Say your product is in English, in Open Sans, and it adds Arabic. Somebody on the team says: "Open Sans is an OpenType font, and OpenType works for Arabic. So Open Sans works for Arabic." The first sentence is true. The second is wrong, because Open Sans has no Arabic letters. The browser would usually show the Arabic text in another font, a [fallback font](fallback-font.md) that nobody chose. That font may need taller lines than Open Sans. With a set [line height](../../design-terms/typography/line-height.md), the line usually does not grow, and a mark above or below an Arabic letter can be cut off. The designer can find out what a font lacks before anybody builds the page, with these questions:

| Question | Who finds out, and how | Read more |
| --- | --- | --- |
| Does the font have a glyph for every character that our languages need? | The designer opens each font file, regular and bold, in a checker, such as the website Hyperglot | [Font coverage](font-coverage.md) |
| Does it have the swaps that our scripts need? | The designer types test words, and somebody who reads the language looks at them | [GSUB](gsub.md#why-it-matters-in-design-systems), which has words to start with |
| Does it have the right places for our marks? | The same two people, with words that have marks | [GPOS](gpos.md#why-it-matters-in-design-systems), which has words too |
| Does it have the extra shapes that our design uses, such as digits of equal width? | The designer looks at the type settings in Figma, and tests the digits | [OpenType features](opentype-features.md) |
| Does it have the weights that we use? | The designer compares the font with the [text styles](../../design-terms/design-systems/text-style.md) | [Font weight](font-weight.md) |
| May we use it in our design tool, on our website and in our app? | The person who gets the font reads its licence | [Font](font.md) |

Ask all six. A font can have every Arabic letter, for example, and still show the letters apart.

Then the designer and the developer put the test words into each place that shows your text, such as the design tool, the website and the app. A good font is not enough when the software does not follow its instructions. The page on GSUB shows how to find the cause of a wrong word.

**Do not forget images, PDF files and charts.** Say your product makes a certificate with a person's name on it. A server often draws it, and that computer has its own fonts and its own software. So the developer makes certificates with the test words and a few real names, in the same way as the product does. Somebody who reads the language looks at the finished certificate, and asks: do the letters connect where the script needs it, is every mark in its place, are the words in the right order, and is there an empty box ([tofu](tofu.md)) in place of a character? The designer compares the letters with the design, because a server that does not have your font can use another one.

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To check a font that is "OpenType": does it have what your text needs? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most of its letters change shape inside a word. An OpenType font can hold the instructions for that, and it can also leave them out
* [Character](../text-in-software/character.md): one unit of text, such as a letter. The font has a list that matches characters to glyphs, and it lists only the ones the font covers
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): a font for it needs instructions for merging consonants, so test a real word and not only single characters
* [Font coverage](font-coverage.md): the characters a font has shapes for. The format does not tell you this, so check the font for each language
* [Language](../../language-terms/linguistics/language.md): test a real word in each one, because the name of the format does not say which languages the font is made for
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): many OpenType fonts are made for it, and the format does not promise any other script
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. The font can hold measurements for placing it, so check that it does
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. A font in this format can have shapes for one script or for many

</details>

<details>

<summary>To find your way in the file: what can an OpenType font hold? (7)</summary>

* [Glyph](glyph.md): the shape a font holds for a character. All the glyphs in the font are stored in the file, usually as outlines
* [GPOS](gpos.md): the part of the file that says where glyphs go, such as a mark above or below a symbol
* [GSUB](gsub.md): the part of the file that lists which glyphs to swap, such as several glyphs for one merged glyph
* [OpenType features](opentype-features.md): named groups of instructions in the file, such as `liga` for standard ligatures. Design tools show some of them as switches
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The file can hold several shapes for one symbol
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. The format can support any character in it, and each font covers only some
* [Variable font](variable-font.md): a kind of OpenType font that holds a range of styles, such as weights or widths

</details>

<details>

<summary>To use it in a text style: which extras does your design need? (3)</summary>

* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits. A font can have equal widths from the start, or only when you ask, so test a column of prices
* [Font weight](font-weight.md): how thick the strokes are. Some OpenType fonts hold one weight, and others hold a whole range
* [Text style](../../design-terms/design-systems/text-style.md): text settings with one name, such as the weight and the size. List the weights in yours before you ask whether a font has them

</details>

<details>

<summary>To find the cause when text looks wrong: which jobs are not done by the format? (7)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text with two directions in one line. Software puts the parts in order by rules from Unicode, so another font does not fix it
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): its vowel marks need instructions in the font. The order of a line that Hebrew shares with English comes from the software
* [Matra](../../language-terms/writing-systems-and-scripts/matra.md): a vowel mark. In Devanagari one of them moves in front of its consonant, and the software moves it, not the font
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. It is not an OpenType feature, so look for it in the design tool or the code
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that reads the font and follows its instructions. A font does nothing by itself, so check each tool as well
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. The format holds instructions for it, and the software does the work
* [Tofu](tofu.md): the empty box for a character that no font has. A server that draws an image may not have your font, so look for boxes in the finished image

</details>

<details>

<summary>To add a language: does the font you have already cover it? (5)</summary>

* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): used for Russian and other languages. Some fonts made for English have it too, so look before you add a second font
* [Design system](../../design-terms/design-system.md): it names the fonts for each script. Write down what each font can do, and not only that it is an OpenType font
* [Fallback font](fallback-font.md): the font that software uses when yours has no shape for a character. If nobody asks what the font has, the browser may choose this one for a whole language
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): some fonts for English have it, and others do not. The name of the format does not tell you
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A font for another script may not fit the value that you chose for the first one, so test it again

</details>

<details>

<summary>Backlinks: 42 pages that link to OpenType</summary>

**Font terms (8):** [Ascent and descent](ascent-and-descent.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [OpenType features](opentype-features.md) · [Variable font](variable-font.md)

**Writing systems & script terms (27):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (3):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Text shaping & layout terms (3):** [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Full-width](../text-in-software/full-width.md)

</details>

### Further learning

* Code & specs: [OpenType specification overview (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
* Design tools: [Use OpenType features (Figma Learn)](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)

## Cited sources

1. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
2. "OpenType font files may have the extension .OTF, .TTF, .OTC or .TTC. (The extension may be upper or lower case.)" - The OpenType Font File, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otff](https://learn.microsoft.com/en-us/typography/opentype/spec/otff)
3. "The extensions .OTC and .TTC should only be used for font collection files" - The OpenType Font File, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otff](https://learn.microsoft.com/en-us/typography/opentype/spec/otff)
4. "It supports the entirety of the TrueType and OpenType specifications, including Variable fonts, Chromatic fonts, and font Collections" - WOFF File Format 2.0, W3C Recommendation [https://www.w3.org/TR/WOFF2/](https://www.w3.org/TR/WOFF2/)
5. "In 2025, WOFF2 accounts for about 65% of font file requests on both desktop and mobile pages" - Fonts, 2025 Web Almanac, HTTP Archive [https://almanac.httparchive.org/en/2025/fonts](https://almanac.httparchive.org/en/2025/fonts)
6. "Glyph outline data can use the CFF or CFF version 2 (“CFF2”) formats, as well as the TrueType glyph format" - OpenType specification overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/overview](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
7. "To retrieve glyphs, the client uses information in the 'cmap' table of the font, which maps the client’s character codes to glyph indices" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
8. "The Glyph Substitution (GSUB) table provides data for substitution of glyphs for appropriate rendering of scripts, such as cursively-connecting forms in Arabic script, or for advanced typographic effects, such as ligatures" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
9. "The Glyph Positioning table (GPOS) provides precise control over glyph placement for sophisticated text layout and rendering in each script and language system that a font supports" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
10. "OpenType Font Variations allow a font designer to incorporate multiple font faces within a font family into a single font resource" - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
11. "All Unicode® characters can be supported, including supplementary-plane characters, as well as Unicode variation sequences" - OpenType specification overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/overview](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
12. Our own test, December 2026: the list of characters in Open Sans Regular, the file from Google Fonts. It has the Greek α, the Cyrillic ж and the Hebrew א, and not the Arabic ب
13. "OpenType can refer to a format or a set of features or functions available in a font" - Use OpenType features (Figma Learn), read in December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
14. "In all cases, the text-processing client is responsible for applying, combining, and arbitrating among features and rendering the result" - Feature Tags, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
15. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
16. "This annex describes specifications for the positioning of characters in text containing characters flowing from right to left, such as Arabic or Hebrew" - Unicode Standard Annex #9: Unicode Bidirectional Algorithm, Revision 52 (Unicode 18.0.0) [https://www.unicode.org/reports/tr9/tr9-52.html](https://www.unicode.org/reports/tr9/tr9-52.html)
