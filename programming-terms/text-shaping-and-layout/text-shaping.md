---
term: Text shaping
slug: text-shaping
aliases:
  - shaping
keywords:
  - shaping
level: intermediate
depth: deep
summary: >-
  Text shaping is the step in which software picks the right shapes from a font
  for a piece of text and decides where each one goes, before the text appears
  on a screen.
related:
  - shaping-engine
  - complex-text-layout
  - gsub
  - gpos
  - opentype
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: Shaping Across Element Boundaries, CSS Text Module Level 3 (W3C)
    url: https://www.w3.org/TR/css-text-3/#boundary-shaping
    type: code
  - title: What is HarfBuzz? (HarfBuzz)
    url: https://harfbuzz.github.io/what-is-harfbuzz.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Text shaping

## Definition

Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes, before the text appears on a screen.<sup>1</sup>

It starts from text stored as [Unicode](../text-in-software/unicode.md) [characters](../text-in-software/character.md), where each character is saved as a number, and it ends with shapes from the font in the right places.<sup>2</sup> Text in every script goes through this step.<sup>3</sup> Text shaping is the name of the job. The software that does the job is called a [shaping engine](shaping-engine.md).

The instructions for the job come from two places. An [OpenType](../fonts/opentype.md) font, the most common kind,<sup>4</sup> holds two lists of them: [GSUB](../fonts/gsub.md), for which shapes to swap for other shapes,<sup>5</sup> and [GPOS](../fonts/gpos.md), for where to place them.<sup>6</sup> The shaping engine also follows rules of its own, such as [reordering](reordering.md) some [symbols](../../language-terms/writing-systems-and-scripts/symbol.md), so they appear in a different order from the one they are stored in.<sup>7</sup> One result of shaping can be a [ligature](../fonts/ligature.md), a single shape that stands for several characters. In the scripts where shaping has the most to do, the same job is also called [complex text layout](complex-text-layout.md).<sup>8</sup>

### Why it matters in design systems

Text on a screen looks like a row of finished symbols, but it is stored as characters. The shapes are kept somewhere else, in a [font](../fonts/font.md), where each shape is called a [glyph](../fonts/glyph.md).<sup>9</sup> Shaping connects the two.

How much work that takes depends on the [script](../../language-terms/writing-systems-and-scripts/script.md), which is the set of symbols and rules a [language](../../language-terms/linguistics/language.md) is written with. For some scripts, shaping is little more than setting one glyph after another. For others there is a lot to work out.<sup>10</sup>

This glossary does not cover every script, so here are four to start with. Select a linked term to go to its glossary page.

| What is stored                                                                                                                                                  | What the reader should see | What shaping did                                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters kāf ك, tāʾ ت and bāʾ ب                                                  | كتب                        | Chose a form of each letter that connects to the letters beside it. This is called [joining](../../language-terms/writing-systems-and-scripts/joining.md).<sup>11</sup>                                                                       |
| The [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) consonants ส, ว, ส and ด, with one vowel mark stored after ว and another after ด    | สวัสดี                     | Placed each vowel mark above its consonant. A [mark](../../language-terms/writing-systems-and-scripts/mark.md) is a symbol that attaches to another symbol.<sup>12</sup>                                                                      |
| Five [Tibetan](../../language-terms/writing-systems-and-scripts/tibetan-script.md) characters: the consonants ra, ga and ya, a vowel mark, then the consonant ད | རྒྱུད                      | Built one stack from the first three consonants, with ra on top, ga in the middle and ya below, and set the vowel mark under it. This is called [stacking](../../language-terms/writing-systems-and-scripts/stacking-script.md).<sup>13</sup> |
| The [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) consonant क, then the vowel mark for "i"                                       | कि                         | Moved the vowel mark to the left of the consonant, although it is stored after it. This is called reordering.<sup>14</sup>                                                                                                                    |

In all four rows the stored characters were already correct. Shaping changed three things: which glyphs were chosen, where they sit, and in the last row the order they appear in.

The font holds the instructions for the first two. The third, the order, is a rule of the shaping engine, and an OpenType font is not meant to do it.<sup>15</sup>

Shaping is also not the only thing that happens to text on its way to the screen. Mixing [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) and [left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md) writing in one line, which is called [bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md), is a different job. So is deciding where a line ends. A shaping engine such as HarfBuzz leaves both to other software.<sup>16</sup>

For your work, this means correct text needs three things at once: the right characters, a font with the glyphs and instructions the script needs, and software that shapes. A [design system](../../design-terms/design-system.md) can name the font. It cannot supply the shaping, because that belongs to each tool the text passes through. So treat a script as supported only in the tools where a person who reads it has seen it shaped correctly.

