---
term: GSUB
slug: gsub
aliases:
  - Glyph Substitution table
keywords:
  - Glyph Substitution table
level: advanced
depth: core
summary: GSUB is the part of a font file that lists which glyphs to swap for other glyphs, and when.
related:
  - gpos
  - opentype
  - opentype-features
  - ligature
  - text-shaping
child_of: opentype
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'GSUB: Glyph Substitution Table (Microsoft)'
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/gsub
    type: code
  - title: Why do I need a shaping engine? (HarfBuzz)
    url: https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# GSUB

## Definition

GSUB is the part of a font file that lists which glyphs to swap for other glyphs, and when.<sup>1</sup>

GSUB is one of the parts of a font in the [OpenType](opentype.md) format, the most widely used one.<sup>2</sup> It is also one of the tools of [text shaping](../text-shaping-and-layout/text-shaping.md). Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes. A [shaping engine](../text-shaping-and-layout/shaping-engine.md), the software that does it, reads GSUB from the font.<sup>3</sup>

The name is short for Glyph Substitution. A [glyph](glyph.md) is one of the shapes stored in a [font](font.md), and substitution means swapping one thing for another.

### Why it matters in design systems

When you type a word, the glyphs on screen are not always the ones you would get by showing each [character](../text-in-software/character.md) on its own. Two characters can appear as one combined glyph, and a [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) can look different because of the symbol beside it.

| What is typed                                                                                                                                                                                                   | What appears                         | Why                                                                                                                                                        |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `f` then `i`                                                                                                                                                                                                    | One merged "fi" glyph, in many fonts | The pair looks tidier as one glyph. This swap is optional.<sup>4</sup>                                                                                     |
| The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters lam (ل) then alef (ا)                                                                                                   | لا                                   | Arabic writes this pair as one shape. This swap is required.<sup>5</sup>                                                                                   |
| The Arabic letters kāf ك, tāʾ ت and bāʾ ب                                                                                                                                                                       | كتب                                  | An Arabic letter has several forms, and the right one depends on its place in the word.<sup>6</sup>                                                        |
| The [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) consonant क, the [mark](../../language-terms/writing-systems-and-scripts/mark.md) that removes its vowel, then the consonant ष | क्ष                                  | Devanagari writes these two consonants as one merged shape, called a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md).<sup>7</sup> |

In each row, the software starts with one glyph for each character, then swaps some of those glyphs for others. The list of swaps has to be kept somewhere, and it is kept in the font, because every font has its own set of glyphs. GSUB is that list.

The font does not do the swapping. A font is a file, and a file does nothing by itself. The shaping engine reads the list and follows it.<sup>8</sup>

A swap can be small or large. The simplest kind replaces one glyph with one other glyph.<sup>9</sup> Another kind replaces several glyphs with a single glyph, and a glyph made that way is called a [ligature](ligature.md).<sup>10</sup> The "fi" glyph and the Arabic لا in the table are both ligatures.

Some swaps are required and some are optional. The font sorts its swaps into named groups, called [OpenType features](opentype-features.md). The group for required ligatures is applied without asking you, and tools are advised not to offer a switch for it.<sup>11</sup> The group for standard ligatures, which holds "fi", is switched on to begin with and can be switched off.<sup>12</sup>

GSUB only swaps glyphs. Two jobs that sit close to it belong somewhere else:

* **Moving a glyph**, such as setting a mark above a symbol, is the job of a second list in the font, called [GPOS](gpos.md).<sup>13</sup>
* **Changing the order of glyphs**, as Devanagari does when a [vowel mark](../../language-terms/writing-systems-and-scripts/matra.md) appears before the consonant it follows, is done by the shaping engine and is not meant to be stored in an OpenType font.<sup>14</sup>

Swapping also leaves the stored text alone. The text is still saved as the same characters, and only the glyphs shown for them change.<sup>15</sup>

All of this matters when you choose a font, because the swaps come from the font itself.<sup>16</sup> A font can have a glyph for every character of a [script](../../language-terms/writing-systems-and-scripts/script.md) and still lack the swaps that script needs. Then the text can appear with the wrong glyphs, and Arabic letters can stand apart instead of [joining](../../language-terms/writing-systems-and-scripts/joining.md). [Font coverage](font-coverage.md) explains how to test for that.

***

## References

**Parent:** [OpenType](opentype.md)

**Also called:**

* Glyph Substitution Table: the full name in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)

### Related terms and mentions

<details>

