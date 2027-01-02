---
term: Code point
slug: code-point
aliases:
  - codepoint
keywords:
  - codepoint
level: foundational
depth: core
summary: A code point is the unique number Unicode assigns to a character of text.
related:
  - character
  - unicode
  - character-encoding
  - plane-bmp
child_of: unicode
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Code Point (Unicode Glossary)
    url: https://www.unicode.org/glossary/#code_point
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Code point

## Definition

A code point is the unique number [Unicode](unicode.md) assigns to a [character](character.md) of text. Unicode is the standard that aims to give every character a number. The code point is how the character (unit of text) is identified in computer programming. For example, the code point for the character á is 225.<sup>1</sup> Developers write that number as `U+00E1`, as explained below.

The code point is what makes text portable: the same number identifies the same character in every system that follows the [Unicode Standard](unicode-standard.md). It also tells apart two characters that look alike. The [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) letter "a" is `U+0061`, and the [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) letter а is `U+0430`.<sup>2</sup> One code point can also look different: [fonts](../fonts/font.md) for Chinese and for Japanese can draw the same [Han character](../../language-terms/writing-systems-and-scripts/han-characters.md) in different ways.<sup>3</sup>

After `U+` comes the number in hexadecimal, a way of counting with sixteen digits, 0 to 9 and A to F, that developers use. In hexadecimal, 225 is E1. Zeros go in front when there are fewer than four digits.<sup>4</sup>

The numbers have a fixed range, called the codespace. It runs from 0 to 10FFFF in hexadecimal, which makes 1,114,112 possible code points.<sup>5</sup> Not every code point is assigned to a character.<sup>6</sup> Some are still free. Unicode calls them reserved, and keeps them for characters it has not added yet.<sup>7</sup>

Storing a code point requires a [character encoding](character-encoding.md) to turn it into bytes, the data actually written to a file or a database. The pieces that it is stored in are called [code units](code-unit.md). In short, a code point says which character it is, and code units are the room that the character takes. Visualizing the character in software requires a font that contains the correct [glyph](../fonts/glyph.md) to represent it.

One code point is not always one character on screen. The letter á has a code point of its own, and it can also be stored as two code points: the letter "a" and an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md). An emoji can be built from several. What a reader counts as one character is, roughly, a [grapheme cluster](grapheme-cluster.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a code point is part of the specifications and content guidelines, the documents that tell people what to build and what to write, and is related to the fonts and to the [components](../../design-terms/component.md) that compare text, such as a search. It matters because two characters can look almost the same to a person, and software treats them as different. So your team has to decide which characters a guideline names by their code point, and not only by how they look. Start with names and labels that have an apostrophe, a dash or a [quotation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) in them. Then the writer, the designer and the developer all use the same one.

Say your product shows the name Hawaiʻi. The character between the two letters "i" is the ʻokina, which stands for a sound in Hawaiian. Its code point is `U+02BB`.<sup>8</sup> The ʻokina looks a lot like the opening quotation mark ‘, which is `U+2018`. A writer puts the quotation mark into a label by mistake, and nobody sees the difference. Then somebody types the name with the ʻokina into your search. If the search compares the text character by character, it does not find the label.<sup>9</sup> Even [normalization](normalization.md), which rewrites text so that two ways of storing it match, does not help, because these are two different characters.

So the content guideline says: "Write Hawaiʻi with the ʻokina, `U+02BB`." A writer can copy the right character from it, and a developer can check which one is stored. People may also type the name with a straight apostrophe or a quotation mark, or leave the ʻokina out, so the writer lists those spellings, and a developer makes the search find the label from each one. Then a designer checks the font together with a developer, in the browser's developer tools (in Chrome under Elements, Computed, Rendered Fonts, and in Firefox in the Fonts tab),<sup>10</sup> because a font can have the quotation mark and not the ʻokina. In our test on a Mac, that was true of Verdana and Gill Sans.<sup>11</sup> The browser then takes the ʻokina from another font, called a [fallback font](../fonts/fallback-font.md), and the name can still look right.

A code point does not say everything. For a Han character, the guideline names the [language](../../language-terms/linguistics/language.md) of the text as well, and for Chinese also Simplified or Traditional, because the same number can be drawn in different ways.

If you are counting text for a limit, a [truncation](../internationalization-and-localization/truncation.md), or to move the cursor by one place, do not rely on the code point. It can match what your reader counts in one name, and be wrong in the next, because of an accent, a vowel [mark](../../language-terms/writing-systems-and-scripts/mark.md), or an emoji. Grapheme clusters come closer to what your reader counts.

***

## References

**Parent:** [Unicode](unicode.md)

### Related terms and mentions

<details>

<summary>To report a character that looks wrong: what does the number tell you? (5)</summary>

* [Character](character.md): the unit of text that the number stands for. Give a developer the numbers of the stored text as well as a picture, because two characters can look the same
* [Character encoding](character-encoding.md): the way the number is written into a file. If software reads the file with another encoding, it gets other numbers, and a reader sees odd characters
* [Fallback font](../fonts/fallback-font.md): the font that software uses when yours has no shape for a character. A font can have a quotation mark and not the ʻokina, so check which font shows it
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The number can be right and a box can still appear, because no available font has a shape for the character
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. The number does not say how the character looks, so the same number can look different in two fonts

</details>

<details>

<summary>To name a character in a guideline: is it the one you mean? (8)</summary>

* [Component](../../design-terms/component.md): a reusable part of an interface, such as a search. If it compares text character by character, it does not match two characters that only look alike, so test it with both
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): used to write Russian and other languages. Its а is `U+0430` and the Latin "a" is `U+0061`, so check the number when somebody pastes a letter from another text or types it on another keyboard
* [Design system](../../design-terms/design-system.md): a set of related systems for the design decisions that teams, tools and technologies share. Name an easily confused character by its code point in the guidelines there, so that every team types the same one
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used to write Chinese and, in part, Japanese and Korean. One code point can be drawn differently for Chinese and for Japanese, so name the language of the text as well
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Ask a developer to mark the language of the text in the code as well, because readers of each language expect some Han characters to be drawn differently
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write English, French and many other languages. Some of its letters look like Greek or Cyrillic ones, and each has a number of its own
* [Normalization](normalization.md): rewriting text into one consistent form. It matches two ways of storing é, and it does not match two characters that only look alike
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol that structures written text and does not represent a sound. The ʻokina stands for a sound, so do not use a quotation mark in its place, even when the two look almost the same

