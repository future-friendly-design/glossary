---
term: Small caps
slug: small-caps
aliases:
  - small capitals
keywords:
  - small capitals
level: intermediate
depth: deep
summary: In typography, small caps are glyphs shaped like capital letters but shorter, designed to sit beside lowercase letters.
related:
  - figure-styles
  - x-height
  - faux-bold
  - typeface
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-caps (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps
    type: code
  - title: Small caps (Butterick's Practical Typography)
    url: https://practicaltypography.com/small-caps.html
    type: authority
child_of: typeface
license: CC-BY-4.0
tags:
  - typography
---

# Small caps

## Definition

In [typography](../../terms/typography.md), small caps are glyphs shaped like capital letters but shorter, designed to sit beside lowercase letters.<sup>1</sup> They are usually a little taller than a lowercase x.<sup>2</sup> A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), and the [x-height](x-height.md) is the height of short lowercase letters such as x.

Small caps are one of the designs a [typeface](../../programming-terms/fonts/typeface.md) can include. A typeface is the design of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) that makes the script in a [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) look and feel cohesive.<sup>3</sup>

They belong to [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have two letter cases, which means each letter has a capital form and a small form. The [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Armenian](../../language-terms/writing-systems-and-scripts/armenian-script.md) scripts are four of them.<sup>4</sup> In a font, real small caps are a set of glyphs of their own. They are not capitals made smaller. Some fonts also hold petite caps, a separate set that is shorter than the small caps.<sup>5</sup>

[OpenType](../../programming-terms/fonts/opentype.md) is a font file format. A font in that format offers small caps through [OpenType features](../../programming-terms/fonts/opentype-features.md), which are named instructions in a font file that tell software how to swap or place the font's glyphs. There are two, and they do different jobs. On the web they are switched on with CSS, the code that styles web pages:

| What it changes                                             | OpenType feature | CSS                                               |
| ----------------------------------------------------------- | ---------------- | ------------------------------------------------- |
| Lowercase letters become small caps. Capitals stay capitals | `smcp`<sup>6</sup> | `font-variant-caps: small-caps`<sup>7</sup>     |
| Capital letters become small caps                           | `c2sc`<sup>8</sup> | `font-variant-caps: all-small-caps`, which switches on both features<sup>9</sup> |

Small caps can bring other shapes with them. A font may include digits designed to sit with its small caps, one of its [figure styles](figure-styles.md).<sup>10</sup>

### Why it matters in design systems

Small caps make a word in capitals stand out less from the text around it, and they only do that in the right font and the right script. They matter most when the font changes, and when a label in small caps is translated.

A word in capital letters stands out in a paragraph. Sometimes that is the point. Often it is an accident. An acronym such as UNICEF is often spelled in capitals, and in the middle of a sentence it stands out more than the words around it. Small caps are generally used for words like these, so that they do not disrupt the flow of the text.<sup>11</sup> They only work when they are designed. In a font that holds real small caps, their height and how dark they look have been tuned to blend with the letters beside them.<sup>12</sup>

So they depend on the font. When a [design system](../design-system.md) changes to a font that holds none, the text [style](../design-systems/style.md) still asks for them, and a browser will usually imitate them,<sup>13</sup> unless it is told not to.<sup>14</sup> The word may no longer blend in, and that is easy to miss.

They depend on the script too, which is the set of symbols a language is written with. A script with one set of letters has no capitals, and so no small caps. The [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md),<sup>15</sup> the [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md)<sup>16</sup> and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md)<sup>17</sup> are three examples. Under the CSS rules, software must not imitate small caps for characters that have no case.<sup>18</sup>

When a label in small caps is translated into Arabic or Hindi, the style has nothing to change. What the small caps were there to show, such as that the text is a heading or a category, is lost. A team then has to show it another way in that script, and decide how with somebody who reads it.

### Examples

Each of these uses the same font, one that holds real small caps.