<summary>To test a font: which swaps does your text need? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): needs a swap for lam and alef, and others for the letters that connect, so test a word that has both
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge, as in Devanagari. When the font lacks the swap, they do not merge
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): consonants merge into new shapes. Test a word with a merge, because the consonants one by one can all look right
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect. They are swapped for the shapes that fit their place in the word, and without the swaps they can stand apart
* [Ligature](ligature.md): one glyph that stands for two or more characters. It is made by a swap, and some are required and others are a style choice
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. In Devanagari, a mark that removes a vowel can lead to a swap
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Some need many swaps and others only a few, so test each script you support
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A swap can change its shape because of the symbol beside it

</details>

<details>

<summary>To find who does what: is it the font or the software? (7)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The stored characters stay the same after a swap, so searching and copying still use them
* [Font](font.md): the file that holds the shapes and the list of swaps. Each font has its own list, so a new font can change which characters appear as one shape
* [Font coverage](font-coverage.md): the characters a font has shapes for. A font can cover every character and lack the swaps, and the page on font coverage says how to test for both
* [Glyph](glyph.md): the shape a font holds for a character. A swap can only use glyphs that are in the same font
* [OpenType features](opentype-features.md): named groups of instructions. A designer can switch some of the groups on or off, and the swaps in them with it
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that reads the list and makes the swaps. A tool without it shows the unswapped shapes
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the whole step of picking and placing shapes. The swaps are one part of it

</details>

<details>

<summary>To fix a shape in the wrong place: is a swap the cause? (3)</summary>

* [GPOS](gpos.md): the part of a font that says where glyphs go. When a glyph is the one you expect and its position is wrong, look here
* [Matra](../../language-terms/writing-systems-and-scripts/matra.md): a vowel mark. When one is on the wrong side of its consonant, the cause is usually the software, and not a swap in the font
* [Reordering](../text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. The software does it, and fonts are told not to try

</details>

<details>

<summary>Backlinks: 9 pages that link to GSUB</summary>

**Font terms (6):** [Font coverage](font-coverage.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [Ligature](ligature.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md)

**Text shaping & layout terms (2):** [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Character](../text-in-software/character.md)

</details>

### Further learning

* Code & specs: [GSUB: Glyph Substitution Table (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
* Foundations: [Why do I need a shaping engine? (HarfBuzz)](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)

## Cited sources

1. "The Glyph Substitution (GSUB) table provides data for substitution of glyphs for appropriate rendering of scripts, such as cursively-connecting forms in Arabic script, or for advanced typographic effects, such as ligatures" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
2. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
3. "Apply OpenType GSUB font features to get the correct glyph shape" - Developing OpenType Fonts for Devanagari Script (Microsoft), Shaping Engine [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
4. "In other language systems, glyph substitutes are aesthetic options for the user, such as the use of ligature glyphs in the English language" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
5. "The Arabic character lam followed by alef will always form a ligated lam-alef form. This ligated form is a requirement of the script’s shaping" - Registered features, p-t: 'rlig', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
6. "in the Arabic script, the glyph shape that depicts a particular character varies according to its position in a word or text string" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
7. "Using the 'akhn' feature, Ka + halant + Ssa is substituted with the KaSsa ligature" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
8. "The GSUB table provides a way to describe such substitutions, enabling applications to apply such substitutions during text layout and rendering to achieve desired results" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
9. Lookup type 1, Single: "Replace one glyph with one glyph" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
10. Lookup type 4, Ligature: "Replace multiple glyphs with one glyph" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
11. "UI suggestion: Control of this feature should not generally be exposed to the user" - Registered features, p-t: 'rlig', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
12. "This feature serves a critical function in some contexts and should be active by default", and "Discretionary feature: can be applied to glyph runs based on document markup, user control or other application criteria" - Registered features, k-o: 'liga', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
13. GPOS "Contains information about X and Y positioning of glyphs to handle single glyph adjustment, adjustment of paired glyphs, cursive attachment, mark attachment, and contextual glyph positioning" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
14. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" "If a font developer attempted to encode such reordering information in an OpenType font, they would need to add a huge number of many-to-many glyph mappings to cover the general algorithms that a shaping engine will use" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
15. "The backing string of Unicode characters is not changed; only the visual presentation is changed" - Windows glyph processing for OpenType fonts, part 1 (Microsoft) [https://learn.microsoft.com/en-us/typography/develop/processing-part1](https://learn.microsoft.com/en-us/typography/develop/processing-part1)
16. "All the information controlling the substitution and relative positioning of glyphs during glyph processing is contained within the font itself" - Windows glyph processing for OpenType fonts, part 1 (Microsoft) [https://learn.microsoft.com/en-us/typography/develop/processing-part1](https://learn.microsoft.com/en-us/typography/develop/processing-part1)
