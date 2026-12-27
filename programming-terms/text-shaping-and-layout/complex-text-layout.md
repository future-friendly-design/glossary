---
term: Complex text layout
slug: complex-text-layout
aliases:
  - CTL
  - complex script
  - complex script rendering
keywords:
  - CTL
  - complex script
  - complex script rendering
level: advanced
depth: deep
summary: >-
  Complex text layout is a name for text shaping in the scripts where shaping
  has the most to do.
related:
  - text-shaping
  - reordering
  - stacking-script
  - bidirectional-text
  - matra
child_of: text-shaping
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Shaping concepts (HarfBuzz)
    url: https://harfbuzz.github.io/shaping-concepts.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Complex text layout

## Definition

Complex text layout is a name for text shaping in the scripts where shaping has the most to do.<sup>1</sup> In those scripts, the right shape or position of a [character](../text-in-software/character.md) depends on the characters around it, or characters appear in a different order from the one they are stored in.<sup>2</sup>

It is not a separate step from [text shaping](text-shaping.md). Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes.

It is often shortened to CTL. A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and rules used to write one or more [languages](../../language-terms/linguistics/language.md), and the scripts that need this extra work are often called complex scripts. [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) and [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) are three of them.<sup>3</sup>

### Why it matters in design systems

Type an English word and each letter appears as you press its key. The first letter sits at the left, the next one to its right, and no letter has to change because of the one beside it. The letters can appear in the same order they are stored.<sup>4</sup>

Many scripts do not work this way, because what appears on screen depends on the neighbours. This glossary does not cover every script or every behaviour, so here are four to start with. Select a linked term to go to its glossary page.

| What happens                                                                                                    | Example                                                                                  | Glossary term                                                            |
| --------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Letters take a joined form                                                                                      | The Arabic letters kāf ك, tāʾ ت and bāʾ ب appear as كتب<sup>5</sup>                      | [Joining](../../language-terms/writing-systems-and-scripts/joining.md)   |
| Two letters become one shape                                                                                    | The Arabic letters lam (ل) and alef (ا) appear as لا<sup>6</sup>                         | [Ligature](../fonts/ligature.md)                                         |
| Consonants merge                                                                                                | The Devanagari consonants क and ष, with no vowel between them, appear as क्ष<sup>7</sup> | [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) |
| A [mark](../../language-terms/writing-systems-and-scripts/mark.md) stored after its consonant appears before it | In the Devanagari कि, the vowel mark is stored after क and shown to its left<sup>8</sup> | [Reordering](reordering.md)                                              |

Displaying text like this takes two things working together. The [font](../fonts/font.md) is a file of shapes, and each shape is called a [glyph](../fonts/glyph.md). The font has to contain the extra glyphs, and instructions for when to use them. The software has to contain a [shaping engine](shaping-engine.md), the part that reads those instructions and applies the rules of the script.<sup>9</sup> So when a team adds a language such as Arabic or Hindi, choosing the font is only half of the work. Each tool that shows the text has to be tested too.

The word "complex" describes the work the software has to do, and says nothing about how hard a script is to read or to write. The comparison behind the word is with English written in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), which one widely used code library, [ICU](../internationalization-and-localization/icu.md), describes as the least complex script to display.<sup>10</sup>

"Not complex" does not mean "no work", either. English text is shaped too. Some pairs of letters are moved closer together, which is called [kerning](../../design-terms/typography/kerning.md), and where a Latin letter carries an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md), the accent has to be placed on it.<sup>11</sup>

You will meet more than one name for this idea:

* **Complex Text Layout (CTL)** is the name used in LibreOffice, a free office suite, where it is a setting you switch on for certain languages.<sup>12</sup>
* **Complex text** and **complex scripts** are the words used in ICU's documentation for its layout engine, which has since been removed.<sup>13</sup>
* **Complex script** is the term in Microsoft's guidance for font makers, which calls every other script a standard script.<sup>14</sup>

The lists behind these names do not match exactly. LibreOffice counts writing from right to left as one reason to call a language CTL.<sup>15</sup> So in LibreOffice the name also covers direction, which is a separate job from shaping. Microsoft's test is narrower: a script is complex if it needs reordering or contextual analysis, which means working out a shape from its neighbours.<sup>16</sup>

### Common mistake

