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
updated: 2027-01-02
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

It is not a separate step from [text shaping](text-shaping.md). Text shaping is the step in which software picks the right shapes from a [font](../fonts/font.md) for a piece of text and decides where each one goes.

The name "complex text layout" is often shortened to CTL. A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). The scripts that need the most shaping are often called complex scripts. [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) and [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) are three of them.<sup>3</sup>

Text shaping is the job, in every script. Complex text layout is a name for the same job in some scripts, and in some tools it is also the name of a setting. In such a tool, that setting often stands beside the one for the [direction](../../language-terms/writing-systems-and-scripts/text-direction.md) of the text, so [In your tools and code](#in-your-tools-and-code) shows how to set that too.

These are four things that can happen in such a script. This glossary does not cover every script or every behaviour. Select a linked term to read more:

| What happens | Example | Glossary term |
| --- | --- | --- |
| Letters connect | In كتب, the Arabic letters ك and ت and ب connect<sup>4</sup> | [Joining](../../language-terms/writing-systems-and-scripts/joining.md) |
| Two letters become one shape | In لا, the Arabic letters ل and ا are one shape<sup>5</sup> | [Ligature](../fonts/ligature.md) |
| Consonants merge | The Devanagari consonants क and ष appear as क्ष, when a [virama](../../language-terms/writing-systems-and-scripts/virama.md) is stored between them. This mark removes the vowel that the first one has of its own<sup>6</sup> | [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) |
| A [mark](../../language-terms/writing-systems-and-scripts/mark.md) appears before the consonant it is stored after | The vowel mark in the Devanagari कि<sup>7</sup> | [Reordering](reordering.md) |

Thai needs something else: sometimes one mark has to stand on top of another. The page on text shaping shows this.

"Complex" is about the work for the software. It says nothing about how hard a script is to read or to write. The word compares these scripts with the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), above all with English.<sup>8</sup> English text is shaped too, and usually needs less work.

The name does not mean the same everywhere:

* **In LibreOffice,** a free office suite, it is a setting. It is for Hindi, Thai, [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) and Arabic, and it also covers writing from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md).<sup>9</sup>
* **In Microsoft's guides for font makers,** a script is complex when its symbols change their order, or change their shape because of their neighbours.<sup>10</sup> Another page by Microsoft, for developers, names direction too<sup>11</sup>

So when a seller says "we support complex scripts", ask which ones, and whether they mean the direction too. A good answer names your scripts, and shows you a finished file in each one.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), complex text layout is part of the settings of the tools that show your text, and is related to text shaping, to the scripts of your languages and to their text direction. It matters because some tools need a setting, or another version, before they are ready for the shapes and the direction of these scripts. A team that works in English never sees that something is missing. So your team has to decide which settings each tool needs before text in such a script goes into it. Then people get a brochure, a slide or a form that they can read.

Say your team makes a brochure in Adobe InDesign, and it needs an Arabic version. The designer pastes the Arabic text, and looks for the button that makes a paragraph run from right to left. It is not there. Adobe's help page says why: this needs the Middle Eastern or North African version of InDesign.<sup>12</sup> So the designer installs that version first, and only then pastes the text.

Then the team takes three steps:

