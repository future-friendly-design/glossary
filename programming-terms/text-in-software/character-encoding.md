---
term: Character encoding
slug: character-encoding
aliases:
  - text encoding
  - charset
keywords:
  - text encoding
  - charset
level: foundational
depth: deep
summary: >-
  A character encoding is the agreed way of turning characters into bytes, the
  small numbers a computer can store, and back again so they can be displayed as
  text in software.
related:
  - utf-8
  - utf-16
  - unicode
  - code-point
  - characters-encoding
child_of: characters-encoding
status: voice-passed
updated: 2026-12-29
contributors:
  - sam-gordashko
further_reading:
  - title: Encoding Standard (WHATWG)
    url: https://encoding.spec.whatwg.org/
    type: code
  - title: 'Character encodings: Essential concepts (W3C)'
    url: https://www.w3.org/International/articles/definitions-characters/
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Character encoding

## Definition

A character encoding is the agreed way of turning [characters](character.md) into bytes, the small numbers a computer can store, and back again so they can be displayed as text in software.<sup>1</sup>

A computer can only store numbers. Not letters, not shapes, only numbers. So to save the word "cat", something has to turn `c`, `a`, and `t` into numbers, and turn those numbers back into letters when the file is opened again. For that to work, the software that saves the file and the software that opens it must agree on what the numbers in the file mean. That agreement is the character encoding.

Today there are two kinds of number. The first is the character's [code point](code-point.md), its number in [Unicode](unicode.md), the standard that aims to give every character one.<sup>2</sup> For example, `é` has the number 233. The second kind is the bytes in the file. The character encoding says which bytes stand for which code point. An encoding called [UTF-8](utf-8.md) saves 233 as two bytes, 195 and 169.

