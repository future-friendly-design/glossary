---
term: Shaping engine
slug: shaping-engine
aliases:
  - shaper
keywords:
  - shaper
level: intermediate
depth: core
summary: >-
  A shaping engine is the software that does text shaping: it reads a font's
  instructions and uses them to pick the right shapes for a piece of text and
  put each one in the right place.
related:
  - text-shaping
  - gsub
  - gpos
  - opentype
  - complex-text-layout
child_of: text-shaping
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Why do I need a shaping engine? (HarfBuzz)
    url: https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Shaping engine

## Definition

A shaping engine is the software that does text shaping: it reads a font's instructions and uses them to pick the right shapes for a piece of text and put each one in the right place.<sup>1</sup>

[Text shaping](text-shaping.md) is the name of the job, and the shaping engine is what does it. It is built into the software you already use, such as a browser, a design tool or an operating system, so you do not normally install it or open it.<sup>2</sup>

### Why it matters in design systems

Press a key on an English keyboard and a letter appears on screen at once, so it looks as if nothing happens in between. In fact, a lot happens.

Text is stored as [characters](../text-in-software/character.md), and each character is saved as a number. A [font](../fonts/font.md) is a file of shapes, and each shape is called a [glyph](../fonts/glyph.md).<sup>3</sup> Software has to get from the stored numbers to the right glyphs and then work out where each glyph sits. The part of the software that does this is the shaping engine.

For a lot of English text the job looks easy: one character, one glyph, each placed to the right of the last. Other writing asks for more. A [script](../../language-terms/writing-systems-and-scripts/script.md) is the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and rules a [language](../../language-terms/linguistics/language.md) is written with, and for many scripts the job takes real work. Here is the same job in three scripts:

| What is stored                                                                                                                                                                        | What the reader should see | What the shaping engine did                                                                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `c`, `a`, `t`                                                                                                                                                                         | `cat`                      | Chose one glyph for each character and placed them left to right.                                                                                                           |
| The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters kāf ك, tāʾ ت and bāʾ ب                                                                        | كتب                        | Chose the [joined](../../language-terms/writing-systems-and-scripts/joining.md) form of each letter. An Arabic letter changes shape with its place in the word.<sup>4</sup> |
| The [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) consonant क, then the vowel [mark](../../language-terms/writing-systems-and-scripts/mark.md) for "i" | कि                         | Moved the vowel mark to the left of the consonant, although it is stored after it.<sup>5</sup>                                                                              |

The result depends on the text, the font, and the script and the language of the text.<sup>6</sup> The font carries more than glyphs. It also carries instructions, such as "when these two glyphs meet, use this one combined glyph instead" and "place this mark this far above that symbol".<sup>7</sup> The font holds the instructions, and the shaping engine follows them.

The shaping engine also brings rules of its own for many scripts.<sup>8</sup> Moving the Devanagari vowel mark in the table above is one of those rules. With the most widely used kind of font, the people who make the font are told to leave that [reordering](reordering.md) out of it, because the shaping engine does it.<sup>9</sup>

Now that the idea is in place, here are the names that go with it. The most widely used font format is called [OpenType](../fonts/opentype.md).<sup>10</sup> An OpenType font keeps its instructions in two parts: [GSUB](../fonts/gsub.md) lists the glyphs to swap, and [GPOS](../fonts/gpos.md) lists where to place them. The shaping engines have names too. On Windows, much of this work is now done by a text system called DirectWrite, which followed an earlier one called Uniscribe.<sup>11</sup> On macOS it is CoreText.<sup>12</sup> HarfBuzz is another, used in Firefox, in Chrome, in LibreOffice (a free office suite) and in design tools such as Figma and Adobe InDesign.<sup>13</sup>

Shaping is not everything that happens to text on its way to the screen. HarfBuzz, for example, places the text it is given along one endless line, and leaves the decision of where a line breaks to other software.<sup>14</sup>

Because a font only holds the glyphs and instructions, the right font is necessary but not enough. A font with every glyph and every instruction still depends on software that follows them. If a tool sets glyphs side by side without shaping them, Arabic comes out as separate letters and the Devanagari vowel mark lands on the wrong side, even though the font had everything needed.

That gives you a way to tell two failures apart. Empty boxes mean that no available font has a glyph for the character, which is a [font coverage](../fonts/font-coverage.md) problem.<sup>15</sup> Separate Arabic letters usually mean that the glyphs were there, and that one of two things was missing. Either the font has no instructions for joining them,<sup>16</sup> or the tool did not follow the instructions. To find out which, first set the [letter spacing](../../design-terms/typography/letter-spacing.md) to zero, because in some tools extra space pulls the letters apart.<sup>17</sup> If they connect now, the spacing was the cause. If not, show the same word in the same tool with a font made for Arabic, such as one of the [Noto fonts](../fonts/noto-fonts.md). If the letters now connect, the first font was the problem. If they still stand apart, it is usually the tool. A Devanagari vowel mark on the wrong side usually means the tool, because moving it is the shaping engine's own job. And because different tools can use different shaping engines, check your text in every tool your team uses, not only in the browser.

***

## References

**Parent:** [Text shaping](text-shaping.md)

**Also called:**