1. **Write the settings beside each tool,** in the guidelines of the design system. [In your tools and code](#in-your-tools-and-code) shows what to set in common tools. The person who uses the tool most does this. Say who has to install or switch on what.
2. **Test the direction with three mixed lines.** Paste each one into the tool, without the quotation marks, in a text box of its own. For Hebrew, put שלום in the place of سلام. This page is in English, so the first two stand in the wrong order here. You can still copy them, because the stored order is right.
   * "سلام Figma 2026!", with the direction set to right to left. It has to look like the box marked "Correct" in the picture below the steps.<sup>13</sup>
   * "Figma سلام 2026!", also set to right to left. From the right end to the left, it has Figma, then the Arabic word, then 2026, then the exclamation mark.
   * "Say سلام to Figma!", set to left to right. "Say" has to stand at the left end, and the exclamation mark at the right end.

   Do not look only at the edge: a line can stand at the right edge and still run from left to right. If a line is wrong:
   * **Only the second line is wrong:** look at the setting again. Somebody may have lined up the text on the right, and not set the direction. If the direction is set, the tool probably goes by the first letter, and not by your setting. Then an Arabic text that starts with an English name goes wrong, so show this line to the seller, or to the developer of your own product.
   * **Only the third line is wrong:** the tool probably turns every line that has Arabic in it. Show it to the same person.
   * **The first line looks like the box marked "Wrong":** it still runs from left to right. Look at the setting again. If it is on, show the line to the seller, or to the developer of your own product.
   * **Another order:** the tool has another problem, so show it to the seller.
3. **Test the shapes too.** The page on [shaping engines](shaping-engine.md) has seven words, with a picture. Ask somebody who reads the language to look at both results.

<figure><img src="../../.gitbook/assets/complex-text-layout-mixed-line.png" alt="The same line in two text boxes. Correct, right to left: the Arabic word stands at the right edge, then Figma 2026 to its left, and the exclamation mark at the left end. Wrong, left to right: the Arabic word stands at the left edge, and the exclamation mark at the right end."><figcaption><p>The line "سلام Figma 2026!" ("Peace, Figma 2026!") on a web page, with the direction set and not set. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

### In your tools and code

This is what the makers' own pages say about writing from right to left. We read them in December 2026 and January 2027. We tested only the setting for a web page, in a browser:

| Tool | What to set |
| --- | --- |
| Figma, a design tool | Set the alignment to right, because a text layer normally starts with left alignment. Figma usually finds the direction by itself. To change it, select the text, and open the main menu, Text, Text direction<sup>14</sup> |
| A web page | The developer writes `dir="rtl"` in the code of the page<sup>15</sup> |
| Adobe InDesign | The Middle Eastern or North African version. Then open the Paragraph panel. In its menu, select Adobe World-Ready Paragraph Composer, which is for these scripts,<sup>16</sup> and in the panel itself, the icon Right-to-Left Paragraph Direction |
| Microsoft 365, such as Word and PowerPoint, on Windows | Add a right-to-left language to the settings first. Then a button for the direction appears on the Home tab, under Paragraph.<sup>17</sup> On a Mac, look in the Format menu: Apple says that some apps have a command for the writing direction there, and some do not<sup>18</sup> |
| Apple Keynote | Add a right-to-left language to the languages of your Mac first. Then a button for the direction appears in the Format sidebar, under Text, Alignment<sup>19</sup> |
| LibreOffice | Since version 26.2, the settings for these scripts are always there.<sup>20</sup> In an older version, first switch on complex text layout, in the settings for languages. To write from right to left, press Ctrl+Shift+D, or Command+Shift+D on a Mac.<sup>21</sup> These scripts have a font setting of their own, under Format, Character, on a tab called Complex, so set a font for your script there too<sup>22</sup> |
| Adobe Acrobat, for forms and notes in a PDF | Works with Arabic and Hebrew on Windows. Switch on the right-to-left language options<sup>23</sup> |

**Is your tool not here,** such as a video editor? Search its help pages for "right-to-left". If you find nothing, ask the seller. The page on text shaping says what you can do when a video tool cannot show Arabic.

**Is your text in Hindi?** Hindi is written in Devanagari, which runs from left to right,<sup>24</sup> so leave the direction as it is. These two tools also have settings for Hindi:

* **Adobe InDesign:** select Adobe World-Ready Paragraph Composer, as for Arabic. It supports Hindi too.<sup>25</sup> If the menu does not have it, try the Middle Eastern version of InDesign.<sup>16</sup> It is the one for Arabic and Hebrew, and its interface is in English.<sup>26</sup>
* **LibreOffice:** set a font for Hindi in the same font setting as for Arabic. In a version before 26.2, switch on complex text layout first, for Hindi too.<sup>9</sup>

**Is your text in Thai?** Thai runs from left to right too. In LibreOffice, set a font for it in the same place as for Hindi.<sup>9</sup> For another tool, search its help pages for "Thai".

In every tool, test the shapes, as in step 3 above.

### Common mistake

**Treating right-to-left as the test.** A team builds "RTL support", sees Arabic start from the right edge, and counts the script as done. But direction and shaping are two separate jobs, and a shaping engine such as HarfBuzz does not sort out mixed-direction text at all.<sup>27</sup> So Arabic can start on the correct side and still come out as separate letters. The opposite mistake is to skip the test for a script that runs from [left to right](../../language-terms/writing-systems-and-scripts/left-to-right.md). Devanagari runs like English, and still needs this work.<sup>24</sup> Lines that mix two directions are called [bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md), and have a page of their own.

### In practice

* **Keep letter spacing at zero for scripts that connect.** Extra space can pull connected letters apart, depending on the tool.<sup>28</sup> A [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) is the styling for one context, such as a language. If your design system has [letter spacing](../../design-terms/typography/letter-spacing.md) [tokens](../../design-terms/design-token.md), named design decisions, give them the value zero in the theme for these languages. In Figma, make a text style with zero for them. Start at zero for Devanagari too, because the space can break the bar along the top of a word.<sup>29</sup> Hindi is sometimes spaced out on purpose, for example in decorative text.<sup>29</sup> The page on [letter spacing](../../design-terms/typography/letter-spacing.md#definition) says what to ask first.

***

## References

**Parent:** [Text shaping](text-shaping.md)

**Also called:**

* CTL: the short name in [LibreOffice](https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html), a free office suite. There, it can also cover writing from right to left
* Complex script: a common word for a script that needs this work, as in the [HarfBuzz manual](https://harfbuzz.github.io/shaping-concepts.html)

### Related terms and mentions

<details>

<summary>To plan for a script: does it need this work? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): yes. Letters connect and change shape, and the text also runs from right to left, so test two things
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): yes, although it runs from left to right like English
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): yes, when it is written with its vowel marks. Its letters do not connect. LibreOffice also counts it because it runs from right to left
* [Language](../../language-terms/linguistics/language.md): check the script that each of your languages is written in, because the script decides how much of this work there is
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): no. "Complex" means complex beside English in this script, and Latin text still goes through shaping
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. "Complex" is about the work for software, and not about how hard the script is to read
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In these scripts, its shape or its place can depend on the symbols beside it
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): yes. Marks have to be placed above and below the consonants

