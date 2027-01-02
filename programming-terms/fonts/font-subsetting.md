---
term: Font subsetting
slug: font-subsetting
aliases:
  - subsetting
keywords:
  - subsetting
level: advanced
depth: core
summary: Font subsetting is the practice of making a smaller copy of a font file by keeping only the glyphs and instructions needed for a chosen set of characters.
related:
  - font-coverage
  - fallback-font
  - variable-font
  - font
child_of: font
status: voice-passed
updated: 2027-01-02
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

Font subsetting is the practice of making a smaller copy of a font file by keeping only the glyphs and instructions needed for a chosen set of characters.<sup>1</sup>

A [font](font.md) is a file that holds shapes, called [glyphs](glyph.md), for the [characters](../text-in-software/character.md) it covers. It also holds instructions for swapping and placing those glyphs. The smaller copy is called a subset font, or just a subset.<sup>2</sup>

A browser has to download a font that is not already on the reader's device, so a smaller file can help the text appear sooner. For example, we cut the font Open Sans down to the letters, [digits](../../language-terms/writing-systems-and-scripts/digit.md) and punctuation of basic English. The full web font was 262 kilobytes, and the copy was 47.<sup>3</sup> Fonts for Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) can be too large to be practical on the web.<sup>4</sup>

Cutting a font down can also take away too much, and no error message appears. Say a developer keeps the letters of the [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) word كتب ("books"), and the cut removes the instructions that [connect](../../language-terms/writing-systems-and-scripts/joining.md) them. Before the cut, readers see كتب. After it, the letters can come apart and look like ك ت ب instead.<sup>5</sup> Other things can be lost too:

| What can be lost | What a reader then sees |
| --- | --- |
| Characters that nobody chose to keep | Those characters in another font, called a [fallback font](fallback-font.md),<sup>6</sup> or empty boxes, called [tofu](tofu.md) |
| Characters that nobody sees, such as the joiner, which tells software how two [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) combine | Symbols that no longer combine as they should. Without the joiner, the Sinhala word ශ්‍රී ("Sri", as in Sri Lanka) lost its combined form<sup>7</sup> |
| [Small caps](../../design-terms/typography/small-caps.md), which are small capital letters | Imitations. The browser usually shrinks the capitals, so their strokes are thinner |
| Digits of equal width, one of the [figure styles](../../design-terms/typography/figure-styles.md) | Digits that may no longer line up in a table, unless the font's normal digits share one width |
| A second shape of a letter or a digit, such as a capital "I" with short bars | The normal shape, such as an "I" that looks like an "l"<sup>8</sup> |
| The drawing of the empty box | In Chrome, sometimes a gap where the box should be<sup>9</sup> |

There are two common ways to make a subset:

| Way | How it works | What a reader gets |
| --- | --- | --- |
| One smaller file | A developer gives a tool a list of characters to keep. The tool removes the others. | The same file on every page. |
| Slices | The font is split into several files, each for some of its characters. The browser downloads a slice only when the page uses a character from it.<sup>10</sup> | Only the slices that the text on the page needs. |

A developer writes in [CSS](../css.md), the code that styles web pages, which characters each slice is for, with a setting called `unicode-range`.<sup>11</sup> Google Fonts, a service that sends fonts to websites, uses slices extensively.<sup>12</sup> Tools often call a slice a subset too. In the tool Next.js, `subsets` only chooses which slices load early.<sup>13</sup> In the free [Fontsource](https://fontsource.org/) packages, `latin.css` loads one slice and no others,<sup>14</sup> so a letter such as ğ is missing.

**Ready slices lack some shapes.** In our test, the ones from Google Fonts and Fontsource had no small caps, no second shapes of letters and no slashed zero (a zero with a line through it). Digits of equal width were still there, and so were the shapes for one language and for [vertical text](../../terms/vertical-text.md).<sup>15</sup> Google keeps everything in the files that you download,<sup>16</sup> so if your design uses such a shape, load that file from your own server.

Slices can lose instructions too. An instruction can link two characters, and it can be lost when they are in different slices.<sup>17</sup> This can happen with fonts for India, where some [scripts](../../language-terms/writing-systems-and-scripts/script.md) share characters. A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). When one font covers two of these scripts and has a slice for each, the browser can take a shared character from the wrong slice. Then a word can become unreadable, says W3C, the body that sets web standards.<sup>18</sup>

