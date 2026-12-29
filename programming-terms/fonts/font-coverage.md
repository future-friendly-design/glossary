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
updated: 2026-12-29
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

A [font](font.md) is the file that holds the shapes software uses to show text, and each shape is called a [glyph](glyph.md). A [character](../text-in-software/character.md) is one unit of text, such as a letter or a digit. Fonts differ in which characters they cover.<sup>2</sup> For example, the font Poppins has a glyph for every letter of English, and none for the ễ in the Vietnamese family name Nguyễn.<sup>3</sup>

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md), such as the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) for English and French. When someone says a font "covers" or "supports" a script, they usually mean that the font has glyphs for characters of that script. Even then, some characters of the script can be missing.

No single font can have a glyph of its own for every character. [Unicode](../text-in-software/unicode.md), the standard that aims to give every character in every script a number, lists 172,808 characters in version 18.0.<sup>4</sup> A font in the [OpenType](opentype.md) format can hold at most 65,535 glyphs.<sup>5</sup> <sup>6</sup> So a product that has to show every script needs several fonts.

Coverage is the first of three things that have to be right before a word is shown correctly:

| What has to be right | The question to ask | What you see when the answer is no |
| --- | --- | --- |
| 1. Shapes: this is the coverage | Does the font have a glyph for every character in the text? | Empty boxes, some characters shown in a different font, or a letter that the browser put together from parts, with its [marks](../../language-terms/writing-systems-and-scripts/mark.md) in the wrong place.<sup>7</sup> <sup>8</sup> |
| 2. Instructions inside the font | Does the font also tell software how to combine and place its glyphs? | Every character may appear, but the word is wrong. Symbols that should connect stand apart, or marks sit in the wrong place.<sup>9</sup> |
| 3. Software | Does the software that picks and places the glyphs read those instructions and follow them? | The same wrong word. The font cannot fix this, because applying the instructions is the software's job.<sup>10</sup> |

The instructions are easy to forget, because without them every character may still appear. In [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), the letters kāf ك, tāʾ ت and bāʾ ب each have a shape for standing alone. In the word كتب ("books"), they connect, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md). In a font without the instructions, the letters can stand apart.<sup>11</sup>

In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the script used to write Hindi, the consonants न and द combine as न्द in the word हिन्दी ("Hindi"), which is called a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md).<sup>12</sup> In a font without the instructions, the न can keep its full shape, with a small mark under it.<sup>13</sup>

An OpenType font keeps these instructions in two lists. [GSUB](gsub.md) says which glyphs to swap for others, and [GPOS](gpos.md) says where to place them.<sup>14</sup> Following these instructions is called [text shaping](../text-shaping-and-layout/text-shaping.md), and the software that does it is a [shaping engine](../text-shaping-and-layout/shaping-engine.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), font coverage is part of [typography](../../terms/typography.md), and is related to the languages you support and to the [components](../../design-terms/component.md) that show people's names and messages. It matters because your team does not write all the text in your product. People type their names and messages too, and a character that the font does not cover may appear in another font, or as an empty box. So your team has to decide which characters a font must have before you choose it: those of the languages you support, and those in people's names. Then people can see their whole name in fonts that you chose.

Say your product uses Poppins, and a customer types the name Nguyễn. The buttons and headings look right, because your team wrote them in English. But Poppins does not cover the ễ, so the browser takes that one letter from another font, called a [fallback font](fallback-font.md). In our test, the ễ had thinner strokes and small finishing lines that the letters beside it do not have. If the browser finds no font with an ễ, the customer may see a box in the middle of their name, called [tofu](tofu.md).