Treating right-to-left as the test. A team builds "RTL support", sees Arabic start from the right edge, and counts the script as done. But direction and shaping are two separate jobs, and a shaping engine such as HarfBuzz does not sort out mixed-direction text at all.<sup>17</sup> So Arabic can run the correct way and still come out as separate letters. It fails the other way round too: Devanagari is written from [left to right](../../language-terms/writing-systems-and-scripts/left-to-right.md), like English, and still needs this work.<sup>18</sup> Check the direction and the shaping as two separate things. This glossary covers direction on its own pages: [text direction](../../language-terms/writing-systems-and-scripts/text-direction.md), [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) and [bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md).

### In practice

* **Test one real word for each behaviour.** The table above is a test plan. Pick a word that joins, a word with a required ligature, a word with a conjunct and a word with a reordered mark, and put them into every tool your text passes through: the design tool, the browser, and anything that produces a PDF or an image. If you do not read the script, ask someone who does, because broken text can look fine to a person who cannot read it.
* **Keep letter spacing at zero for scripts that join.** Extra space can pull joined symbols apart, depending on the tool, and readers of the Arabic script expect connected letters to stay connected.<sup>19</sup> If your [design system](../../design-terms/design-system.md) has [letter spacing](../../design-terms/typography/letter-spacing.md) [tokens](../../design-terms/design-token.md), give them the value zero for these scripts. Do not space out ordinary words in Devanagari either, because the bar along the top of a word breaks wherever space is added.<sup>20</sup>
* **Look for more than one font setting in office tools.** LibreOffice keeps one font setting for text in the Latin script, one for Chinese, Japanese and Korean, and one for complex text layout.<sup>21</sup> When you build templates, set your [brand](../../design-terms/design-tokens/brand.md) font in the first, and in the last a font that covers the script with complex text layout that you need, such as Arabic.

***

## References

**Parent:** [Text shaping](text-shaping.md)

**Also called:**

* CTL: the short name in [LibreOffice](https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html), a free office suite. There, it can also cover writing from right to left
* Complex script: a common word for a script that needs this work, as in the [HarfBuzz manual](https://harfbuzz.github.io/shaping-concepts.html)

### Related terms and mentions

<details>

<summary>To plan for a script: does it need this work? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): yes. Letters connect and change shape, and the text also runs from right to left, so test two things
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): yes, although it runs from left to right like English
* [Language](../../language-terms/linguistics/language.md): check the script that each of your languages is written in, because the script decides how much of this work there is
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): no. "Complex" means complex beside English in this script, and Latin text still goes through shaping
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. "Complex" is about the work for software, and not about how hard the script is to read
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In these scripts, its shape or its place can depend on the symbols beside it
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): yes. Marks have to be placed above and below the consonants

</details>

<details>

<summary>To write a test plan: which words do you try? (5)</summary>

* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge. Try a word that has one, in every tool
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect. Try a word whose letters all have to connect, such as كتب in Arabic
* [Ligature](../fonts/ligature.md): one shape that stands for two or more characters. Try a word with a required one, such as lam and alef in Arabic
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Try a word with marks, and look at where each one sits
* [Reordering](reordering.md): showing symbols in a different order from the stored one. Try a word with a vowel mark that has to appear before its consonant

</details>

<details>

<summary>To find out why it fails: is it the text, the font or the tool? (5)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The stored characters can be right while the shapes on screen are wrong, so do not retype them first
* [Font](../fonts/font.md): the file that holds the shapes. It needs extra shapes for these scripts, and instructions for when to use them
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. Its page has a table that helps you tell missing shapes from missing instructions
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. These scripts often need more than one for a character
* [Shaping engine](shaping-engine.md): the software that does this work. Without one, the font's instructions are not used

</details>

<details>

<summary>To set up a design system for these scripts: what do you set, and what do you test? (4)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): in LibreOffice, the brand's font goes in the font setting for Latin text. It may not cover these scripts, so choose a font that does in the setting for complex text layout
* [Design system](../../design-terms/design-system.md): list the tools your team uses, and test each script in every one
* [Design token](../../design-terms/design-token.md): a design decision with a name. In a theme for Arabic, a token for letter spacing can have the value zero
* [Letter spacing](../../design-terms/typography/letter-spacing.md): the space between all the characters. Keep it at zero for scripts that connect, because it can pull connected letters apart

</details>

<details>

<summary>To keep other jobs apart: what is not part of this work? (5)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text with two directions in one line. Test it on its own, because another part of the software puts the directions in order
* [ICU](../internationalization-and-localization/icu.md): a collection of code for text in many languages. It once had an engine for this work, which has been removed, so older advice may be out of date
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): a direction of writing. It does not tell you that a script is simple: Devanagari runs this way
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. When Arabic starts from the right edge, only the direction is done
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): which way a script runs. Check it as well as the shaping, because one can be right and the other wrong

