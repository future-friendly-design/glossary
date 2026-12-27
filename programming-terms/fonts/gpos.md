---
term: GPOS
slug: gpos
aliases:
  - Glyph Positioning table
keywords:
  - Glyph Positioning table
level: advanced
depth: core
summary: GPOS is the part of a font file that tells software where to place each glyph in relation to the glyphs around it.
related:
  - gsub
  - opentype
  - opentype-features
  - text-shaping
child_of: opentype
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: 'GPOS: Glyph Positioning Table (Microsoft)'
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/gpos
    type: code
  - title: Why do I need a shaping engine? (HarfBuzz)
    url: https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# GPOS

## Definition

GPOS is the part of a font file that tells software where to place each glyph in relation to the glyphs around it.<sup>1</sup>

GPOS is one of the parts of a font in the [OpenType](opentype.md) format, the most widely used one.<sup>2</sup> It is also one of the tools of [text shaping](../text-shaping-and-layout/text-shaping.md). Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes. A [shaping engine](../text-shaping-and-layout/shaping-engine.md), the software that does it, reads GPOS from the font.<sup>3</sup>

The name is short for Glyph Positioning. A [glyph](glyph.md) is one of the shapes stored in a [font](font.md).

### Why it matters in design systems

Choosing a font for a [design system](../../design-terms/design-system.md) usually means choosing its GPOS too, and that affects where [marks](../../language-terms/writing-systems-and-scripts/mark.md), the [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) that attach to other symbols, sit in the labels. With the wrong choice, marks can float, collide or pile up, even when the font has a glyph for each of them. If somebody changes the font in a [text style](../../design-terms/design-systems/text-style.md), the text properties that a team sets once and reuses, the marks in that text can move. When the mark is a separate glyph, the measurements for placing it should come from the font. An OpenType font usually keeps them in its GPOS. A font can have glyphs for the marks of a [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages, and still lack the measurements for placing them.

In a [language](../../language-terms/linguistics/language.md) that uses many marks, a mark in the wrong place can make a word hard to read or change what it says.<sup>4</sup> In Yoruba, no single [character](../text-in-software/character.md) holds ẹ́, a letter with one mark above it and one below, so software usually has to place at least one of its marks, with measurements from the font.<sup>5</sup>

You cannot edit GPOS in a design tool. What you can do is choose fonts with care and test them, because the placing information comes from the font itself.<sup>6</sup> So test a font with real words that carry marks, in each tool your team uses. Include a letter that has no ready-made character, such as ẹ́. Then ask someone who reads the script whether the marks sit where they should.

Every symbol you see on screen has been put in an exact spot. Often the rule is simple. Place a glyph, move along by its width, and place the next one.<sup>7</sup>

That simple rule is not enough for a lot of writing:

| What needs placing                                                                                      | Example                                                                                                                                                                                             | When it is not placed well                                                                                                               |
| ------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Two letters whose shapes leave a gap between them                                                       | `A` next to `V`                                                                                                                                                                                     | The pair looks too far apart. Closing the gap is called [kerning](../../design-terms/typography/kerning.md).<sup>8</sup> |
| A mark that belongs above or below a symbol | The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) vowel marks in `بَ` (ba), `بِ` (bi), `بُ` (bu)                                                                      | The mark sits too high, too low, or on top of the symbol.<sup>9</sup>                                                    |
| A mark that sits on another mark                                                                        | The Vietnamese ế in Tiếng Việt, where a [tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md), which shows the tone of the syllable, sits on top of a mark that changes the vowel | In a font that builds ế from separate parts, the two marks can overlap.<sup>10</sup>                                          |

The measurements for this are kept in the font, because they depend on the font's own glyphs. The right spot for a mark depends on the height and width of the symbol it belongs to.<sup>11</sup> GPOS is where an OpenType font usually keeps those measurements.

The font does not place anything. A font is a file, and the placing is done by the shaping engine, which reads GPOS and follows it. It does this after any glyphs have been swapped for others, so that it is placing the final glyphs.<sup>12</sup> Those swaps are listed in a second part of the font, called [GSUB](gsub.md). GSUB says which glyphs. GPOS says where they go.

Kerning is a refinement that gives better typographic quality,<sup>13</sup> and in a design tool you can often switch it off. Placing marks is different, because the word itself can depend on it.

The [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) needs its marks placed too. In Latin, [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) or [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) text, Microsoft's guide for font makers has the shaping engine place each separate [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) on its base letter in this way.<sup>14</sup> The base letter is the letter that the accent belongs to, such as the e in é.

***

## References

**Parent:** [OpenType](opentype.md)

**Also called:**

* Glyph Positioning Table: the full name in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)

### Related terms and mentions

<details>