Your team can find this out before the customer does. [Hyperglot](https://hyperglot.rosettatype.com/), a free website by the type company Rosetta, has a checker that shows which languages a font supports.<sup>15</sup> A designer opens the font there, as a `.ttf` or `.otf` file, and searches for a language. For Poppins, the answer was "Vietnamese (not supported)".<sup>16</sup>

Now your team can choose between three things:

* **Change to a font that covers Vietnamese.** The name is then in one font, and the look of the whole product changes.
* **Use a second font, one that covers Vietnamese, only in the places that show names.** The name is then in one font, and it looks different from the text around it.
* **Keep Poppins, and put a second font that covers Vietnamese after it in the list of fonts.** This changes the least. But only the ễ comes from the second font,<sup>17</sup> so the name is still in two fonts. Choose one that looks close to Poppins, so that people notice the second font less. If your font is not Poppins, look at the name in Chrome too: Chrome can ignore the second font and build the ễ itself, with the marks in the wrong place.

With each choice, check the [line height](../../design-terms/typography/line-height.md) too, because an ễ has two marks above the letter and needs more room.

### Common mistake

**Trusting a label such as "supports Latin".** Coverage is counted in characters, and a script is shared by many languages that need different characters. Vietnamese is written in Latin script, and Unicode keeps the characters that Vietnamese needs in at least four separate groups of Latin characters.<sup>18</sup> A font made for English may cover only the first group. On Google Fonts, Poppins comes with "latin" and "latin-ext", which is short for extended Latin, and the font still has no ễ.<sup>19</sup> So check the font for each language you support, one by one, and not for the name of a script.

### In practice

* **Make a list of languages first.** Write down the languages your product shows, and the ones people use for names, addresses and messages.
* **Check the font for each language on the list.** The checker in the case above does this. It looks for shapes, so it does not tell you whether a word comes out right. It still listed Arabic for a font from which we had taken the instructions.<sup>20</sup>
* **Test real words with a real reader.** Type several words in each language, in each tool your text passes through, and ask someone who reads the language whether the words look right. A font can also use one shape for two characters. In our test on a Mac, the font Menlo drew [Georgian](../../language-terms/writing-systems-and-scripts/georgian-script.md) capitals with the shapes of the small letters, so nothing looked missing (December 2026).
* **Choose a font for each script that these languages use, and ask a developer to load it.** Otherwise the device chooses one. Japanese, Korean, Simplified Chinese and Traditional Chinese ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) usually need a font each. They share characters, and readers of each language expect small differences in the shapes.<sup>21</sup> The [Noto fonts](noto-fonts.md) are a free collection built to fill gaps.
* **Find the cause before you change the font.** When every character is there and the word is still wrong, the cause can be the font, the software, or extra [letter spacing](../../design-terms/typography/letter-spacing.md) that pulls connected symbols apart.<sup>22</sup> The page on shaping engines shows how to find out which.
* **Check each [weight](font-weight.md) and style.** Bold and italic are usually separate font files, and they can cover less than the regular one. When a [typeface](typeface.md) covers several scripts, its italic sometimes leaves one out, such as Arabic.<sup>23</sup> The Arial on our Mac does this (December 2026). So check each file.
* **Check the file you ship, not the font you licensed.** A font file is often cut down to make it smaller, which is called [font subsetting](font-subsetting.md), and the cut can remove characters or instructions. Ask the developer for the smaller file as `.ttf` or `.otf`, and open it in the same checker. When a font is cut into several files, no single file has to cover a whole language, so test real words on the finished page instead.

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
* [CLDR](../internationalization-and-localization/cldr.md): a free collection of data about languages. When a checker does not have your language, start from two lists there, "Main Letters" and "Others: auxiliary". They are not complete, so look for capitals, digits, punctuation and the characters in people's names too
* [Component](../../design-terms/component.md): a form field or a profile card shows text that people typed. Look at those first, because your team did not write that text
* [Language](../../language-terms/linguistics/language.md): make the list for each language. "Supports Latin" does not tell you whether the font covers Vietnamese
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. List every script your product has to show, and then choose a font for each one
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It lists more characters than one font can hold shapes for, so a product for every script needs several fonts
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. A font that covers the script is not enough: the language can also need other quotation marks and a larger line height

</details>

<details>