</details>

<details>

<summary>To compare with English: which part of the work happens there too? (2)</summary>

* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark that changes a sound or a meaning. In a Latin word, software may have to place it on its letter
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. English text gets it too, so "not complex" does not mean "no work"

</details>

<details>

<summary>Backlinks: 41 pages that link to Complex text layout</summary>

**Text shaping & layout terms (3):** [Reordering](reordering.md) · [Shaping engine](shaping-engine.md) · [Text shaping](text-shaping.md)

**Writing systems & script terms (37):** [Abjad](../../language-terms/writing-systems-and-scripts/abjad.md) · [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Matra](../../language-terms/writing-systems-and-scripts/matra.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tsheg](../../language-terms/writing-systems-and-scripts/tsheg.md) · [Virama](../../language-terms/writing-systems-and-scripts/virama.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Font terms (1):** [Font coverage](../fonts/font-coverage.md)

</details>

### Further learning

* Foundations: [Shaping concepts (HarfBuzz)](https://harfbuzz.github.io/shaping-concepts.html)

## Cited sources

1. "for other scripts (often unceremoniously called complex scripts), any combination of several shaping operations may be required, and the rules for how and when they are applied vary from script to script" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
2. "In this document, "standard" refers to any non-complex script, that is, any script that does not require re-ordering or contextual analysis" - Developing OpenType Fonts for Standard Scripts (Microsoft), Introduction [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
3. "Examples of complex scripts are the Indic scripts (for example, Devanagari, Tamil, Telugu, and Gujarati), Thai, and Arabic" - Layout Engine, ICU Documentation [https://unicode-org.github.io/icu/userguide/layoutengine/](https://unicode-org.github.io/icu/userguide/layoutengine/)
4. "Using the Latin script, characters can be displayed from left to right in the order that they are stored in memory" - Layout Engine, ICU Documentation [https://unicode-org.github.io/icu/userguide/layoutengine/](https://unicode-org.github.io/icu/userguide/layoutengine/)
5. "To decide, you need to analyze the whole string and determine the appropriate glyph for each character based on its position" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
6. "When supported by the style of the font, lam-alef ligatures are considered obligatory" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
7. "a fully ligated conjunct K.SSA, in which the components are no longer distinct" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
9. "HarfBuzz and other shaping engines implement these rules" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
10. "The Latin script, which is the most commonly used script among software developers, is also the least complex script to display especially when it is used to write English" - Layout Engine, ICU Documentation [https://unicode-org.github.io/icu/userguide/layoutengine/](https://unicode-org.github.io/icu/userguide/layoutengine/)
11. "Apply feature 'kern' to provide pair kerning between base glyphs requiring adjustment for better typographical quality" and "Apply feature 'mark' to position diacritic glyphs to the base glyph" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
12. "Currently, LibreOffice supports Hindi, Thai, Hebrew, and Arabic as CTL languages" and "Enable CTL support using" - General Glossary: Complex Text Layout (CTL), LibreOffice Help [https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html](https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html)
13. "We refer to these scripts as “complex scripts” and to text written in these scripts as “complex text.”" and "The ICU Line LayoutEngine has been removed in ICU 58" - Layout Engine, ICU Documentation [https://unicode-org.github.io/icu/userguide/layoutengine/](https://unicode-org.github.io/icu/userguide/layoutengine/)
14. "In this document, "standard" refers to any non-complex script, that is, any script that does not require re-ordering or contextual analysis" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
15. "Languages with complex text layout may have some or all of the following features", one of which is "The text direction is from right to left" - General Glossary: Complex Text Layout (CTL), LibreOffice Help [https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html](https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html)
16. "Standard Script - Any non-complex script; any script that does not require re-ordering or contextual analysis in the shaping process" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
17. "HarfBuzz won't help you with bidirectionality" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
18. Of the scripts of South Asia: "With minor historical exceptions, they are written from left to right" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
19. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
20. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
21. "you can change the formatting for the following font types", which are "Western text font - Latin character sets", "Asian text font - Chinese, Japanese, or Korean character sets" and "Complex text layout font - right-to-left text direction" - Font, LibreOffice Help [https://help.libreoffice.org/latest/en-US/text/shared/01/05020100.html](https://help.libreoffice.org/latest/en-US/text/shared/01/05020100.html)
