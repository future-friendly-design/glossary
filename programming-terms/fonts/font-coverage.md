---
term: Font coverage
slug: font-coverage
aliases:
  - character coverage
  - language support
  - glyph coverage
keywords:
  - character coverage
  - language support
  - glyph coverage
level: intermediate
depth: deep
summary: Font coverage is the set of characters that a font file has glyphs for.
related:
  - fallback-font
  - font-subsetting
  - full-width
  - font
child_of: font
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: CSS Fonts Module Level 3 (W3C)
    url: https://www.w3.org/TR/css-fonts-3/
    type: code
  - title: 'The Unicode Standard 18.0, chapter 5: Implementation Guidelines'
    url: https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Font coverage

## Definition

Font coverage is the set of characters that a font file has glyphs for.<sup>1</sup>

[Fonts](font.md), the files that hold the shapes software uses to show text, differ in which characters they cover.<sup>2</sup>

When someone says a font "covers" or "supports" a [script](../../language-terms/writing-systems-and-scripts/script.md), this is the first thing they mean: the font has [glyphs](glyph.md) for [characters](../text-in-software/character.md) of that script. It may not have one for every character.

### Why it matters in design systems

You paste a person's name into a design and part of it turns into empty boxes. Or the name does appear, but in a style that is plainly not the one you chose. Both have the same cause. The text asked for characters your font holds no shape for, so the software either borrowed a shape from some other font, called a [fallback font](fallback-font.md), or found nothing at all and showed a placeholder box, called [tofu](tofu.md).<sup>3</sup>

Every font runs out somewhere, and that is a matter of arithmetic, not of effort. [Unicode](../text-in-software/unicode.md), the standard that aims to give every character in every [script](../../language-terms/writing-systems-and-scripts/script.md) its own number, lists 172,808 characters in version 18.0.<sup>4</sup> A font in the [OpenType](opentype.md) format records how many shapes it holds in a slot of a fixed size.<sup>5</sup> The largest number that slot can hold is 65,535.<sup>6</sup> So one font cannot give every character a shape of its own. It has room for well under half of them. A product that has to show every script needs several fonts working together, and choosing which fonts is a design decision.

Holding the shapes is also only the first of three levels of coverage, and a font can pass one level and fail the next.

| Level           | The question to ask                                                                              | What you see when the answer is no                                                                                                    |
| --------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Shapes       | Does the font hold a shape for every character in the text?                                      | Empty boxes, or some characters shown in a different font.<sup>7</sup> <sup>8</sup>                                                                |
| 2. Instructions | Does the font also hold the instructions this script needs for combining and placing its shapes? | Every character may appear, but the word is wrong. [Symbols](../../language-terms/writing-systems-and-scripts/symbol.md) that should connect stand apart, or [marks](../../language-terms/writing-systems-and-scripts/mark.md) sit in the wrong place.<sup>9</sup> |
| 3. Software     | Does the software that picks and places the shapes read those instructions and follow them?      | The same wrong word. The font cannot fix this, because applying the instructions is the software's job.<sup>10</sup>                   |

Level 2 is the one people miss, because nothing looks missing. In many scripts, it is not enough to set one shape after the next. In [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), the letters kāf ك, tāʾ ت and bāʾ ب each have a shape for standing alone, but in the word كتب they connect. In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the consonants न and द join as न्द, as in the word हिन्दी ("Hindi"). Some fonts have one combined shape for the two, and others have a shorter form of न, called a half form, that sits against द.<sup>11</sup> These behaviours are required for the text to be correct, and the instructions for them have to be in the font.<sup>12</sup> When a font has a glyph for every one of those characters but none of the instructions, software may show them side by side, unconnected and unjoined. All the characters show up, and the word is still wrong to anyone who can read it.

The instructions are kept in two lists inside the font. [GSUB](gsub.md) says which glyphs to swap for others, and [GPOS](gpos.md) says where to place them.<sup>13</sup> The work of following them is called [text shaping](../text-shaping-and-layout/text-shaping.md), the software that does it is a [shaping engine](../text-shaping-and-layout/shaping-engine.md), and writing that needs a lot of this work is said to need [complex text layout](../text-shaping-and-layout/complex-text-layout.md). To find out whether the font or the software is the cause, first set the letter spacing, the space added between all the characters, to zero, because in some tools extra space pulls connected symbols apart.<sup>14</sup> If the word is now right, the spacing was the cause. If not, show it in the same tool with another font made for that script. If it now comes out right, the cause is in your font. If it is still wrong, the cause may be the software.

