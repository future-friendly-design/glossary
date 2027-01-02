---
term: Unicode
slug: unicode
aliases: []
level: foundational
depth: core
summary: >-
  Unicode is the standard that aims to give every character in the world's
  scripts a unique number.
related:
  - code-point
  - character-encoding
  - utf-8
  - plane-bmp
  - characters-encoding
child_of: characters-encoding
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Unicode (Unicode Glossary)
    url: https://www.unicode.org/glossary/#unicode
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Unicode

## Definition

Unicode is the standard that aims to give every [character](character.md) in the world's scripts a unique number.<sup>1</sup> A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). Unicode is developed and maintained by the [Unicode Consortium](https://home.unicode.org/),<sup>2</sup> a nonprofit organization.

For example, the number of the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) symbol न is 2344. A computer can only store numbers, so somewhere there has to be a list saying which number means which character.

Before Unicode, different organizations made different lists, and one list could cover only a few languages.<sup>3</sup> When text moved between systems, software could open it with the wrong list, and the wrong characters could appear. Unicode's contribution is a single agreement: one number per character, the same number everywhere. So software can store, search and exchange text in different languages with one list.<sup>4</sup>

Unicode writes the number 2344 as `U+0928`, which is the same number in hexadecimal, a way of counting with sixteen digits. A number like this is called a [code point](code-point.md), and there is room for about 1.1 million of them.<sup>5</sup> What a reader sees as one letter can have two numbers, because é can be stored as one character or two. The published specification is the [Unicode Standard](unicode-standard.md), and new versions still add characters. Two capital letters of Haíɫzaqvḷa, an [endangered language](../../language-terms/linguistics/endangered-language.md) in Canada, were added only in September 2024.<sup>6</sup>

What Unicode does not do is just as important. Before somebody's name appears on a screen, three more things have to happen, and none of them is done by the list of numbers:

| What has to happen | What does it | What you may see when it goes wrong |
| --- | --- | --- |
| Each number is stored as bytes, the small numbers that a computer can store | A [character encoding](character-encoding.md) such as [UTF-8](utf-8.md). Unicode defines three of these encodings,<sup>7</sup> so the word "Unicode" does not tell you which one a file or a database uses | Odd characters, such as Ã© where é should be<sup>8</sup> |
| Software finds a shape for each character | The browser or the app, which looks for the shape in a [font](../fonts/font.md). A font covers only the characters it was drawn for | Empty boxes, called [tofu](../fonts/tofu.md), or a font that you did not choose<sup>9</sup> |
| Software picks the right shapes and puts each one in its place, which is called [text shaping](../text-shaping-and-layout/text-shaping.md) | A [shaping engine](../text-shaping-and-layout/shaping-engine.md), with instructions from the font<sup>10</sup> | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters that stand apart when they should connect |

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), Unicode is part of the code that stores and shows text, and is related to the [components](../../design-terms/component.md) that show what people write, to the fonts, and to the scripts that your product supports. It matters because a product that uses Unicode can store a person's name and still not be able to show it. So your team has to decide which checks a component has to pass before you say that it supports a language. Start with three checks: the text is saved, a font that your team chose shows every character that the language uses, and the shapes are the right ones, in the right places. Then people see their own words on the screen, and not a row of empty boxes.

Say your product already supports Amharic, which is written in the [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). The specification of your comment component says "supports Unicode". Somebody writes the Amharic greeting ሰላም ("selam", "peace"), and it is saved correctly. But your font has no shapes for Ethiopic. If a reader's device has another font for it, the browser can use that one, which nobody on your team chose. If not, three empty boxes may appear. So "supports Unicode" says how a product stores text, and not whether people can read it.

So your team replaces those two words with the three checks. Somebody writes ሰላም in a comment, saves it and opens it again: it is still there, so the first check passes. On the designer's Mac the word also looks fine, because the Mac comes with a font for it.<sup>11</sup> So a developer opens the browser's developer tools, which can show the font that was used: in Chrome under Elements, Computed, Rendered Fonts, and in Firefox in the Fonts tab.<sup>12</sup> The font is not one that your team chose, so the second check fails. A designer chooses a font for Ethiopic. A developer makes the page load the font file, and names the font in the code as a [fallback font](../fonts/fallback-font.md), the one that is used when your main font has no shape for a character. Then the developer looks in Chrome's developer tools again. Beside the name of the new font, it has to say "Network resource". "Local file" means that the font came from this computer, so other people may still see boxes.<sup>13</sup> After that, somebody who reads Amharic looks at the comment, and says whether every shape is right. But ሰላም tests only three characters, so that person needs longer text too. The new font may need more room above and below the line, so look at the [line height](../../design-terms/typography/line-height.md) too.

