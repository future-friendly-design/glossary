---
term: Font subsetting
slug: font-subsetting
aliases:
  - subsetting
keywords:
  - subsetting
level: advanced
depth: core
summary: Font subsetting is the practice of making a smaller copy of a font file by keeping only the glyphs and instructions needed for the characters a product expects to use.
related:
  - font-coverage
  - fallback-font
  - variable-font
  - font
child_of: font
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: unicode-range (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range
    type: code
  - title: Incremental Font Transfer (W3C)
    url: https://www.w3.org/TR/IFT/
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Font subsetting

## Definition

Font subsetting is the practice of making a smaller copy of a font file by keeping only the glyphs and instructions needed for the characters a product expects to use.<sup>1</sup>

A [font](font.md) is a file that holds one or more shapes, called [glyphs](glyph.md), for each [character](../text-in-software/character.md) it covers, together with instructions for swapping and placing those glyphs. A subset is a smaller part taken from a whole set, so the smaller copy made from a font is called a subset font, or just a subset.<sup>2</sup>

### Why it matters in design systems

A font that is not already on a reader's device has to be downloaded before a page can use it. A font that covers many [scripts](../../language-terms/writing-systems-and-scripts/script.md) can be a large file, and a page written in one [language](../../language-terms/linguistics/language.md) uses only a small part of it. Subsetting removes the rest so the page can appear sooner. It is a sensible thing to do. It is also done out of the designer's sight, in the step that prepares a product for release, or by the service that hosts the fonts. Google Fonts, one such service, uses the slicing described below extensively.<sup>3</sup>

Subsetting can change a font's [coverage](font-coverage.md), the set of characters it has glyphs for, and the font you chose and tested is no longer the file your readers receive.

There are two common ways to do it.

| Way                | How it works                                                                                                                                                             | Who decides what a reader gets   |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------- |
| Cut it once        | One smaller file is made in advance from a list of characters. Everything not on the list is removed.                                                                    | Whoever wrote the list.          |
| Cut it into slices | The font is split into several files, each labelled with the characters it holds. The browser downloads a slice only when the page uses a character from it.<sup>4</sup> | The text on the page, each time. |

On the web, the label on a slice is written in [CSS](../css.md), the language that sets how web pages look, with a setting called `unicode-range`. A browser is not allowed to use a slice for any character outside its label.<sup>5</sup>

There are two risks, and neither one produces an error message. Cutting a font once carries both. Slicing carries the second, and the first only when some characters are left out of every slice.

**The first risk is text nobody listed.** A list of characters is a prediction about what people will write, and people write their names. Suppose a subset kept only the letters English uses. Vietnamese is also written in [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and in the phrase Tiếng Việt ("Vietnamese") the letters ế and ệ are not on that list. The software takes those two letters from some other font, called a [fallback font](fallback-font.md), and the rest from yours, so one word is shown in two fonts.<sup>6</sup> For a script that was left out entirely, such as the [Ethiopic](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) in ሰላም ("selam", "peace"), the whole word goes to a fallback font, or to empty boxes, called [tofu](tofu.md), when the device has no font for it. The full font may have held every one of those glyphs. The file that was shipped does not.

**The second risk is losing the instructions.** Many scripts need more than one glyph per character. In [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), the letters kāf ك, tāʾ ت and bāʾ ب connect when they form the word كتب, and the font holds the instructions that make them connect. A subsetting tool has settings for which of these instructions are kept and which are dropped.<sup>7</sup> Slicing has its own version of the problem, because instructions that link a character in one slice to a character in another can be lost.<sup>8</sup> A working group at W3C, the body that sets web standards, studied slicing and gives an example from the scripts of India. When one font covers two of those scripts and is sliced by script, the characters the two scripts share are taken from only one slice, and the text becomes unreadable.<sup>9</sup> Every character still appears. The word is wrong.

Both failures are easy for the team to miss. Its own text was on the list, and when instructions are lost, every character still appears. So the questions are worth asking before the font is shipped:

* **What was the subset built from?** It should be built from the scripts and languages the product supports, including text people type in. A list made only from the words in the product today misses what people type in tomorrow.
* **Were the instructions for each script kept?** Ask for a real word in each supported script to be checked after subsetting, by someone who reads it.
* **What happens to a character outside the subset?** There should be a named fallback font for each script, chosen on purpose.
* **Is it tested again when the release process changes?** A subset is made by a setting, and a setting can change without anyone looking at the text.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Subset: the word for the smaller part of a font, as in the [guide to Google Fonts](https://developers.google.com/fonts/docs/getting_started) for developers

### Related terms and mentions

<details>

<summary>To decide what to keep: what will people need? (5)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Keep the ones people can type, such as in names, and not only the ones on the page today
* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits. The cut can remove them, so digits may stop lining up in a table
* [Language](../../language-terms/linguistics/language.md): build the subset from the languages you support. A list made for English leaves out characters that other languages need
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the script of English, Vietnamese and many other languages. A subset with only English letters can leave one Vietnamese word shown in two fonts
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters with shapes of their own. The cut can remove them, so ask for `smcp` and `c2sc` by name

</details>

<details>

<summary>To find out why text broke after a release: did the cut remove something? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): the letters can stop connecting when the cut removes the font's instructions, although every letter still appears
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): it has hundreds of characters, one for each syllable, so a partial subset drops real syllables
* [Fallback font](fallback-font.md): the font software uses when yours has no shape for a character. When one character in a word looks different, the subset may not have a shape for it
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the file you ship, because the subset covers less than the full font
* [Glyph](glyph.md): one of the shapes in a font. The subset can lack a glyph that the full font has, so compare the two before you look for another font
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Two scripts in one font can share characters, and slicing the font by script can break one of them
* [Tofu](tofu.md): the empty box people see when no available font has the shape. If the text used to be right, ask whether the font was cut down

</details>

<details>

<summary>To make your fonts smaller: what do you plan first? (4)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Their fonts are very large, so plan how to cut and load them
* [CSS](../css.md): the code that styles web pages. When a font is cut into slices, `unicode-range` tells the browser which characters each slice is for
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. It comes in many families, so load only the ones you need before you cut one down
* [SIL fonts](sil.md): free fonts from SIL Global. Their licence, which Noto uses too, counts a subset as a changed font, so check whether it needs a new name

</details>

<details>

<summary>Backlinks: 15 pages that link to Font subsetting</summary>

**Font terms (8):** [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Noto fonts](noto-fonts.md) · [SIL fonts](sil.md) · [Tofu](tofu.md)

**Writing systems & script terms (3):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md)

