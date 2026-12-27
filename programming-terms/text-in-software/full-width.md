---
term: Full-width
slug: full-width
aliases:
  - fullwidth
  - zenkaku
keywords:
  - fullwidth
  - zenkaku
level: advanced
depth: deep
summary: >-
  A full-width character fills one full square cell, the same width as a typical
  Chinese, Japanese, or Korean character, while a half-width character takes
  about half of it.
related:
  - tategaki
  - font-coverage
  - character
child_of: character
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-east-asian (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-east-asian
    type: code
  - title: Halfwidth and Fullwidth Forms, U+FF00-FFEF (Unicode chart)
    url: https://www.unicode.org/charts/PDF/UFF00.pdf
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Full-width

## Definition

A full-width character fills one full square cell, the same width as a typical Chinese, Japanese, or Korean character, while a half-width character takes about half of it.<sup>1</sup>

### Why it matters in design systems

Chinese<sup>2</sup> and Japanese<sup>3</sup> text is traditionally set on a grid: each character sits in its own square cell, and the cells line up down the column and across the line. A full-width [character](character.md) fills the cell, which in typographic terms is one em, the full width of the type size; a half-width character takes about half of it.<sup>4</sup> The two names come from older East Asian encodings, where a half-width character took up one narrow column on the screen, and a full-width one took up two.<sup>5</sup> Latin letters and digits mixed into that text can be full-width or half-width. In horizontal Japanese text, letters usually keep the different widths of an ordinary font,<sup>6</sup> so the characters after them may no longer line up with the grid.

[Unicode](unicode.md) includes a Halfwidth and Fullwidth Forms block (U+FF00 to U+FFEF) that holds full-width Latin letters, digits, and punctuation, plus half-width Katakana and half-width Hangul, the Korean [script](../../language-terms/writing-systems-and-scripts/script.md).<sup>7</sup> Those exist mainly so that text from older character lists, the ones that predate Unicode, could be converted into Unicode and back without losing anything.<sup>8</sup>

Full-width digits also reach a form. A person who types with an [input method editor](../internationalization-and-localization/input-method-editor.md), software used to write languages such as Chinese and Japanese, may not know which width their digits have.<sup>9</sup> A phone number can then start with `０９０`, and a check that allows only `0` to `9` refuses it, as Chrome 159 did in our test (December 2026). So a developer makes the text field [component](../../design-terms/component.md) turn full-width digits into ordinary ones before the check,<sup>10</sup> and every form that uses the component can accept both.

### Example

A full-width comma `，` (U+FF0C), used in Chinese text, takes up the same square cell as a Han character such as `漢` (U+6F22), while the ordinary comma `,` (U+002C) is narrower.

### Common mistake

Treating the letters and digits in the Halfwidth and Fullwidth Forms block as the normal way to set width in Chinese, Japanese, and Korean text. Those characters exist largely for compatibility with the older character lists; using them as content can break search and matching, because a full-width `Ａ` (U+FF21) is a different character, with a different number, from a regular `A` (U+0041).

### In practice

* **CSS and [OpenType](../fonts/opentype.md):** `font-variant-east-asian: full-width` asks the font for its full-width shapes, and the text stays made of ordinary [code points](code-point.md). In the font, the wide shapes are the [OpenType feature](../fonts/opentype-features.md) `fwid`, and the half-width ones are `hwid`. See [font-variant-east-asian (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-east-asian).
* **Search with a normalized copy:** the NFKC form of [normalization](normalization.md) turns `Ａ` into `A`, so a search for one finds the other. Save the text as the person typed it, because NFKC also turns the Chinese comma `，` into an ordinary `,`.
* **Ask people who read the [language](../../language-terms/linguistics/language.md)** where they expect full-width or half-width digits and punctuation, and do not take the answer for Japanese as the answer for Chinese or Korean.

***

## References

**Parent:** [Character](character.md)

**Also called:**

* Fullwidth: the spelling in the [Unicode glossary](https://www.unicode.org/glossary/#fullwidth)
* Zenkaku: the Japanese word, in the same [glossary](https://www.unicode.org/glossary/#fullwidth)

### Related terms and mentions

<details>

<summary>To accept a number that people type: why does a form refuse the right digits? (2)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. If the text field turns wide digits into ordinary ones before it checks them, each form that uses it does not have to solve this again
* [Input method editor (IME)](../internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean. The digits it gives can be wide, so test phone and card number fields with one

</details>

<details>

<summary>To search or compare text: why does `Ａ` not match `A`? (3)</summary>

* [Code point](code-point.md): the number Unicode gives a character. `Ａ` is `U+FF21` and `A` is `U+0041`, so software sees two different characters
* [Normalization](normalization.md): rewriting text into one consistent form. NFKC, one of the forms, turns wide letters into ordinary ones, so use it to compare text in a search, and keep what the person typed
* [Unicode](unicode.md): the standard that gives every character a number. It has these wide letters mainly so that older text can be converted, so do not type them only for their look

</details>

<details>

<summary>To make letters wide in a design: which part has to do it? (3)</summary>

* [CSS](../css.md): the code that styles web pages. Its setting `font-variant-east-asian: full-width` changes the look, and the text stays ordinary, so people can still search for it
* [OpenType](../fonts/opentype.md): a font file format. A font in this format can hold a wide and a narrow shape for one character. Without the wide one, the text keeps its normal width and no error appears
* [OpenType features](../fonts/opentype-features.md): named groups of instructions in a font. `fwid` asks for wide shapes and `hwid` for narrow ones, so give a developer these names

</details>

<details>

<summary>To set Chinese, Japanese or Korean text: what has to line up? (4)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Their characters usually fill a square, so decide once which width Latin letters and numbers have beside them
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Ask its readers where they expect wide or narrow digits, because the habits are not the same everywhere
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma. The Chinese comma `，` fills a whole square, so an ordinary `,` in its place breaks the line of squares
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Latin letters can be wide and Hangul letters can be narrow, so look at the width and not only at the script

</details>

<details>

<summary>Backlinks: 5 pages that link to Full-width</summary>

**Text encoding & character terms (1):** [Normalization](normalization.md)

**Writing systems & script terms (3):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md)

**Typography (1):** [Figure styles](../../design-terms/typography/figure-styles.md)

</details>

### Further learning

* Code & specs: [font-variant-east-asian (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-east-asian)
* Foundations: [Halfwidth and Fullwidth Forms, U+FF00-FFEF (Unicode chart)](https://www.unicode.org/charts/PDF/UFF00.pdf)

## Cited sources

1. "Characters of East Asian character sets whose glyph image extends across the entire character display cell" ... "Characters of East Asian character sets whose glyph image occupies half of the character display cell" - Unicode Glossary: Fullwidth and Halfwidth [https://www.unicode.org/glossary/#fullwidth](https://www.unicode.org/glossary/#fullwidth)
2. "In principle, the characters, including Han characters (Hanzi) and punctuation, used in Chinese composition are squares with the ratio of 1:1, and are seamlessly arranged with one another" - Requirements for Chinese Text Layout, W3C [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/)
3. "In principle, all character frames of ideographic (cl-19), hiragana (cl-15) and katakana (cl-16) characters used in Japanese composition are designed in a square box, and these characters are composed without intervening spacing" - Requirements for Japanese Text Layout, W3C [https://www.w3.org/TR/jlreq/](https://www.w3.org/TR/jlreq/)
4. "By convention, 1/2 Em wide characters of East Asian legacy encodings are called "halfwidth" (or hankaku characters in Japanese); the others are called correspondingly "fullwidth" (or zenkaku) characters" - Unicode Standard Annex #11: East Asian Width [https://www.unicode.org/reports/tr11/](https://www.unicode.org/reports/tr11/)
5. "the two-display-cell width is known as the fullwidth or zenkaku form" - The Unicode Standard, Core Specification, Chapter 18, section 18.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
6. "In horizontal writing mode the basic approach is to use proportional Western fonts" - Requirements for Japanese Text Layout, W3C, section 3.2.2 [https://www.w3.org/TR/jlreq/](https://www.w3.org/TR/jlreq/)
7. "The characters in this block consist of fullwidth forms of the ASCII block (except SPACE), certain characters of the Latin-1 Supplement, and some currency symbols. In addition, this block contains halfwidth forms of the Katakana and Hangul Compatibility Jamo characters" - The Unicode Standard, Core Specification, Chapter 18, section 18.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
8. "To achieve round-trip conversion compatibility with such mixed-width encoding systems, it is necessary to encode both fullwidth and halfwidth forms of certain characters" - The Unicode Standard, Core Specification, Chapter 18, section 18.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
9. "many input mechanisms, particularly in Asia, do not allow you to easily enter characters in the form used by IDNA2008. Even if they do allow the correct character form, the user might not know which form they are entering", about full-width and half-width characters in the names of websites - RFC 5895, Mapping Characters for Internationalized Domain Names in Applications (IDNA) 2008, IETF, section 2 [https://www.rfc-editor.org/rfc/rfc5895.txt](https://www.rfc-editor.org/rfc/rfc5895.txt)
10. "as an example, "０" (FULLWIDTH DIGIT ZERO, U+FF10) would be mapped to "0" (DIGIT ZERO U+0030)" - RFC 8264, PRECIS Framework: Preparation, Enforcement, and Comparison of Internationalized Strings in Application Protocols, IETF, section 5.2.1 [https://www.rfc-editor.org/rfc/rfc8264.txt](https://www.rfc-editor.org/rfc/rfc8264.txt)
