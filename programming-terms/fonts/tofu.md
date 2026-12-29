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
updated: 2026-12-28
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

A [glyph](glyph.md) is the shape a [font](font.md) holds for a [character](../text-in-software/character.md), and the box shows that one is missing.<sup>2</sup>

For example, the Amharic greeting ሰላም ("selam", "peace") is written with three characters of [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). On a device with no font for Ethiopic, the same word appears as three empty boxes, as in the image below.

<figure><img src="../../.gitbook/assets/tofu-selam.png" alt="The Amharic word ሰላም shown twice: correctly on the left, and as three empty rectangles on the right."><figcaption><p>Left: the Amharic word ሰላም in Kefa, a font that has Ethiopic shapes. Right: the same three characters in Arial, a font that has none, with no other font to use, so each one appears as an empty box, which is called tofu.</p></figcaption></figure>

The text itself is not damaged. The software received the characters correctly, and then could not find a font with a glyph for them.<sup>3</sup> Nothing needs to be typed again, and the same text can be read anywhere that has a suitable font and software that [shapes](../text-shaping-and-layout/text-shaping.md) the [script](../../language-terms/writing-systems-and-scripts/script.md) correctly, which means that it picks the right glyphs and places them.

Tofu is the last step of a longer search. Before showing a box, a web browser tries the font you chose, then any other fonts you listed, called [fallback fonts](fallback-font.md), and then usually the fonts on the device that it can use.<sup>4</sup> So the same page can show boxes on one device and readable text on another. A box in place of an icon can mean that the icon font did not load, or that it has no such icon.<sup>5</sup>

The box is put there on purpose. A font keeps one special glyph to show when a character is missing, which font makers call `.notdef`.<sup>6</sup> But the sign of a missing character does not look the same everywhere:

| What you see | Where it comes from |
| --- | --- |
| An empty box, or a box with a question mark or an X inside | These are the shapes recommended for `.notdef`<sup>7</sup> |
| A box with small digits and letters inside | Some software shows the number of the character.<sup>8</sup> Firefox did this in our test<sup>9</sup> |
| An empty space | Some fonts have nothing drawn in their `.notdef`. Chrome can then show only a gap, as it did in our test,<sup>10</sup> and a reader may not know that something is missing<sup>11</sup> |

Tofu is often confused with a different failure that looks just as broken.

| What you see  | Example                  | What went wrong                                                                                                                                                          | What fixes it                                       |
| ------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------- |
| Empty boxes   | □□□                      | No available font has a shape for these characters. This is tofu.                                                                                                        | A font that has glyphs for these characters. Look for one made for their script, the set of symbols that the text is written in.                      |
| Wrong characters | `Ã©` where `é` should be | The stored numbers were turned back into characters using the wrong list. This is a [character encoding](../text-in-software/character-encoding.md) failure.<sup>12</sup> | Reading the text with the encoding it was saved in. If the wrong characters were saved again, somebody has to repair the stored text. |

A `?` or a `�` inside a word usually has another cause too, and the page on character encoding explains both.

The word also gave a font collection its name. The [Noto fonts](noto-fonts.md) project says its name is short for "no tofu".<sup>13</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), tofu is part of [typography](../../terms/typography.md) and text rendering, the step that turns stored text into shapes on a screen, and is related to [font coverage](font-coverage.md), the set of characters a font has glyphs for, and to the devices people use. It matters because a box takes the place of a character in somebody's name or message, and people cannot read that character. The people who make the product may never see the box, because their own computers can have a font that a customer's phone does not. So your team has to decide where to look for boxes before a release: on which devices, in which files, such as a PDF, and with which words. Then your team can find the boxes before the people who use your product do.

Say your shop lets people put a message on a gift card, and a customer types ሰላም. On the website the word looks right, because the customer's phone has a font for Ethiopic. The card is printed from a PDF, and the PDF is made on another computer, a server. That computer may have no font for Ethiopic.<sup>14</sup> Without a font for Ethiopic, the card arrives with three boxes on it. Your team tested the website and not the card, so nobody saw them.

So your team treats the boxes as a missing font. Somebody finds out which script the text is written in. A developer adds a font for it on the server. On the website, the developer loads that font too and names it in the list of fonts, so that the result does not depend on what each device has. Then the team adds the gift card to the things it checks before each release, with real words in every [language](../../language-terms/linguistics/language.md) that the shop supports.

Look at the finished product, and not only at the design file. When a font lacks a character, Figma shows that character in a Noto font,<sup>15</sup> so the design may have no boxes where the product has them. Look for gaps as well as boxes. Open the page in Firefox on a computer too, because in our test Firefox showed a box each time, also where Chrome showed a gap. If the product used to show the text correctly, ask whether the font file was cut down to make it smaller, which is called [font subsetting](font-subsetting.md), because the cut can remove the very shapes that are now missing.

