---
term: GPOS
slug: gpos
aliases:
  - Glyph Positioning table
keywords:
  - Glyph Positioning table
level: advanced
depth: core
summary: GPOS is the part of a font file that tells software where to place each glyph in relation to the glyphs around it.
related:
  - gsub
  - opentype
  - opentype-features
  - text-shaping
child_of: opentype
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'GPOS: Glyph Positioning Table (Microsoft)'
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/gpos
    type: code
  - title: Why do I need a shaping engine? (HarfBuzz)
    url: https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# GPOS

## Definition

GPOS is the part of a font file that tells software where to place each glyph in relation to the glyphs around it.<sup>1</sup>

A [glyph](glyph.md) is one of the shapes stored in a [font](font.md). For example, here are the [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) word كَتَبَ ("he wrote") and the Yoruba letter ẹ́, with GPOS and without it. The rings show where to look:

<figure><img src="../../.gitbook/assets/gpos-marks.png" alt="An Arabic word and a letter e with an accent above and a dot below, each shown twice. With GPOS, every mark stands above or below its letter. Without GPOS, the last short line of the Arabic word hangs beside its letter, the dot below it has moved to the left, and the accent touches the right side of the e. An orange ring is around each of the three."><figcaption><p>The same text in Noto Sans Arabic and Noto Sans, and in copies of these fonts from which we took GPOS out. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Without GPOS, the browser had to guess where the [marks](../../language-terms/writing-systems-and-scripts/mark.md) go. A mark is a [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) that is added to another symbol, such as a letter. A mark in the wrong place can make a word hard to read, or change what it says.<sup>2</sup>

The name is short for Glyph Positioning. GPOS is one of the parts of a font in the [OpenType](opentype.md) format.

In a horizontal line, placing is often simple: place a glyph, move along by its width, and place the next one.<sup>3</sup> GPOS is for the cases where that is not enough:

| What needs placing | Example | When it goes wrong |
| --- | --- | --- |
| A mark above or below a letter | The Arabic [vowel marks](../../language-terms/writing-systems-and-scripts/harakat.md) in بَ (ba), بِ (bi) and بُ (bu)<sup>4</sup> | The mark floats beside the letter, or touches it |
| A mark on another mark | The two marks of the Vietnamese ế, in a font that builds it from parts. The upper mark is a [tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md)<sup>5</sup> | The two marks touch |
| The dots of a letter, in a font that keeps each dot as a glyph of its own | The dot of ب in [Noto Sans Arabic](noto-fonts.md)<sup>6</sup> | The dot moves away from its letter, also in a word with no vowel marks |
| Two letters with a gap between them | "A" beside "V" | The pair looks too far apart. Closing the gap is called [kerning](../../design-terms/typography/kerning.md)<sup>7</sup> |

The [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) scripts need this too, when an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) is a glyph of its own.<sup>8</sup> For é, many fonts have one ready glyph, and then there is nothing to place.

The measurements fit only the glyphs of one font, because the right place depends on the height and the width of the letter.<sup>9</sup> So regular and bold each have their own.

The font does not place anything. A [shaping engine](../text-shaping-and-layout/shaping-engine.md), a part of the software, reads GPOS and follows it. This is one part of [text shaping](../text-shaping-and-layout/text-shaping.md). First the software swaps glyphs, from a list called [GSUB](gsub.md), and then it places the final ones.<sup>10</sup> So GSUB says which glyph, and GPOS says where it goes.

Software should always place marks,<sup>11</sup> and people can switch kerning off.<sup>12</sup> Some fonts for [scripts](../../language-terms/writing-systems-and-scripts/script.md) such as Devanagari keep a part of it in another feature, `dist`, which stays on.<sup>13</sup> Placing marks and kerning are both [OpenType features](opentype-features.md), which are names for groups of instructions.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), GPOS is part of the font files that your product loads, and is related to your [text styles](../../design-terms/design-systems/text-style.md) and to the marks in your [languages](../../language-terms/linguistics/language.md). It matters because a text style puts one font on many labels, and the measurements in that font decide where the marks in all of them stand. So your team has to decide which words with marks a font has to pass, before a text style gets that font. Then people can read every word, with each mark where it belongs.

Say your product is in Arabic, and the designer gives the text style for labels a new font. The labels look right, because everyday Arabic is usually written without its short vowel marks.<sup>14</sup> Later the product adds lessons for children, and those words have vowel marks. Now the marks hang beside their letters. The new font is the cause, and until now no label showed it.

So test the font before it goes into the text style. These words are a start:

| Language | Words |
| --- | --- |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | The words العَرَبِيَّة ("Arabic"), كِتَابًا ("a book") and سلام ("peace"). The page on GSUB has the same words, and says how their letters should look |
| [Hindi](../../language-terms/writing-systems-and-scripts/devanagari.md) | किंतु ("but") and कृपया ("please"). The dot has to stand above the क. The tall stroke of the क has to end in the small curve. It is wrong when the stroke ends free, and the curve stands to the right of it |
| [Vietnamese](../../language-terms/writing-systems-and-scripts/latin-script.md) | Tiếng Việt ("Vietnamese"), and Nguyễn (a family name), also in capitals |
| [Yoruba](../../language-terms/writing-systems-and-scripts/latin-script.md) | ẹ́ and its capital Ẹ́. The page on [combining marks](../text-in-software/combining-mark.md) shows how to list the other letters |

The Vietnamese and the Yoruba words can look right in a font without GPOS, because it has one ready glyph for a letter with its marks, or because the browser guesses well. That is a pass: the test asks whether the marks are right, and not whether the font has GPOS.

Then take four steps:

1. **Finish the list.** Somebody who reads the language, such as your translator, adds words. Use whole words, and not only single letters: most Arabic letters have another shape at the start, in the middle and at the end of a word, and a mark needs a place on each shape. Include a mark above, a mark below, and two marks on one letter.
2. **Test every font file that the text style can use.** Regular, bold and italic are usually separate files, and one can pass while another fails. The designer types the words in the design tool. The developer shows them on a test page, in Chrome and in Firefox, and in the app. The developer also checks that each word comes whole from the file you are testing, because a browser can take a letter from another font. Then the marks can look right, and nobody has tested your font. A font that is installed on the computer can stand in for your file too. The page on [fallback fonts](fallback-font.md#in-practice) shows where to see both.
3. **Look at the words in large type,** such as `4rem` (64 pixels). The designer looks for marks that hang beside their letter, touch it, or touch each other. The exact place can differ from font to font: in Arabic, the mark for "i" can stand below the letter, or above it under a second mark.<sup>15</sup> So the person who reads the language decides whether each word is right. Then look at the words in the product's own [components](../../design-terms/component.md), such as a button, at the smallest size that you use. If a mark is cut off there, the [line height](../../design-terms/typography/line-height.md) may be too small.
4. **Decide.** The text style gets the font when every word passes. If a word fails, find the cause with the three questions in step 4 of the page on GSUB: is it the same file, is it the font, or is it the software? Use the same [weight](font-weight.md) for the comparison, such as bold beside bold. If it is the font, keep the old font for that language until you find one that passes. A new language waits until then. The [typeface](typeface.md) (the design) may then need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language).

Keep the words beside the text style, and use them again each time its font changes. A checker for [font coverage](font-coverage.md) cannot replace this test, because a font can have a glyph for every mark and still put the marks in the wrong place.

***

## References

**Parent:** [OpenType](opentype.md)

**Also called:**

* Glyph Positioning Table: the full name in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)

### Related terms and mentions

<details>

<summary>To add a language: does its text have marks to place? (4)</summary>

* [Combining mark](../text-in-software/combining-mark.md): a character that attaches to the one before it, such as an accent. Its page tests single letters, and an Arabic mark also needs whole words
* [Language](../../language-terms/linguistics/language.md): a mark in the wrong place can make another word, so ask somebody who reads the language to check
* [Line height](../../design-terms/typography/line-height.md): the space that one line of text takes up. A mark can stand in the right place and still be cut off, so look at both
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. A font can have shapes for a script's marks, and no measurements for placing them

</details>

<details>

<summary>To choose the words: which marks does the script have? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its vowel marks sit above or below a letter. Test a word with those marks, and not only the plain letters
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): an accent can be stored apart from its letter, so test a Cyrillic word that is stored that way
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the script of Hindi. Some of its marks stand above and some below, so test a word of each kind
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): as in Latin, an accent can be stored apart from its letter, so test a Greek word that is stored that way
* [Harakat](../../language-terms/writing-systems-and-scripts/harakat.md): the short vowel marks of Arabic. Everyday text leaves them out, so a font can fail with them for months before anybody sees it
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): it has accents to place when they are stored apart from their letters, so do not test only the scripts that are known for their marks
* [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md): a mark that shows the tone of a syllable. In Vietnamese it can sit on top of another mark, and in some fonts the two can overlap

</details>

<details>