### Common mistake

Working out how much room text needs by counting its characters. A character limit on a form field, or a rule that cuts a label off after 20 characters, assumes that each character becomes one glyph of about the same width. Shaping does not work that way. Two characters can become one glyph, and one character can need different glyphs in different places.<sup>17</sup> The Thai word in the table shows the effect: it is stored as six characters, but only four of them take up room along the line. Its two vowel marks sit above their consonants and add no width of their own.<sup>18</sup> Size a [component](../../design-terms/component.md) from real words, shaped in the real font, in each language you support.

### In practice

* **Say which language the text is in.** Shaping uses the script and the language of the text, as well as the characters and the font.<sup>19</sup> Languages that share a script can expect different shapes for the same character. Some [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) letters, for example, can appear one way in Russian and another way in Bulgarian.<sup>20</sup> The picture below this point shows four of them, в, г, д and т, in one font. On the web, the browser reads the language marked on the content and uses it when it chooses and places glyphs.<sup>21</sup> So mark the language of every piece of text with a [language tag](../internationalization-and-localization/language-tag.md), a short code that names the language, including a single name or quotation in another language.

<figure><img src="../../.gitbook/assets/language-code-changes-letter-shapes.png" alt="The Cyrillic letters в, г, д and т in two rows, and all four change. Marked as Russian, they look like small capital letters. Marked as Bulgarian, в is a tall letter with two loops, г is like a backwards s, д is like the Latin g, and т is like the Latin m."><figcaption><p>The same four letters in the same font, Commissioner, with two language codes. Tested in Chrome 159 and Firefox 162 on a Mac, December 2026.</p></figcaption></figure>

* **Keep a word in one piece.** A shaping engine such as HarfBuzz works on one stretch of text at a time. A change of font, font size, script, language or direction inside the text starts a new stretch, and each stretch is shaped by itself.<sup>22</sup> The rules for web pages add that shaping must be broken where a border, or space added around part of the text (padding or a margin), comes between two symbols.<sup>23</sup> A change that leaves the glyphs alone, such as an underline, must not break shaping on a web page.<sup>24</sup> So if you give part of a word its own font, or put a border or padding around it, symbols that should connect across that point can come apart. Try the design on a word in a script that joins before you approve it.
* **Be careful with effects that move symbols one at a time.** An animation that brings symbols in one by one, or a heading set along a curve, may treat each symbol as a separate piece. But the right form of an Arabic letter can only be chosen by looking at the letters around it.<sup>25</sup> And when text follows a curve, each glyph is usually turned by itself, so glyphs that were designed to connect may no longer meet.<sup>26</sup> Before you approve an effect like this, try it on an Arabic word, and ask a person who reads Arabic whether the letters still connect.

***

## References

**Also called:**

* Shaping: the short name, as in the [HarfBuzz manual](https://harfbuzz.github.io/what-is-harfbuzz.html). HarfBuzz is software that does this job

### Related terms and mentions

<details>

<summary>To find out why a word looks broken when no character is missing: what can cause it? (7)</summary>

* [Fallback font](../fonts/fallback-font.md): another font that software uses for part of the text. When the font changes halfway through a word, the two parts are shaped separately, so symbols that should connect may stand apart
* [Font](../fonts/font.md): the file that holds the shapes and some of the instructions for shaping. When a font lacks the instructions for Arabic, its letters can stand apart
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. Its page has a table that helps you tell a font that lacks shapes from a font that lacks instructions
* [Font subsetting](../fonts/font-subsetting.md): making a smaller copy of a font file. The cut can remove instructions for shaping, and every character still appears
* [Language tag](../internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Browsers use it to choose glyphs, so without it a character can appear in the form of another language
* [Shaping engine](shaping-engine.md): the software that does the shaping. Different tools can use different ones, so a word can be right in one tool and broken in another
* [Tracking](../../design-terms/typography/tracking.md): extra space between characters, also called letter spacing. In some tools it pulls the connected letters of Arabic apart, so keep it at zero for scripts like Arabic

</details>

<details>

<summary>To test a word: what should correct shaping look like? (6)</summary>

* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge, as in Devanagari. Which ones merge depends on the font and the language, so ask somebody who reads the language
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect and change shape with their place in the word, as in Arabic. Some never connect to the next letter, so a gap can be correct
* [Ligature](../fonts/ligature.md): one shape that stands for two or more characters. Arabic needs one for lam and alef, and the "fi" in English is optional
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Check that each mark is with the symbol it belongs to, and does not overlap another mark
* [Reordering](reordering.md): showing symbols in a different order from the stored one. A vowel mark that is typed second and appears first can be correct, so do not retype it
* [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md): a script that builds stacks of consonants. When the consonants of one stack stand in a row, the stack was not built

</details>

<details>

<summary>To add a language: how much shaping does its script need? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a lot. A letter has up to four basic forms, and more in some styles, and software chooses one by looking at the letters beside it
* [Complex text layout](complex-text-layout.md): a name for text shaping in the scripts that need the most of it. It is not an extra step, but LibreOffice has a setting with this name
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): little. Some letters have another form in Bulgarian than in Russian, so mark the language of the text
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): a lot. Consonants can merge, and one vowel mark moves to the left of its consonant, so test a word with a merge and a word with that mark
* [Language](../../language-terms/linguistics/language.md): two languages can share a script and expect different shapes for the same character, so test each language
* [Script](../../language-terms/writing-systems-and-scripts/script.md): the symbols and rules a language is written with. Text in every script is shaped, and the script decides how much work that is
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): software has to place marks above and below the consonants. It almost never changes the order, because a vowel on the left is stored first
* [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md): software has to build stacks of consonants and place vowel marks above and below them, so test a word with a tall stack