Coverage is counted in characters, so a label such as "supports Latin" does not tell you much either. Vietnamese is written in [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and the phrase Tiếng Việt ("Vietnamese") uses the letters ế and ệ, which each carry two marks at once. Unicode lists the characters Vietnamese needs in at least four separate groups of Latin characters,<sup>15</sup> and a font drawn with English in mind may hold only the first. So check coverage against the [languages](../../language-terms/linguistics/language.md) you support, one by one, and not against the name of a script. For many languages, [CLDR](../internationalization-and-localization/cldr.md), a free collection of data about languages, lists the characters that are commonly used.<sup>16</sup>

### Common mistake

Checking the font against your own text and stopping there. The labels, buttons and headings in a product are written by the team, so they are easy to check. The text that breaks coverage is written by other people: names, addresses, messages and search terms, in whatever script those people write. Nobody can list it in advance. A font that covers every word in the design file can still lack glyphs for a customer's name, which can show as boxes on the first day, and the person who sees the boxes is the person whose name it is.

### In practice

* **Decide the scripts first, then choose the fonts.** List every script the product must display, including the text people type in. Name a font for each one on purpose, so the choice is not left to whatever the device happens to have. The [Noto fonts](noto-fonts.md) are a free collection built to fill these gaps.
* **Test with a real word and a real reader.** A grid of single characters only tests level 1. Type a real word in the script, and ask someone who reads it whether it looks right. That check touches all three levels, but only for the characters in that word and the software you ran it in. So test several words in each language, and repeat it in each tool your text passes through. A font can also list a character and draw it with the shape of another one. In our test on a Mac, Menlo drew Georgian capitals with the shapes of the small letters, so nothing looked missing (December 2026).
* **Check each [weight](font-weight.md) and style.** Bold and italic are usually separate font files, and they can cover less than the regular one. A family that mixes scripts will sometimes leave a script such as Arabic out of its italic.<sup>17</sup>
* **Check the file you ship, not the font you licensed.** Font files are often cut down to make them smaller, which is called [font subsetting](font-subsetting.md), and the cut can remove characters or instructions that the full font had.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Character coverage: the words in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-4/)

### Related terms and mentions

<details>

<summary>To make a list for your font: which characters does it need? (8)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name of a language in that language. A language picker can show many scripts in one small menu, so check every name in it
* [Character](../text-in-software/character.md): one unit of text, such as a letter. Coverage is counted in characters, so list the ones people can type as well as the ones in your design
* [CLDR](../internationalization-and-localization/cldr.md): a free collection of data about languages. For many languages it lists the characters in common use, so start your list from there
* [Language](../../language-terms/linguistics/language.md): make the list for each language. "Supports Latin" does not tell you whether the font covers Vietnamese
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): Unicode keeps the Latin characters that Vietnamese needs in at least four groups, and a font made for English may cover only the first
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. List every script your product has to show, and then choose a font for each one
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It lists more characters than one font can hold shapes for, so a product for every script needs several fonts
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. A font that covers the script is not enough: the language can also need other quotation marks and a larger line height

</details>

<details>

<summary>To find out why text looks wrong: is a shape missing, or an instruction? (5)</summary>

* [Fallback font](fallback-font.md): the font software uses when yours has no shape for a character. A word in another style is a sign that yours does not cover it
* [Glyph](glyph.md): the shape a font holds for a character. When a font has no glyph for a character, no setting can add it
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. A font can have the mark and lack the instructions for placing it, so the mark sits in the wrong place
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. When symbols that should connect stand apart, the shapes are there and the instructions may be missing
* [Tofu](tofu.md): the empty box people see when no available font covers a character

</details>

<details>

<summary>To test real words: does the whole word come out right? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a font can cover every letter and still not connect them, so test a word and not single letters
* [Complex text layout](../text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. In those scripts, a font that covers every character can still show a word wrongly
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): some consonants join, as न and द do. A font can cover both of those and not have the instruction to join them
* [GPOS](gpos.md): the part of a font that says where glyphs go. A font can cover the marks of a script and lack this part, so software cannot tell where to put them
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. Without the swaps that a script needs, characters that the font covers can appear in the wrong form
* [OpenType](opentype.md): the most widely used format for font files. A font in this format can hold the instructions for a script, or leave them out
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that follows the instructions in a font. If the font has the instructions and the word is still wrong, look at the tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. It can go wrong although the font has a shape for every character