<summary>To test a word: is each part in the right place? (8)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. One character can hold é with its accent, and a font may have one ready-made shape for it, so also test a letter with no character of its own, such as ẹ́
* [Component](../../design-terms/component.md): a part of an interface, such as a button. A mark can be right on a test page and cut off in a small button, so look there too
* [Design system](../../design-terms/design-system.md): the labels of many components use its font, so test words with marks before you choose a font, and write down those words, to test them again when the font changes
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark that changes a sound or a meaning. When it is stored as a separate character, the font needs measurements to place it
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. An old font can have kerning and no GPOS, so good kerning does not prove that marks are placed well
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. When marks float, collide or pile up, the font may lack the measurements for them
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The place for a mark depends on the height and the width of the symbol it belongs to
* [Text style](../../design-terms/design-systems/text-style.md): text properties that a team sets once and reuses. When its font changes, test words with marks again, because the new font has other measurements for placing them

</details>

<details>

<summary>To find who does what: is it the font or the software? (7)</summary>

* [Fallback font](fallback-font.md): the font that software uses when yours has no shape for a character. A mark can come from it and stand in the right place, so check which font was used
* [Font coverage](font-coverage.md): the characters a font has shapes for. It can include every mark, and the measurements can still be missing
* [Glyph](glyph.md): the shape a font holds for a character. The measurements depend on the glyphs of one font, so they do not fit another font
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. The swaps come first, and then software places the final glyphs
* [OpenType features](opentype-features.md): named groups of instructions. The one called `kern` controls the kerning, and you can switch it off
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that reads the measurements and places the glyphs. When a mark is wrong in one tool only, look at the tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the whole step of picking and placing shapes. The placing is the last part of it

</details>

<details>

<summary>To compare two fonts: what has to be the same? (3)</summary>

* [Font](font.md): the file that holds the shapes and the measurements. Another font has other measurements, so test the marks again after a change
* [Font weight](font-weight.md): how thick the strokes are. Regular and bold have measurements of their own, so test each weight
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Use one to compare with: when the marks are right there and wrong in your font, your font is usually the cause

</details>

<details>

<summary>To keep another font for one language: where do you save it? (2)</summary>

* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can keep the old font for one language when the new one fails the test
* [Typeface](typeface.md): the design that a font carries. Its page follows one case, from the choice to the token

</details>

<details>

<summary>Backlinks: 7 pages that link to GPOS</summary>

**Font terms (4):** [Font coverage](font-coverage.md) · [GSUB](gsub.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md)

**Typography (1):** [Kerning](../../design-terms/typography/kerning.md)

**Text shaping & layout terms (2):** [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [GPOS: Glyph Positioning Table (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
* Foundations: [Why do I need a shaping engine? (HarfBuzz)](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)

## Cited sources

1. "The Glyph Positioning table (GPOS) provides precise control over glyph placement for sophisticated text layout and rendering in each script and language system that a font supports" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
2. "These writing systems require controlled placement of all marks in relation to one another for legibility and linguistic accuracy" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
3. "For some writing systems (or scripts) and languages, the process is simple, requiring the shaper to do little more than advance the horizontal position forward by the correct amount for each successive glyph" - Shaping concepts, HarfBuzz Manual [https://harfbuzz.github.io/shaping-concepts.html](https://harfbuzz.github.io/shaping-concepts.html)
4. "A mark-to-base attachment positions combining marks with respect to base glyphs, as when positioning vowels, diacritical marks, or tone marks in Arabic, Hebrew, and Vietnamese" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
5. "A mark-to-mark attachment positions one mark relative to another, as when positioning tone marks with respect to vowel diacritical marks in Vietnamese" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
6. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac. In Noto Sans Arabic, ب is one glyph for the curve and one for the dot. In a copy without GPOS, the dot of كتب moved to the left. In Arial and Tahoma, the letter and its dot are one glyph
7. "A pair adjustment positions two glyphs with respect to one another. Kerning is an example of pair adjustment" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
8. "Apply feature 'mark' to position diacritic glyphs to the base glyph" - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
9. "exactly where you should draw the breve depends on the height and width of the preceding zhe glyph. To find the right position, you need to consult the table inside the font (the GPOS table) that contains positioning information" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
10. "Using positioning information in the GPOS table and baseline offset information in the BASE table, the client then positions the glyphs" - Advanced typographic tables: OpenType Layout, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1](https://learn.microsoft.com/en-us/typography/opentype/spec/ttochap1)
11. 'mark': "In recommended usage, this feature triggers positioning of mark glyphs required for correct layout. It should always be applied" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko)
12. 'kern': "when activated by default for a text run, it should be possible for users to disable it for that run" - Registered features, k-o, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko)
13. "the feature ‘dist’ can be used in the same way as the ‘kern’ feature" and "it does not rely on the application to enable kerning" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
14. "In Modern Standard Arabic short vowel diacritics are usually not shown, except in dictionaries, educational materials, and where the pronunciation needs to be made clear" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
15. "When kasra and shadda diacritics appear together, the kasra may be below the base character (right), or below the shadda (left), depending on the font" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
