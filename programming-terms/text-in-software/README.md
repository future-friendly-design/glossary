# Text encoding & character terms

## How software stores text

When a person writes, they produce visible [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) on a surface. When software stores that same writing, it becomes numbers, and each number is saved as bytes, the small numbers that a computer can store.

That trip is not always one to one. What a reader counts as one [character](character.md) may be several numbers underneath, and the shape on screen comes from a [font](../fonts/font.md), which was never involved in the storing. So text has several layers: what a reader sees, the numbers, the bytes, and the shapes in the font.

### Why it matters

If this is new to you, start with [Character](character.md).

Many text problems in a [design system](../../design-terms/design-system.md) come from confusing two of those layers. Find your case, and open the page beside it:

* **A text field cuts an emoji, or the [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) off a letter, or a character limit counts one emoji as four:** [Grapheme cluster](grapheme-cluster.md)
* **A search misses a name because of its accent:** [Normalization](normalization.md)
* **A search misses words in Thai or Japanese:** [Segmentation](segmentation.md)
* **A form refuses the digits that somebody types, such as ０１２ or ٠١٢:** [Full-width](full-width.md)
* **A name shows odd characters, such as Ã©:** [Character encoding](character-encoding.md)
* **A name shows odd characters in a spreadsheet, or a database refuses a name that the form accepted:** [UTF-8](utf-8.md)
* **The preview of a message ends with a broken emoji, or a developer counts text with `length`, the size that JavaScript gives:** [UTF-16](utf-16.md)
* **An emoji or a word breaks in a heading that appears piece by piece:** [Surrogate pair](surrogate-pair.md)
* **A specification says "at most 255", and not whether that means characters, bytes or something else:** [Code unit](code-unit.md)
* **Your product supports a [script](../../language-terms/writing-systems-and-scripts/script.md) that was added to Unicode, the list of characters that software uses, in the last few years:** [Unicode Standard](unicode-standard.md)
* **You choose a font for a language or a place:** [Font coverage](../fonts/font-coverage.md)

#### The layers, from writing to bytes

Here is one letter, é, counted at each layer.

| Layer                                       | What it is                                  | é                                    |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------ |
| [Grapheme](grapheme.md)                     | the unit of writing itself, before software | one grapheme                         |
| [Character](character.md)                   | the unit of text that software stores       | one character, or two                |
| [Code point](code-point.md)                 | the number [Unicode](unicode.md) assigns                  | `U+00E9`, or `U+0065` followed by `U+0301` |
| [Grapheme cluster](grapheme-cluster.md)     | roughly what a reader counts as one character, found by software | one cluster, either way              |
| [Glyph](../fonts/glyph.md)                  | the shape a font holds                      | one glyph, or two placed together    |
| [Character encoding](character-encoding.md) | the rule for storing it as bytes            | in [UTF-8](utf-8.md), two bytes, or three        |

The gap between the rows widens in scripts that often combine symbols and marks. In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), नमस्ते is six characters that a reader sees as three written units, so a "six character" limit and a reader will disagree.

***

### Terms by topic

{% hint style="info" %}
This glossary does not cover every part of the text model. Select a linked term to navigate to its glossary page to learn more.

If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}

#### Unicode and its numbers

Unicode is the standard that aims to give every character a number of its own, so that the same number means the same character in every system that uses it. The terms below are the character itself, its number, the large slices that the numbers are divided into, and the document that defines all of this. A surrogate pair is how one encoding, UTF-16, stores the numbers above 65,535.

[**Character**](character.md)

A character is the basic unit of text that software encodes and numbers.

[**Code point**](code-point.md)

A code point is the unique number Unicode assigns to a character of text.

[**Plane / Basic Multilingual Plane**](plane-bmp.md)

A plane is one slice of Unicode's numbering range, 65,536 numbers long; the Basic Multilingual Plane is the first slice, and it holds most of the characters in everyday use.

[**Surrogate pair**](surrogate-pair.md)

A surrogate pair is two code units, small pieces of stored text, that together hold one character whose number is too big for one unit of UTF-16.

[**Unicode**](unicode.md)

Unicode is the standard that aims to give every character in the world's scripts a unique number.

[**Unicode Standard**](unicode-standard.md)

The Unicode Standard is the published specification that defines Unicode, maintained by the Unicode Consortium.

#### Storing text as bytes

A code point is only a number. An encoding is the rule that turns these numbers into bytes and back again, and a file opened with the wrong rule can come out as odd characters. UTF-8 and UTF-16 are two encodings, and a code unit is the smallest piece of storage that an encoding uses.

[**Character encoding**](character-encoding.md)

A character encoding is the agreed way of turning characters into bytes, the small numbers a computer can store, and back again so they can be displayed as text in software.

[**Code unit**](code-unit.md)

A code unit is the smallest unit of storage an encoding uses to represent text.

[**UTF-8**](utf-8.md)

UTF-8 is the most common way to store Unicode text on the web, using one to four bytes per character.

[**UTF-16**](utf-16.md)

UTF-16 stores Unicode text in 16-bit units, using one or two units for each character.

#### Characters that combine

Some characters attach to a character before them instead of standing on their own, which is one way to store an accent, a vowel mark, or an enclosing shape. An accented letter such as é can be stored either as one character or as a base plus a mark, and normalization is what makes those two forms compare as equal.

[**Combining mark**](combining-mark.md)

A combining mark is a character that attaches to a character before it, such as an accent.

[**Enclosing mark**](enclosing-mark.md)

An enclosing mark is a character that is shown as a shape around the character it is attached to, such as a circle or a box.

[**Normalization**](normalization.md)

Normalization rewrites text into one consistent form, so that the same text, stored in two different ways, matches when software compares it.

[**Precomposed character**](precomposed-character.md)

A precomposed character is a single character that can also be stored as several characters.

[**Spacing combining mark**](spacing-combining-mark.md)

A spacing combining mark is a character that attaches to a character before it and takes up its own width on the line, rather than sitting only above or below that character.

#### Counting and splitting text

Where one "character" ends and the next begins is a question with several answers, and picking the wrong one can break an emoji into parts or take the accent off a letter.

[**Grapheme**](grapheme.md)

A grapheme is the smallest unit of writing that a particular writing system treats as different from any other.

[**Grapheme cluster**](grapheme-cluster.md)

A grapheme cluster is roughly what a reader thinks of as one character, even if it is made of several code points.

[**Segmentation**](segmentation.md)

Segmentation is the process of dividing text into meaningful units, such as sentences, words, or the units that a reader counts as one character.

#### Character forms

Some characters exist in more than one width or form. That affects how text lines up in a column, and whether a form accepts a number that somebody types.

[**Full-width**](full-width.md)

A full-width character fills one full square cell, the same width as a typical Chinese, Japanese, or Korean character, while a half-width character takes about half of it.

***

### Where to go next

* To add a language to your product, start with [Trace a language's requirements](../../language-terms/linguistics/language.md#trace-a-languages-requirements). It goes from the script to the fonts, the [line height](../../design-terms/typography/line-height.md), and how dates and numbers are written.
* The shapes that show these characters are covered in [Text shaping & layout terms](../text-shaping-and-layout/) and [Font terms](../fonts/).
* The [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md) being represented are covered in [Writing systems & scripts](../../language-terms/writing-systems-and-scripts/).
* Building a product for more than one [language](../../language-terms/linguistics/language.md) is covered in [Internationalization & localization terms](../internationalization-and-localization/).
