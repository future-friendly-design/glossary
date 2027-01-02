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
updated: 2027-01-02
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

For example, here is the Amharic greeting ሰላም ("selam", "peace"), first in a font that has glyphs for it, and then in a font that has none:

<figure><img src="../../.gitbook/assets/tofu-selam.png" alt="The Amharic word ሰላም shown twice: correctly on the left, and as three empty rectangles on the right."><figcaption><p>Left: the Amharic word ሰላም in Kefa, a font that has Ethiopic shapes. Right: the same three characters in Arial, a font that has none, with no other font to use, so each one appears as an empty box, which is called tofu.</p></figcaption></figure>

A [glyph](glyph.md) is the shape a [font](font.md) holds for a [character](../text-in-software/character.md). The word ሰላም has three characters, so there are three boxes. The word is written in [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md).

The text is not damaged, so nobody has to type it again. The software received the characters correctly, and then could not find a font with a glyph for them.<sup>2</sup> To make the word appear in a product, a developer adds a font made for its script. The software also has to [shape](../text-shaping-and-layout/text-shaping.md) the word: it picks the right glyphs and places them.

The box appears when a longer search has failed. Before showing a box, a web browser tries the font you chose, then any other fonts you listed, called [fallback fonts](fallback-font.md), and then usually other fonts on the device.<sup>3</sup> So the same page can show boxes on one device and readable text on another. Two browsers on one computer can differ too: in our test on a Mac, Chrome found a font of the Mac for a new script, and Firefox showed boxes.<sup>4</sup> So look in each browser that you support. An old phone may have no font for a script that is new in Unicode. The page on the [Unicode Standard](../text-in-software/unicode-standard.md) says how to plan for that. Icons can come from a font too. A box in place of an icon can mean that the icon font did not load, or that it has no shape for the icon.<sup>5</sup>

The box is put there on purpose. A font keeps one special glyph to show when a character is missing, which font makers call `.notdef`.<sup>6</sup> A missing character does not look the same everywhere:<sup>7</sup>

| What you see | Where it comes from |
| --- | --- |
| An empty box, or a box with a question mark or an X inside | The `.notdef` of a font. The guide for font makers recommends these shapes<sup>8</sup> |
| A box with small digits and letters inside | Some software shows the number of the character that no font has.<sup>9</sup> Firefox did this in our test. A number from D800 to DFFF, such as D83D, means that code cut a character in two (a [surrogate pair](../text-in-software/surrogate-pair.md)). No font repairs that<sup>10</sup> |
| An empty space | Some fonts have nothing drawn in their `.notdef`. Chrome can then show only a gap, as it did in our test,<sup>11</sup> and a reader may not know that something is missing<sup>12</sup> |

Tofu is often confused with another failure:

| What you see  | Example                  | What went wrong                                                                                                                                                          | What fixes it                                       |
| ------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------- |
| Empty boxes   | □□□                      | No available font has a shape for these characters. This is tofu.                                                                                                        | A font that has glyphs for these characters.                      |
| Wrong characters | Ã© where é should be | Software stores text as numbers. Here, it used the wrong list to turn them back into characters. This is a [character encoding](../text-in-software/character-encoding.md) failure.<sup>13</sup> | A developer makes the software read the text with the encoding it was saved in. If the wrong characters were saved, the stored text needs repair. Text that was typed for a special font can look wrong in the same way without that font: see [Endangered language](../../language-terms/linguistics/endangered-language.md). |

A plain question mark (?) inside a word, with no box around it, is usually not tofu. Nor is a �. The page on character encoding explains both.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), tofu is part of [typography](../../terms/typography.md) and text rendering, the step that turns stored text into shapes on a screen, and is related to [font coverage](font-coverage.md), the set of characters a font has glyphs for, and to the devices people use. It matters because a box takes the place of a character in somebody's name or message, and people cannot read that character. The people who make the product may never see the box, because their own computers can have a font that a customer's phone does not. So your team has to decide where to look for boxes before a release: on which devices, in which files, such as a PDF, and with which words. Then your team can find the boxes before the people who use your product do.

Say your shop lets people put a message on a gift card, and a customer types ሰላም. On the website the word looks right, because the customer's phone has a font for Ethiopic. The card is printed from a PDF, and the PDF is made on another computer, a server. That computer may have no font for Ethiopic.<sup>14</sup> Then the card arrives with three boxes on it. Your team tested only the website, so nobody saw them.

