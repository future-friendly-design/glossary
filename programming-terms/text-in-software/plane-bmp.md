---
term: Plane / Basic Multilingual Plane
slug: plane-bmp
aliases:
  - BMP
  - Unicode plane
  - supplementary plane
keywords:
  - BMP
  - Unicode plane
  - supplementary plane
level: intermediate
depth: core
summary: >-
  A plane is one slice of Unicode's numbering range, 65,536 numbers long; the
  Basic Multilingual Plane is the first slice, and it holds most of the
  characters in everyday use.
related:
  - code-point
  - surrogate-pair
  - utf-16
  - unicode
child_of: unicode
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Plane (Unicode Glossary)
    url: https://www.unicode.org/glossary/#plane
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Plane / Basic Multilingual Plane

## Definition

A plane is one slice of [Unicode](unicode.md)'s numbering range, 65,536 numbers long;<sup>1</sup> the Basic Multilingual Plane is the first slice, and it holds most of the characters in everyday use.<sup>2</sup>

For example, the letter "A" and न, used to write Hindi, are in the first plane, and 👍 is in the next one. The planes are numbered from 0, so these are Plane 0 and Plane 1.

Unicode is the standard that aims to give every [character](character.md) a number, called its [code point](code-point.md). There are about 1.1 million numbers, in 17 planes:<sup>3</sup>

| Plane | What it holds | For example |
| --- | --- | --- |
| 0, the Basic Multilingual Plane (BMP) | Most characters in everyday use | A, न, 王 |
| 1 | Most emoji. Many historic [scripts](../../language-terms/writing-systems-and-scripts/script.md), and some that people use today, such as Adlam | 👍 |
| 2 and 3 | More [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), used to write Chinese and, in part, Japanese and Korean. Most are rare, and a few are common in Cantonese. Also Seal, the old script that Han characters come from | 𨋢, a word for a lift (an elevator)<sup>4</sup> |
| 4 to 13 | No characters yet<sup>5</sup> | |
| 14 | A few special characters that people do not see | |
| 15 and 16 | Numbers that a company or a group can give a meaning of its own | |

You can see the plane in the way that a number is written. After `U+` comes the number in hexadecimal, a way of counting in which the letters A to F are digits too. Four digits mean the first plane: न is `U+0928`, and the last number there is `U+FFFF`. Five or six digits mean another plane: 👍 is `U+1F44D`.

Characters outside the first plane also take more room. In [UTF-8](utf-8.md), the usual way to store files, each one takes four bytes. In [UTF-16](utf-16.md), which JavaScript uses inside, each one takes two units, called a [surrogate pair](surrogate-pair.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a plane is part of the text that your product stores and shows, and is related to the [fonts](../fonts/font.md) that you choose and to the tools that save the text, such as a database. It matters because a font or a tool can handle every common character, and still not one that is outside the first plane. So your team has to decide which fonts and tools are tested with such a character before you choose them. Then people can use the everyday words of their own city.

Say your product opens in Hong Kong. A designer looks for a font, and tests the common character 升 ("rise") and the Cantonese word 𨋢, which is `U+282E2`. This is what three free fonts have (December 2026):<sup>6</sup>

| [Noto font](../fonts/noto-fonts.md) | 升 | 𨋢 |
| --- | --- | --- |
| Noto Sans HK, for Hong Kong | Yes | Yes |
| Noto Sans TC, for Traditional Chinese | Yes | Yes |
| Noto Sans SC, for Simplified Chinese | Yes | No |

The screen can hide the "No". On the designer's Mac, 𨋢 looked right with all three fonts, because the browser took it from another font when Noto Sans SC did not have it. So a developer opens the browser's developer tools, and looks up which font was used for 𨋢: in Chrome under Elements, Computed, Rendered Fonts, and in Firefox in the Fonts tab.<sup>7</sup> The font has to be the one that the designer chose, and Chrome has to say "Network resource" beside it. "Local file" means that the font came from this computer, and other people may not have it. The page on [font coverage](../fonts/font-coverage.md) has other ways. The team chooses Noto Sans HK, and the developer checks 𨋢 once more on the finished page, in each [weight](../fonts/font-weight.md) that the product uses. If your product shows Simplified Chinese in another font, that is a signal: the font may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language), the part of your [design tokens](../../design-terms/design-token.md) that changes with the active language.

Then the developer tests the database, the place where the product keeps its saved data: save 𨋢 in a comment, and open the comment again. This shows whether there is room for characters outside the first plane. If 𨋢 is not the same, and the database is MySQL, it may have an old setting. Ask for `utf8mb4`, as the page on [UTF-8](utf-8.md) explains.

