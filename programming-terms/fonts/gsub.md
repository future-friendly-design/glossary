---
term: GSUB
slug: gsub
aliases:
  - Glyph Substitution table
keywords:
  - Glyph Substitution table
level: advanced
depth: core
summary: GSUB is the part of a font file that lists which glyphs to swap for other glyphs, and when.
related:
  - gpos
  - opentype
  - opentype-features
  - ligature
  - text-shaping
child_of: opentype
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'GSUB: Glyph Substitution Table (Microsoft)'
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/gsub
    type: code
  - title: Why do I need a shaping engine? (HarfBuzz)
    url: https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# GSUB

## Definition

GSUB is the part of a font file that lists which glyphs to swap for other glyphs, and when.<sup>1</sup>

A [glyph](glyph.md) is one of the shapes stored in a [font](font.md). For example, here are the words العَرَبِيَّة ("Arabic"), in the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), and हिन्दी ("Hindi"), in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), with the swaps and without them. The rings show where to look:

<figure><img src="../../.gitbook/assets/gsub-swaps.png" alt="Two words, each shown twice. With the swaps, the letters of the Arabic word connect, and two consonants of the Hindi word join. Without the swaps, there is a gap before the last Arabic letter, the short line under another Arabic letter touches its dot, and a small slanted mark hangs under one Hindi consonant. An orange ring is around each of the three."><figcaption><p>The same two words in Noto Sans Arabic and Noto Sans Devanagari, and in copies of these fonts from which we took all the swaps out. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

An Arabic letter has several shapes, and the right one depends on its place in the word.<sup>2</sup> So the font has several glyphs for one letter, and GSUB says which one to use. In हिन्दी, the consonant न takes a short form that joins the द after it. Without the swap, न keeps its full form, with a small mark under it.<sup>3</sup>

The name is short for Glyph Substitution. Substitution means putting one thing in the place of another. GSUB is one of the parts of a font in the [OpenType](opentype.md) format. The list in one font does not fit another font, because each font has its own glyphs.

The font only holds the list. A [shaping engine](../text-shaping-and-layout/shaping-engine.md), a part of the software, reads the list and makes the swaps.<sup>4</sup> This is a part of [text shaping](../text-shaping-and-layout/text-shaping.md). The stored [characters](../text-in-software/character.md) stay the same, so people can still search for the word.<sup>5</sup>

Some swaps are needed, and others are a style choice:

| What is typed | What appears | Is the swap needed? |
| --- | --- | --- |
| The Arabic letters ك, then ت, then ب | كتب | Yes. Most letters of a word connect, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md) |
| The Arabic letters ل and ا | لا | Yes. The pair is written as one shape<sup>6</sup> |
| The Devanagari consonants क and ष, with a [mark](../../language-terms/writing-systems-and-scripts/mark.md) between them that removes a vowel | क्ष | Yes. The two merge into a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md)<sup>7</sup> |
| "f" and "i" | One merged "fi", in some fonts | No. It is a style choice<sup>8</sup> |

When several glyphs become one, the new glyph is called a [ligature](ligature.md).<sup>9</sup>

GSUB is easy to mix up with two other terms:

* **[OpenType features](opentype-features.md)** are names for groups of instructions. A feature is the name, and GSUB or GPOS holds the instructions. For example, software asks for `liga`, and finds the swaps for common ligatures in GSUB.
* **[GPOS](gpos.md)** says where to place a glyph. GSUB says which glyph.<sup>10</sup>

A change in the order of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) is no swap. It is called [reordering](../text-shaping-and-layout/reordering.md), and it is the job of the software, and not of GSUB.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), GSUB is part of the font files that your product loads, and is related to the [scripts](../../language-terms/writing-systems-and-scripts/script.md) of your languages. A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). It matters because a font can have a glyph for every character and still lack the swaps, and no empty box warns you. So your team has to decide which words show whether a font has the swaps that a script needs. Then people see whole words, written the way they know them.

Say your product adds Arabic, and the designer tests a font with one word, كتب. The letters connect, so the team says yes to the font. But one easy word can hide a gap. We typed كتب in the copy from the picture above, the one with no swaps. The word looked right, in Chrome and in Firefox. This font also has some ready-made connected shapes, and the browsers used those. The word العَرَبِيَّة, with its vowel marks, had a gap before its last letter.<sup>12</sup>

So test with several words. These are a start. The Arabic words also test the marks, so the page on GPOS uses the same ones. For Hindi, it has two other words:

| Word | It looks right when | It looks wrong when |
| --- | --- | --- |
| Arabic: العَرَبِيَّة and كِتَابًا ("a book") | In these two words, each letter connects to the next one, except after ا and ر | There is a gap in another place, or a letter has the wrong shape |
| Arabic: سلام ("peace") | The ل and the ا form one shape, لا | They stand side by side as two upright strokes. In a few modern fonts, this is on purpose<sup>13</sup> |
| Hindi: हिन्दी | The न is short and joins the द | A small mark hangs under the न |
| Hindi: मार्च ("March") | A small hook stands above the च | A whole र stands before the च |
| Hindi: क्षेत्र ("region") | The word starts with one merged shape, क्ष, and ends with another, त्र | The क and the ष stand side by side, and so do the त and the र |

Then take four steps:

1. **Finish the list.** Somebody who reads the language adds words. Languages can share a script and still have letters of their own. For Pashto, add پښتو ("Pashto"), because the Arabic language does not use its letter ښ. For another script, this person writes the whole list, and says what a wrong shape looks like. If nobody on your team reads the language, ask your translator.
2. **Show the words in each place where people will read them.** Use the regular, the bold and the italic, if your product has them, because each is usually a file of its own. Set the [letter spacing](../../design-terms/typography/letter-spacing.md) to zero.
   * **The designer** types the words in the design tool.
   * **The developer** puts them in the app, and on a test page that uses the code of your website. A browser can take letters from another font, so the developer checks that each word comes whole from the font you are testing. The page on [fallback fonts](fallback-font.md#in-practice) shows where to look.
   * **Then the developer looks where the font comes from.** If your page loads a font file, the name of the font has to have "Network resource" beside it in Chrome. "Local file" means a font that is installed on this computer, such as the Noto fonts that come with a Mac. Then the test says nothing about the file that your page loads.<sup>14</sup> If your product uses a font of the device on purpose, often called a system font, "Local file" is right. Then test on each kind of device that you support, because its fonts can differ.
3. **Ask the reader.** Is each word written the way you expect? The font passes when the answer is yes for every word. If a word is wrong anywhere, take step 4 before you decide.
4. **If a word is wrong, find the cause.** Ask three questions, in this order:
   * **Is it the same font file?** An app and a website can load two copies of one font, and a smaller copy can lack the swaps. Making one is called [font subsetting](font-subsetting.md). The developer compares the files, and loads the one that has the swaps.
   * **Is it the font?** Show the word in the same place, in another font made for that script, such as one of the [Noto fonts](noto-fonts.md). In a design tool, the designer does this. For a website or an app, the developer does it in a test version. If the word is right in the Noto font, your font is usually the cause. The developer first checks that every character of the word comes from your font, as in step 2. Then the designer writes to the makers of your font, or chooses another [typeface](typeface.md) (the design) for that language. It may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language).
   * **Is it the software?** If the word is wrong in the Noto font too, this is the usual cause. On a website, the developer first looks for a line of code that switches the swaps off. In your own app, your developer repairs it: that part of the app may not use a shaping engine. In a tool from another company, the person who uses it reports it to the company. Until it is repaired, do not show this language there.

No list tests every word. Use these words again when the font changes, or when somebody makes a new copy of its file.

***

## References

**Parent:** [OpenType](opentype.md)

**Also called:**

* Glyph Substitution Table: the full name in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)

### Related terms and mentions

<details>

<summary>To test a font: which swaps does your text need? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): needs a swap for lam and alef, and others for the letters that connect, so test a word that has both
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that merge, as in Devanagari. When the font lacks the swap, they do not merge
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): consonants merge into new shapes. Test a word with a merge, because the consonants one by one can all look right
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect. They are swapped for the shapes that fit their place in the word, and without the swaps they can stand apart
* [Ligature](ligature.md): one glyph that stands for two or more characters. It is made by a swap, and some are required and others are a style choice
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. In Devanagari, a mark that removes a vowel can lead to a swap
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Some need many swaps and others only a few, so test each script you support
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A swap can change its shape because of the symbol beside it

</details>

<details>

