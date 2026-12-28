---
term: Tofu
slug: tofu
aliases:
  - .notdef glyph
  - missing glyph box
keywords:
  - .notdef glyph
  - missing glyph box
level: foundational
depth: core
summary: "Tofu is the nickname for the empty box that appears in place of a character when no font available to the software has a glyph for it."
related:
  - glyph
  - font
  - font-coverage
child_of: glyph
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'OpenType recommendations: Glyph 0, the .notdef glyph (Microsoft)'
    url: >-
      https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph
    type: code
  - title: 'The Unicode Standard 18.0, chapter 5: Implementation Guidelines'
    url: https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Tofu

## Definition

Tofu is the nickname for the empty box that appears in place of a character when no font available to the software has a glyph for it.<sup>1</sup>

A [glyph](glyph.md) is the shape a [font](font.md) holds for a character, and the box shows that one is missing.<sup>2</sup>

For example, the Amharic greeting ሰላም ("selam", "peace") is written with three [characters](../text-in-software/character.md) of [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). On a device with no font for Ethiopic, the same word appears as three empty boxes, as in the image below.

<figure><img src="../../.gitbook/assets/tofu-selam.png" alt="The Amharic word ሰላም shown twice: correctly on the left, and as three empty rectangles on the right."><figcaption><p>Left: the Amharic word ሰላም in Kefa, a font that has Ethiopic shapes. Right: the same three characters in Arial, a font that has none, with no other font to use, so each one appears as an empty box, which is called tofu.</p></figcaption></figure>

### Why it matters in design systems

A row of small empty rectangles where words should be is easy to dismiss as a glitch. For the person reading, it is their name, their message or their [language](../../language-terms/linguistics/language.md) that has been replaced by boxes, and they cannot read any of it.

Each box stands for one real character. The software received the character correctly and then could not find a font with a [glyph](glyph.md) for it.<sup>3</sup> So the text itself is not damaged. Nothing needs to be typed again, and the same text can be read anywhere that has a suitable font and software that shapes the script correctly.

The box is put there on purpose. A font keeps one special shape to show when a character is missing, which font makers call `.notdef`,<sup>4</sup> and the recommended drawing for it is an empty rectangle, or a rectangle with a question mark or an X inside.<sup>5</sup> Some software shows the character's number in its place.<sup>6</sup> A visible box is far better than the alternative. If nothing were shown, a reader would see what looks like a space and never learn that something is missing.<sup>7</sup>

Tofu is the last step of a longer search. Before showing a box, a web browser tries the font you chose, then any other fonts you listed, called [fallback fonts](fallback-font.md), then the fonts on the device that it can use.<sup>8</sup> For text, a box means all of them failed. A box where an icon should be usually means that the icon font did not load.<sup>9</sup> This is why tofu is a matter of [font coverage](font-coverage.md), the set of characters a font has shapes for, and why the same page can show boxes on one device and readable text on another.

Tofu is often confused with a different failure that looks just as broken.

| What you see  | Example                  | What went wrong                                                                                                                                                          | What fixes it                                       |
| ------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------- |
| Empty boxes   | □□□                      | No available font has a shape for these characters. This is tofu.                                                                                                        | A font that has glyphs for these characters. Look for one made for their [script](../../language-terms/writing-systems-and-scripts/script.md).                      |
| Wrong characters | `Ã©` where `é` should be | The stored numbers were turned back into characters using the wrong list. This is a [character encoding](../text-in-software/character-encoding.md) failure.<sup>10</sup> | Reading the text with the encoding it was saved in. |

The word also gave a font collection its name. The [Noto fonts](noto-fonts.md) project says its name is short for "no tofu".<sup>11</sup>

When you see tofu in a product, treat it as a missing font and act on that. Find out which script the boxes belong to. Add a font for that script to the product's list of fonts on purpose, so the result does not depend on what each device has. And if the product used to show that text correctly, ask whether the font file was cut down to make it smaller, which is called [font subsetting](font-subsetting.md), because a cut can remove the very shapes that are now missing.

***

## References

**Parent:** [Glyph](glyph.md)

**Also called:**

* `.notdef` glyph: the name of the shape in a font file, as in the [OpenType recommendations](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)

### Related terms and mentions

<details>