How do you find such a character for another [language](../../language-terms/linguistics/language.md)? Ask somebody who reads it: "Which common words are often missing in apps, or look wrong?" A developer then looks up each character of those words on the [character page](https://util.unicode.org/UnicodeJsps/character.jsp) of Unicode. If a number has five or six digits after `U+`, test your fonts with that character. For many languages there is none. Then test the font with the words themselves.

An emoji such as 👍 shows the same mistake in a database. It says nothing about your font, because emoji usually come from a font of their own.

***

## References

**Parent:** [Unicode](unicode.md)

**Also called:**

* BMP: the short form of Basic Multilingual Plane, also in the [Unicode glossary](https://www.unicode.org/glossary/#BMP)

### Related terms and mentions

<details>

<summary>To choose a font or a tool: does it go past the first plane? (8)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Keep one test character for each script there, so that nobody tests a new tool with English only
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. A token for the typeface can hold one font for Hong Kong and another for Simplified Chinese, so test the character in each of them
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. It can have the common characters of a language and lack the ones in another plane
* [Font coverage](../fonts/font-coverage.md): the set of characters a font has shapes for. "Supports Chinese" does not say whether that goes past the first plane, so check the character itself
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. Some of its characters are in another plane, so test with more than the common ones
* [Noto fonts](../fonts/noto-fonts.md): a collection of free fonts for many scripts. Those for Hong Kong, Traditional Chinese, Simplified Chinese and Japanese do not hold the same characters, so check yours
* [Theme](../../design-terms/theme.md): the values of your tokens in one context. When each language has its own font, repeat the test with the theme of that language turned on
* [UTF-8](utf-8.md): the encoding for files and the web. It takes four bytes for a character outside the first plane, and an old setting in MySQL has room for three

</details>

<details>

<summary>To find out why only some text breaks: how is it stored? (7)</summary>

* [Character](character.md): the basic unit of text that software stores. Most of the ones people use every day are in the first plane, so a problem with the others can stay hidden until somebody types an emoji
* [Code point](code-point.md): the number Unicode gives a character. When it has five or six digits after `U+`, the character is outside the first plane
* [Font weight](../fonts/font-weight.md): how thick the strokes are. A bold file can lack a character that the regular one has, so look at 𨋢 in both
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Fulani can be written in Adlam, a script outside the first plane, so a problem that English never shows can reach every word
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Many historic ones and some in use today are outside the first plane, so look up yours before you test
* [Surrogate pair](surrogate-pair.md): the two code units that UTF-16 uses for a character outside the first plane. Code that cuts text can split them, and then the character is broken
* [UTF-16](utf-16.md): an encoding that JavaScript uses inside. This is where an emoji gets a length of two, so do not use that number as a limit

</details>

<details>

<summary>Backlinks: 5 pages that link to Plane / Basic Multilingual Plane</summary>

**Text encoding & character terms (3):** [Surrogate pair](surrogate-pair.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md)

**Font terms (1):** [Font coverage](../fonts/font-coverage.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Plane (Unicode Glossary)](https://www.unicode.org/glossary/#plane)

## Cited sources

1. "contiguous Unicode code points, where the first code point is an integer multiple of 65,536" - Unicode Glossary: Plane, which gives the size as "A range of 65,536" [https://www.unicode.org/glossary/#plane](https://www.unicode.org/glossary/#plane)
2. "By far the majority of all Unicode characters for almost all textual data can be found in the BMP" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "Planes are numbered from 0 to 16, with the number being the first code point of the plane divided by 65,536" - Unicode Glossary: Plane [https://www.unicode.org/glossary/#plane](https://www.unicode.org/glossary/#plane). What each plane holds: "This includes many historic scripts, a number of lesser-used contemporary scripts, special-purpose invented scripts, notational systems or large pictographic symbol sets" ... "While there are a small number of common-use CJK characters in the SIP (for example, for Cantonese usage), the vast majority of Plane 2 characters are extremely rare or of historical interest only" ... "This plane also includes a block for the Seal script, the major historic precursor to the Han script" ... "Plane 15 and Plane 16 are allocated for private use" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "(Cant.) an elevator (from the British 'lift')" - Unihan data for U+282E2, Unicode [https://www.unicode.org/cgi-bin/GetUnihanData.pl?codepoint=282E2](https://www.unicode.org/cgi-bin/GetUnihanData.pl?codepoint=282E2)
5. "All other planes are reserved; there are no characters assigned in them", after Planes 0 to 3 and 14 to 16 are described - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, section 2.9 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
6. Our own check, December 2026, of the characters that Google Fonts lists for each font, such as Noto Sans HK [https://fonts.googleapis.com/css2?family=Noto+Sans+HK](https://fonts.googleapis.com/css2?family=Noto+Sans+HK), and of the font file of Noto Sans SC. With Noto Sans SC, Chrome 159 and Firefox 162 on a Mac both showed 𨋢, although the font does not have it
7. "open Elements > Computed, scroll all the way down, and, under Rendered Fonts" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects); "The top section of the Font Editor shows the fonts used by the currently inspected element" - Edit fonts, Firefox DevTools documentation [https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_fonts/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_fonts/index.html); "Network resource" and "Local file", the two labels in the source of Chrome's developer tools - Chrome DevTools [https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts](https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts)