***

## References

**Parent:** [Glyph](glyph.md)

**Also called:**

* `.notdef` glyph: the name of the shape in a font file, as in the [OpenType recommendations](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)

### Related terms and mentions

<details>

<summary>To find out what went wrong: is it the font or the text? (7)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Each box stands for one that was stored correctly, so nobody has to type it again
* [Character encoding](../text-in-software/character-encoding.md): the way characters are turned into numbers. Wrong characters, such as `Ã©` for `é`, point to this, and empty boxes point to a font
* [Fallback font](fallback-font.md): the next font that software tries. For text, a box means that software found no font it could use, in your list or on the device
* [Font](font.md): the file that holds the shapes. The same page can show boxes on one device and text on another, because devices have different fonts
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the font you want to add, before you ship it
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. If the text used to be right, the cut may have removed its shapes. It can remove the drawing of the box too, and then people may see only a gap
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks glyphs and places them. It cannot add a missing glyph, so look at the font first when you see a box

</details>

<details>

<summary>To make the boxes go away: which font do you add? (6)</summary>

* [Design system](../../design-terms/design-system.md): shares decisions across teams. Keep one list of fonts for each script there, so that a website and a PDF can use the same fonts
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): the script of Amharic and other languages. When its text turns into boxes, a font such as Noto Sans Ethiopic has the shapes
* [Language](../../language-terms/linguistics/language.md): people type names and messages in many languages. Find out which ones, and add a font for each script they use
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts, split into families. Look for the family for your script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Find out which one the boxes belong to, and add a font for it
* [Typography](../../terms/typography.md): the work of deciding how written text looks. When you choose a typeface, choose a font for each script too, or some text may show as boxes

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
4. "If a document contains characters not supported by the character maps of the fonts contained in a font family list, a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, W3C Recommendation, section 2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
5. "user agents must display some form of missing glyph symbol for that character rather than attempting installed font fallback for that codepoint" (about Private Use Area characters, which many icon fonts use) - CSS Fonts Module Level 4, W3C [https://www.w3.org/TR/css-fonts-4/#char-handling-issues](https://www.w3.org/TR/css-fonts-4/#char-handling-issues)
6. "character codes that do not correspond to any glyph in the font should be mapped to glyph index 0. The glyph at this location must be a special glyph representing a missing character, commonly known as .notdef" - cmap: Character to Glyph Index Mapping Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/cmap](https://learn.microsoft.com/en-us/typography/opentype/spec/cmap)
7. "It is recommended that the shape of the .notdef glyph be either an empty rectangle, a rectangle with a question mark inside of it, or a rectangle with an “X”" - OpenType font recommendations, Glyph 0: the .notdef glyph (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
8. "any unrenderable character can only be indicated by some placeholder, such as displaying the hexadecimal value of the code point" - The Unicode Standard, Version 18.0, section 5.3 Unknown and Missing Characters [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
9. Our own test, December 2026: characters of the Tolong Siki script, for which our Mac has no font, in Firefox 162. Each one appeared as a box with its number inside, such as 011DB0, in all 32 fonts that we tried
10. Our own test, December 2026: the same characters in Chrome 159 on a Mac. With the full files of Open Sans, Pacifico and Vazirmatn, whose `.notdef` has no drawing, only an empty space appeared. With the full files of 28 other fonts, a box or another shape appeared. With Open Sans loaded from the Google Fonts CSS address, a box from another font appeared
11. "This glyph should not be left without an outline as the user will only see what looks like a space if a glyph is missing and not be aware of the active font’s limitation" - OpenType font recommendations, Glyph 0: the .notdef glyph (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
12. "Garbled or incorrectly rendered or processed characters, generally caused by using the wrong character encoding to interpret the bytes in a string or file" - Internationalization Glossary, W3C Group Note: Mojibake [https://www.w3.org/TR/i18n-glossary/#dfn-mojibake](https://www.w3.org/TR/i18n-glossary/#dfn-mojibake)
13. "The name is also short for “no tofu,” as the project aims to eliminate the tofu-like blank rectangles that appear when no font is available for your text" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
14. The guide for Puppeteer, a tool that can make a PDF from a web page, installs extra fonts on the computer that runs it: "Install latest chrome dev package and fonts to support major charsets (Chinese, Japanese, Arabic, Hebrew, Thai and a few others)" - Troubleshooting, Puppeteer documentation [https://pptr.dev/troubleshooting](https://pptr.dev/troubleshooting)
15. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
