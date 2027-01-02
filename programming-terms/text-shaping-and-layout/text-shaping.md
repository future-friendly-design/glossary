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
updated: 2027-01-02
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

A [font](../fonts/font.md) is a file that holds the shapes, and each shape is called a [glyph](../fonts/glyph.md). For example, here are four words, with shaping and without it. The rings show where to look:

<figure><img src="../../.gitbook/assets/text-shaping-with-without.png" alt="Four words, each shown twice. With shaping, the Arabic letters connect, and the word runs from right to left. Without shaping, the letters stand apart, in the opposite order. In the Hindi word, a tall vowel mark moves from the left of the first consonant to its right, and a small slanted mark appears under another consonant. In the Thai word, two marks above each consonant run into each other. In the Tibetan word, the curved mark on top moves from the first letter to the second, and a small letter that belongs under the third slides under the last one. Orange rings are around these places."><figcaption><p>From top to bottom: "peace" in Arabic, "Hindi" in Hindi, "here" in Thai and "Tibetan" in Tibetan. Both sides use the same Noto fonts. Left: Chrome 159. Right: Pillow 11.3, a tool that writes text into images, with a setting that does not shape. December 2026.</p></figcaption></figure>

A [mark](../../language-terms/writing-systems-and-scripts/mark.md) is a symbol that is added to another symbol, such as an accent. In Hindi, most vowels that follow a consonant (a sound such as k) are written as marks. This is what shaping did in each word:

| Word | What shaping did |
| --- | --- |
| [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): سلام | Chose the form of each letter that connects to its neighbours, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md).<sup>2</sup> Shaping also made ل and ا into one shape<sup>3</sup> |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md): हिन्दी | Moved the tall mark to the start. It is stored after the first letter. This is called [reordering](reordering.md).<sup>4</sup> Shaping also joined two consonants, so there is no small slanted mark below |
| [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): ที่นี่ | Placed the upper mark on top of the lower one<sup>5</sup> |
| [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md): བོད་སྐད | Set one consonant under another, which is called [stacking](../../language-terms/writing-systems-and-scripts/stacking-script.md).<sup>6</sup> It also put the curved mark on the first letter |

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). Text in every script is shaped, English too.<sup>7</sup> But in English or French there is often little to do.

Shaping starts from the stored text: [Unicode](../text-in-software/unicode.md) [characters](../text-in-software/character.md), each saved as a number.<sup>8</sup> Shaping does not change the stored text. So a word can be stored correctly and still look wrong.

The software that does the job is called a [shaping engine](shaping-engine.md). It gets its instructions from two places:

* **From the font.** An [OpenType](../fonts/opentype.md) font, the most common kind, has two lists. [GSUB](../fonts/gsub.md) says which glyphs to swap,<sup>9</sup> and [GPOS](../fonts/gpos.md) says where to place them.<sup>10</sup>
* **From its own rules.** Reordering is one of these rules. People who make fonts for Devanagari are told to leave it to the engine.<sup>11</sup>

Text shaping is easy to mix up with [complex text layout](complex-text-layout.md).<sup>12</sup> Text shaping is the job, in every script. Complex text layout is a name for the same job in some scripts, and in some tools it is also the name of a setting.

Two other jobs are separate: working out the [direction](../../language-terms/writing-systems-and-scripts/text-direction.md) of the text, and finding where a line ends. HarfBuzz, a widely used shaping engine, leaves both to other software.<sup>13</sup>

A PDF or an image usually keeps the finished shapes. So a word that is right when the file is made usually stays right for everybody who opens it, and a wrong word stays wrong.<sup>14</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), text shaping is part of the software that shows your text, and is related to your fonts and to the scripts of your languages. It matters because each tool that turns stored text into shapes does this work again, and one tool can fail where another is right. So your team has to decide which tools a text in each script may pass through on its way to a reader. Then people see whole words everywhere: on the website, in a PDF and in a video.

Say your product adds Arabic, and the website looks right. Then somebody makes a video with Arabic subtitles, and the letters stand apart. The text and the font are the same as on the website. The video tool did not shape the subtitles. This happens: in December 2025, somebody reported it for Kdenlive, a free video editor. The letters were connected in the window for typing, and apart in the video.<sup>15</sup>