</details>

<details>

<summary>To talk to a developer: which part does which job? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Shaping starts from the stored characters, and does not change them
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. Shaping ends with a list of glyphs, and a position for each one
* [GPOS](../fonts/gpos.md): the part of a font that says where glyphs go, such as a mark above or below a symbol
* [GSUB](../fonts/gsub.md): the part of a font that lists which glyphs to swap, such as the joined forms of an Arabic letter
* [OpenType](../fonts/opentype.md): the most widely used format for font files. It has a place for shaping instructions, and a font can still leave them out
* [OpenType features](../fonts/opentype-features.md): named groups of the instructions in a font. The ones a script needs are applied by the software, so you may not find them in the menu of a design tool
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Shaping can give the same symbol another shape, because of the symbols beside it
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Text can be stored correctly and still be shaped wrongly

</details>

<details>

<summary>To check the text direction: what does shaping leave to other software? (3)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text with two directions in one line. Putting its parts in order is a separate job, so test it as well as the shaping
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): the direction of English, and of Devanagari too. So a script that runs this way can still need a lot of shaping
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of Arabic and Hebrew. Arabic text can start from the right and still be shown as separate letters

</details>

<details>

<summary>To design with shaped text: what do you have to check yourself? (3)</summary>

* [Component](../../design-terms/component.md): a reusable part of an interface, such as a button. Size it with real words in the real font, because the number of characters does not tell you how wide a word is
* [Design system](../../design-terms/design-system.md): can name a font for each script. It cannot supply the shaping, so write down in which tools a reader has checked each script
* [Grapheme cluster](../text-in-software/grapheme-cluster.md): roughly what a reader sees as one character. Shaping can show several stored characters as one shape, and a limit on characters can still split them

</details>

<details>

<summary>Backlinks: 53 pages that link to Text shaping</summary>

**Text shaping & layout terms (3):** [Complex text layout](complex-text-layout.md) · [Reordering](reordering.md) · [Shaping engine](shaping-engine.md)

**Writing systems & script terms (34):** [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Virama](../../language-terms/writing-systems-and-scripts/virama.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (6):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md)