1. Type `UNICEF` and apply the `c2sc` feature. The capitals become small caps,<sup>19</sup> and the acronym no longer stands out in its sentence.
2. Type `UNICEF` and apply only `font-variant-caps: small-caps`. Nothing changes. That value switches on `smcp`, which replaces lowercase letters, and this word has none.
3. Type `Witness Protection` and apply `font-variant-caps: small-caps`. The W and the P stay as capitals and the other letters become small caps, so the result is a mix of the two.<sup>20</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Check that the font holds small caps before you design with them. In CSS, `font-synthesis-small-caps: none` stops the browser from imitating them,<sup>21</sup> so a font without small caps shows ordinary letters and the gap is easy to see. | Use the small caps button of a word processor. A style guide for typography, Butterick's Practical Typography, says never to, because it makes imitations, even when the font has real small caps.<sup>22</sup> |
| Give small caps a text [style](../design-systems/style.md) of their own, with extra [tracking](tracking.md), an even change to the space between characters. The same guide treats them like text in all capitals<sup>23</sup> and suggests starting between `0.05em` and `0.12em`, which is 5 to 12 percent of the font size.<sup>24</sup> | Reuse the spacing of the text around them. |
| Ask for `smcp` and `c2sc` by name when somebody makes a smaller copy of a font file, which is called [font subsetting](../../programming-terms/fonts/font-subsetting.md). | Expect the tool to keep them. One widely used tool keeps a short list of features unless told otherwise, and these two are not on it.<sup>25</sup> |

### Common mistake

**Letting software fake them.** When small caps are requested in CSS and the font holds none, the CSS rules say that software should imitate them, for example by replacing the lowercase letters with scaled-down capitals.<sup>26</sup> The result is an imitation of the same kind as [faux bold](../../programming-terms/fonts/faux-bold.md). Fake small caps come out too tall, and their vertical strokes are too light beside the rest of the font.<sup>27</sup> Imitation of this kind is a fallback, and it does not reach the quality of a design made for the purpose.<sup>28</sup>

Nothing warns you when it happens, and the text still looks like small caps at a glance.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Small capitals: in the [CSS documentation on MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps) and in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)

### Related terms and mentions

<details>

<summary>To use real small caps: does the font hold them? (6)</summary>

* [Faux bold](../../programming-terms/fonts/faux-bold.md): bold that software imitates when there is no bold font. Browsers usually imitate small caps too, when the font holds none
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Not every font has small caps, so check before you design with them
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. It can remove the small caps, so ask for `smcp` and `c2sc` by name
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Real small caps are glyphs of their own, not capitals made smaller
* [OpenType](../../programming-terms/fonts/opentype.md): the font file format that offers small caps through named features
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. `smcp` changes lowercase letters into small caps, and `c2sc` changes capitals

</details>

<details>

<summary>To translate a label in small caps: does the other script have capitals? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has no capitals, so small caps change nothing. Mark the label in another way
* [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md): has capital and lowercase letters, so a font can hold small caps for Armenian
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has capital and lowercase letters. Check that the font holds small caps for Cyrillic, and not only for Latin
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): has no capitals, so a heading in small caps loses that style when it is translated into Hindi
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): has capital and lowercase letters, so test the small caps with real Greek text
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): has one set of letters, so it has no capitals and no small caps
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has capital and lowercase letters, and small caps let an acronym such as UNICEF blend in with the words around it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Small caps only work in a script that has capital and lowercase letters

</details>

<details>

<summary>To set them in a design: which settings go with them? (4)</summary>

* [Design system](../design-system.md): when it changes to a font with no small caps, a browser usually imitates them, and that is easy to miss
* [Figure styles](figure-styles.md): the different designs of digits in a font. Some fonts have digits that are made to sit beside small caps
* [Style](../design-systems/style.md): a set of design settings that is saved once and used again. Give small caps a text style of their own
* [Tracking](tracking.md): an even change to the space between characters. Give small caps more tracking than the text around them

</details>

<details>

<summary>To explain what they are: which words come up? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. The `smcp` feature changes how a lowercase a looks, and the character stays a lowercase a
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A typeface is a design for symbols and marks, and small caps are one part of it
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Small caps are another design for some of the symbols
* [Typography](../../terms/typography.md): the work of deciding how text looks. Small caps are one way to make a word stand out less than capitals do
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Small caps can only be used when its script has capitals
* [x-height](x-height.md): the height of short lowercase letters. Small caps are usually a little taller