To add the right font, your team first has to know the script. The boxes hide it, but the message stored with the order is still right. A developer copies the message from there, and pastes the characters that show as boxes, one by one, into the [character page](https://util.unicode.org/UnicodeJsps/character.jsp) of [Unicode](../text-in-software/unicode.md). It names the script of most characters, such as Ethiopic.<sup>15</sup> An emoji belongs to no single script, so for that box the server needs an emoji font. For [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), which Chinese, Japanese and Korean share, find out the language too, because readers of each language expect small differences in the shapes.<sup>16</sup> The customer can also tell you. Do not copy from the PDF: when we tried, the characters behind the boxes did not come out right.<sup>17</sup>

Then the designer chooses a font for that script, and the developer adds it on the server. The website loads it too, so that the result does not depend on each device. Before each release, the team now checks a gift card as well, with words in the languages that the shop supports and in others that customers write in.

When your team looks for boxes:

* **Check the finished product, and not only the design file.** When a font lacks a character, Figma shows that character in a [Noto font](noto-fonts.md),<sup>18</sup> so the design may have no boxes where the product has them.
* **Look for gaps as well.** Open the page in Firefox too, on a computer. In our test Firefox always showed a box, also where Chrome showed a gap.
* **Ask whether the font file was cut down,** if the text used to be right. This is called [font subsetting](font-subsetting.md), and it can remove the shapes that are now missing.

***

## References

**Parent:** [Glyph](glyph.md)

**Also called:**

* `.notdef` glyph: the shape in a font file that the box often comes from, as in the [OpenType recommendations](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)

### Related terms and mentions

<details>

<summary>To find out what went wrong: is it the font or the text? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Each box stands for one that was stored correctly, so nobody has to type it again
* [Character encoding](../text-in-software/character-encoding.md): the way characters are turned into numbers. Wrong characters, such as Ã© for é, point to this, and empty boxes point to a font
* [Endangered language](../../language-terms/linguistics/endangered-language.md): its people may have typed texts for a special font. Without that font, such a text can show boxes or wrong characters
* [Fallback font](fallback-font.md): the next font that software tries. For text, a box means that software found no font it could use, in your list or on the device
* [Font](font.md): the file that holds the shapes. The same page can show boxes on one device and text on another, because devices have different fonts
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the font you want to add, before you ship it
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. If the text used to be right, the cut may have removed its shapes. It can remove the drawing of the box too, and then people may see only a gap
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks glyphs and places them. It cannot add a missing glyph, so look at the font first when you see a box

</details>

<details>

<summary>To find out why there is a box: what does its number say, and how new is the character? (3)</summary>

* [Surrogate pair](../text-in-software/surrogate-pair.md): two halves that hold one character. Firefox shows half of one as a box, with a number from D800 to DFFF. Then ask a developer where the text is cut, and do not look for a font
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. A developer can look up the number, and then find a font for the script. A number from E000 to F8FF, or from F0000 on, is often an icon, so check first whether the icon font loaded
* [Unicode Standard](../text-in-software/unicode-standard.md): the specification that adds new characters with each version. The newer a script is, the less you can expect a phone to have a font for it

</details>

<details>

<summary>To make the boxes go away: which font do you add? (8)</summary>

* [Design system](../../design-terms/design-system.md): shares decisions across teams. Keep one list of fonts for each script there, so that a website and a PDF can use the same fonts
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): the script of Amharic and other languages. When its text turns into boxes, a font such as Noto Sans Ethiopic has the shapes
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. When the boxes hide it, find out the language too, and add a font made for that language
* [Language](../../language-terms/linguistics/language.md): people type names and messages in many languages. Find out which ones, and add a font for each script they use
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts, split into families. Look for the family for your script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Find out which one the boxes belong to, and add a font for it
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A font made for one script may have no shapes for the symbols of another, so look for the script first
* [Typography](../../terms/typography.md): the work of deciding how written text looks. When you choose a typeface, choose a font for each script too, or some text may show as boxes

</details>

<details>

<summary>Backlinks: 18 pages that link to Tofu</summary>

**Font terms (7):** [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Glyph](glyph.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md)

**Language & linguistic terms (3):** [Autonym](../../language-terms/linguistics/autonym.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Glottolog](../../language-terms/linguistics/glottolog.md)

**Typography (1):** [Figure styles](../../design-terms/typography/figure-styles.md)

**Internationalization & localization terms (1):** [Localization (l10n)](../internationalization-and-localization/localization.md)

