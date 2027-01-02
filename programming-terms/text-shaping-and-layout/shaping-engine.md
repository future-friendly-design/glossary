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
updated: 2027-01-02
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

[Text shaping](text-shaping.md) is the name of the job, and the shaping engine is what does it. A shaping engine is built into the software you already use, such as a browser, a design tool or an operating system, so you do not normally install it or open it.<sup>2</sup>

For example, here is the same job in three [scripts](../../language-terms/writing-systems-and-scripts/script.md). A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md):

| What is stored | What the reader should see | What the shaping engine did |
| --- | --- | --- |
| "c", "a", "t" | cat | Chose one shape for each letter, and placed them from left to right |
| The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters ك, then ت, then ب | كتب | Chose the [joined](../../language-terms/writing-systems-and-scripts/joining.md) form of each letter. Most Arabic letters change shape with their place in the word<sup>3</sup> |
| The consonant क (k) in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the script of Hindi, then a [mark](../../language-terms/writing-systems-and-scripts/mark.md) for the vowel "i" | कि | Moved the vowel mark to the left of the consonant<sup>4</sup> |

The engine needs four things: the stored [characters](../text-in-software/character.md), the [font](../fonts/font.md), the script and the language.<sup>5</sup> The font holds the shapes, called [glyphs](../fonts/glyph.md). An [OpenType](../fonts/opentype.md) font, the most common kind, also holds instructions: [GSUB](../fonts/gsub.md) says which glyphs to swap, and [GPOS](../fonts/gpos.md) says where to place them. The engine follows these, and brings rules of its own for many scripts.<sup>6</sup> Moving the vowel mark, which is called [reordering](reordering.md), is one of its own rules. People who make fonts for Devanagari are told to leave it to the engine.<sup>7</sup>

A program can also show text with no shaping engine. Then it only places one shape after another. This can happen without a warning. Pillow, a free tool that writes text into images, looks for an engine on the computer. On our Mac it found none, and no error appeared.<sup>8</sup>

So a wrong word has different causes, and what you see is a first sign:

| What you see | What it usually means |
| --- | --- |
| Empty boxes | No font that the software tried has a shape for the character.<sup>9</sup> The page on [font coverage](../fonts/font-coverage.md) says what to do |
| Arabic letters that stand apart, in the right order | Extra [letter spacing](../../design-terms/typography/letter-spacing.md), or a style on only some of the letters: set the spacing to zero, and give the whole word one style. If the letters still stand apart, it is usually a font without the instructions,<sup>10</sup> or software without shaping. The three questions in step 4 on the page about GSUB find out which |
| The letters of one Arabic word in the wrong order, from left to right | If they stand apart: the software. The part that works out the direction is missing, and an engine such as HarfBuzz does not do that job.<sup>11</sup> If they connect: somebody may have typed the word backwards<sup>12</sup> |
| A vowel mark in Devanagari on the wrong side of its consonant | The software, because the font is not meant to move it. Or somebody typed the mark in the wrong place. The page on reordering has a test that tells the two apart |

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a shaping engine is part of the tools that show your text, and is related to your fonts and to the scripts of your languages. It matters because the best font cannot help in a tool that does not shape the text. So your team has to decide what a tool has to show before you buy it or build on it. Then people can read their language in everything that you make with it.

Say your product is in English, Arabic and Hindi, and your team wants to buy a tool that makes images for social media, with a headline on each one. The seller says: "We support all languages." The designer asks for a trial, types the Hindi word हिन्दी, and saves the image. The tall mark belongs at the very start, and in the image it stands after the first consonant. The font is not the cause, so another font does not repair it.

Before you buy, take four steps. If you have the tool already, start at step 2:

1. **Ask the seller.** The person who buys the tool sends these questions:
   * Does the tool shape the text in the finished file too, and not only while you type?
   * Which shaping engine does it use? HarfBuzz is a common answer: Chrome, Firefox, Figma, LibreOffice and Adobe InDesign use it, say its makers.<sup>13</sup> DirectWrite on Windows<sup>14</sup> and CoreText on a Mac<sup>15</sup> are two others. The name shows that the seller knows the subject. It does not replace step 2.
   * Who has checked the text in each of our languages? Can that person read the language?
   * How do we set the text to run from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md)? The page on [complex text layout](complex-text-layout.md) has three lines that test this.
   * Can we use our own fonts?
   * If a word is wrong, who repairs it, and where do we report it?