**Typography (2):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Character](../text-in-software/character.md)

</details>

### Further learning

* Code & specs: [unicode-range (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
* Foundations: [Incremental Font Transfer (W3C)](https://www.w3.org/TR/IFT/)

## Cited sources

1. "A font subset is a modified version of a font file" "that contains only the data needed to render a subset of: the code points, layout features, and design-variation space" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 3.1 [https://www.w3.org/TR/IFT/#font-subset-dfn](https://www.w3.org/TR/IFT/#font-subset-dfn)
2. "A font subsetter produces a font subset from an input font based on a desired font subset definition" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 7.1 [https://www.w3.org/TR/IFT/#encoding-considerations](https://www.w3.org/TR/IFT/#encoding-considerations)
3. "For example, a font which supports Latin, Greek, and Cyrillic can be split into three subsets; typically only one will be downloaded. Google Fonts uses this approach extensively" - Progressive Font Enrichment: Evaluation Report, W3C Working Group Note, section 2.5 [https://www.w3.org/TR/PFE-evaluation/](https://www.w3.org/TR/PFE-evaluation/)
4. "If the page doesn't use any character in this range, the font is not downloaded; if it uses at least one, the whole font is downloaded" - unicode-range, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
5. "User agents must not download or use the font for codepoints outside this set" - CSS Fonts Module Level 3, W3C Recommendation, section 4.5 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
6. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
7. "Specify (=), add to (+=) or exclude from (-=) the comma-separated set of OpenType layout feature tags that will be preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
8. "Unlike traditional font subsetting approaches Incremental Font Transfer retains the encoding of layout rules between segments" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 1 [https://www.w3.org/TR/IFT/](https://www.w3.org/TR/IFT/)
9. "the shared characters will be rendered from only one of the subsets based on the priority of the unicode range declarations. As a result syllable clustering and glyph shaping doesn't work correctly; the text doesn't just look less beautiful, it becomes unreadable" - Progressive Font Enrichment: Evaluation Report, W3C Working Group Note, section 2.8 [https://www.w3.org/TR/PFE-evaluation/#fail-subset](https://www.w3.org/TR/PFE-evaluation/#fail-subset)