</details>

<details>

<summary>To limit, cut or count text: does one number stand for what a reader counts as one? (6)</summary>

* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. The size that code gives for a text is often a count of these, so one code point can count as two
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. It can have a number of its own, so á can be one number in one name and two in the next
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. An emoji can have several numbers, so count these instead when people see the limit
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. The vowel marks of Hindi have numbers of their own, so a word can have more numbers than a reader counts units
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. An accented letter such as á can have one number, or be built from two, so counting numbers does not count what a reader sees
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. A cut between two numbers can take the accent off its letter, or break an emoji into parts

</details>

<details>

<summary>To support a new language: do the symbols of its script have numbers yet? (2)</summary>

* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Not every script has numbers in Unicode, and without them other people's software cannot read the text
* [Unicode Standard](unicode-standard.md): the published specification with all the numbers. Look up which version added a character, because an older phone or font may not know it yet

</details>

<details>

<summary>Backlinks: 22 pages that link to Code point</summary>

**Text encoding & character terms (12):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Surrogate pair](surrogate-pair.md) · [Unicode](unicode.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (7):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md)

**Font terms (1):** [Glyph](../fonts/glyph.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Code Point (Unicode Glossary)](https://www.unicode.org/glossary/#code_point)

## Cited sources

1. "For example, the code point for the letter á in the Unicode coded character set is 225 in decimal, or 0xE1 in hexadecimal notation" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
2. "0061 LATIN SMALL LETTER A" and "0430 CYRILLIC SMALL LETTER A" - The list of character names, Unicode 18.0.0 [https://www.unicode.org/Public/18.0.0/ucd/NamesList.txt](https://www.unicode.org/Public/18.0.0/ucd/NamesList.txt)
3. "There may be a wide variation in the glyphs used in different countries and for different applications" - The Unicode Standard, Version 18.0, Core Specification, Chapter 18: East Asia, on Han characters [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
4. "Leading zeros are omitted, unless the code point would have fewer than four hexadecimal digits" - The Unicode Standard, Version 18.0, Core Specification, Appendix A: Notational Conventions [https://www.unicode.org/versions/Unicode18.0.0/core-spec/appendix-a/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/appendix-a/)
5. "the codespace consists of the integers from 0 to 10FFFF16, comprising 1,114,112 code points available for assigning the repertoire of abstract characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
6. "Not all code points are assigned to encoded characters" - Unicode Glossary: Code Point [https://www.unicode.org/glossary/#code\_point](https://www.unicode.org/glossary/#code_point)
7. "Any code point of the Unicode Standard that is reserved for future assignment" - Unicode Glossary: Reserved Code Point [https://www.unicode.org/glossary/#reserved\_code\_point](https://www.unicode.org/glossary/#reserved_code_point)
8. "U+02BB ʻ MODIFIER LETTER TURNED COMMA is used to represent the ʻokina (glottal stop) in the orthography for Hawaiian" - The Unicode Standard, Version 18.0, Core Specification, Chapter 7 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
9. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: JavaScript did not find Hawaiʻi with `U+02BB` in a text that had it with `U+2018`, and the two were still different after NFC and after NFKC. It did not match the spellings with a straight apostrophe or without the ʻokina either
10. "open Elements > Computed, scroll all the way down, and, under Rendered Fonts" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects); "The top section of the Font Editor shows the fonts used by the currently inspected element" - Edit fonts, Firefox DevTools documentation [https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_fonts/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_fonts/index.html)
11. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: of 15 fonts, Verdana, Gill Sans, Optima, Trebuchet MS and Impact had `U+2018` and not `U+02BB`. We compared the width of each character with two different fallback fonts behind it