2. **Try these words.** The designer copies them from the table into the tool, in the [Noto fonts](../fonts/noto-fonts.md) of the picture: Noto Sans for each script, and Noto Serif Tibetan. If you cannot choose these fonts there, use one that the tool has for the script. A wrong word can then also come from that font, so ask the seller which of the two it is. For a script that runs from right to left, such as Arabic, the designer also puts in the three lines from step 2 on the page about complex text layout, because a single word does not show the order of a whole line. That page says what is right. Then the designer compares the words in the finished file with the picture. The rings show where to look:<sup>16</sup>

<figure><img src="../../.gitbook/assets/shaping-engine-test-words.png" alt="Seven words, each shown twice: when the tool shapes the text, and when it does not. Without shaping, the letters of the two Arabic words stand apart and in the opposite order, and small marks pile up in the second word. In the first Hindi word, the tall mark stands after the first letter, and a small slanted mark hangs below. In the second Hindi word, a whole letter takes the place of the small hook on top. In the Tamil word, the round mark stands on the right. In the Thai word, two marks run into each other. In the Tibetan word, the curved mark is on the second letter, and the small letter below is under the last one. Orange rings are around these places."><figcaption><p>From top to bottom, the seven words of the table, in Noto fonts. Left: Chrome 159. Right: Pillow 11.3, with a setting that does not shape. December 2026.</p></figcaption></figure>

| Word | When the tool shapes it |
| --- | --- |
| Arabic: سلام ("peace") | The letters connect, except the last one |
| Arabic: العَرَبِيَّة ("Arabic") | Each small mark is clear of the letters and of the other marks. Some tools connect the letters and still fail here<sup>17</sup> |
| Hindi: हिन्दी ("Hindi") | A tall mark stands at the very start. The small slanted mark under the word, in a ring in the right half of the picture, is not there |
| Hindi: मार्च ("March") | A small hook stands on top, at the end |
| [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md): மே ("May") | The mark with two loops stands on the left |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md): ที่นี่ ("here") | Two marks stand above each letter, one over the other |
| [Tibetan](../../language-terms/writing-systems-and-scripts/tibetan-script.md): བོད་སྐད ("Tibetan") | The curved mark is on the first letter, and the small letter below is under ས, the third one. The dot in the middle is not a letter |

3. **Ask somebody who reads the language.** You can compare shapes, and only a reader can say that a word is right. They add words of their own, because no list tests everything. Also show them a text of three lines, as in step 3 on the page about text shaping, because a tool can show every word correctly and then cut one in two at the end of a line. For a script that is not in the table, this person writes the list.
4. **Decide for each script.** The tool passes when every word is right in the finished file, and the reader says yes to the text of three lines. For a script that runs from right to left, the three lines for the direction have to be right there too. These seven words test the tool, and not your own font: the pages on GSUB and GPOS have words for that in Arabic, Hindi, Vietnamese and Yoruba. For Thai, use ที่นี่ again, and ปี ("year"). In both, each mark has to stay clear of the other marks and of the tall strokes, and the mark in ปี may not hang far out on the left.<sup>18</sup> Then ask the reader. For another script, somebody who reads the language writes the list. If a word or a line is wrong, tell the seller, with a picture of it, a picture of the right one, and the name of the font. For the direction, first look at the setting, as the page on complex text layout says. Until it is repaired, use another tool for this language, and write that in the guidelines of the design system.

If your own team builds the tool, such as the code that makes the picture beside a shared link, the developer adds a shaping engine, such as HarfBuzz, and tries the same words on the server too, the computer that makes the finished images. As with Pillow, the engine can be there on one computer and missing on another.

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

<summary>To test your tools: what should each one show? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most of its letters connect. In a tool that does not shape text, all of them stand apart
* [Design system](../../design-terms/design-system.md): names the tools that your team may use for each script. The best font cannot help in a tool without a shaping engine
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the vowel mark in कि belongs on the left. A tool that does not shape text shows it on the right
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect and change shape with their place in the word. The engine chooses the form by looking at the letters beside each one
* [Language](../../language-terms/linguistics/language.md): test a word from each one in every tool, because different tools can use different engines
* [Letter spacing](../../design-terms/typography/letter-spacing.md): a change to the space between all the characters. In some tools it pulls connected letters apart, so set it to zero before you test a font or a tool
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Check that the engine puts each mark with the symbol it belongs to
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. An engine can shape one script correctly and another one wrongly