<summary>To find who does what: is it the font or the software? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The stored characters stay the same after a swap, so searching and copying still use them
* [Combining mark](../text-in-software/combining-mark.md): a character that attaches to the one before it. Its page says how to check that a whole word comes from the font you are testing
* [Font](font.md): the file that holds the shapes and the list of swaps. Each font has its own list, so a new font can change which characters appear as one shape
* [Font coverage](font-coverage.md): the characters a font has shapes for. A font can cover every character and lack the swaps, and the page on font coverage says how to test for both
* [Glyph](glyph.md): the shape a font holds for a character. A swap can only use glyphs that are in the same font
* [OpenType features](opentype-features.md): named groups of instructions. A designer can switch some of the groups on or off, and the swaps in them with it
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that reads the list and makes the swaps. A tool without it shows the unswapped shapes
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the whole step of picking and placing shapes. The swaps are one part of it

</details>

<details>

<summary>To fix a wrong shape or a wrong place: is a swap the cause? (5)</summary>

* [GPOS](gpos.md): the part of a font that says where glyphs go. When a glyph is the one you expect and its position is wrong, look here
* [Matra](../../language-terms/writing-systems-and-scripts/matra.md): a vowel mark. When one is on the wrong side of its consonant, the cause is usually the software, and not a swap in the font
* [Reordering](../text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. The software does it, and fonts are told not to try
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can hold another typeface for the language whose swaps your font lacks
* [Typeface](typeface.md): the design that a font carries. When your font lacks a swap, one language may need another typeface

</details>

<details>

<summary>To set up the test: what can give a wrong answer? (6)</summary>

* [Design system](../../design-terms/design-system.md): it names a font for each script. Keep the test words beside that name, to use them again when the font changes
* [Fallback font](fallback-font.md): the font that software uses when yours has no shape for a character. A word can look right in it, and then nobody has tested your font
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. The copy can lose swaps, so test that file too
* [Language](../../language-terms/linguistics/language.md): two languages with one script can need different swaps, so test words from each language
* [Letter spacing](../../design-terms/typography/letter-spacing.md): added space can pull connected letters apart in some tools. Set it to zero, or a good font can seem to fail
* [Noto fonts](noto-fonts.md): a free collection for many scripts. If a word is right in a Noto font and wrong in yours, your font is usually the cause

</details>

<details>

<summary>Backlinks: 10 pages that link to GSUB</summary>

**Font terms (7):** [Font coverage](font-coverage.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [Ligature](ligature.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md)

**Text shaping & layout terms (3):** [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [GSUB: Glyph Substitution Table (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
* Foundations: [Why do I need a shaping engine? (HarfBuzz)](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)

## Cited sources

1. "The Glyph Substitution (GSUB) table provides data for substitution of glyphs for appropriate rendering of scripts, such as cursively-connecting forms in Arabic script, or for advanced typographic effects, such as ligatures" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
2. "in the Arabic script, the glyph shape that depicts a particular character varies according to its position in a word or text string" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
3. "Devanagari has distinctly shaped half forms for most consonants" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
4. "The GSUB table provides a way to describe such substitutions, enabling applications to apply such substitutions during text layout and rendering to achieve desired results" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
5. "The backing string of Unicode characters is not changed; only the visual presentation is changed" - Windows glyph processing for OpenType fonts, part 1 (Microsoft) [https://learn.microsoft.com/en-us/typography/develop/processing-part1](https://learn.microsoft.com/en-us/typography/develop/processing-part1)
6. 'rlig': "The Arabic character lam followed by alef will always form a ligated lam-alef form. This ligated form is a requirement of the script’s shaping" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt)
7. "Using the 'akhn' feature, Ka + halant + Ssa is substituted with the KaSsa ligature" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
8. "In other language systems, glyph substitutes are aesthetic options for the user, such as the use of ligature glyphs in the English language" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
9. Lookup type 4, Ligature: "Replace multiple glyphs with one glyph" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
10. GPOS "Contains information about X and Y positioning of glyphs to handle single glyph adjustment, adjustment of paired glyphs, cursive attachment, mark attachment, and contextual glyph positioning" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
11. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
12. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with a copy of Noto Sans Arabic without its GSUB. The words كتب and سلام looked the same as in the full font. In العَرَبِيَّة there was a gap before the last letter, and in پښتو the second letter kept the shape that it has when it stands alone
13. "These ligatures occur in almost all font designs, except for a few modern styles" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
14. "Network resource" and "Local file", the two labels in the source of Chrome's developer tools - Chrome DevTools [https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts](https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts). In our test, December 2026, in Chrome 159 on a Mac, a page named Noto Sans Arabic and could not load its own font file. The word سلام looked right, from the installed Noto Sans Arabic