<summary>To find out why text looks wrong: is a shape missing, or an instruction? (7)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea, which share many characters. A font can cover a character and show the shape that readers of another language expect, so choose a font made for the language
* [Fallback font](fallback-font.md): the font software uses when yours has no shape for a character. A word in another style is a sign that yours does not cover it
* [Glyph](glyph.md): the shape a font holds for a character. When a font has no glyph for a character, no setting can add it
* [Letter spacing](../../design-terms/typography/letter-spacing.md): the space added between all the characters. Set it to zero before you blame the font, because in some tools extra space pulls connected symbols apart
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. A font can have the mark and lack the instructions for placing it, so the mark sits in the wrong place
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. When symbols that should connect stand apart, the shapes are there and the instructions may be missing
* [Tofu](tofu.md): the empty box people see when no available font covers a character

</details>

<details>

<summary>To choose the words you test: what is easy to miss? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a font can cover every letter and still not connect them, so test a word and not single letters
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that combine, with no vowel between them. Test a word that has one, because a font can cover each consonant and not have the instruction to combine them
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): some consonants combine, as न and द do. A font can cover both of those and not have the instruction to combine them
* [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md): a font can list the Georgian capitals and draw them as small letters, so compare the two and do not trust the list
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that makes symbols connect and change shape in a word. Test a whole word, because single letters do not show whether they connect
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the script of English, Vietnamese and many other languages. Test a name such as Nguyễn, because a font made for English may not have the ễ

</details>

<details>

<summary>To fix a wrong word: is the problem in the font or in the software? (6)</summary>