</details>

<details>

<summary>To write a test plan: which words do you try? (6)</summary>

* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge. Try a word that has one, in every tool
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect. Try more than one word, such as سلام and العَرَبِيَّة in Arabic, because one easy word can hide a gap
* [Ligature](../fonts/ligature.md): one shape that stands for two or more characters. Try a word with a required one, such as lam and alef in Arabic
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Try a word with marks, and look at where each one sits
* [Reordering](reordering.md): showing symbols in a different order from the stored one. Try a word with a vowel mark that has to appear before its consonant
* [Virama](../../language-terms/writing-systems-and-scripts/virama.md): a mark that removes the vowel of a consonant. Try हिन्दी, where it is stored after the न. If you can see it there, the font or the tool may lack something

</details>

<details>

<summary>To find out why it fails: is it the text, the font or the tool? (5)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The stored characters can be right while the shapes on screen are wrong, so do not retype them first
* [Font](../fonts/font.md): the file that holds the shapes. It needs extra shapes for these scripts, and instructions for when to use them
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. Its page shows how to find out whether a shape is missing. When none is, look for missing instructions
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. These scripts often need more than one for a character
* [Shaping engine](shaping-engine.md): the software that does this work. Without one, the font's instructions are not used

</details>

<details>

<summary>To set up a design system for these scripts: what do you set, and what do you test? (5)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): in LibreOffice, the brand's font goes in the font setting for Latin text. It may not cover these scripts, so choose a font that does in the setting for complex text layout
* [Design system](../../design-terms/design-system.md): list the tools your team uses, and test each script in every one
* [Design token](../../design-terms/design-token.md): a design decision with a name. In a theme for Arabic, a token for letter spacing can have the value zero
* [Letter spacing](../../design-terms/typography/letter-spacing.md): the space between the characters in a piece of text. Add none in scripts that connect, because added space can pull connected letters apart
* [Theme](../../design-terms/theme.md): the styling for one context, such as a language. In a theme for Arabic, the letter spacing can be zero