<summary>To add a language: does its text have marks to place? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its vowel marks sit above or below a letter. Test a word with those marks, and not only the plain letters
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): an accent can be stored apart from its letter, so test a Cyrillic word that is stored that way
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): as in Latin, an accent can be stored apart from its letter, so test a Greek word that is stored that way
* [Language](../../language-terms/linguistics/language.md): a mark in the wrong place can make another word, so ask somebody who reads the language to check
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): it has accents to place when they are stored apart from their letters, so do not test only the scripts that are known for their marks
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. A font can have shapes for a script's marks, and no measurements for placing them

</details>

<details>

<summary>To test a word: is each part in the right place? (8)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. One character can hold é with its accent, and a font may have one ready-made shape for it, so also test a letter with no character of its own, such as ẹ́
* [Design system](../../design-terms/design-system.md): its font is in the labels of many components, so test words with marks before you choose one, and write down which words to test when it changes
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark that changes a sound or a meaning. When it is stored as a separate character, the font needs measurements to place it
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. An old font can have kerning and no GPOS, so good kerning does not prove that marks are placed well
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. When marks float, collide or pile up, the font may lack the measurements for them
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The place for a mark depends on the height and the width of the symbol it belongs to
* [Text style](../../design-terms/design-systems/text-style.md): text properties that a team sets once and reuses. When its font changes, test words with marks again, because the new font has other measurements for placing them
* [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md): a mark that shows the tone of a syllable. In Vietnamese it can sit on top of another mark, and in some fonts the two can overlap

</details>

<details>

<summary>To find who does what: is it the font or the software? (7)</summary>

* [Font](font.md): the file that holds the shapes and the measurements. Another font has other measurements, so test the marks again after a change
* [Font coverage](font-coverage.md): the characters a font has shapes for. It can include every mark, and the measurements can still be missing
* [Glyph](glyph.md): the shape a font holds for a character. The measurements depend on the glyphs of one font, so they do not fit another font
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. The swaps come first, and then software places the final glyphs
* [OpenType features](opentype-features.md): named groups of instructions. The one called `kern` controls the kerning, and you can switch it off
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that reads the measurements and places the glyphs. When a mark is wrong in one tool only, look at the tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the whole step of picking and placing shapes. The placing is the last part of it

</details>

<details>

<summary>Backlinks: 7 pages that link to GPOS</summary>

**Font terms (4):** [Font coverage](font-coverage.md) · [GSUB](gsub.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md)

**Typography (1):** [Kerning](../../design-terms/typography/kerning.md)

**Text shaping & layout terms (2):** [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [GPOS: Glyph Positioning Table (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
* Foundations: [Why do I need a shaping engine? (HarfBuzz)](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)

## Cited sources

1. "The Glyph Positioning table (GPOS) provides precise control over glyph placement for sophisticated text layout and rendering in each script and language system that a font supports" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
2. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
3. "Apply OpenType GPOS features to position glyphs or marks" - Developing OpenType Fonts for Devanagari Script (Microsoft), Shaping Engine [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
4. "These writing systems require controlled placement of all marks in relation to one another for legibility and linguistic accuracy" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
5. "{ẹ́}", in the list of characters commonly used to write Yoruba (`exemplarCharacters`), where the braces hold a letter that is stored as more than one character - Unicode CLDR, release 49.1, language data for Yoruba [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml)
6. "All the information controlling the substitution and relative positioning of glyphs during glyph processing is contained within the font itself" - Windows glyph processing for OpenType fonts, part 1 (Microsoft) [https://learn.microsoft.com/en-us/typography/develop/processing-part1](https://learn.microsoft.com/en-us/typography/develop/processing-part1)
7. "For some writing systems (or scripts) and languages, the process is simple, requiring the shaper to do little more than advance the horizontal position forward by the correct amount for each successive glyph" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
8. "A pair adjustment positions two glyphs with respect to one another. Kerning is an example of pair adjustment" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
9. "A mark-to-base attachment positions combining marks with respect to base glyphs, as when positioning vowels, diacritical marks, or tone marks in Arabic, Hebrew, and Vietnamese" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
10. "A mark-to-mark attachment positions one mark relative to another, as when positioning tone marks with respect to vowel diacritical marks in Vietnamese" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
11. "exactly where you should draw the breve depends on the height and width of the preceding zhe glyph. To find the right position, you need to consult the table inside the font (the GPOS table) that contains positioning information" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
12. "Using positioning information in the GPOS table and baseline offset information in the BASE table, the client then positions the glyphs" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
13. "Apply feature 'kern' to provide pair kerning between base glyphs requiring adjustment for better typographical quality" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
14. "Apply feature 'mark' to position diacritic glyphs to the base glyph" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
