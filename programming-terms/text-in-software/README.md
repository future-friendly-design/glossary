# Text encoding & character terms

## How software stores text

When a person writes, they produce visible [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) on a surface. When software stores that same writing, it becomes numbers, and those numbers become bytes.

That trip is not always one to one. What a reader counts as one character may be several numbers underneath, and the shape on screen comes from a [font](../fonts/font.md), which was never involved in the storing. Many text bugs come from treating one of those layers as if it were another.

### Why it matters

Many text problems in a [design system](../../design-terms/design-system.md) come from confusing two of those layers: a name field that cuts the accent off a letter, a search that misses a name because its accent is stored in another way, a character limit that counts one emoji as four. Knowing which layer you are standing on tells you which tool fixes the problem.

#### The layers, from writing to bytes

Each row is a different answer to the question "how many characters is this?", using the accented letter é as the example.

| Layer                                       | What it is                                  | é                                    |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------ |
| [Grapheme](grapheme.md)                     | the unit of writing itself, before software | one grapheme                         |
| [Character](character.md)                   | the unit of text that software stores       | one character, or two                |
| [Code point](code-point.md)                 | the number Unicode assigns                  | U+00E9, or U+0065 followed by U+0301 |
| [Grapheme cluster](grapheme-cluster.md)     | roughly what a reader counts as one character, found by software | one cluster, either way              |
| [Glyph](../fonts/glyph.md)                  | the shape a font holds                      | one glyph, or two placed together    |
| [Character encoding](character-encoding.md) | the rule for storing it as bytes            | in UTF-8, two bytes, or three        |

The gap between the rows widens in scripts that often combine symbols and marks. In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), नमस्ते is six characters that a reader sees as three written units, so a "six character" limit and a reader counting on their fingers will disagree.

***

### Terms by topic

{% hint style="info" %}
This glossary does not cover every part of the text model. Select a linked term to navigate to its glossary page to learn more.

If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}

#### Unicode and its numbers

Unicode is the shared list that aims to give every character a number of its own, so that the same number means the same character in every system that uses it.

* [Code point](code-point.md)
* [Plane / Basic Multilingual Plane](plane-bmp.md)
* [Surrogate pair](surrogate-pair.md)
* [Unicode](unicode.md)
* [Unicode Standard](unicode-standard.md)

#### Storing text as bytes

A code point is a number, not a file. An encoding is the rule that turns those numbers into bytes and back again, and a file opened with the wrong rule can come out as odd characters.

* [Character encoding](character-encoding.md)
* [Code unit](code-unit.md)
* [UTF-8](utf-8.md)
* [UTF-16](utf-16.md)

#### Characters that combine

Some characters attach to a character before them instead of standing on their own, which is one way to store an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md), a vowel mark, or an enclosing shape. An accented letter such as `é` can be stored either as one character or as a base plus a mark, and normalization is what makes those two forms compare as equal.

* [Combining mark](combining-mark.md)
* [Enclosing mark](enclosing-mark.md)
* [Normalization](normalization.md)
* [Precomposed character](precomposed-character.md)
* [Spacing combining mark](spacing-combining-mark.md)

#### Counting and splitting text

Where one "character" ends and the next begins is a question with several answers, and picking the wrong one can break an emoji into parts or take the accent off a letter.

* [Grapheme](grapheme.md)
* [Grapheme cluster](grapheme-cluster.md)
* [Segmentation](segmentation.md)

#### Character forms

Some characters exist in more than one width or form, which affects how text lines up in a column.

* [Full-width](full-width.md)

### Where to go next

* The shapes these characters turn into are covered in [Text shaping & layout terms](../text-shaping-and-layout/) and [Font terms](../fonts/).
* The [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md) being represented are covered in [Writing systems & scripts](../../language-terms/writing-systems-and-scripts/).
* Building a product for more than one [language](../../language-terms/linguistics/language.md) is covered in [Internationalization & localization terms](../internationalization-and-localization/).
