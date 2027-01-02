---
term: Surrogate pair
slug: surrogate-pair
aliases:
  - surrogates
keywords:
  - surrogates
level: advanced
depth: core
summary: >-
  A surrogate pair is two code units, small pieces of stored text, that together
  hold one character whose number is too big for one unit of UTF-16.
related:
  - utf-16
  - plane-bmp
  - code-point
child_of: utf-16
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'String: length (MDN)'
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length
    type: code
  - title: Surrogate Pair (Unicode Glossary)
    url: https://www.unicode.org/glossary/#surrogate_pair
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Surrogate pair

## Definition

A surrogate pair is two code units, small pieces of stored text, that together hold one character whose number is too big for one unit of UTF-16.<sup>1</sup>

For example, 👍 is one [character](character.md), and [UTF-16](utf-16.md) stores it in two halves. A surrogate is something that stands in for something else: here, the two halves together stand in for one number that is too big.

UTF-16 is a way of storing text that JavaScript and some other programming languages use. It saves text in pieces of one size, called [code units](code-unit.md), and one piece can hold a number up to 65,535. [Unicode](unicode.md), the standard that aims to give every character a number, has numbers up to about 1.1 million. So a character with a number above 65,535 gets two pieces. Most emoji do, and so do some [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md), such as 𨋢, a Cantonese word for a lift (an elevator).<sup>2</sup>

| Name | What it is | For 👍 |
| --- | --- | --- |
| [Code point](code-point.md) | The number of the character | `U+1F44D` |
| Surrogate | One half of a pair. It is a code unit, and not a character | `D83D` is one, and `DC4D` is another |
| Surrogate pair | The two halves together. They hold one character | `D83D` `DC4D` |

These numbers are in hexadecimal, a way of counting with sixteen digits, 0 to 9 and A to F. Unicode keeps the numbers from D800 to DFFF for the halves, and gives them to no character.<sup>3</sup> So one half alone means nothing.<sup>4</sup>

Only UTF-16 has surrogate pairs.<sup>5</sup> [UTF-8](utf-8.md), the usual way to store files, saves 👍 as one character of four bytes.

When code separates the two halves, both are broken. In our test, Chrome 159 showed a � for each half. Firefox 162 showed a small box with four digits and letters in it, such as D83D (December 2026).<sup>6</sup> That box looks like [tofu](../fonts/tofu.md), the empty box for a character that no [font](../fonts/font.md) has. But no font can repair half a character. And when a text with half a pair is saved in UTF-8, the character is lost: in our test, the half became a �.<sup>6</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a surrogate pair is part of the text that your product shows, and is related to the [components](../../design-terms/component.md) that take a text apart, such as a preview of a message or a heading that appears piece by piece, and to the [scripts](../../language-terms/writing-systems-and-scripts/script.md) that people write in. It matters because code can cut between the two halves, and a test with English words never shows it. So your team has to decide which texts each of these components is tried with before it is released. Then people do not find a � in their own words.

Say your product has a heading that appears piece by piece. The developer's code takes the heading apart with `split("")`, which cuts after every code unit,<sup>7</sup> and moves each piece by itself. "Welcome" looks right. Then the product opens in Hong Kong, and a heading has the word 𨋢 in it. That one character becomes two � in Chrome, and two small boxes in Firefox. The team looks for another font, which does not help.

So the designer writes in the specification: "A heading appears one [grapheme cluster](grapheme-cluster.md) at a time only when all its words are in the [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) or the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) script, and the page runs from left to right. In such a heading, no word is cut at the end of a line. Every other heading appears as a whole." A grapheme cluster is roughly what a reader counts as one character. English is written in Latin, and Hindi in Devanagari. A developer builds this by looking up the script of every character, and finds the clusters with `Intl.Segmenter`, a tool in the browser, and not with rules of their own. Characters that belong to no single script in Unicode, such as spaces, the digits 0 to 9, punctuation, € and emoji, do not count.

The designer adds these texts:

| Text | What has to happen |
| --- | --- |
| Welcome to our café 👍🏽 👨‍👩‍👧 🇨🇦 | The é, the thumb, the family and the flag each appear whole, in one step. In a narrow window, no word is cut at the end of a line |
| स्वागत ("welcome"), in Hindi | It appears in three steps, स्वा, ग and त |
| Each of these by itself, on a page that runs from left to right: Take the 𨋢 to floor 3; مرحبا ("hello"), in Arabic; வணக்கம் ("hello"), in Tamil; and a word in each script that your product supports, apart from Latin and Devanagari | Each one appears in one step |
| Google Maps, on a page that runs from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md) | It appears in one step |
| Google Maps میں خوش آمدید ("welcome to Google Maps"), in Urdu, on the same page | It appears in one step, with Google Maps on the right |

To count the steps, a developer makes the code print the pieces that it moves, and compares them with the table. For the first text, the developer stores the é as two characters, with `"café".normalize("NFD")`, because the code can also split a letter from its accent. To see whether the code breaks one of these texts, the developer then puts each one on a page twice: in the heading, and in a line below it that does not move, with the same style and direction. The designer compares the two in Chrome and in Firefox. When the heading has finished, the shapes and their order have to be the same. The spaces between letters can differ a little, and Latin letters that the line joins into one shape, such as "fi" in some fonts ([ligature](../fonts/ligature.md)), can stand apart in the heading. No � and no box may appear, also not on the way there. If the line below has a box too, a font is missing, so repair that first. The rule has a limit: in our test, the small hook above the Hindi word नैर्ऋत्य ("south-west") became a whole र in the heading.<sup>6</sup>

Why as a whole? In our test, letters came apart in [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), which [connects](../../language-terms/writing-systems-and-scripts/joining.md) them, and in [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md). A Chinese line could start with a comma, and on a page that runs from right to left, Google Maps became Maps Google.<sup>6</sup> So add another script to the rule only after somebody who reads it has compared real words, in a narrow window too.

In a preview that [shortens](../internationalization-and-localization/truncation.md) a message, cut between two grapheme clusters. The page on UTF-16 shows how to see a wrong cut.

Every script that Unicode has added since 2012 has all its characters above 65,535.<sup>8</sup> In Adlam, a script used to write Fulani, every letter is stored as a pair. So the people whose scripts came into Unicode most recently can meet this mistake in every word they write.

***

## References

**Parent:** [UTF-16](utf-16.md)

### Related terms and mentions

<details>

<summary>To find out why � or a box appears: was the text cut? (6)</summary>

* [Code unit](code-unit.md): the smallest piece of storage an encoding uses, and one half of a pair. Code that cuts after a fixed number of these can stop between the two halves of an emoji
* [Component](../../design-terms/component.md): a reusable piece of an interface. Look for the ones that shorten a text or show it piece by piece, because each of those can break a pair
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. No font has a shape for half a character, so ask a developer where the text is cut, and do not change the font
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. In Firefox, half a pair is shown as a box too, so look at the stored text before you look for another font
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. A cut "after 20 characters" in the code can fall inside a pair, so ask the developer to cut between grapheme clusters. If nothing cuts it, check the encoding
* [Unicode](unicode.md): the standard that gives every character a number. It keeps a range of numbers for the halves of a pair, so software can see that half a pair is a mistake

</details>

<details>

<summary>To cut or count safely: which unit keeps a pair whole? (8)</summary>

* [Character](character.md): the basic unit of text that software stores. A pair holds one, and half of a pair is not a character at all
* [Code point](code-point.md): the number Unicode gives a character. Code that goes through a text one number at a time never splits a pair
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi and other languages. Two consonants and a vowel mark can be one cluster, such as स्वा, and older software can still cut it in two
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Cut only between these, and both a pair and an accent stay whole
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that makes symbols connect and change shape in a word. Moving one cluster at a time takes them apart, so show such a text as a whole
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write English and many other languages. Its common letters have no pairs, so an English word alone does not show this mistake
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. Keeping pairs whole does not protect it, because it can be stored as a character of its own, after the one it changes
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): used to write Tamil and Badaga. The shape க்ஷ is two clusters, so a cut between clusters can still take it apart

</details>

<details>