fontTools, a widely used tool, removes small caps, digits of equal width, second shapes<sup>19</sup> and the drawing of the empty box<sup>20</sup> unless the developer asks for them. By default, it keeps the instructions that a script needs, such as the ones that connect Arabic letters.<sup>21</sup>

Under the SIL Open Font License, which many free fonts use, a cut counts as a change to the font. So the copy may need another font name, the name that people see in a list of fonts.<sup>22</sup> The page on [SIL fonts](sil.md) explains the licence.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), font subsetting is part of the code that brings your fonts to a web page, and is related to [font coverage](font-coverage.md), the set of characters a font has glyphs for, and to the languages you support. It matters because the font that readers receive may no longer be the font your team chose and tested. A step in the code can cut it, or the service that sends the fonts can, and a designer may never see that happen. So your team has to decide what may be cut out of a font to make it smaller, and what has to stay: the characters for the languages you support and for people's names, the instructions for combining and placing them, and extra shapes, such as small caps. Then pages can load faster, and people still see their words in the font you chose.

Say your team designs with Open Sans. To make the pages load faster, a developer cuts the font down to the characters of basic English. The design tool still has the full font, so every design looks right. Then a customer with the Turkish name Doğan signs in. The smaller file has no ğ, so the browser takes that one letter from another font, and the name is shown in two fonts.<sup>23</sup>

So the designer and the developer decide together, before the cut, which characters stay. They start from the languages that the product supports and from people's names, and not from the words on the page today. A list of single characters always misses some, so these two steps keep whole groups first:

1. **Keep whole groups.** Characters have numbers, such as U+0020 for the space, and are divided into groups, which [Unicode](../text-in-software/unicode.md) calls blocks. For every product, the developer keeps U+0020 to U+024F, U+0300 to U+036F, U+1E00 to U+1EFF, and U+2000 to U+20CF. They hold Latin letters for many languages, digits, punctuation and currency symbols. They hold [marks](../../language-terms/writing-systems-and-scripts/mark.md) too, as characters of their own, because a letter such as ễ can be stored in parts. For each other script, the developer adds the group for that script, and not for the language, in [this official list](https://www.unicode.org/Public/18.0.0/ucd/Blocks.txt). For Persian, that is "Arabic", U+0600 to U+06FF. The name can differ a little from ours: for [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), it is "Greek and Coptic". Skip names such as "Arabic Supplement", because step 2 adds what you need from those.<sup>24</sup>
2. **Add your own text, and check.** Put into one file all the text of your product in each language, and typical names and messages. Add four lists for each language from [CLDR](../internationalization-and-localization/cldr.md), a free collection of data about languages: "Main Letters", "Others: auxiliary", "Others: numbers" and "Others: punctuation", in the column "Native". Choose your language on [its pages](https://www.unicode.org/cldr/charts/49/summary/root.html) first, because the link opens "Root", which is not a language. For scripts that have capitals, add everything again in capitals. A tool such as fontTools can keep the characters in this file. It can also compare the new font with a text, and name what is missing. Compare again when your text changes, because a character that is not in your groups or your file, such as ™, is lost.<sup>25</sup>

For Chinese, Japanese and Korean on a website, do not cut the font. Load it in slices, so that a page downloads only the ones it needs. You can take ready slices from Google Fonts or, for your own server, from Fontsource. With Fontsource, copy the font name from its CSS, because it can be another one, such as "Noto Sans SC Variable".<sup>26</sup> But ready slices can lack characters: for [Noto Sans SC](noto-fonts.md), more than half, among them 䶮, which people have in their names.<sup>27</sup> So the developer loads the whole file too, under its own name, such as `"Noto Sans SC Whole"`, and with `unicode-range: U+3400-9FFF, U+20000-3FFFF`, the numbers of most Chinese characters. In the list, it goes right after the slices. Then only a page with a missing Chinese character downloads it: 4 to 11 megabytes for one weight.<sup>28</sup> To check, put 䶮 alone on a page, with your product's language tag for Chinese: [Rendered Fonts](fallback-font.md#in-practice) has to say "Network resource".

If the product also has a font for another script, such as Arabic, the developer keeps all of its [OpenType features](opentype-features.md), the named groups of instructions. In fontTools, the setting is `--layout-features="*"`.<sup>21</sup> Then somebody who reads the language checks several words in the new file, because one word can look right when others are wrong.<sup>29</sup>

Ask these questions before the smaller font goes out:

* **Does the copy have the right name and its licence?** Step 4 on the page about [SIL fonts](sil.md#why-it-matters-in-design-systems) says what to do for a font with the SIL Open Font License. For any other font, its licence has to allow a smaller copy. If it does not, load the full file.
* **What happens to a character outside the subset?** A name can have one, such as the ə in Məmmədov when Azerbaijani is not one of your languages. The ə then comes from a fallback font, so choose one that has it. Do this for each script.
* **Is the subset tested again when the release process changes?** A subset is made by a setting, and a setting can change without anyone looking at the text.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Subset: the word for the smaller part of a font, as in the [guide to Google Fonts](https://developers.google.com/fonts/docs/getting_started) for developers

### Related terms and mentions

<details>

<summary>To decide what to keep: what will people need? (6)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Keep the ones people can type, such as in names, and not only the ones on the page today
* [CLDR](../internationalization-and-localization/cldr.md): a free collection of data about languages. Four of its lists help the tool to keep the characters of each language, as in the second step above. For Chinese, Japanese and Korean, keep every character of the font instead, because names and messages use characters that are not on the lists
* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits. The cut can remove them, so digits may stop lining up in a table
* [Language](../../language-terms/linguistics/language.md): build the subset from the languages you support. A list made for English leaves out characters that other languages need
* [OpenType features](opentype-features.md): named groups of instructions in a font. Keep all of them for a script such as Arabic, and ask by name for the ones that are a style choice
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters with shapes of their own. The cut can remove them, so ask for `smcp` and `c2sc` by name

</details>

<details>

<summary>To add a script: which of its characters do you keep? (7)</summary>

* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. A cut for English keeps 0 to 9 and not ० to ९, so keep every set of digits that your product shows
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): it has hundreds of characters, most of them for one syllable each. Keep all the ones that your languages use, because a list with only some of them drops real syllables
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): used for Greek. In the official list its group is called "Greek and Coptic", and old spellings with more accents are in "Greek Extended"
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the script of English, Vietnamese and many other languages. A subset with only English letters can show one Turkish or Vietnamese word in two fonts
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. A mark can be stored as a character of its own, so keep the marks of Vietnamese as well as its finished letters
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Its official list of blocks says which numbers belong to a script
* [Vertical text](../../terms/vertical-text.md): text in columns. It needs other shapes for brackets and full stops, so a slice that you make has to keep them

</details>

<details>

<summary>To find out why text broke after a release: did the cut remove something? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): the letters can stop connecting when the cut removes the font's instructions, although every letter still appears
* [Fallback font](fallback-font.md): the font software uses when yours has no shape for a character. When one character in a word looks different, the subset may not have a shape for it
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the file you ship, because the subset covers less than the full font
* [Glyph](glyph.md): one of the shapes in a font. The subset can lack a glyph that the full font has, so compare the two before you look for another font
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that makes symbols connect and change shape in a word. If they stand apart in the new file and connect in the full font, the cut may have removed the instructions
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Two scripts in one font can share characters, and slicing the font by script can break one of them
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts the symbols of a word connect, and a cut can remove the instructions for that
* [Tofu](tofu.md): the empty box people see when no available font has the shape. If the text used to be right, ask whether the font was cut down

</details>

<details>

<summary>To make your fonts smaller: what do you plan first? (6)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Their fonts are very large, so plan how to split and load them
* [CSS](../css.md): the code that styles web pages. When a font is split into slices, `unicode-range` tells the browser which characters each slice is for
* [Design system](../../design-terms/design-system.md): shares decisions across teams. Write down there what a cut has to keep, so that each product does not find out by itself
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. It comes in many families, so load only the ones you need before you cut one down
* [SIL fonts](sil.md): free fonts from SIL Global. Their licence, which Noto uses too, counts a subset as a changed font, so check whether it needs a new name
* [Variable font](variable-font.md): one file with a range of styles, in place of several files. Compare the sizes after the cut, because people download the smaller copies

</details>

<details>

<summary>Backlinks: 17 pages that link to Font subsetting</summary>

**Font terms (9):** [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [GSUB](gsub.md) · [Noto fonts](noto-fonts.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Variable font](variable-font.md)

**Writing systems & script terms (3):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md)

**Typography (3):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Legibility](../../design-terms/typography/legibility.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Internationalization & localization terms (1):** [CLDR](../internationalization-and-localization/cldr.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [unicode-range (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
* Foundations: [Incremental Font Transfer (W3C)](https://www.w3.org/TR/IFT/)

## Cited sources

1. "A font subset is a modified version of a font file" "that contains only the data needed to render a subset of: the code points, layout features, and design-variation space" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 3.1 [https://www.w3.org/TR/IFT/#font-subset-dfn](https://www.w3.org/TR/IFT/#font-subset-dfn)
2. "A font subsetter produces a font subset from an input font based on a desired font subset definition" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 7.1 [https://www.w3.org/TR/IFT/#encoding-considerations](https://www.w3.org/TR/IFT/#encoding-considerations)
3. Our own test, December 2026: the variable font Open Sans from Google Fonts, saved as WOFF2 with fontTools 4.69. With all its characters it was 262,052 bytes. With only U+0020 to U+007E it was 46,624 bytes. The file is at [https://github.com/google/fonts/tree/main/ofl/opensans](https://github.com/google/fonts/tree/main/ofl/opensans)
4. "even using WOFF 2 [WOFF2], fonts for CJK languages can be too large to be practical" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 1 [https://www.w3.org/TR/IFT/](https://www.w3.org/TR/IFT/)
5. Our own test, December 2026: كتب in copies of Noto Sans Arabic, Cairo and Amiri, cut with fontTools to the basic Arabic characters (U+0600 to U+06FF) and basic English, in Chrome 159 and Firefox 162 on a Mac. With the default settings the letters connected. With a setting that keeps no features, they stood apart in all three fonts and both browsers. When we took out the features and kept every character, they still connected in all three, because those fonts also hold ready-made connected shapes
6. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
7. Our own test, December 2026: ශ්‍රී in Noto Sans Sinhala, in Chrome 159 and Firefox 162 on a Mac, in copies cut to the main list of Sinhala in CLDR. Without U+200D the word showed two separate symbols and a visible mark. With it, the word was the same as in the full font. दर्‍या, in Noto Sans Devanagari and with the main list of Marathi, also lost its form
8. Our own test, December 2026: Open Sans has a second capital I with short bars, in the features `ss01`, `ss03` and `salt`. fontTools 4.69 with its default settings removed it from the copy, and kept it when we asked for those features by name
9. Our own test, December 2026: characters that no font on our Mac has, in copies of 26 fonts that fontTools cut down with its default settings. Chrome 159 showed an empty space in all of them. In three, we also asked fontTools to keep the drawing, and Chrome showed a box. In the other 23, we also gave the copy a `unicode-range` in the CSS, and Chrome showed a box from another font. Firefox 162 showed a box of its own each time
10. "If the page doesn't use any character in this range, the font is not downloaded; if it uses at least one, the whole font is downloaded" - unicode-range, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
11. "This descriptor defines the set of Unicode [UNICODE] codepoints that may be supported by the font face for which it is declared" - CSS Fonts Module Level 3, W3C Recommendation, section 4.5, `unicode-range` [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
12. "For example, a font which supports Latin, Greek, and Cyrillic can be split into three subsets; typically only one will be downloaded. Google Fonts uses this approach extensively" - Progressive Font Enrichment: Evaluation Report, W3C Working Group Note, section 2.5 [https://www.w3.org/TR/PFE-evaluation/](https://www.w3.org/TR/PFE-evaluation/)
13. "The font subsets defined by an array of string values with the names of each subset you would like to be preloaded" - Font Module, Next.js documentation [https://nextjs.org/docs/app/api-reference/components/font](https://nextjs.org/docs/app/api-reference/components/font)
14. "To include just one subset, import its CSS file" - Individual Subsets, Fontsource documentation [https://fontsource.org/docs/getting-started/subsets](https://fontsource.org/docs/getting-started/subsets)
15. Our own look, January 2027, at the regular weight of 17 families, as the files of Google Fonts for Chrome and of the Fontsource packages, version 5, beside the whole files in the [Google Fonts repository](https://github.com/google/fonts). None of the ready files held `smcp`, `zero`, `onum`, `dlig`, a stylistic set or a character variant. `tnum` was still in Inter, EB Garamond, Open Sans, Figtree, Alegreya and Roboto, `locl` in all 16 families that have it, and `vert` in Noto Sans JP, SC, TC and KR. In Chrome 159 and Firefox 162 on a Mac, the brackets and the full stop of Noto Sans JP were right in a column, and Source Sans 3 showed the Bulgarian shapes
16. "At the time of writing, non-essential OpenType features aren’t included in web fonts served via Google Fonts’ API; however, the OpenType features are still present in the downloadable fonts" - OpenType features in practice, Google Fonts Knowledge [https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice](https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice)
17. "Unlike traditional font subsetting approaches Incremental Font Transfer retains the encoding of layout rules between segments" - Incremental Font Transfer, W3C Candidate Recommendation Draft, section 1 [https://www.w3.org/TR/IFT/](https://www.w3.org/TR/IFT/)
18. "the shared characters will be rendered from only one of the subsets based on the priority of the unicode range declarations. As a result syllable clustering and glyph shaping doesn't work correctly; the text doesn't just look less beautiful, it becomes unreadable" - Progressive Font Enrichment: Evaluation Report, W3C Working Group Note, section 2.8 [https://www.w3.org/TR/PFE-evaluation/#fail-subset](https://www.w3.org/TR/PFE-evaluation/#fail-subset). In our own test, December 2026, with Noto Sans Devanagari in Chrome 159 and Firefox 162 on a Mac, the words were right when both slices had the shared characters. When only the other slice had them, दर्‍या lost its form
19. "By default, 'calt', 'ccmp', 'clig', 'curs', 'dnom', 'frac', 'kern', 'liga', 'locl', 'mark', 'mkmk', 'numr', 'rclt', 'rlig', 'rvrn', and all features required for script shaping are preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
20. "When including a '.notdef' glyph, remove its outline. This saves a few bytes. [default]" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
21. "all features required for script shaping are preserved" by default, and a setting can "Specify (=), add to (+=) or exclude from (-=) the comma-separated set of OpenType layout feature tags that will be preserved". On `*`: "Keep all features" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
22. "Removing any parts of the font when delivering a webfont to a browser, including unused glyphs and smart font code, is considered modification. This is permitted by the OFL but would not normally allow the use of RFNs" - OFL-FAQ, question 2.6, SIL Open Font License. RFNs are names that the makers of a font have reserved. The rule for them "applies to the font menu name and other mechanisms that specify a font in a document" (question 5.3) [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
23. Our own test, December 2026: Doğan in Open Sans, in Chrome 159 and Firefox 162 on a Mac. With the full font, every letter came from Open Sans. With the copy that has only U+0020 to U+007E, the ğ came from another font
24. "0370..03FF; Greek and Coptic" and "0600..06FF; Arabic" - Blocks.txt, Unicode Character Database, version 18.0 [https://www.unicode.org/Public/18.0.0/ucd/Blocks.txt](https://www.unicode.org/Public/18.0.0/ucd/Blocks.txt). Our own test, December 2026, with fontTools 4.68, in Chrome 159 and Firefox 162 on a Mac: we cut 15 fonts for 16 languages to these groups and the lists of step 2, without our test sentences. The languages were Arabic, Bengali, Czech, English, French, Georgian, Greek, Hindi, Lithuanian, Persian, Polish, Thai, Turkish, Ukrainian, Vietnamese and Yoruba. In sentences with names, prices, phone numbers and email addresses, all letters, digits and marks looked the same as in the full font, also in names stored in parts. What came from another font was symbols, such as ™, → and the long minus sign, and two Arabic signs that hold whole words. The first group then ended at U+017F. In January 2027, ending it at U+024F added 3 to 4 kilobytes to Open Sans, and kept the letters Ơ, ơ, Ư and ư of Vietnamese. In the first test, as WOFF2, Open Sans went from 261 kilobytes to 111, Inter from 329 to 120, Noto Sans Arabic from 352 to 189, and Mukta from 128 to 120. With every group that has Arabic in its name, Noto Sans Arabic stayed at 352. In an earlier test, with ễ stored as e, U+0302 and U+0303 and no separate marks in the copy, Firefox took the tilde from another font, and it stood over the n
25. "It is not a complete set of letters used for a language, nor should it be considered to apply to multiple languages in a particular country" and "The main and auxiliary sets should only contain lower case characters (except for the special case of Turkish and similar languages, where the dotted capital I should be included); the upper case letters are to be mechanically added when the set is used" - Unicode Locale Data Markup Language, Part 2: General, Unicode Technical Standard #35, Exemplars [https://www.unicode.org/reports/tr35/tr35-general.html](https://www.unicode.org/reports/tr35/tr35-general.html). In fontTools, `--text-file` reads the characters to keep from a file, and `--no-ignore-missing-unicodes` makes it "Stop and fail if some requested Unicode characters are not available in the font" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html). Our own test, December 2026: we repeated the test of source 24 with our sentences in the file, and every sentence looked the same as in the full font. When we compared a copy made without them with a text that had ™, fontTools stopped and named U+2122. With Open Sans cut for Turkish in this way, and the first group ending at U+017F, the ư in Trường came from another font
26. The table "includes 864 ideographs for use in personal names in Japan" - kJinmeiyoKanji, Unicode Han Database (Unihan), Unicode Standard Annex #38 [https://www.unicode.org/reports/tr38/](https://www.unicode.org/reports/tr38/). Our own count, December 2026, with Unihan 18.0 and the CLDR 49 page for Japanese: 821 of them are on neither list. For Chinese, the same document describes a government table whose third level, of 1,605 characters, has characters "used for personal names, place names, and for science and technology". On the CLDR page for Chinese, 1,600 of them are on neither list. In our own test, in Chrome 159 and Firefox 162 on a Mac, with Noto Sans JP and Noto Sans SC cut to the two lists, 翔 and 婷 came from another font. With the whole font split into slices, they came from the Noto font. For Korean, ㅋ, ㅠ and ㅎ (in U+3130 to U+318F) are on none of the four lists. In slices of Noto Sans KR, with the ranges that Google Fonts uses, ㅋㅋㅋ, names and prices looked the same as in the full font. Names stored in parts did not, because those ranges leave out the characters for the parts. With one more slice for them, the names came from Noto Sans KR. In January 2027, the Fontsource packages of Noto Sans SC, TC, JP and KR had 102 to 125 slices for the regular weight, and a page with 中文骨 loaded three or four of them. The CSS of the variable package has `font-family: 'Noto Sans SC Variable'` [https://cdn.jsdelivr.net/npm/@fontsource-variable/noto-sans-sc/index.css](https://cdn.jsdelivr.net/npm/@fontsource-variable/noto-sans-sc/index.css)
27. Our own count, January 2027: the whole Noto Sans SC has 30,890 characters, and the slices from Google Fonts and from Fontsource 13,635. They left out 661 of the 1,605 characters on the third level of the Chinese government table, which has characters for names, and 43 of the 6,500 on the first two levels. Of 䶮, the Unicode Han Database says "used in personal names". In Chrome 159 and Firefox 162 on a Mac, 䶮 came from the next font. For Noto Sans TC, the slices had 12,372 of 20,745 characters, for Noto Sans KR 17,648 of 23,174, and for Noto Sans JP 16,657 of 16,732, with all 864 in the Japanese table for names
28. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: the slices of Noto Sans SC from Fontsource, and after them in the list the whole regular font from Google Fonts. With 中文骨您好, an emoji, English and an arrow, neither browser downloaded the whole file. With 䶮, both did, and Chrome named Noto Sans SC. Without the whole file, Chrome took 䶮 from a font of the Mac. Without the `unicode-range`, an emoji was enough for both to download it. The whole file was 10.6 megabytes as `.ttf`, and 4.2 as `.woff2`. All 704 characters of the Chinese government table that the slices leave out are in this range
29. Our own test, December 2026: كتب and سلام and كَتَبَ in copies of Noto Sans Arabic, Cairo and Amiri cut to the main list of Arabic in CLDR, that kept only the features `isol`, `init`, `medi` and `fina`, in Chrome 159 and Firefox 162 on a Mac. كتب was right in Cairo and Amiri, and wrong in Noto Sans Arabic. The other two words were wrong in all three