**Text encoding & character terms (5):** [Character encoding](../text-in-software/character-encoding.md) · [Code unit](../text-in-software/code-unit.md) · [Enclosing mark](../text-in-software/enclosing-mark.md) · [Surrogate pair](../text-in-software/surrogate-pair.md) · [Unicode](../text-in-software/unicode.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [OpenType recommendations: Glyph 0, the .notdef glyph (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
* Foundations: [The Unicode Standard 18.0, chapter 5: Implementation Guidelines](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)

## Cited sources

1. "tofu being the nickname for the blank boxes that are shown when a computer or site lacks font support for a particular character" - More than 800 languages in a single typeface: creating Noto for Google, Monotype case study [https://www.monotype.com/resources/case-studies/more-than-800-languages-in-a-single-typeface-creating-noto-for-google](https://www.monotype.com/resources/case-studies/more-than-800-languages-in-a-single-typeface-creating-noto-for-google)
2. "An implementation may receive a code point to which a character is assigned in the Unicode Standard, but be unable to render it, because it lacks a font for the code point or is otherwise incapable of rendering it appropriately" - The Unicode Standard, Version 18.0, section 5.3 Unknown and Missing Characters [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
3. "If a document contains characters not supported by the character maps of the fonts contained in a font family list, a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, W3C Recommendation, section 2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
4. Our own test, January 2027, on a Mac with macOS 26.6: three letters of the script Nag Mundari, in Chrome 159 and Firefox 162. The Mac comes with Noto Sans Nag Mundari. Firefox showed boxes, also when the CSS named this font, and the letters when the page loaded its file
5. "user agents must display some form of missing glyph symbol for that character rather than attempting installed font fallback for that codepoint" (about Private Use Area characters, which many icon fonts use) - CSS Fonts Module Level 4, W3C [https://www.w3.org/TR/css-fonts-4/#char-handling-issues](https://www.w3.org/TR/css-fonts-4/#char-handling-issues)
6. "character codes that do not correspond to any glyph in the font should be mapped to glyph index 0. The glyph at this location must be a special glyph representing a missing character, commonly known as .notdef" - cmap: Character to Glyph Index Mapping Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/cmap](https://learn.microsoft.com/en-us/typography/opentype/spec/cmap)
7. "If a particular character cannot be displayed using any font, the user agent should indicate by some means that a character is not being displayed" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
8. "It is recommended that the shape of the .notdef glyph be either an empty rectangle, a rectangle with a question mark inside of it, or a rectangle with an “X”" - OpenType font recommendations, Glyph 0: the .notdef glyph (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
9. "any unrenderable character can only be indicated by some placeholder, such as displaying the hexadecimal value of the code point" - The Unicode Standard, Version 18.0, section 5.3 Unknown and Missing Characters [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
10. Our own test, December 2026: characters of the Tolong Siki script, for which our Mac has no font, in Firefox 162. Each one appeared as a box with its number inside, such as 011DB0, in all 32 fonts that we tried. In another test, code put the two halves of 👍 in boxes of their own, and Firefox showed D83D and DC4D
11. Our own test, December 2026: the same characters in Chrome 159 on a Mac. With the full files of Open Sans, Pacifico and Vazirmatn, whose `.notdef` has no drawing, only an empty space appeared. With the full files of 28 other fonts, a box or another shape appeared. With Open Sans loaded from the Google Fonts CSS address, a box from another font appeared
12. "This glyph should not be left without an outline as the user will only see what looks like a space if a glyph is missing and not be aware of the active font’s limitation" - OpenType font recommendations, Glyph 0: the .notdef glyph (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph](https://learn.microsoft.com/en-us/typography/opentype/spec/recom#glyph-0-the-notdef-glyph)
13. "Garbled or incorrectly rendered or processed characters, generally caused by using the wrong character encoding to interpret the bytes in a string or file" - Internationalization Glossary, W3C Group Note: Mojibake [https://www.w3.org/TR/i18n-glossary/#dfn-mojibake](https://www.w3.org/TR/i18n-glossary/#dfn-mojibake)
14. The guide for Puppeteer, a tool that can make a PDF from a web page, installs extra fonts on the computer that runs it: "Install latest chrome dev package and fonts to support major charsets (Chinese, Japanese, Arabic, Hebrew, Thai and a few others)" - Troubleshooting, Puppeteer documentation [https://pptr.dev/troubleshooting](https://pptr.dev/troubleshooting)
15. "1200..1248 ; Ethiopic # Lo [73] ETHIOPIC SYLLABLE HA..ETHIOPIC SYLLABLE QWA" and "1F300..1F3FA ; Common" - Scripts.txt, Unicode Character Database, version 18.0 [https://www.unicode.org/Public/18.0.0/ucd/Scripts.txt](https://www.unicode.org/Public/18.0.0/ucd/Scripts.txt). Our own check, December 2026: the character page gives Ethiopic for ሰ. "Common" is for characters that belong to no single script, such as the emoji 🎁 (U+1F381)
16. "text in Simplified Chinese, Traditional Chinese, Japanese, and Korean languages may share the same code point for an ideographic character, but speakers of these languages expect the glyphs used to vary in small details from language to language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
17. Our own test, December 2026: a page with three characters that no font on our Mac has. Copied from the page in Chrome 159, all three were right. From a PDF that Chrome made of the page, two programs gave none of them back, and a third gave two
18. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