</details>

<details>

<summary>Backlinks: 13 pages that link to Small caps</summary>

**Typography (3):** [Figure styles](figure-styles.md) · [Tracking](tracking.md) · [x-height](x-height.md)

**Design systems (1):** [Style](../design-systems/style.md)

**Font terms (7):** [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Font](../../programming-terms/fonts/font.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-variant-caps (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps)
* Foundations: [Small caps (Butterick's Practical Typography)](https://practicaltypography.com/small-caps.html)

## Cited sources

1. "Small caps are short capital letters designed to blend with lowercase text" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
2. "They're usually slightly taller than lowercase letters" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
3. "A typeface (or font family) is a design of letters, numbers and other symbols, to be used in printing or for electronic display" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
4. 'smcp': "Script/language sensitivity: Used for bicameral scripts (i.e. those with case differences), such as Latin, Greek, Cyrillic, and Armenian" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
5. 'pcap': "Some fonts contain an additional size of capital letters, shorter than the regular smallcaps and whimsically referred to as petite caps" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
6. 'smcp': "This feature turns glyphs for lowercase characters into small capitals" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
7. "small-caps Enables display of small capitals (OpenType feature: smcp)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
8. 'c2sc': "This feature turns capital characters into small capitals" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
9. "all-small-caps Enables display of small capitals for both upper and lowercase letters (OpenType features: c2sc, smcp)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
10. 'smcp': "Forms related to small capitals, such as oldstyle figures, may be included" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
11. 'c2sc': "It is generally used for words which would otherwise be set in all caps, such as acronyms, but which are desired in small-cap form to avoid disrupting the flow of text" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
12. "The color and height of real small caps have been calibrated to blend well with the normal uppercase and lowercase letters" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
13. "if small-caps or all-small-caps is specified but small-caps glyphs are not available for a given font, user agents should simulate a small-caps font, for example by taking a normal font and replacing the glyphs for lowercase letters with scaled versions of the glyphs for uppercase characters" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
14. "This property controls whether user agents are allowed to synthesize small caps font faces when a font family lacks small caps faces" and "none Synthesis of small caps faces is not allowed" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.8.3 Controlling synthesized small caps: The font-synthesis-small-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-small-caps](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-small-caps)
15. "There is no case distinction" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
16. "There is no case distinction" - Hebrew orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
17. "There is no case distinction" - Hindi orthography notes (Devanagari), Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
18. "when a user agent simulates small capitals, it must not attempt to simulate alternates for codepoints which are considered caseless" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
19. 'c2sc': "The user types UNICEF or SCUBA, applies 'c2sc' and gets small cap text" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
20. 'smcp': "The user applies this feature to text with mixed capitals and lowercase and gets mixed capitals and small cap glyphs" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
21. "This property controls whether user agents are allowed to synthesize small caps font faces when a font family lacks small caps faces" and "none Synthesis of small caps faces is not allowed" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.8.3 Controlling synthesized small caps: The font-synthesis-small-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-small-caps](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-small-caps)
22. "Don't click on the small-cap formatting box in your word processor. Ever" and "It produces inferior counterfeits. (Even when you're using a font with real small caps.)" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
23. "The rules for all caps also apply to small caps: use small caps sparingly, add letterspacing, and turn on kerning" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
24. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
25. "By default, 'calt', 'ccmp', 'clig', 'curs', 'dnom', 'frac', 'kern', 'liga', 'locl', 'mark', 'mkmk', 'numr', 'rclt', 'rlig', 'rvrn', and all features required for script shaping are preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
26. "if small-caps or all-small-caps is specified but small-caps glyphs are not available for a given font, user agents should simulate a small-caps font, for example by taking a normal font and replacing the glyphs for lowercase letters with scaled versions of the glyphs for uppercase characters" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
27. "compared to the other characters in the font, the fake small caps that result are too tall, and their vertical strokes are too light" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
28. "Synthesis is a fallback strategy because the end result, while perhaps better than nothing at all, does not meet the level of quality of a face designed for the purpose" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.8 Controlling synthetic faces [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-intro](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-intro)
