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
updated: 2026-12-27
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

### Why it matters in design systems

Every label in a [design system](../../design-terms/design-system.md), and every name saved from its forms, is stored with a character encoding. An older one, in any tool or database, can limit whose names the product can save.

Somebody types their name, नमन, into a form, and the next page shows `???`. Some of the software behind the form was using a character encoding that cannot store these characters, so it saved a plain `?` for each one.<sup>2</sup> The name is then gone from what was saved, and correcting the encoding afterwards does not bring it back.

The form field is not broken, and a name such as Anna usually goes through, so the team may not notice. In its design system, a team can say that every tool and database uses a character encoding that can store the names of all its users, and test each form with नमन as well as Anna.

The reason is in how a computer stores text. A computer can only store numbers. Not letters, not shapes, only numbers. So to save the word "cat", something has to turn `c`, `a`, and `t` into numbers, and turn those numbers back into letters when the file is opened again.

For that to work, both ends have to agree on which number means which character. That agreement is the character encoding. In its simplest form it is a list, with a number beside each character. If the software that saves the text uses one character encoding and the software that opens it uses a different one, the text being shown as [glyphs](../fonts/glyph.md) on the page, the shapes you see, can be different from the characters being stored in the file to represent the text. This time, unlike the `???`, nothing in the file changed. The numbers are still there, they were just turned back into characters using the wrong list, which is why the original text can often be recovered.

Early character encodings did two jobs at once: they listed the characters that software could store, and set the number that each one was saved as. Many had room for about 256 characters. Some of those encodings covered English and some European [languages](../../language-terms/linguistics/language.md), and left no room for Hindi, Chinese, or Amharic, because the people who built them were not designing for those languages. It is usually not possible to mix two character encodings in one page or one database, which made supporting more than a few languages difficult.<sup>3</sup>

[Unicode](unicode.md) split those two jobs. Unicode now owns the list, aiming to give every character in every [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) its own number, called a [code point](code-point.md).<sup>4</sup> The character encoding owns the second half: the rule for writing those numbers into a file.<sup>5</sup>

That is why [UTF-8](utf-8.md) is not an alternative to Unicode. UTF-8 is one of Unicode's own encodings, and it can store every character Unicode has ever assigned, using between one and four bytes per character.<sup>6</sup> Latin-1 is one of the older lists for character encoding, still sitting in older files and databases.

Here is the same text stored under two different character encodings. The stored values are written in hexadecimal, a base-16 way of counting that developers use, so the number 65 appears as `41`:

| Character | Unicode's number | Stored by UTF-8 as | Stored by Latin-1 as   |
| --------- | ---------------- | ------------------ | ---------------------- |
| `A`       | 65               | `41`               | `41`                   |
| `é`       | 233              | `C3 A9`            | `E9`                   |
| `न`       | 2344             | `E0 A4 A8`         | cannot store it at all |

Two things fall out of that table. Text written by one encoding and read by the other can come out wrong: save `é` as UTF-8 and it is stored as `C3 A9`, but Latin-1 reads each number as a whole character, so you get `Ã` and `©` instead. That failure has a name, mojibake.<sup>7</sup> And Latin-1 simply has no number for `न`, so a product using it cannot store the `न` in a name at all. Not truncated, not garbled. Impossible.

What happens to that name then depends on the software. Some software stops with an error. Some saves a plain `?` for each character it cannot store, as in the form at the start. That is one way people's names turn into question marks. A web form can do something else: it can send a code in place of the character, `&#2344;` for `न`, and a reader may then see the code.<sup>8</sup>

### Common mistake

Assuming it is already handled. Encoding is invisible when it works, so nobody checks it, and every tool in the chain has a default that is probably UTF-8 but might not be. The bug then hides through the entire build, because English text looks identical under almost every encoding. It appears the first time somebody enters an accented name, a curly quotation mark, an emoji, or any [script](../../language-terms/writing-systems-and-scripts/script.md) other than Latin. By then the broken text is usually already saved, which is what makes this expensive: you are repairing stored data, not changing code.

### In practice

For files and the web, the answer is always UTF-8. The WHATWG Encoding Standard requires that new formats and protocols, and existing ones used in new contexts, use it exclusively.<sup>9</sup> What a design systems team can actually do about it:

* **Ask what the whole chain uses.** Design tool, front end, database, API, exports, and any spreadsheet a translator opens. One step disagreeing can corrupt everything after it, and the step that breaks it is rarely the one where anybody notices. To find it, follow one name from step to step, and look for the first place where it is stored wrong. A designer can look at the steps that people can open, such as the form, an export or the spreadsheet. A developer can look up the same name in the database and in the data that one step sends to the next.
* **Test with text you cannot read.** Put a name in a script your team does not use into every form, save it, load it back, and look at it. Testing in English cannot find this class of bug, which is exactly why it reaches real users.
* **Learn to tell it apart from a [font](../fonts/font.md) problem.** Text turning into `Ã©`-style rubble is an encoding failure: the right characters were stored, then read with the wrong list. A `�` can be an encoding failure too, or text that some software cut in the middle of a character, for example to fit a limit: the software read something that it could not turn into a character,<sup>10</sup> and what is stored may still be right. A plain `?` inside a name usually means that the character was lost when a step saved or exported the text. If no earlier step still has the name, somebody has to enter it again. Empty boxes are a [font coverage](../fonts/font-coverage.md) failure: the right characters arrived, but no available font has a glyph to draw them. They all look equally broken on screen, and encoding and font problems go to completely different people to fix.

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
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. It can have a question mark or an X inside. The name is still stored correctly, so add a font for its script

</details>

<details>

<summary>To choose how text is stored: which encoding is it, and is it the same everywhere? (5)</summary>

* [Code point](code-point.md): the number Unicode gives a character. It is the same in every Unicode encoding, and only the way it is written into the file changes
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there that every tool and database stores text as UTF-8, and that forms are tested with names in several scripts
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

<summary>To see whose names are at risk: which text did older encodings leave out? (4)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. Latin-1, an older encoding, has no number for `न`, so software that uses it cannot store that character in a name
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar. Many older encodings had room only for English and some European languages, so names in other languages may be lost in old files and databases
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Test each form with a name in a script your team does not use, because English text can look right in the wrong encoding
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. An older encoding could not hold the characters of every one, so a list with names from many countries was hard to keep in one database

</details>

<details>

<summary>To repair it in the right place: is it the text or the font? (3)</summary>

* [Character](character.md): the basic unit of text that software stores. If the wrong ones are already saved, correcting the encoding is not enough, and the saved names have to be repaired too
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Choosing another one does not repair `Ã©`, because the software is asking it for the wrong characters
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. Clear shapes that make no sense, such as `Ã©`, point to the encoding. A missing glyph often shows as a box

</details>

<details>

<summary>Backlinks: 8 pages that link to Character encoding</summary>

**Text encoding & character terms (5):** [Code point](code-point.md) · [Code unit](code-unit.md) · [Unicode](unicode.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Font terms (1):** [Tofu](../fonts/tofu.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../internationalization-and-localization/internationalization.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Encoding Standard (WHATWG)](https://encoding.spec.whatwg.org/)
* Foundations: [Character encodings: Essential concepts (W3C)](https://www.w3.org/International/articles/definitions-characters/)

## Cited sources

1. "The character encoding reflects the way the coded character set is mapped to bytes for manipulation in a computer" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
2. "each non-ASCII character encodes as a question mark (?). If the application then decodes this data, the information is lost" - Character encoding in .NET, Microsoft Learn, on ASCII, an encoding with room for even fewer characters than Latin-1 [https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding](https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding)
3. "it is usually impossible to combine different encodings on the same Web page or in a database, so it is usually very difficult to support multilingual pages using 'legacy' approaches to encoding" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
4. "The Unicode Consortium provides a large, single character set that aims to include all the characters needed for any writing system in the world" ... "Units of a coded character set are known as code points" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
5. "Mapping from a character set definition to the actual code units used to represent the data" - Unicode Glossary: Character Encoding Form [https://www.unicode.org/glossary/#character\_encoding\_form](https://www.unicode.org/glossary/#character_encoding_form)
6. "The Unicode encoding form that assigns each Unicode scalar value to an unsigned byte sequence of one to four bytes in length" - Unicode Glossary: UTF-8 Encoding Form [https://www.unicode.org/glossary/#utf\_8\_encoding\_form](https://www.unicode.org/glossary/#utf_8_encoding_form)
7. "Garbled or incorrectly rendered or processed characters, generally caused by using the wrong character encoding to interpret the bytes in a string or file" - Internationalization Glossary, W3C Group Note: Mojibake [https://www.w3.org/TR/i18n-glossary/#dfn-mojibake](https://www.w3.org/TR/i18n-glossary/#dfn-mojibake)
8. "when a resource uses the windows-1252 encoding a server will not be able to distinguish between an end user entering “💩” and “`&#128169;`” into a form", on the encoding that browsers use when a page says Latin-1 - Encoding Standard, WHATWG, Security background [https://encoding.spec.whatwg.org/#security-background](https://encoding.spec.whatwg.org/#security-background)
9. "New protocols and formats, as well as existing formats deployed in new contexts, must use the UTF-8 encoding exclusively" - Encoding Standard, WHATWG, Names and labels [https://encoding.spec.whatwg.org/#names-and-labels](https://encoding.spec.whatwg.org/#names-and-labels)
10. "On encoding, use ? (ASCII character). On decoding, use � (U+FFFD, the official REPLACEMENT CHARACTER)", for the setting "replace". Without a setting, the software stops: "The default error handler is 'strict'" - Python documentation: codecs [https://docs.python.org/3/library/codecs.html](https://docs.python.org/3/library/codecs.html)