<summary>To find out what went wrong: is it the font or the text? (6)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Each box stands for one that was stored correctly, so nobody has to type it again
* [Character encoding](../text-in-software/character-encoding.md): the way characters are turned into numbers. Wrong characters, such as `Ã©` for `é`, point to this, and empty boxes point to a font
* [Fallback font](fallback-font.md): the next font that software tries. For text, a box means that software found no font it could use, in your list or on the device
* [Font](font.md): the file that holds the shapes. The same page can show boxes on one device and text on another, because devices have different fonts
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the font you want to add, before you ship it
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. If the text used to be right, the cut may have removed its shapes

</details>

<details>

<summary>To make the boxes go away: which font do you add? (4)</summary>

* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): the script of Amharic and other languages. When its text turns into boxes, a font such as Noto Sans Ethiopic has the shapes
* [Language](../../language-terms/linguistics/language.md): people type names and messages in many languages. Find out which ones, and add a font for each script they use
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts, split into families. Look for the family for your script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Find out which one the boxes belong to, and add a font for it

</details>

<details>

<summary>Backlinks: 13 pages that link to Tofu</summary>

**Font terms (6):** [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Glyph](glyph.md) · [Noto fonts](noto-fonts.md)

**Language & linguistic terms (3):** [Autonym](../../language-terms/linguistics/autonym.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Glottolog](../../language-terms/linguistics/glottolog.md)

**Text encoding & character terms (3):** [Character encoding](../text-in-software/character-encoding.md) · [Surrogate pair](../text-in-software/surrogate-pair.md) · [Unicode](../text-in-software/unicode.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [OpenType recommendations: Glyph 0, the .notdef glyph (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
* Foundations: [The Unicode Standard 18.0, chapter 5: Implementation Guidelines](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)

## Cited sources

1. "tofu being the nickname for the blank boxes that are shown when a computer or site lacks font support for a particular character" - More than 800 languages in a single typeface: creating Noto for Google, Monotype case study [https://www.monotype.com/resources/case-studies/more-than-800-languages-in-a-single-typeface-creating-noto-for-google](https://www.monotype.com/resources/case-studies/more-than-800-languages-in-a-single-typeface-creating-noto-for-google)
2. "If a particular character cannot be displayed using any font, the user agent should indicate by some means that a character is not being displayed" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
3. "An implementation may receive a code point to which a character is assigned in the Unicode Standard, but be unable to render it, because it lacks a font for the code point or is otherwise incapable of rendering it appropriately" - The Unicode Standard, Version 18.0, section 5.3 Unknown and Missing Characters [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
4. "character codes that do not correspond to any glyph in the font should be mapped to glyph index 0. The glyph at this location must be a special glyph representing a missing character, commonly known as .notdef" - cmap: Character to Glyph Index Mapping Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/cmap](https://learn.microsoft.com/en-us/typography/opentype/spec/cmap)
5. "It is recommended that the shape of the .notdef glyph be either an empty rectangle, a rectangle with a question mark inside of it, or a rectangle with an “X”" - OpenType font recommendations, Glyph 0: the .notdef glyph (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
6. "any unrenderable character can only be indicated by some placeholder, such as displaying the hexadecimal value of the code point" - The Unicode Standard, Version 18.0, section 5.3 Unknown and Missing Characters [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
7. "This glyph should not be left without an outline as the user will only see what looks like a space if a glyph is missing and not be aware of the active font’s limitation" - OpenType font recommendations, Glyph 0: the .notdef glyph (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
8. "If a document contains characters not supported by the character maps of the fonts contained in a font family list, a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, W3C Recommendation, section 2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
9. "user agents must display some form of missing glyph symbol for that character rather than attempting installed font fallback for that codepoint" (about Private Use Area characters, which many icon fonts use) - CSS Fonts Module Level 4, W3C [https://www.w3.org/TR/css-fonts-4/#char-handling-issues](https://www.w3.org/TR/css-fonts-4/#char-handling-issues)
10. "Garbled or incorrectly rendered or processed characters, generally caused by using the wrong character encoding to interpret the bytes in a string or file" - Internationalization Glossary, W3C Group Note: Mojibake [https://www.w3.org/TR/i18n-glossary/#dfn-mojibake](https://www.w3.org/TR/i18n-glossary/#dfn-mojibake)
11. "The name is also short for “no tofu,” as the project aims to eliminate the tofu-like blank rectangles that appear when no font is available for your text" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