* Shaper: a short name, as in the [HarfBuzz manual](https://harfbuzz.github.io/shaping-concepts.html). HarfBuzz is a shaping engine that many products use

### Related terms and mentions

<details>

<summary>To find out why a word looks wrong: is it the engine or the font? (8)</summary>

* [Font](../fonts/font.md): the file that holds the shapes and the instructions. The engine can only follow instructions that the font has, so check the font too
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. Empty boxes mean that shapes are missing, and the engine cannot add them
* [GPOS](../fonts/gpos.md): the part of a font that says where glyphs go. When marks are in the wrong place, the font may lack these measurements
* [GSUB](../fonts/gsub.md): the part of a font that lists which glyphs to swap. When Arabic letters stand apart, the font may lack these swaps
* [Noto fonts](../fonts/noto-fonts.md): a free collection of fonts for many scripts. Try the word in the one for your script. If it comes out right, your first font is the problem
* [OpenType](../fonts/opentype.md): the most widely used format for font files. Fonts in this format keep instructions for the engine, and each font has different ones
* [OpenType features](../fonts/opentype-features.md): named groups of instructions in a font. The engine applies the ones that a script needs, without asking the designer
* [Reordering](reordering.md): showing symbols in a different order from the stored one. With most fonts the engine does this, so check the tool first

</details>

<details>

<summary>To test your tools: what should each one show? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most of its letters connect. In a tool that does not shape text, all of them stand apart
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the vowel mark in कि belongs on the left. A tool that does not shape text shows it on the right
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect and change shape with their place in the word. The engine chooses the form by looking at the letters beside each one
* [Language](../../language-terms/linguistics/language.md): test a word from each one in every tool, because different tools can use different engines
* [Letter spacing](../../design-terms/typography/letter-spacing.md): a change to the space between all the characters. In some tools it pulls connected letters apart, so set it to zero before you test a font or a tool
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Check that the engine puts each mark with the symbol it belongs to
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. An engine can shape one script correctly and another one wrongly

</details>

<details>

<summary>To talk to a developer: what goes in, and what comes out? (4)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The engine reads the stored characters, and does not change them
* [Complex text layout](complex-text-layout.md): a name for text shaping in the scripts that need the most of it. The same engine does it, so it is not another tool to look for
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. The engine chooses between the glyphs in the font, and does not draw new ones
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The engine can show the same one in different shapes

</details>

<details>

<summary>Backlinks: 40 pages that link to Shaping engine</summary>

**Text shaping & layout terms (3):** [Complex text layout](complex-text-layout.md) · [Reordering](reordering.md) · [Text shaping](text-shaping.md)

**Writing systems & script terms (28):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Font terms (8):** [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [GSUB](../fonts/gsub.md) · [Ligature](../fonts/ligature.md) · [OpenType](../fonts/opentype.md) · [OpenType features](../fonts/opentype-features.md)

**Text encoding & character terms (1):** [Unicode](../text-in-software/unicode.md)

</details>

### Further learning

* Foundations: [Why do I need a shaping engine? (HarfBuzz)](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)

## Cited sources

1. "If you give HarfBuzz a font and a string containing a sequence of Unicode codepoints, HarfBuzz selects and positions the corresponding glyphs from the font, applying all of the necessary layout rules and font features" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
2. "normally, a layout engine, toolkit, or other library will turn text into glyphs for you" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
3. "OpenType fonts contain a set of glyphs (that is, shapes to represent the letters, numbers, punctuation marks, and all other symbols)" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
4. "To decide, you need to analyze the whole string and determine the appropriate glyph for each character based on its position" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
5. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
6. "The shaping process is dependent on the input string, the active font, the script (or writing system) that the string is in, and the language that the string is in" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
7. GSUB "Contains information about glyph substitutions to handle single glyph substitution" and "multiple glyph substitution (ligatures)"; GPOS "Contains information about X and Y positioning of glyphs to handle" several kinds, among them "mark attachment" - OpenType Layout overview (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
8. "For many of the scripts supported in Unicode, these steps involve script-specific layout rules, including complex joining, reordering, and positioning behavior. Implementing these rules is the job of the shaping engine" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
9. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
10. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
11. The article, which explains "the Windows Unicode Script Processor (Uniscribe)", carries a note that it "describes the infrastructure in place prior to the DirectWrite platform that is now responsible for much of the text layout and display in Windows" - Windows glyph processing for OpenType fonts, part 1 (Microsoft) [https://learn.microsoft.com/en-us/typography/develop/processing-part1](https://learn.microsoft.com/en-us/typography/develop/processing-part1)
12. "You could use Uniscribe if you are writing Windows software; you could use CoreText on macOS; or you could use HarfBuzz" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
13. "HarfBuzz is used in Android, Chrome, ChromeOS, Firefox, Flutter, GNOME, GTK+, KDE, Qt, LibreOffice, OpenJDK, XeTeX, Adobe Photoshop, Illustrator, InDesign, Microsoft Edge, Amazon Kindle, PlayStation, Godot Engine, Unreal Engine, Figma, Canva, QuarkXPress, Scribus, smart TVs, car displays, and many other places" - HarfBuzz README, Users [https://github.com/harfbuzz/harfbuzz/blob/main/README.md](https://github.com/harfbuzz/harfbuzz/blob/main/README.md)
14. "HarfBuzz won't help you with line breaking, hyphenation, or justification. As mentioned above, HarfBuzz lays out the string along a single line of, notionally, infinite length" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
15. "The .notdef glyph is very important for providing the user feedback that a glyph is not found in the font" and "It is recommended that the shape of the .notdef glyph be either an empty rectangle" - Recommendations for OpenType Fonts, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
16. "Some legacy fonts may include a given character in the character map but lack the shaping information (e.g. OpenType layout tables or Graphite tables) necessary for correctly rendering text runs containing that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
17. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