<summary>To choose the test texts: which writing has pairs? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages. Its common letters have no pairs, but they connect, so it finds a mistake that an emoji does not show
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Keep the list of test texts there, so that each component that takes a text apart is tested with the same ones
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. Most common characters have no pair, so ask for one that has, such as 𨋢
* [Ligature](../fonts/ligature.md): one shape that stands for two or more characters, such as "fi" in some fonts. When each letter moves by itself, the two stand apart, so expect that difference in a test text with "fi"
* [Plane / Basic Multilingual Plane](plane-bmp.md): one part of the range of Unicode's numbers. Every character outside the first part needs a pair in UTF-16, and that includes most emoji
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): writing that starts on the right, as Adlam and Arabic do. When code moves each word by itself, Google Maps can become Maps Google, so do not take such a text apart
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Some, such as Adlam, need a pair for each letter, so test with a word and not only with an emoji
* [UTF-8](utf-8.md): another encoding, with no pairs in it. A file in UTF-8 can be right, and the code that reads it can still split the text in UTF-16

</details>

<details>

<summary>Backlinks: 8 pages that link to Surrogate pair</summary>

**Text encoding & character terms (5):** [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md)

**Font terms (1):** [Tofu](../fonts/tofu.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String: length (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
* Foundations: [Surrogate Pair (Unicode Glossary)](https://www.unicode.org/glossary/#surrogate_pair)

## Cited sources

1. "A representation for a single abstract character that consists of a sequence of two 16-bit code units, where the first value of the pair is a high-surrogate code unit, and the second is a low-surrogate code unit" - Unicode Glossary: Surrogate Pair [https://www.unicode.org/glossary/#surrogate\_pair](https://www.unicode.org/glossary/#surrogate_pair)
2. "(Cant.) an elevator (from the British 'lift')" - Unihan data for U+282E2, Unicode [https://www.unicode.org/cgi-bin/GetUnihanData.pl?codepoint=282E2](https://www.unicode.org/cgi-bin/GetUnihanData.pl?codepoint=282E2)
3. "Surrogate code points (in the range U+D800..U+DFFF) are reserved for use in pairs to represent supplementary code points in UTF-16" ... "There are not and will never be surrogate characters" - Unicode FAQ: Basic Questions [https://www.unicode.org/faq/basic\_q.html](https://www.unicode.org/faq/basic_q.html)
4. "Isolated surrogate code units have no interpretation on their own" - The Unicode Standard, Core Specification, Chapter 3, definition D75 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
5. "Surrogate pairs are used only in UTF-16" - The Unicode Standard, Core Specification, Chapter 3, definition D75 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
6. Our own test, December 2026, in Chrome 159 and Firefox 162, on a Mac, with five fonts, and with words in eleven scripts in one font. Each half, then each grapheme cluster, and then each word stood in a box of its own (`display: inline-block`), as code for an animation can do. In Chinese, a comma or a full stop then started a line at 11 of 57 widths in Chrome, and at 12 in Firefox. When we saved a text with half a pair as UTF-8 (`TextEncoder`), both browsers wrote the three bytes of �. On 30 December 2026, नैर्ऋत्य differed in Mukta, Hind, Noto Sans Devanagari and Kohinoor Devanagari, and not in Devanagari Sangam MN and Devanagari MT. Its meaning: "the south-west" - The Oxford Hindi-English Dictionary, R. S. McGregor [https://dsal.uchicago.edu/dictionaries/mcgregor/](https://dsal.uchicago.edu/dictionaries/mcgregor/)
7. "the string is not split by user-perceived characters (grapheme clusters) or unicode characters (code points), but by UTF-16 code units. This destroys surrogate pairs" - String.prototype.split(), MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/split](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/split)
8. Counted in two files of Unicode data, Version 18.0.0: 82 scripts were added from Version 6.1 to Version 18.0, and every character listed under one of them is above U+FFFF - Scripts [https://www.unicode.org/Public/18.0.0/ucd/Scripts.txt](https://www.unicode.org/Public/18.0.0/ucd/Scripts.txt) and DerivedAge [https://www.unicode.org/Public/18.0.0/ucd/DerivedAge.txt](https://www.unicode.org/Public/18.0.0/ucd/DerivedAge.txt). Version 6.1 was released on "2012 January 31" - Unicode 6.1.0 [https://www.unicode.org/versions/Unicode6.1.0/](https://www.unicode.org/versions/Unicode6.1.0/)