Your team can find this before the video goes out:

1. **List the tools.** The designer writes down every tool that turns your text into shapes: the design tool, the website, the app, and the tools that make videos, PDF files, images and slides. Count the picture that appears beside a shared link too. Ask the developer and the people who make videos and documents, because each of them knows other tools. Look for somebody who reads each language now, because that can take time.
2. **Put test words through each tool.** The person who uses the tool does this. The page on shaping engines has the words, and says what you should see. For a script that runs from right to left, it also sends you to three lines that test the direction. Look at the finished file, and not only at the window where you type. These words test the tool, in the [Noto fonts](../fonts/noto-fonts.md). Then test your own font too, in each tool that uses it, also for videos and images. The pages about GSUB and GPOS have words for this, and the page on shaping engines has two for Thai.
3. **Ask somebody who reads the language,** such as your translator: is each word written the way you expect? Also show them a text of three lines in the finished video, image or page, with your own font, style and effects. Take a paragraph from your own product in that language, and let the tool end the lines by itself. If it cannot, the reader says where each line ends. Is every word whole, also at the end of a line? Are the lines in the right order, and does no line touch another? Thai has no spaces between words, so a tool can cut a word in two there. The page on [segmentation](../text-in-software/segmentation.md) says what a developer can do about it on a website.
4. **Write the answers beside each script,** in the guidelines of the design system. For example: "Arabic: the design tool, the website and the app. Not for subtitles." For each "not", the person who uses the tool reports the wrong word to its makers.
5. **Test again after a big update of a tool.** The same person does this, because a new version can shape text in another way.

**What can you do for the video today?** Here are three ways:

* **On your website, keep the subtitles out of the picture.** The developer adds them as a text file beside the video, in the format WebVTT. Then the browser shapes them. In our test, Chrome and Firefox showed Arabic, Hindi and Thai subtitles correctly.<sup>16</sup> But when a line in Arabic starts with an English word, such as the name of a product, the browser runs the whole line from left to right. So the developer writes `&rlm;`, the code for an invisible character, at the start of that line.<sup>16</sup>
* **Try another part of the same tool.** In the report about Kdenlive, titles were right where subtitles were wrong, once the option for right-to-left text was on.
* **Use another tool for the subtitles,** also when the video goes to another website. Put the test words through that one first.

### Common mistake

**Working out how much room text needs by counting its characters.** Characters and glyphs do not match one to one.<sup>17</sup> The Thai word ที่นี่ is stored as six characters, and only two of them take up room along the line. The other four are marks above, with no width of their own.<sup>18</sup> Two of them stand above each letter, one over the other, so the word can need a taller [line height](../../design-terms/typography/line-height.md). So the designer sets the size of a [component](../../design-terms/component.md) with real words, in the real font, in each language. If a field needs a limit, count [grapheme clusters](../text-in-software/grapheme-cluster.md), roughly what a reader counts as one character.

### In practice

* **In Hindi and Arabic, style whole words, and not parts of a word.** Bold, a larger size, a border, or padding (space inside a box) on only some of the letters can break the word. In our test, each of the four broke a Hindi word in Chrome and in Firefox. Firefox also took an Arabic word apart each time. Chrome did so only in some fonts.<sup>19</sup> The rules for web pages require this at a border or at padding.<sup>20</sup> A full colour, a background colour and an underline changed no shape. A see-through colour can show dark spots where Arabic letters overlap.<sup>21</sup> In one Chinese and one Thai word that we tried, bold on a part of the word broke nothing.<sup>22</sup>
* **You can still make the first letter large, in some scripts.** In English it is fine. In Hindi, make the whole first written syllable large, and not one letter: a consonant, or all the consonants that merge, with the marks. In हिन्दी, that is हि.<sup>23</sup> In [CSS](../css.md), the code that styles web pages, `::first-letter` did this in both browsers.<sup>24</sup> In Arabic, a large first letter is rare,<sup>25</sup> and browsers can take it off the word: Firefox did so in every font that we tried, and Chrome in some. Use a colour there, or nothing.
* **Let an Arabic heading appear as a whole.** An animation that moves letters one by one can take a word apart too. In some other scripts, the letters may move. The page on [surrogate pairs](../text-in-software/surrogate-pair.md) has a rule for this to copy into your specification, and headings to test it with.
* **Set the language of the text.** The developer does this with a [language tag](../internationalization-and-localization/language-tag.md), a short code for the language. Browsers use it to choose glyphs.<sup>26</sup> For example, some [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) letters have one shape in Russian and another in Bulgarian,<sup>27</sup> if the font has both. Without the tag, a reader of Bulgarian may get the Russian ones.