</details>

<details>

<summary>To read the test words: what does each script need from the engine? (4)</summary>

* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of Arabic and Hebrew. Another part of the software works it out, so ask the seller about it too
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): the engine moves some vowel marks to the left of their consonant
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): the engine places one mark above another. A word with only one mark on each consonant can look right without shaping
* [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md): the engine builds stacks of consonants. Without it, the lower part of a stack can slide under the next letter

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
3. "To decide, you need to analyze the whole string and determine the appropriate glyph for each character based on its position" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
4. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
5. "The shaping process is dependent on the input string, the active font, the script (or writing system) that the string is in, and the language that the string is in" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
6. "For many of the scripts supported in Unicode, these steps involve script-specific layout rules, including complex joining, reordering, and positioning behavior. Implementing these rules is the job of the shaping engine" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
7. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
8. "Raqm layout is recommended for all non-English text", and when it is not available, "basic layout will be used" - ImageFont module, Pillow documentation [https://pillow.readthedocs.io/en/latest/reference/ImageFont.html](https://pillow.readthedocs.io/en/latest/reference/ImageFont.html). In our test in December 2026, Pillow 11.3 on a Mac did not find Raqm, used its basic layout, and gave no error
9. "The .notdef glyph is very important for providing the user feedback that a glyph is not found in the font" and "It is recommended that the shape of the .notdef glyph be either an empty rectangle" - Recommendations for OpenType Fonts, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
10. "Some legacy fonts may include a given character in the character map but lack the shaping information (e.g. OpenType layout tables or Graphite tables) necessary for correctly rendering text runs containing that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
11. "HarfBuzz won't help you with bidirectionality" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
12. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: سلام with its letters stored in the opposite order. The letters connect to each other, in new shapes
13. "HarfBuzz is used in Android, Chrome, ChromeOS, Firefox, Flutter, GNOME, GTK+, KDE, Qt, LibreOffice, OpenJDK, XeTeX, Adobe Photoshop, Illustrator, InDesign, Microsoft Edge, Amazon Kindle, PlayStation, Godot Engine, Unreal Engine, Figma, Canva, QuarkXPress, Scribus, smart TVs, car displays, and many other places" - HarfBuzz README, read on 30 December 2026 [https://github.com/harfbuzz/harfbuzz/blob/main/README.md](https://github.com/harfbuzz/harfbuzz/blob/main/README.md)
14. "Language-guided script itemization, number substitution, and glyph shaping ensure that text in any script has the correct layout and rendering" - Introducing DirectWrite (Microsoft) [https://learn.microsoft.com/en-us/windows/win32/directwrite/introducing-directwrite](https://learn.microsoft.com/en-us/windows/win32/directwrite/introducing-directwrite)
15. "You could use Uniscribe if you are writing Windows software; you could use CoreText on macOS; or you could use HarfBuzz" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
16. Our own test, December 2026. Correct: Chrome 159 and Firefox 162 on a Mac, in Noto fonts. Without shaping: Pillow 11.3 with its basic layout, in the same fonts. The Thai word สวัสดี ("hello") looked right without shaping, so it is no test. The names of Hindi and Tibetan and the months are from the Unicode data collection CLDR, version of December 2026 [https://github.com/unicode-org/cldr/tree/main/common/main](https://github.com/unicode-org/cldr/tree/main/common/main)
17. Our own test, December 2026: we put the ready-made connected shapes of Noto Sans Arabic into Pillow 11.3 by hand, in the order of the screen, with no shaping engine. سلام looked right. In العَرَبِيَّة, two marks touched each other, and one ran into the dot of its letter
18. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with copies of Noto Sans Thai. Without GSUB and GPOS, the two marks in ที่นี่ ran into each other. Without GSUB alone, they did not, and the mark in ปี hung out on the left. Without GPOS alone, all marks were in place. "ปี" is in the Unicode data collection CLDR [https://github.com/unicode-org/cldr/blob/main/common/main/th.xml](https://github.com/unicode-org/cldr/blob/main/common/main/th.xml)