**Font terms (9):** [Fallback font](../fonts/fallback-font.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [GSUB](../fonts/gsub.md) · [Ligature](../fonts/ligature.md) · [OpenType](../fonts/opentype.md) · [Tofu](../fonts/tofu.md)

**Text encoding & character terms (1):** [Unicode](../text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Shaping Across Element Boundaries, CSS Text Module Level 3 (W3C)](https://www.w3.org/TR/css-text-3/#boundary-shaping)
* Foundations: [What is HarfBuzz? (HarfBuzz)](https://harfbuzz.github.io/what-is-harfbuzz.html)

## Cited sources

1. "Text shaping is the process of transforming a sequence of Unicode codepoints that represent individual characters (letters, diacritics, tone marks, numbers, symbols, etc.) into the orthographically and linguistically correct two-dimensional layout of glyph shapes taken from a specified font" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
2. "Before a Unicode sequence can be rendered, the codepoints in the sequence must be mapped to the corresponding glyphs provided in the font, and those glyphs must be positioned correctly relative to each other" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
3. "correctly shaping a text run in any script may still involve Unicode normalization, ligature substitutions, mark positioning, kerning, and applying other font features" - Script-specific shaping, HarfBuzz Manual [https://harfbuzz.github.io/script-specific-shaping.html](https://harfbuzz.github.io/script-specific-shaping.html)
4. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
5. "Using information in the GSUB table, the client modifies the resulting glyph sequence, substituting positional or vertical glyphs, ligatures, or other alternatives as appropriate" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
6. "Apply OpenType GPOS features to position glyphs or marks" - Developing OpenType Fonts for Devanagari Script (Microsoft), Shaping Engine [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
7. "Reorder the characters as necessary" - Developing OpenType Fonts for Devanagari Script (Microsoft), Shaping Engine [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
8. SVG text supports "complex text layout where: there is not always a one-to-one correspondence between characters and glyphs, characters may change shape depending on location (e.g. Arabic), and characters may be reordered or combined depending on context (e.g. Devanagari)" - Scalable Vector Graphics (SVG) 2, Chapter 11: Text (W3C) [https://www.w3.org/TR/SVG2/text.html](https://www.w3.org/TR/SVG2/text.html)
9. "Glyphs represent the shapes that characters can have when they are rendered or displayed" and "A repertoire of glyphs makes up a font" - The Unicode Standard, Version 18.0, Chapter 2: General Structure [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
10. "For some writing systems (or scripts) and languages, the process is simple, requiring the shaper to do little more than advance the horizontal position forward by the correct amount for each successive glyph. But, for other scripts (often unceremoniously called complex scripts), any combination of several shaping operations may be required" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
11. "The Arabic script is cursive, even in its printed form (see Figure 9-1). As a result, the same letter may be written in different forms depending on how it joins with its neighbors" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
12. "the Thai combining marks above (U+0E31, U+0E34..U+0E37, U+0E47..U+0E4E) should be displayed outward from the base character they modify, in the order in which they appear in the text" - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
13. "The base consonant can be written singly or it can have other consonants added above or below it to make a vertically "stacked" letter", and of the vowel marks "one is written below" - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
14. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
15. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
16. "HarfBuzz won't help you with bidirectionality" and "HarfBuzz won't help you with line breaking, hyphenation, or justification" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
17. "glyphs and characters do not strictly correspond one-to-one. For example, a user might type two characters, which might be better represented with a single ligature glyph. Conversely, the same character might take different forms at the beginning, middle, or end of a word" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
18. Nonspacing Mark: "It generally does not consume space along the visual baseline in and of itself" - Unicode Glossary [https://www.unicode.org/glossary/#nonspacing\_mark](https://www.unicode.org/glossary/#nonspacing_mark)
19. "The shaping process is dependent on the input string, the active font, the script (or writing system) that the string is in, and the language that the string is in" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
20. "Many languages share a common script, but the shape of certain letters can vary across those languages. For example, certain Cyrillic letters have different shapes in Russian text than in Bulgarian" - CSS Fonts Module Level 3, section 6.2 (W3C) [https://www.w3.org/TR/css-fonts-3/#language-specific-support](https://www.w3.org/TR/css-fonts-3/#language-specific-support)
21. "user agents are required to infer the OpenType language system from the content language and use that when selecting and positioning glyphs using an OpenType font" - CSS Fonts Module Level 3, section 6.2 (W3C) [https://www.w3.org/TR/css-fonts-3/#language-specific-support](https://www.w3.org/TR/css-fonts-3/#language-specific-support)
22. "if you change the font, font size, script, language, or direction within your string, then you will need to shape each run independently and output them independently" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
23. "Text shaping must be broken at inline box boundaries when any of the following are true", the first of which is "Any of margin/border/padding separating the two typographic character units in the inline axis is non-zero" - CSS Text Module Level 3, section 7.3 (W3C) [https://www.w3.org/TR/css-text-3/#boundary-shaping](https://www.w3.org/TR/css-text-3/#boundary-shaping)
24. "Text shaping must not be broken across inline box boundaries when there is no effective change in formatting, or if the only formatting changes do not affect the glyphs (as in applying text decoration)" - CSS Text Module Level 3, section 7.3 (W3C) [https://www.w3.org/TR/css-text-3/#boundary-shaping](https://www.w3.org/TR/css-text-3/#boundary-shaping)
25. "To decide, you need to analyze the whole string and determine the appropriate glyph for each character based on its position" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
26. "Typically, supplemental rotation, scaling and translation transformations are done for each glyph to be rendered. As a result, with align, fonts where the glyphs are designed to be connected (e.g., cursive fonts), the connections may not align properly when text is rendered along a path" - Scalable Vector Graphics (SVG) 1.1 (Second Edition), Chapter 10: Text (W3C) [https://www.w3.org/TR/SVG11/text.html#TextPathElementMethodAttribute](https://www.w3.org/TR/SVG11/text.html#TextPathElementMethodAttribute)
