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
status: voice-passed
version_added: 0.1
updated: 2026-10-13T00:00:00.000Z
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

[Text shaping](text-shaping.md) is the name of the job, and the shaping engine is what does it. It is built into the software you already use, such as a browser, a design tool or an operating system, so you never install it or open it.<sup>2</sup>

### Why it matters in design systems

Press a key and a letter appears on screen at once, so it looks as if nothing happens in between. In fact, a lot happens.

Text is stored as [characters](../text-in-software/character.md), and each character is saved as a number. A [font](../fonts/font.md) is a file of shapes, and each shape is called a [glyph](../fonts/glyph.md).<sup>3</sup> Software has to get from the stored numbers to the right glyphs and then work out where each glyph sits. The part of the software that does this is the shaping engine.

For a lot of English text the job looks easy: one character, one glyph, each placed to the right of the last. Other writing asks for more. A [script](../../language-terms/writing-systems-and-scripts/script.md) is the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and rules a [language](../../language-terms/linguistics/language.md) is written with, and for many scripts the job takes real work. Here is the same job in three scripts:

| What is stored                                                                                                                                                                        | What the reader should see | What the shaping engine did                                                                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `c`, `a`, `t`                                                                                                                                                                         | `cat`                      | Chose one glyph for each character and placed them left to right.                                                                                                           |
| The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters kāf ك, tāʾ ت and bāʾ ب                                                                        | كتب                        | Chose the [joined](../../language-terms/writing-systems-and-scripts/joining.md) form of each letter. An Arabic letter changes shape with its place in the word.<sup>4</sup> |
| The [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) consonant क, then the vowel [mark](../../language-terms/writing-systems-and-scripts/mark.md) for "i" | कि                         | Moved the vowel mark to the left of the consonant, although it is stored after it.<sup>5</sup>                                                                              |

A shaping engine needs two things to do this: the text and a font. The font carries more than glyphs. It also carries instructions, such as "when these two glyphs meet, use this one combined glyph instead" and "place this mark this far above that symbol".<sup>6</sup> The font holds the instructions, and the shaping engine follows them.

The shaping engine also brings rules of its own, a set for each script.<sup>7</sup> Moving the Devanagari vowel mark in the table above is one of those rules. With the most widely used kind of font, it is not stored in the font at all, and the font should not even try to do that [reordering](reordering.md), because the shaping engine does it.<sup>8</sup>

Now that the idea is in place, here are the names that go with it. The most widely used font format is called [OpenType](../fonts/opentype.md).<sup>9</sup> An OpenType font keeps its instructions in two parts: [GSUB](../fonts/gsub.md) lists the glyphs to swap, and [GPOS](../fonts/gpos.md) lists where to place them. The shaping engines have names too. On Windows, much of this work is now done by a text system called DirectWrite, which followed an earlier one called Uniscribe.<sup>10</sup> On macOS it is CoreText.<sup>11</sup> HarfBuzz is another, used in Firefox, in Chrome, in LibreOffice (a free office suite) and in design tools such as Figma and Adobe InDesign.<sup>12</sup>

Shaping is not everything that happens to text on its way to the screen. HarfBuzz, for example, works on one line at a time and leaves the decision of where a line breaks to other software.<sup>13</sup>

This is why the right font is necessary but not enough. A font with every glyph and every instruction still depends on software that follows them. If a tool sets glyphs side by side without shaping them, Arabic comes out as separate letters and the Devanagari vowel mark lands on the wrong side, even though the font had everything needed.

That gives you a way to tell two failures apart. Empty boxes mean the font has no glyph for the character, which is a [font coverage](../fonts/font-coverage.md) problem.<sup>14</sup> Separate Arabic letters, or a mark on the wrong side, mean the glyphs were there and nothing shaped them. And because different tools can use different shaping engines, check your text in every tool your team uses, not only in the browser.

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Character](../text-in-software/character.md) · [Complex text layout](complex-text-layout.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [GSUB](../fonts/gsub.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ligature](../fonts/ligature.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Matra](../../language-terms/writing-systems-and-scripts/matra.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [OpenType](../fonts/opentype.md) · [OpenType features](../fonts/opentype-features.md) · [Reordering](reordering.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text shaping](text-shaping.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Text shaping & layout terms](./)

### Further reading

* Foundations: [Why do I need a shaping engine? (HarfBuzz)](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)

### Sources

1. "If you give HarfBuzz a font and a string containing a sequence of Unicode codepoints, HarfBuzz selects and positions the corresponding glyphs from the font, applying all of the necessary layout rules and font features" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
2. "normally, a layout engine, toolkit, or other library will turn text into glyphs for you" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
3. "OpenType fonts contain a set of glyphs (that is, shapes to represent the letters, numbers, punctuation marks, and all other symbols)" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
4. "To decide, you need to analyze the whole string and determine the appropriate glyph for each character based on its position" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
5. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
6. GSUB "Contains information about glyph substitutions to handle single glyph substitution" and "multiple glyph substitution (ligatures)"; GPOS "Contains information about X and Y positioning of glyphs to handle" several kinds, among them "mark attachment" - OpenType Layout overview (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
7. "For many of the scripts supported in Unicode, these steps involve script-specific layout rules, including complex joining, reordering, and positioning behavior. Implementing these rules is the job of the shaping engine" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
8. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
9. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
10. The article, which explains "the Windows Unicode Script Processor (Uniscribe)", carries a note that it "describes the infrastructure in place prior to the DirectWrite platform that is now responsible for much of the text layout and display in Windows" - Windows glyph processing for OpenType fonts, part 1 (Microsoft) [https://learn.microsoft.com/en-us/typography/develop/processing-part1](https://learn.microsoft.com/en-us/typography/develop/processing-part1)
11. "You could use Uniscribe if you are writing Windows software; you could use CoreText on macOS; or you could use HarfBuzz" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
12. "HarfBuzz is used in Android, Chrome, ChromeOS, Firefox, Flutter, GNOME, GTK+, KDE, Qt, LibreOffice, OpenJDK, XeTeX, Adobe Photoshop, Illustrator, InDesign, Microsoft Edge, Amazon Kindle, PlayStation, Godot Engine, Unreal Engine, Figma, Canva, QuarkXPress, Scribus, smart TVs, car displays, and many other places" - HarfBuzz README, Users [https://github.com/harfbuzz/harfbuzz/blob/main/README.md](https://github.com/harfbuzz/harfbuzz/blob/main/README.md)
13. "HarfBuzz won't help you with line breaking, hyphenation, or justification. As mentioned above, HarfBuzz lays out the string along a single line of, notionally, infinite length" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
14. "The .notdef glyph is very important for providing the user feedback that a glyph is not found in the font" and "It is recommended that the shape of the .notdef glyph be either an empty rectangle" - Recommendations for OpenType Fonts, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