</details>

<details>

<summary>To keep other jobs apart: what is not part of this work? (5)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text with two directions in one line. Test it on its own, because another part of the software puts the directions in order
* [ICU](../internationalization-and-localization/icu.md): a collection of code for text in many languages. It once had an engine for this work, which has been removed, so older advice may be out of date
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): a direction of writing. It does not tell you that a script is simple: Devanagari runs this way
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. When Arabic starts from the right edge, only the direction is done
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): which way text runs. Check it as well as the shaping, because one can be right and the other wrong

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
4. "The Arabic script is cursive, even in its printed form (see Figure 9-1). As a result, the same letter may be written in different forms depending on how it joins with its neighbors" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
5. "When supported by the style of the font, lam-alef ligatures are considered obligatory" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
6. "a fully ligated conjunct K.SSA, in which the components are no longer distinct" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
7. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. "The Latin script, which is the most commonly used script among software developers, is also the least complex script to display especially when it is used to write English" - Layout Engine, ICU Documentation [https://unicode-org.github.io/icu/userguide/layoutengine/](https://unicode-org.github.io/icu/userguide/layoutengine/)
9. "Currently, LibreOffice supports Hindi, Thai, Hebrew, and Arabic as CTL languages" and "The text direction is from right to left" - General Glossary: Complex Text Layout (CTL), LibreOffice Help [https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html](https://help.libreoffice.org/latest/en-US/text/shared/00/00000005.html)
10. "Standard Script - Any non-complex script; any script that does not require re-ordering or contextual analysis in the shaping process" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
11. "Bidirectional rendering is handling of text that reads both left-to-right and right-to-left" is the first of the "properties that a complex script might have" - About Complex Scripts (Microsoft) [https://learn.microsoft.com/en-us/windows/win32/intl/about-complex-scripts](https://learn.microsoft.com/en-us/windows/win32/intl/about-complex-scripts)
12. "These features require the Middle Eastern or North African version of InDesign" - Control text direction in InDesign, Adobe Help, read on 30 December 2026 [https://helpx.adobe.com/indesign/desktop/language-and-proofing/arabic-and-hebrew/change-text-direction.html](https://helpx.adobe.com/indesign/desktop/language-and-proofing/arabic-and-hebrew/change-text-direction.html)
13. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac. With no direction set, the letters of سلام were connected and in the right order, and the line stood on the left with the ! on the right. With `dir="rtl"`, the line stood on the right with the ! on the left. In January 2027, in the same browsers, we tried "Figma سلام 2026!" too. With `dir="rtl"` both lines were right. With `dir="auto"`, which takes the direction from the first letter, only the line that starts with Arabic was right. "Say سلام to Figma!" was right with `dir="ltr"`, and wrong with `dir="rtl"`. With שלום, the results were the same
14. "By default, Figma automatically handles text direction based on language detection. However, you can override text direction with controls", in the menu "Text > Text direction", and "In Figma Design files, text layers default to left alignment" - Add right-to-left text, Figma Learn, read on 30 December 2026 [https://help.figma.com/hc/en-us/articles/4972283635863](https://help.figma.com/hc/en-us/articles/4972283635863)
15. "Add dir="rtl" to the html tag any time the overall document direction is right-to-left (RTL)" - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
16. "World-Ready composers let you create and edit text in Middle Eastern and other complex-script languages" and "To access full right-to-left and typographic support for these languages, install Hebrew or Arabic versions of InDesign" - Set up World-Ready composers for Arabic and Hebrew, Adobe Help, read on 1 January 2027 [https://helpx.adobe.com/indesign/desktop/language-and-proofing/arabic-and-hebrew/set-up-arabic-and-hebrew.html](https://helpx.adobe.com/indesign/desktop/language-and-proofing/arabic-and-hebrew/set-up-arabic-and-hebrew.html). We did not try it in InDesign
17. "this only appears if you have a right-to-left language enabled" - Using right-to-left languages in Office, Microsoft Support, read on 30 December 2026 [https://support.microsoft.com/en-US/office/languages/using-right-to-left-languages-in-office](https://support.microsoft.com/en-US/office/languages/using-right-to-left-languages-in-office)
18. "choose a writing direction command from the Format menu" and "Some apps may not offer the commands" - Change the direction of text as you type on Mac, Apple Support, read on 30 December 2026 [https://support.apple.com/guide/mac-help/change-direction-text-type-mac-mh21243/mac](https://support.apple.com/guide/mac-help/change-direction-text-type-mac-mh21243/mac)
19. "To use bidirectional text, you must have at least one right-to-left language in your device’s preferred language list" - Use bidirectional text in Keynote on Mac, Apple Support, read on 30 December 2026 [https://support.apple.com/guide/keynote/tanf8cbce81c/mac](https://support.apple.com/guide/keynote/tanf8cbce81c/mac)
20. "RTL/CTL and CJK editing features are now always shown" - LibreOffice 26.2 Release Notes, The Document Foundation, read on 1 January 2027 [https://wiki.documentfoundation.org/ReleaseNotes/26.2](https://wiki.documentfoundation.org/ReleaseNotes/26.2). We did not try it in LibreOffice
21. "To enable support for complex text layout and Asian character sets", select "the Enabled box in the corresponding area" - Font, LibreOffice Help, read on 30 December 2026 [https://help.libreoffice.org/latest/en-US/text/shared/01/05020100.html](https://help.libreoffice.org/latest/en-US/text/shared/01/05020100.html). "You can change the text writing direction directly by pressing one of the following key combinations", and the first pair will "switch to right-to-left text entry" - Languages Using Complex Text Layout, LibreOffice Help, read on 30 December 2026 [https://help.libreoffice.org/latest/en-US/text/shared/guide/ctl.html](https://help.libreoffice.org/latest/en-US/text/shared/guide/ctl.html)
22. "you can change the formatting for the following font types", which are "Western text font - Latin character sets", "Asian text font - Chinese, Japanese, or Korean character sets" and "Complex text layout font - right-to-left text direction", and "Choose Format - Character - Font tab" - Font, LibreOffice Help [https://help.libreoffice.org/latest/en-US/text/shared/01/05020100.html](https://help.libreoffice.org/latest/en-US/text/shared/01/05020100.html). The tab is called "Complex" - charnamepage.ui, source code of LibreOffice 26.2, read on 1 January 2027 [https://github.com/LibreOffice/core/blob/libreoffice-26-2/cui/uiconfig/ui/charnamepage.ui](https://github.com/LibreOffice/core/blob/libreoffice-26-2/cui/uiconfig/ui/charnamepage.ui)
23. "In Windows, Acrobat supports Arabic and Hebrew", and "You can use the right-to-left language options in Acrobat to display the user interface elements for controlling paragraph direction, digit style, and ligature" - Asian, European, and Middle Eastern language support, Adobe Help, read on 30 December 2026 [https://helpx.adobe.com/acrobat/desktop/get-started/learn-the-basics/language-support.html](https://helpx.adobe.com/acrobat/desktop/get-started/learn-the-basics/language-support.html)
24. Of the scripts of South Asia: "With minor historical exceptions, they are written from left to right" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
25. "Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Oriya, Punjabi, Tamil, and Telugu, with support for complex conjunct formation and vowel mark positioning" - Adobe World-Ready Composer overview, Adobe Help, read on 1 January 2027 [https://helpx.adobe.com/indesign/desktop/language-and-proofing/language-settings/adobe-world-ready-composer-overview.html](https://helpx.adobe.com/indesign/desktop/language-and-proofing/language-settings/adobe-world-ready-composer-overview.html)
26. "InDesign supports Arabic and Hebrew in the following versions with full right-to-left language support and Arabic/Hebrew features", the first of which is "Middle Eastern version with an English interface" - Available languages, Adobe Help, read on 1 January 2027 [https://helpx.adobe.com/indesign/desktop/get-started/system-and-product-info/available-languages.html](https://helpx.adobe.com/indesign/desktop/get-started/system-and-product-info/available-languages.html)
27. "HarfBuzz won't help you with bidirectionality" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
28. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
29. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable" and "the character spacing is sometimes used. Also it is used for decorative style of writing" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