Latin-1 is one of the older lists for character encoding, still sitting in older files and databases. Here are three characters in both encodings. `न` belongs to [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the [script](../../language-terms/writing-systems-and-scripts/script.md) that Hindi is written in:

| Character | Unicode's number | Stored by UTF-8 as | Stored by Latin-1 as   |
| --------- | ---------------- | ------------------ | ---------------------- |
| `A`       | 65               | 65                 | 65                     |
| `é`       | 233              | 195, 169           | 233                    |
| `न`       | 2344             | 224, 164, 168      | cannot store it at all |

Two things can go wrong. The first is about reading. If the software that saves the text uses one character encoding and the software that opens it uses a different one, the text being shown as [glyphs](../fonts/glyph.md) on the page, the shapes you see, can be different from the characters being stored in the file to represent the text. Save `é` as UTF-8, and the file holds the bytes 195 and 169. Software that uses Latin-1 takes each byte for a whole character, so you see `Ã` for 195 and `©` for 169. That failure has a name, mojibake.<sup>3</sup> If nobody has saved the wrong text, a developer can still open the file with the right encoding.

The second is about saving. Latin-1 simply has no number for `न`, so a product using it cannot store the `न` in a name at all. Not truncated, not garbled. Impossible. Some software then stops with an error, and some saves a plain `?` in its place.<sup>4</sup>

Early character encodings did two jobs at once: they listed the characters, and set the number that each one was saved as. Many had room for about 256 characters. Some covered English and some European [languages](../../language-terms/linguistics/language.md), and left no room for Hindi, Chinese, or Amharic, because the people who built them were not designing for those languages. Usually, two encodings could not be mixed in one page or one database, the place where a product keeps its saved data.<sup>5</sup>

Unicode split those two jobs. Unicode owns the list and its numbers. The character encoding owns the second half: the rule for writing those numbers into a file.<sup>6</sup> So UTF-8 is not an alternative to Unicode. It is one of Unicode's own encodings, and stores every Unicode character in one to four bytes.<sup>7</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a character encoding is part of the code that stores text, and is related to the [components](../../design-terms/component.md) where people type, such as a form field. It matters because one older encoding, in any tool behind the form, can limit whose names the product can save. So your team has to decide which names, in more than one script, every form is tested with, and to ask for UTF-8 in every tool and database that can use it, old ones too. Then people see their names the way they typed them.

Somebody types their name, नमन, into a form, and the next page shows `???`. Some software behind the form used a character encoding that has no numbers for these characters, so it saved a `?` for each one. Correcting the encoding afterwards does not bring the name back. If no other tool still has it, the person has to type it again.

A name such as Anna usually goes through, so the team may not notice. That is why every form is tested with नमन as well as Anna.

### Common mistake

Assuming it is already handled. Encoding is invisible when it works, so nobody checks it, and every tool has a default that is probably UTF-8 but might not be. The bug then hides, because plain English letters look right in almost every encoding that browsers can read.<sup>8</sup> It appears the first time somebody enters an accented name, a curly [quotation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md), an emoji, or any script other than [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md). By then the broken text is usually already saved, so a developer has to correct both the setting and the saved text. `Ã©` can often be turned back into `é`,<sup>9</sup> and a plain `?` cannot.

### In practice

For files and the web, the answer is always UTF-8. The WHATWG, the group that writes the HTML standard, requires it for new formats.<sup>10</sup> What a design systems team can do:

* **Ask what the whole chain uses.** Design tool, website or app, database, exports, and any spreadsheet a translator opens. One step disagreeing can corrupt everything after it, and the step that breaks it is rarely the one where anybody notices. To find it, follow one name from step to step. A designer can look at the form, an export or the spreadsheet, and a developer at the database and at what one step sends to the next.
* **Ask for the exact setting.** In the database MySQL, `utf8` has been the name of an older setting that has no room for most emoji, or for scripts such as Adlam. Ask for `utf8mb4` instead.<sup>11</sup> A database that uses [UTF-16](utf-16.md), another of Unicode's encodings, can store them all too.<sup>12</sup>
* **Test with text you cannot read.** Put a name in a script your team does not use into every form, and an emoji such as 👍 where a form accepts one. Save them and load them back. You can compare a name that you cannot read: paste both versions into a spreadsheet, and `=EXACT(A1,B1)` shows `TRUE` when they are the same.<sup>13</sup> If not, ask a developer, and look for the signs in the table below.
* **Learn to tell it apart from a [font](../fonts/font.md) problem.** The two problems look equally broken on screen, and often go to different people to fix:

| What you see | What usually happened | What to do |
| --- | --- | --- |
| Odd characters, such as `Ã©` | The right characters were stored, then read with the wrong encoding | Ask a developer to set the software to the encoding that the text was saved in, for `Ã©` usually UTF-8. If `Ã©` itself is saved, ask them to turn it back |
| `�` | The software read something that it could not turn into a character:<sup>14</sup> the wrong encoding, or text that was cut in the middle of a character | Ask a developer what is stored, because it may still be right |
| A plain `?` inside a name | The character was lost when a step saved or exported the text | Look for an earlier step that still has the name |
| A code such as `&#2344;` where `न` should be | A web form sent the code, because the encoding of its page cannot store the character<sup>15</sup> | Ask a developer to make the page use UTF-8, and to turn the code back into the character |
| Empty boxes, called [tofu](../fonts/tofu.md) | A [font coverage](../fonts/font-coverage.md) problem: the characters arrived, but no available font has a glyph for them | Add a font that covers the script |

***

## References

**Parent:** [Characters, encoding & text model](../../terms/characters-encoding.md)

**Also called:**

* `charset`: the name in [HTML](https://developer.mozilla.org/en-US/docs/Glossary/Character_encoding), the code that holds the content of a web page

### Related terms and mentions

<details>

<summary>To find out why a name looks wrong or cannot be found: what do you see? (5)</summary>

* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. When only some characters of a name are boxes, or look like another font, check this and not the encoding
* [Normalization](normalization.md): rewriting text into one consistent form. A name such as José can look right and still not be found, because `é` can be stored in two ways in the same encoding
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma or an apostrophe. In English text, a curly apostrophe or quotation mark that turns into odd characters can be the first sign of a wrong encoding
* [Surrogate pair](surrogate-pair.md): two UTF-16 code units that hold one character, such as an emoji. When software cuts the text between the two, a reader can see `�`. A wrong encoding can show `�` too, so check both
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. It can have a question mark or an X inside. The name is still stored correctly, so add a font for its script. A plain `?` with no box around it is something else: that character was probably lost

</details>

<details>

<summary>To choose how text is stored: which encoding is it, and is it the same everywhere? (6)</summary>

* [Code point](code-point.md): the number Unicode gives a character. It is the same in every Unicode encoding, and only the way it is written into the file changes
* [Component](../../design-terms/component.md): a reusable part of an interface, such as a form field. The field can work, and the name can still be lost behind it, so test what comes back after saving
* [Design system](../../design-terms/design-system.md): a set of related systems for the design decisions that teams, tools and technologies share. Say there that files and web pages use UTF-8, that every database can store all of Unicode's characters, and that forms are tested with names in several scripts
* [Internationalization (i18n)](../internationalization-and-localization/internationalization.md): the work that prepares a product for other languages. Choose the encoding as part of it, before people start to save their names
* [Unicode](unicode.md): the standard that gives every character a number. "We use Unicode" does not say which encoding a file has, so ask that as well
* [UTF-8](utf-8.md): the encoding to use for files and the web. It takes one to four bytes for a character, so a database limit in bytes holds fewer Hindi characters than English ones

</details>

<details>

<summary>To set a limit on a name: what does the software count? (3)</summary>

* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. Code often counts these and not what a reader sees, so the same limit can allow less text in one script than in another
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use it for a limit that people see
* [UTF-16](utf-16.md): an encoding that some programming languages use inside. Many emoji count as two there, so a counter can jump by two

</details>

<details>

<summary>To see whose names are at risk: which text did older encodings leave out? (5)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. Latin-1, an older encoding, has no number for `न`, so software that uses it cannot store that character in a name
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar. Many older encodings had room only for English and some European languages, so names in other languages may be lost in old files and databases
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write English, French and many other languages. Its plain letters look right in almost every encoding, and `é` may not, so test with accents too
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Test each form with a name in a script your team does not use, because English text can look right in the wrong encoding
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. An older encoding could not hold the characters of every one, so a list with names from many countries was hard to keep in one database

</details>

<details>

<summary>To repair it in the right place: is it the text or the font? (3)</summary>

* [Character](character.md): the basic unit of text that software stores. If the wrong ones are already saved, correcting the encoding is not enough, and the saved names have to be repaired too
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Choosing another one does not repair `Ã©`, because the software is asking it for the wrong characters
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. Clear shapes that make no sense, such as `Ã©`, point to the encoding. A missing glyph often shows as a box

</details>

<details>

<summary>Backlinks: 9 pages that link to Character encoding</summary>

**Text encoding & character terms (6):** [Character](character.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Unicode](unicode.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Font terms (1):** [Tofu](../fonts/tofu.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../internationalization-and-localization/internationalization.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Encoding Standard (WHATWG)](https://encoding.spec.whatwg.org/)
* Foundations: [Character encodings: Essential concepts (W3C)](https://www.w3.org/International/articles/definitions-characters/)

## Cited sources

1. "The character encoding reflects the way the coded character set is mapped to bytes for manipulation in a computer" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
2. "The Unicode Consortium provides a large, single character set that aims to include all the characters needed for any writing system in the world" ... "Units of a coded character set are known as code points" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
3. "Garbled or incorrectly rendered or processed characters, generally caused by using the wrong character encoding to interpret the bytes in a string or file" - Internationalization Glossary, W3C Group Note: Mojibake [https://www.w3.org/TR/i18n-glossary/#dfn-mojibake](https://www.w3.org/TR/i18n-glossary/#dfn-mojibake)
4. "each non-ASCII character encodes as a question mark (?). If the application then decodes this data, the information is lost" - Character encoding in .NET, Microsoft Learn, on ASCII, an encoding with room for even fewer characters than Latin-1 [https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding](https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding); "Raise UnicodeError (or a subclass), this is the default" - Python documentation: codecs, on the setting "strict" [https://docs.python.org/3/library/codecs.html](https://docs.python.org/3/library/codecs.html)
5. "it is usually impossible to combine different encodings on the same Web page or in a database, so it is usually very difficult to support multilingual pages using 'legacy' approaches to encoding" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
6. "Mapping from a character set definition to the actual code units used to represent the data" - Unicode Glossary: Character Encoding Form [https://www.unicode.org/glossary/#character\_encoding\_form](https://www.unicode.org/glossary/#character_encoding_form)
7. "The Unicode encoding form that assigns each Unicode scalar value to an unsigned byte sequence of one to four bytes in length" - Unicode Glossary: UTF-8 Encoding Form [https://www.unicode.org/glossary/#utf\_8\_encoding\_form](https://www.unicode.org/glossary/#utf_8_encoding_form)
8. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the letters, digits and signs of plain English (ASCII) read the same in 36 of the 38 encodings of the Encoding Standard that we tried. The two others were the two kinds of UTF-16
9. Our own test, December 2026, in Python: we read ten names and words in UTF-8 with an older encoding, and then turned the wrong text back. With Latin-1, all ten came back. With Windows-1252, a very similar encoding, seven did, and the software stopped at the other three, one of them ሰላም
10. "New protocols and formats, as well as existing formats deployed in new contexts, must use the UTF-8 encoding exclusively" - Encoding Standard, WHATWG, Names and labels [https://encoding.spec.whatwg.org/#names-and-labels](https://encoding.spec.whatwg.org/#names-and-labels)
11. "alias for the utf8mb3 character set, but this usage is now deprecated" and "The recommended character set for MySQL is utf8mb4" - MySQL 8.4 Reference Manual, 12.9.3 The utf8 Character Set [https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8.html](https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8.html); "Supports BMP characters only (no support for supplementary characters)" - 12.9.2 The utf8mb3 Character Set [https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8mb3.html](https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8mb3.html)
12. "All three encoding forms can be used to represent the full range of encoded characters in the Unicode Standard" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, section 2.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
13. "Compares two text strings and returns TRUE if they are exactly the same, FALSE otherwise" - EXACT function, Microsoft Support [https://support.microsoft.com/en-us/excel/functions/exact-function](https://support.microsoft.com/en-us/excel/functions/exact-function)
14. "On encoding, use ? (ASCII character). On decoding, use � (U+FFFD, the official REPLACEMENT CHARACTER)", for the setting "replace". Without a setting, the software stops: "The default error handler is 'strict'" - Python documentation: codecs [https://docs.python.org/3/library/codecs.html](https://docs.python.org/3/library/codecs.html)
15. "when a resource uses the windows-1252 encoding a server will not be able to distinguish between an end user entering “💩” and “`&#128169;`” into a form", on the encoding that browsers use when a page says Latin-1 - Encoding Standard, WHATWG, Security background [https://encoding.spec.whatwg.org/#security-background](https://encoding.spec.whatwg.org/#security-background). Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: from a page in Latin-1, both sent `&#2344;` for `न`