***

## References

**Also called:**

* Shaping: the short name, as in the [HarfBuzz manual](https://harfbuzz.github.io/what-is-harfbuzz.html). HarfBuzz is software that does this job

### Related terms and mentions

<details>

<summary>To find out why a word looks broken when no character is missing: what can cause it? (7)</summary>

* [Fallback font](../fonts/fallback-font.md): another font that software uses for part of the text. When the font changes halfway through a word, the two parts are shaped separately, so symbols that should connect may stand apart
* [Font](../fonts/font.md): the file that holds the shapes and some of the instructions for shaping. When a font lacks the instructions for Arabic, its letters can stand apart
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. Its page shows how to find out whether a shape is missing. When every shape is there and the word is still wrong, the font may lack instructions
* [Font subsetting](../fonts/font-subsetting.md): making a smaller copy of a font file. The cut can remove instructions for shaping, and every character still appears
* [Language tag](../internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Browsers use it to choose glyphs, so without it a character can appear in the form of another language
* [Shaping engine](shaping-engine.md): the software that does the shaping. Its page has words to test a tool with, and questions for the seller
* [Tracking](../../design-terms/typography/tracking.md): the adjustment of the space between all the characters in a piece of text by the same amount. In some tools, added space pulls the connected letters of Arabic apart, so keep it at zero for scripts like Arabic

</details>

<details>

<summary>To test a word: what should correct shaping look like? (7)</summary>

* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge, as in Devanagari. Which ones merge depends on the font and the language, so ask somebody who reads the language
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect and change shape with their place in the word, as in Arabic. Some never connect to the next letter, so a gap can be correct
* [Ligature](../fonts/ligature.md): one shape that stands for two or more characters. Arabic needs one for lam and alef, and the "fi" in English is optional
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Check that each mark is with the symbol it belongs to, and does not overlap another mark
* [Noto fonts](../fonts/noto-fonts.md): a free collection of fonts for many scripts. Use them to test the tool first, so that your own font cannot be the cause
* [Reordering](reordering.md): showing symbols in a different order from the stored one. A vowel mark that is typed second and appears first can be correct, so do not retype it
* [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md): a script that builds stacks of consonants. When the consonants of one stack stand in a row, the stack was not built

</details>

<details>

<summary>To add a language: how much shaping does its script need? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a lot. A letter has up to four basic forms, and more in some styles, and software chooses one by looking at the letters beside it
* [Complex text layout](complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Its page has the settings that some tools need first, such as Word and InDesign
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

<summary>To check the text direction and the ends of lines: what does shaping leave to other software? (5)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text with two directions in one line. Putting its parts in order is a separate job, so test it as well as the shaping
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): the direction of English, and of Devanagari too. So a script that runs this way can still need a lot of shaping
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of Arabic and Hebrew. Arabic text can start from the right and still be shown as separate letters
* [Segmentation](../text-in-software/segmentation.md): dividing text into units, such as words. In Thai, software has to find the words before it can end a line, so look at the ends of the lines too
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): which way text runs. HarfBuzz, a widely used shaping engine, leaves it to other software, so test it as well as the shapes

</details>

<details>

<summary>To design with shaped text: what do you have to check yourself? (6)</summary>

* [Component](../../design-terms/component.md): a reusable part of an interface, such as a button. Size it with real words in the real font, because the number of characters does not tell you how wide a word is
* [CSS](../css.md): the code that styles web pages. Bold or padding on a part of an Arabic or Hindi word can break it, so style the whole word
* [Design system](../../design-terms/design-system.md): can name a font for each script. It cannot supply the shaping, so write down in which tools a reader has checked each script
* [Grapheme cluster](../text-in-software/grapheme-cluster.md): roughly what a reader sees as one character. Shaping can show several stored characters as one shape, and a limit on characters can still split them
* [Line height](../../design-terms/typography/line-height.md): the space that one line takes up. Shaping can put one mark on top of another, as in Thai, so test with words that have both
* [Surrogate pair](../text-in-software/surrogate-pair.md): two pieces that store one character. Its page says which headings may appear piece by piece, and has texts to test them with

</details>

<details>

<summary>Backlinks: 56 pages that link to Text shaping</summary>

**Text shaping & layout terms (3):** [Complex text layout](complex-text-layout.md) · [Reordering](reordering.md) · [Shaping engine](shaping-engine.md)

**Writing systems & script terms (34):** [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Virama](../../language-terms/writing-systems-and-scripts/virama.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (6):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md)

**Typography (1):** [Font size](../../design-terms/typography/font-size.md)

**Programming Terms (1):** [CSS](../css.md)

**Font terms (10):** [Fallback font](../fonts/fallback-font.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Font weight](../fonts/font-weight.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [GSUB](../fonts/gsub.md) · [Ligature](../fonts/ligature.md) · [OpenType](../fonts/opentype.md) · [Tofu](../fonts/tofu.md)

**Text encoding & character terms (1):** [Unicode](../text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Shaping Across Element Boundaries, CSS Text Module Level 3 (W3C)](https://www.w3.org/TR/css-text-3/#boundary-shaping)
* Foundations: [What is HarfBuzz? (HarfBuzz)](https://harfbuzz.github.io/what-is-harfbuzz.html)

## Cited sources

1. "Text shaping is the process of transforming a sequence of Unicode codepoints that represent individual characters (letters, diacritics, tone marks, numbers, symbols, etc.) into the orthographically and linguistically correct two-dimensional layout of glyph shapes taken from a specified font" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
2. "The Arabic script is cursive, even in its printed form (see Figure 9-1). As a result, the same letter may be written in different forms depending on how it joins with its neighbors" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
3. "When supported by the style of the font, lam-alef ligatures are considered obligatory" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
4. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
5. "the Thai combining marks above (U+0E31, U+0E34..U+0E37, U+0E47..U+0E4E) should be displayed outward from the base character they modify, in the order in which they appear in the text" - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
6. "The base consonant can be written singly or it can have other consonants added above or below it to make a vertically "stacked" letter" - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
7. "correctly shaping a text run in any script may still involve Unicode normalization, ligature substitutions, mark positioning, kerning, and applying other font features" - Script-specific shaping, HarfBuzz Manual [https://harfbuzz.github.io/script-specific-shaping.html](https://harfbuzz.github.io/script-specific-shaping.html)
8. "Before a Unicode sequence can be rendered, the codepoints in the sequence must be mapped to the corresponding glyphs provided in the font, and those glyphs must be positioned correctly relative to each other" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
9. "Using information in the GSUB table, the client modifies the resulting glyph sequence, substituting positional or vertical glyphs, ligatures, or other alternatives as appropriate" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
10. "Apply OpenType GPOS features to position glyphs or marks" - Developing OpenType Fonts for Devanagari Script (Microsoft), Shaping Engine [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
11. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
12. SVG text supports "complex text layout where: there is not always a one-to-one correspondence between characters and glyphs, characters may change shape depending on location (e.g. Arabic), and characters may be reordered or combined depending on context (e.g. Devanagari)" - Scalable Vector Graphics (SVG) 2, Chapter 11: Text (W3C) [https://www.w3.org/TR/SVG2/text.html](https://www.w3.org/TR/SVG2/text.html)
13. "HarfBuzz won't help you with bidirectionality" and "HarfBuzz won't help you with line breaking, hyphenation, or justification" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
14. Our own test, December 2026: we saved a page with words in Arabic, Hindi, Thai, Tamil and Tibetan as a PDF from Chrome 159 on a Mac. The program pdftoppm, which draws a PDF, showed the same shapes in the same places
15. "While the text appears correctly shaped in the Subtitle Editor, the preview shows individual, disconnected letters", and "Internal Title Clips render Arabic correctly when the RTL option is enabled" - Bug 513925, KDE Bugtracking System, reported for version 25.12.0 on 28 December 2025, and still open on 30 December 2026 [https://bugs.kde.org/show_bug.cgi?id=513925](https://bugs.kde.org/show_bug.cgi?id=513925)
16. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: a video with a WebVTT file, with العَرَبِيَّة and سلام, and with हिन्दी, मार्च and किताब. The letters connected, the marks were in place, and the Arabic line ran from right to left with no setting. For a line that starts with an English word: the direction "is determined by looking up the first strong directional character in each line", and "the author can use an U+200E LEFT-TO-RIGHT MARK or U+200F RIGHT-TO-LEFT MARK character at the start of the line to correct it" - WebVTT: The Web Video Text Tracks Format (W3C) [https://www.w3.org/TR/webvtt1/](https://www.w3.org/TR/webvtt1/). `&rlm;` stands for U+200F. In our test, January 2027, in the same browsers, "Figma سلام 2026!" ran from left to right without it, and from right to left with it. The marks in the Thai words ที่นี่ and น้ำ were in place
17. "glyphs and characters do not strictly correspond one-to-one. For example, a user might type two characters, which might be better represented with a single ligature glyph. Conversely, the same character might take different forms at the beginning, middle, or end of a word" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
18. Nonspacing Mark: "It generally does not consume space along the visual baseline in and of itself" - Unicode Glossary [https://www.unicode.org/glossary/#nonspacing\_mark](https://www.unicode.org/glossary/#nonspacing_mark)
19. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, in Noto Sans Arabic and Noto Sans Devanagari. We changed the middle letter of كتب and the न् of हिन्दी. Padding, a border, bold and a larger size each broke the Hindi word in both browsers. In the Arabic word, Firefox showed three separate letters each time. Chrome kept the connected shapes, and padding left gaps between them. We also tried the Arabic word in five fonts of the Mac. Firefox did the same in all five. Chrome showed separate letters in Geeza Pro, Damascus and Al Nile, and connected shapes in Arial and Tahoma. Colour, background colour and an underline changed no shape in any font
20. "Text shaping must be broken at inline box boundaries when any of the following are true", the first of which is "Any of margin/border/padding separating the two typographic character units in the inline axis is non-zero" - CSS Text Module Level 3, section 7.3 (W3C) [https://www.w3.org/TR/css-text-3/#boundary-shaping](https://www.w3.org/TR/css-text-3/#boundary-shaping)
21. "Making each letter transparent can expose these overlapping joinings, which should be avoided" - Arabic & Persian Layout Requirements, 4.3.7.2 Transparency (W3C) [https://www.w3.org/TR/alreq/](https://www.w3.org/TR/alreq/)
22. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: 迎 in 欢迎光临 in PingFang SC, and the marks of ที่นี่ in Noto Sans Thai
23. "Instead of enlarging just the first letter in the word, it is normal to enlarge the first syllable. If the first character is the beginning of a conjunct, the whole conjunct should be included in the styling" - Hindi, Devanagari orthography notes, Styling initials (Richard Ishida) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
24. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with हिन्दी, किताब, स्वागत and मार्च, larger, bold and both. In سلام and كتب, in Noto Sans Arabic, Firefox showed the first letter in its separate form. Chrome kept it connected, except when the letter was a box of its own (`float`). With a larger first letter in كتب, Firefox did the same in Geeza Pro, Damascus, Al Nile, Arial and Tahoma, and Chrome took the letter off in the first three
25. "It is possible to find cases where Arabic enlarges and styles the first character at the beginning of a paragraph, but it is quite rare" - Modern Standard Arabic orthography notes, Styling initials (Richard Ishida) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
26. "user agents are required to infer the OpenType language system from the content language and use that when selecting and positioning glyphs using an OpenType font" - CSS Fonts Module Level 3, section 6.2 (W3C) [https://www.w3.org/TR/css-fonts-3/#language-specific-support](https://www.w3.org/TR/css-fonts-3/#language-specific-support)
27. "Many languages share a common script, but the shape of certain letters can vary across those languages. For example, certain Cyrillic letters have different shapes in Russian text than in Bulgarian" - CSS Fonts Module Level 3, section 6.2 (W3C) [https://www.w3.org/TR/css-fonts-3/#language-specific-support](https://www.w3.org/TR/css-fonts-3/#language-specific-support)