These checks are about characters and shapes. The spelling and punctuation rules of a language are part of its [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md), and need a check of their own. How a list is sorted ([collation](../internationalization-and-localization/collation.md)) and how text is counted are separate decisions.

***

## References

**Parent:** [Characters, encoding & text model](../../terms/characters-encoding.md)

### Related terms and mentions

<details>

<summary>To show a name: Unicode has the characters, so why is it not on the screen? (6)</summary>

* [Character](character.md): the basic unit of text that Unicode numbers. Software saves the character and not its shape, so ask a developer whether the characters of a name were saved before you look for another font
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. It covers only some of the characters in Unicode, so check it for each language you support
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. Unicode gives each character a number and does not draw it, so the shape always comes from a font
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that picks the shapes and places them. Tools can use different ones, so a word that looks right in the browser still has to be tested in the design tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step that picks shapes from a font and places them. When it goes wrong, every Arabic letter can be there and still not connect to the next
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. The name is usually still stored correctly, so add a font and do not type it again

</details>

<details>

<summary>To store a name: what do you still have to choose, so that it does not come back as odd characters? (3)</summary>

* [Character encoding](character-encoding.md): the way the numbers are written into a file. A tool that reads a UTF-8 file with an older encoding turns é into Ã©, so ask every tool which encoding it uses
* [Code point](code-point.md): the number itself, written like `U+00E9`. When a character is wrong, ask a developer for the numbers of the stored text, because the screen does not show them
* [UTF-8](utf-8.md): the encoding to ask for in files and on the web. "We use Unicode" does not say that a tool uses it, so name UTF-8 in your specification

</details>

<details>

<summary>To say that a component supports a language: what do you check first? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): most of its letters connect in a word. Software connects them when it shows the text, so test that in every tool that shows it
* [Component](../../design-terms/component.md): a reusable part of an interface, such as a comment. Write the checks in its specification, because "supports Unicode" says only that the text can be stored
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. Some vowel marks are stored after a consonant and shown before it, so a font alone is not enough
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): used to write Amharic and other languages. Unicode has its characters, and a font made for English may have no shapes for them, so choose a font for it
* [Fallback font](../fonts/fallback-font.md): the font that software uses when your main font has no shape for a character. Name one for each script you support, and one each for Simplified Chinese, Traditional Chinese, Japanese and Korean, or the device chooses for you
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A font for another script can need more of it, so check it after you add one
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. It can be stored as a character of its own, so the font needs a shape for it, and the software has to put it in the right place
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual element of a script. Unicode calls it a character, so when a developer asks which characters you need, list the symbols and the marks of each language

</details>

<details>

<summary>To support a language: what does Unicode leave to you? (8)</summary>

* [CLDR](../internationalization-and-localization/cldr.md): a shared collection of data about languages. Unicode has the characters of a date, and CLDR says whether the day or the month comes first in each place
* [Collation](../internationalization-and-localization/collation.md): the rules for putting text in order. A list sorted by Unicode numbers puts "Zorn" before "anna", so ask for the rules of the reader's language
* [Design system](../../design-terms/design-system.md): a set of related systems for the design decisions that teams, tools and technologies share. Decide there which font shows which script, because storing text as Unicode does not settle it
* [Endangered language](../../language-terms/linguistics/endangered-language.md): a language at risk of falling out of use. Check that Unicode has every character it needs, because two capital letters of Haíɫzaqvḷa were missing until 2024. A letter with a mark can be stored as two characters, and is then not missing
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Its characters can all be in Unicode while people still have no keyboard to type them
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. One that was added a short time ago may still have no font on your readers' devices
* [Unicode Standard](unicode-standard.md): the published specification. Look up the version that added a script, and then check whether your platforms support that version
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. A font can have every character, and the quotation marks can still be the wrong ones, so check the rules as well