</details>

<details>

<summary>To choose the files you ship: what does each one cover? (5)</summary>

* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. The copy can cover less than the font you tested
* [Font weight](font-weight.md): how thick the strokes are. A bold file can cover fewer characters than the regular one, so check each file
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Use it to fill a gap, and check that the family for your script has every character you need
* [SIL fonts](sil.md): free fonts from SIL Global. Look here for symbols that many other fonts leave out
* [Typeface](typeface.md): the design that a font carries. It is drawn for particular scripts, so its name does not tell you which languages the files cover

</details>

<details>

<summary>Backlinks: 59 pages that link to Font coverage</summary>

**Font terms (11):** [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font subsetting](font-subsetting.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [SIL fonts](sil.md) · [Tofu](tofu.md)

**Writing systems & script terms (34):** [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Syllabary](../../language-terms/writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (9):** [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../internationalization-and-localization/internationalization.md)

**Text shaping & layout terms (3):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Character encoding](../text-in-software/character-encoding.md)

</details>

### Further learning

* Code & specs: [CSS Fonts Module Level 3 (W3C)](https://www.w3.org/TR/css-fonts-3/)
* Foundations: [The Unicode Standard 18.0, chapter 5: Implementation Guidelines](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)

## Cited sources

1. "The character map of a font defines the mapping of characters to glyphs for that font" - CSS Fonts Module Level 3, W3C Recommendation, section 2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
2. "This allows for differences in available fonts across platforms and for differences in the range of characters supported by individual fonts" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/#font-family-prop](https://www.w3.org/TR/css-fonts-3/#font-family-prop)
3. "If a document contains characters not supported by the character maps of the fonts contained in a font family list, a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, W3C Recommendation, section 2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
4. "Unicode 18.0 adds 13,007 characters, for a total of 172,808 characters" - Unicode 18.0.0, The Unicode Consortium [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
5. "uint16 numGlyphs The number of glyphs in the font" - maxp: Maximum Profile, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/maxp](https://learn.microsoft.com/en-us/typography/opentype/spec/maxp)
6. "uint16 16-bit unsigned integer" - OpenType Font File, Data types, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otff](https://learn.microsoft.com/en-us/typography/opentype/spec/otff)
7. "character codes that do not correspond to any glyph in the font should be mapped to glyph index 0. The glyph at this location must be a special glyph representing a missing character, commonly known as .notdef" - cmap: Character to Glyph Index Mapping Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/cmap](https://learn.microsoft.com/en-us/typography/opentype/spec/cmap)
8. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
9. "Some legacy fonts may include a given character in the character map but lack the shaping information (e.g. OpenType layout tables or Graphite tables) necessary for correctly rendering text runs containing that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
10. "In all cases, the text-processing client is responsible for applying, combining, and arbitrating among features and rendering the result" - Registered features, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
11. "If the coded character sequence would normally render with a full conjunct, but such a conjunct is not available, the fallback rendering is to use half-forms" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
12. "many other features are used to activate capabilities that are required for correct display of text; for example, required ligatures for Arabic script, or positioning of mark glyphs" - OpenType specification overview (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/overview](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
13. GSUB "Contains information about glyph substitutions" GPOS "Contains information about X and Y positioning of glyphs" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
14. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
15. "The Vietnamese vowels and other letters are found in the Basic Latin, Latin-1 Supplement, and Latin Extended-A blocks. Additional precomposed vowels and tone marks are found in the Latin Extended Additional block" - The Unicode Standard, Version 18.0, section 7.1 Latin [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
16. "The exemplar character sets contain the commonly used letters for a given modern form of a language" - Exemplar Characters, Unicode CLDR Project [https://cldr.unicode.org/translation/core-data/exemplars](https://cldr.unicode.org/translation/core-data/exemplars)
17. "Fonts that support a mixture of scripts will sometimes omit specific scripts such as Arabic from the set of glyphs supported in the italic face" - CSS Fonts Module Level 3, W3C Recommendation, section 3.4 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