* [Complex text layout](../text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. In those scripts, a font that covers every character can still show a word wrongly
* [GPOS](gpos.md): the part of a font that says where glyphs go. A font can cover the marks of a script and lack this part, so software cannot tell where to put them
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. Without the swaps that a script needs, characters that the font covers can appear in the wrong form
* [OpenType](opentype.md): the most widely used format for font files. A font in this format can hold the instructions for a script, or leave them out
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that follows the instructions in a font. If the font has the instructions and the word is still wrong, look at the tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. It can go wrong although the font has a shape for every character

</details>

<details>

<summary>To choose the files you ship: what does each one cover? (8)</summary>

* [Design system](../../design-terms/design-system.md): shares decisions across teams. Write down what a font has to cover, so that each team does not have to work it out again
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. The copy can cover less than the font you tested
* [Font weight](font-weight.md): how thick the strokes are. A bold file can cover fewer characters than the regular one, so check each file
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. When you choose a font for a language with taller marks, the old line height may be too small
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Use it to fill a gap, and check that the family for your script has every character you need
* [SIL fonts](sil.md): free fonts from SIL Global. Look here for symbols that many other fonts leave out
* [Typeface](typeface.md): the design that a font carries. It is drawn for particular scripts, so its name does not tell you which languages the files cover
* [Typography](../../terms/typography.md): the work of deciding how written text looks. A character that the font does not cover may appear in another font, and then it does not get the look you chose

</details>

<details>

<summary>Backlinks: 60 pages that link to Font coverage</summary>

**Font terms (11):** [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font subsetting](font-subsetting.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [SIL fonts](sil.md) · [Tofu](tofu.md)

**Writing systems & script terms (34):** [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Syllabary](../../language-terms/writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (9):** [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Typography (1):** [Legibility](../../design-terms/typography/legibility.md)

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
3. Our own test, December 2026: the font file of Poppins Regular on Google Fonts has a glyph for A to Z and a to z, and none for ễ (U+1EC5). On a web page, in Chrome 159 and Firefox 162 on a Mac, the ễ in the name Nguyễn came from another font, in regular and in bold. The file is at [https://github.com/google/fonts/tree/main/ofl/poppins](https://github.com/google/fonts/tree/main/ofl/poppins)
4. "Unicode 18.0 adds 13,007 characters, for a total of 172,808 characters" - Unicode 18.0.0, The Unicode Consortium [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
5. "uint16 numGlyphs The number of glyphs in the font" - maxp: Maximum Profile, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/maxp](https://learn.microsoft.com/en-us/typography/opentype/spec/maxp)
6. "uint16 16-bit unsigned integer" - OpenType Font File, Data types, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otff](https://learn.microsoft.com/en-us/typography/opentype/spec/otff)
7. "character codes that do not correspond to any glyph in the font should be mapped to glyph index 0. The glyph at this location must be a special glyph representing a missing character, commonly known as .notdef" - cmap: Character to Glyph Index Mapping Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/cmap](https://learn.microsoft.com/en-us/typography/opentype/spec/cmap)
8. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/). For the marks, our own test, December 2026: the font DM Sans has no ễ. Chrome 159 on a Mac built the letter from the ê and the tilde of the font, and the two marks ran into each other. Firefox 162 took the ễ from another font
9. "Some legacy fonts may include a given character in the character map but lack the shaping information (e.g. OpenType layout tables or Graphite tables) necessary for correctly rendering text runs containing that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
10. "In all cases, the text-processing client is responsible for applying, combining, and arbitrating among features and rendering the result" - Registered features, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
11. Our own test, December 2026: كتب in Noto Sans Arabic, Cairo, Amiri, Tajawal, Noto Naskh Arabic, Rubik and Vazirmatn, in Chrome 159 and Firefox 162 on a Mac. With their OpenType features taken out, the letters stood apart in all seven fonts and in both browsers
12. "If the coded character sequence would normally render with a full conjunct, but such a conjunct is not available, the fallback rendering is to use half-forms" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/). So some fonts have one combined shape for the two, and others have a shorter form of न that sits against द
13. Our own test, December 2026: हिन्दी in Noto Sans Devanagari, Hind, Poppins, Mukta, Noto Serif Devanagari and Tiro Devanagari Hindi, in Chrome 159 and Firefox 162 on a Mac, with their OpenType features taken out. The mark is a visible virama. Unicode names this as the form to show when a font has no other: "If those are not available, the fallback rendering should use an explicit (visible) virama" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
14. GSUB "Contains information about glyph substitutions" GPOS "Contains information about X and Y positioning of glyphs" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
15. "The Checker web app detects which languages a font supports" - Hyperglot, Rosetta Type/Research [https://hyperglot.rosettatype.com/](https://hyperglot.rosettatype.com/)
16. Our own test, December 2026: Poppins Regular from Google Fonts in the checker of Hyperglot 0.8.2. It marked the missing characters too, ễ among them. It accepts `.ttf` and `.otf` files. By default, "Your fonts will be used locally, in the browser", and only an extra check of the instructions sends the file to its server [https://hyperglot.rosettatype.com/](https://hyperglot.rosettatype.com/)
17. Our own test, December 2026: Nguyễn in Poppins, with Lora, Montserrat or Be Vietnam Pro after it in `font-family`, in Chrome 159 and Firefox 162 on a Mac. Each time only the ễ came from the second font. In 46 other fonts, which have an ê and a separate tilde but no ễ, Firefox took the ễ from the second font, and Chrome built it from the parts. In Figtree the marks ran into each other, and in Satoshi and Mona Sans the tilde stood over the n
18. "The Vietnamese vowels and other letters are found in the Basic Latin, Latin-1 Supplement, and Latin Extended-A blocks. Additional precomposed vowels and tone marks are found in the Latin Extended Additional block" - The Unicode Standard, Version 18.0, section 7.1 Latin [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
19. Our own check, December 2026: the file that describes Poppins on Google Fonts names the subsets "devanagari", "latin" and "latin-ext" [https://github.com/google/fonts/blob/main/ofl/poppins/METADATA.pb](https://github.com/google/fonts/blob/main/ofl/poppins/METADATA.pb)
20. Our own test, December 2026: a copy of the font Amiri without its OpenType features, in the checker of Hyperglot 0.8.2 with its default settings. It listed Standard Arabic as supported. In Chrome and Firefox, the letters of كتب stood apart in the same file
21. "text in Simplified Chinese, Traditional Chinese, Japanese, and Korean languages may share the same code point for an ideographic character, but speakers of these languages expect the glyphs used to vary in small details from language to language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
22. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
23. "Fonts that support a mixture of scripts will sometimes omit specific scripts such as Arabic from the set of glyphs supported in the italic face" - CSS Fonts Module Level 3, W3C Recommendation, section 3.4 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