</details>

<details>

<summary>Backlinks: 73 pages that link to Unicode</summary>

**Text encoding & character terms (18):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (36):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Matra](../../language-terms/writing-systems-and-scripts/matra.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Pictographic](../../language-terms/writing-systems-and-scripts/pictographic.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (3):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Sign language](../../language-terms/linguistics/sign-language.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Font terms (8):** [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Font subsetting](../fonts/font-subsetting.md) · [Glyph](../fonts/glyph.md) · [Noto fonts](../fonts/noto-fonts.md) · [OpenType](../fonts/opentype.md) · [SIL fonts](../fonts/sil.md) · [Tofu](../fonts/tofu.md)

**Internationalization & localization terms (6):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [CLDR](../internationalization-and-localization/cldr.md) · [ICU](../internationalization-and-localization/icu.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Unicode (Unicode Glossary)](https://www.unicode.org/glossary/#unicode)

## Cited sources

1. "The Unicode Consortium provides a large, single character set that aims to include all the characters needed for any writing system in the world" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/); "The Unicode Standard provides a unique number for every character, no matter what platform, device, application or language" - What is Unicode?, Unicode Consortium [https://www.unicode.org/standard/WhatIsUnicode.html](https://www.unicode.org/standard/WhatIsUnicode.html)
2. "Unicode is developed and maintained by the Unicode Consortium" - Unicode Glossary: Unicode [https://www.unicode.org/glossary/#unicode](https://www.unicode.org/glossary/#unicode); "The Unicode Consortium is a non-profit, 501(c)(3) organization" - What is Unicode?, Unicode Consortium [https://www.unicode.org/standard/WhatIsUnicode.html](https://www.unicode.org/standard/WhatIsUnicode.html)
3. "different organizations have assembled different sets of characters and created encodings for them – one set may cover just Latin-based Western European languages (excluding EU countries such as Bulgaria or Greece), another may cover a particular Far Eastern language (such as Japanese)" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
4. "Unicode provides a uniform means for storing, searching, and interchanging text in any language" - Unicode Glossary: Unicode [https://www.unicode.org/glossary/#unicode](https://www.unicode.org/glossary/#unicode)
5. "the codespace consists of the integers from 0 to 10FFFF16, comprising 1,114,112 code points available for assigning the repertoire of abstract characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
6. "until version 16.0 of the standard, released in September 2024, two capital letters needed to write Haíɫzaqvḷa remained absent" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
7. "The Unicode Standard provides three distinct encoding forms for Unicode characters, using 8-bit, 16-bit, and 32-bit units. These are named UTF-8, UTF-16, and UTF-32" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, section 2.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
8. "Garbled or incorrectly rendered or processed characters, generally caused by using the wrong character encoding to interpret the bytes in a string or file" - Internationalization Glossary, W3C Group Note: Mojibake [https://www.w3.org/TR/i18n-glossary/#dfn-mojibake](https://www.w3.org/TR/i18n-glossary/#dfn-mojibake)
9. "a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, W3C Recommendation, section 2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
10. "For many of the scripts supported in Unicode, these steps involve script-specific layout rules, including complex joining, reordering, and positioning behavior. Implementing these rules is the job of the shaping engine" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html); GSUB "Contains information about glyph substitutions to handle single glyph substitution" and "multiple glyph substitution (ligatures)"; GPOS "Contains information about X and Y positioning of glyphs to handle" several kinds, among them "mark attachment" - OpenType Layout overview (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
11. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: ሰላም was shown when the only font asked for was Arial, which has no Ethiopic shapes. It was as wide as in Kefa, a font that comes with the Mac
12. "open Elements > Computed, scroll all the way down, and, under Rendered Fonts" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects); "The top section of the Font Editor shows the fonts used by the currently inspected element" - Edit fonts, Firefox DevTools documentation [https://firefox-source-docs.mozilla.org/devtools-user/page\_inspector/how\_to/edit\_fonts/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_fonts/index.html)
13. "Network resource" and "Local file", the two labels in the source of Chrome's developer tools - Chrome DevTools [https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts](https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts). In our own test, January 2027, in Chrome 159 on a Mac, ሰላም was shown in Kefa both when the page loaded the font file and when the file was missing. Only the first was reported as a font from the page
