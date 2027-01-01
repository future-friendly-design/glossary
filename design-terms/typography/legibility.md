---
term: Legibility
slug: legibility
aliases: []
level: foundational
depth: deep
summary: In typography, legibility is how easily a reader can see and recognise characters, and tell one from another.
related:
  - readability
  - glyph
  - typeface
  - x-height
  - symbol
  - typography
status: voice-passed
updated: 2027-01-01
contributors:
  - sam-gordashko
further_reading:
  - title: Legibility, Readability, and Comprehension (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/legibility-readability-comprehension/
    type: authority
  - title: How to pick a Typeface for User Interface and App Design? (Pimp my Type)
    url: https://pimpmytype.com/functional-text/
    type: resource
child_of: typography
contrasts_with:
  - readability
license: CC-BY-4.0
tags:
  - typography
---

# Legibility

## Definition

In [typography](../../terms/typography.md), legibility is how easily a reader can see and recognise characters, and tell one from another.<sup>1</sup>

A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter or a digit. Can a lowercase "l" be mistaken for a capital "I" or the digit "1"? Can a capital "O" pass for a zero? The answer starts with the [typeface](../../programming-terms/fonts/typeface.md), which is the design that a set of letters and other [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) shares, and with the [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) file holds for each character. It also depends on how the text is shown. Tiny text is harder to make out,<sup>2</sup> and so is text that does not stand out from its background.<sup>3</sup> [Accessibility](../design-systems/accessibility.md) says how much contrast text needs. When the box around the text is not tall enough, a [mark](../../language-terms/writing-systems-and-scripts/mark.md) above or below a letter, such as an accent, can be cut off, and the word can look like another word.<sup>4</sup> [Line height](line-height.md#common-mistake) says what to change. Letters that stand closer together than normal are harder to make out too.<sup>5</sup> With too little [letter spacing](letter-spacing.md), an r and an n can look like an m in some fonts.<sup>6</sup>

Typefaces with unusual shapes, such as ones that imitate handwriting, are usually less legible.<sup>7</sup> At small sizes, the height of the lowercase letters, the [x-height](x-height.md), matters more than the height of the capitals.<sup>8</sup> That holds for [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md).<sup>9</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md).

In a study of Latin letters on screens, a bold [weight](../../programming-terms/fonts/font-weight.md) helped only when the strokes were very thin.<sup>10</sup>

A font can hold a second shape for the same character. Some fonts have a second zero with a diagonal stroke, which is easier to tell from a capital O.<sup>11</sup>

Legibility is a different question from [readability](readability.md), which is how comfortably a reader can move through a whole block of text. When every character is clear, a paragraph can still be tiring to read, because [line length](measure.md) and line height are separate decisions.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), legibility is part of typography, and is related to your typefaces, to the languages you support, and to the [components](../component.md) that hold functional text, such as buttons and form fields. It matters because a typeface that suits a large heading can make two characters look alike in a small label. One typeface may not work for all your languages, so the typeface may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which typeface each kind of text gets, in each language, and test it at the smallest size that the text will have. Then people can read a password or a booking reference, and type it somewhere else without a mistake.

Not all text needs the same care. Decorative fonts and big sizes of fonts don't have to be so particular. But when you're getting into instructions, reports, paragraphs, medical text, buttons and other functional text, we really want to make sure that we can see. We want that text to be easy to see, easy to read, and easy to distinguish between all the different glyphs and characters that are in there.

So the job of the text decides which typeface can do it. A handwritten display font can be really okay for the welcome screen of an app. But we definitely don't want that on a label, or where somebody is entering a password. When a [brand](../design-tokens/brand.md) changes to a [typeface that looks like handwriting](script-typeface.md), the design system needs a second typeface for its labels and form fields. A language can need its own typeface too. The font Poppins has no ễ for Vietnamese, so a browser takes it from another font, which nobody tested. That is a signal that your tokens may need a language theme.

Sometimes the font can help. Maybe you want all of your zeros to have a line through them, so it's easier to tell 0 from an o. The steps are under "When two characters look alike".

### Do and don't

| Do | Don't |
| --- | --- |
| Check legibility in every language, with real words, at your smallest size. | Test with English only. It has almost no marks, so it cannot show that one is cut off. |
| Test real names too, such as Illia and Nguyễn, because a font can lack a letter. [Font coverage](../../programming-terms/fonts/font-coverage.md) says what to do then. | Test only the words in your design file. People's names can have other letters. |
| If r and n look like an m, try a little more letter spacing. It can keep them apart. | Add letter spacing to words whose symbols connect, as in Arabic and Hindi. It can break them. |

#### What to check in each script

This table does not cover every script. Select a linked term to read more.

| Script | What to look at | What to do |
| --- | --- | --- |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), used for Arabic, Persian and Urdu | The dots. Many letters share one base form and are told apart by the number and position of their dots.<sup>12</sup> The word جبل ("mountain") has one dot more than حبل ("rope").<sup>13</sup> | If you cannot count the dots, make the text larger. |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), used for Hindi | The marks above the letters. Without its top mark, the Thai ที่ ("at") looks like ที ("time"). Without its dot, the Hindi हैं ("are") looks like है ("is").<sup>4</sup> <sup>14</sup> | Raise the line height until every mark is whole. |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), used for Chinese | The length of a stroke: 未 ("not yet") and 末 ("end") differ only in that.<sup>15</sup> Characters with more strokes also have to be larger before people can read them.<sup>16</sup> | Choose the text size with characters that have many strokes. |

ICANN, the organization that coordinates domain names on the internet, has [lists of look-alike shapes](https://www.icann.org/resources/pages/string-similarity-evaluation-2026-07-22-en) in more than 20 scripts.<sup>17</sup> They were made for domain names, so use them as a start.

#### When two characters look alike

**If I, l and 1 look alike, or O and 0,** more space cannot help. Take these steps:

1. **Test the normal shapes first, at your smallest size.** Ask somebody who has not seen the text to read and type the five characters Il1O0. If they get it right, stop here, because a second shape can be less clear. In Raleway, the second l is a plain line, like the capital I.<sup>18</sup> In Red Hat Mono, only the normal zero has a line through it.<sup>19</sup>
2. **Look for a second shape in the same font.** In Figma, a designer opens the Details tab of the Type menu, and looks under Numbers, Stylistic Sets and Character Variants.<sup>20</sup> A stylistic set can change several characters at once, also ones that you want to keep. A character variant is made to change one character, so try it first.<sup>21</sup> A zero with a line in Figma does not prove that the code can show one, so go on to step 3.
3. **Ask a developer to turn the second shape on.** It is an [OpenType feature](../../programming-terms/fonts/opentype-features.md), a named group of instructions in the font file. In [CSS](../../programming-terms/css.md), the code that styles web pages, the zero is `font-variant-numeric: slashed-zero`.<sup>22</sup> The I and the l in Inter are `font-feature-settings: "cv08", "cv05"`. Other fonts use other numbers, up to `ss20` and `cv99`, so look in the font's documentation. Then repeat step 1 on the finished product, and ask somebody who reads each of your other languages whether the words still look right. In Mukta, a font for Hindi, `"ss01"` changes ल and श.<sup>23</sup>
4. **If nothing changed, the font file may have lost the second shapes.** That can happen in [font subsetting](../../programming-terms/fonts/font-subsetting.md), when a smaller copy of the file is made. Google Fonts, a service that hosts fonts, sends websites copies without them,<sup>24</sup> and keeps them in the files that you download.<sup>25</sup> Ask the developer to load the downloaded file, and to take out the link to Google Fonts.<sup>26</sup> Then repeat step 1.
5. **If there is no second shape, or it is not clear enough, choose another typeface.**

When the typeface changes, start again.

#### Try it in a real font

[Inter](https://fonts.google.com/specimen/Inter) is a free font with second shapes for I, l and zero. The preview on its page cannot switch them on, so try this:<sup>27</sup>

1. On that page, select "Get font", then "Download all". Open the zip file.
2. Drag `Inter-VariableFont_opsz,wght.ttf` onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Tester", replace the text with Il1O0 Illia. The I and the l look nearly the same.
4. Select the button beside `ss02`, named "Disambiguation" (making things easy to tell apart). The I gets short bars, the l gets a small tail, and the zero gets a line through it.

If nothing changes while the button says "On", the font has no second shape for your text.

### Common mistake

**Approving a zero with a line that only the design file shows.** A designer turns it on in Figma to make the numbers more legible, and everybody signs it off. Then a developer finds that the product shows the plain zero. Figma can show a zero with a line that the code cannot, because the product's font files hold no such zero. The setting in CSS can only ask for a shape that the font file holds.<sup>28</sup> The team has to find a copy of the font that has it, or choose another font for the numbers, and ask for the approvals again. So before anybody approves a second shape, ask a developer to show it on a test page, with the font files that the product will use.

### Future friendly approach to testing for legibility

**Keep one short test string, and try it in every font.** This is the one that Sam Gordashko always uses for technical apps. It is for the Latin script and the digits most easily mistaken for its letters. It shows how the characters that are easily mistaken for each other look at different font sizes and settings.

```
iIlL10oO8B
Il1 S5 esa eco 0Oc
turn tum
```

Set the string in the real font, at the smallest size your text will appear. We want to be sure that at small sizes similar letters don't blend into each other (the last line), and that for technical use cases it's easy to identify the difference between letters and numbers with similar shapes.

The groups "esa" and "eco" are part of the squint test, where you look with half-closed eyes: check if the openings in letters such as e, s and c close up when very small. In the last line, compare the "rn" in "turn" with the "m" in "tum". The idea of testing u, m and n comes from a talk by [Oliver Schöndorfer](https://pimpmytype.com/bio/), a typography consultant.

For another script or language, as in Arabic, Hindi, Chinese or Vietnamese text, the string is going to be different. Ask somebody who reads it: what are the little combinations of symbols that might look similar, if the font is not set up for this purpose?

It's very rare that one font does it all. So the system should support different fonts for specific use cases, to fill in the gaps.

If another string suits your text better, use it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose a typeface: is it clear enough for what people have to read? (8)</summary>

* [Accessibility](../design-systems/accessibility.md): whether people with disabilities can use what you make. Even a clear typeface is hard to read when the text has too little contrast with its background
* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand picks a typeface that looks like handwriting, labels and form fields need a second one
* [Component](../component.md): a reusable part of an interface, such as a button or a form field. Its text is often small, so test the typeface at that size
* [Design system](../design-system.md): may need one typeface for headings and a clearer one for buttons, form fields and other functional text
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Bold does not always make a small label clearer, so compare the weights at the real size
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. It is usually less legible, so keep it away from labels and passwords
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. It decides whether l, I and 1 look alike
* [x-height](x-height.md): the height of the lowercase letters. At small sizes, it matters more for legibility than the height of the capitals

</details>

<details>

<summary>To tell similar characters apart: what can you check in the font? (8)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. Legibility asks whether a reader can tell one character from another
* [CSS](../../programming-terms/css.md): the code that styles web pages. It can ask for the zero with a line, and nothing warns you when the font has none
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Not every font has a second shape for the zero, the I or the l, so look at them again when the font changes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. One letter of a name can come from another font, so test real names
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. The copy can lose the zero with a line and other second shapes, so look at the finished page
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Two characters are easy to mix up when their glyphs are too alike
* [Letter spacing](letter-spacing.md): the space between characters. Too little of it can make an r and an n look like an m, and more of it cannot help when the shapes are the same
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions in a font file. They can swap in a zero with a line, or a clearer I or l. In some fonts the second shape is less clear than the normal one

</details>

<details>

<summary>To test it in every script: which shapes are easy to mix up? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many letters share one base shape and differ only in their dots, so the dots have to stay clear in small text
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has uppercase and lowercase letters. A test string in Latin letters does not show all the Cyrillic letters that look alike
* [Design token](../design-token.md): a named design decision that tools and code share. The token for a typeface can hold another one for a language, so test the text of that language in its own typeface
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): some characters differ only in the length of one stroke, and some have many strokes, so they may need larger text
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A new language can bring another script, and then the old test string does not test its text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): test l, I and 1, and O and 0. A test string in Latin letters is not a test of another script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The shapes that are easy to mix up can be different in each script, so ask somebody who reads it to write the test
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Test the symbols that look alike at the smallest size your text will have
</details>

<details>

<summary>To keep every mark whole: what can be cut off? (5)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): its marks stand above the line that joins the letters, so look at them first when the line height is tight
* [Line height](line-height.md): how much space each line takes up. Too little of it can cut off a mark, and the word can look like another word
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a symbol that modifies another symbol. When it is cut off, the meaning can change
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): one mark can stand on top of another above a letter, so test the highest ones
* [Theme](../theme.md): the styling decisions for one context, such as a language. It can give Thai or Hindi a taller line height than English

</details>

<details>

<summary>To make a whole page easy to read: what is left when every character is clear? (2)</summary>

* [Measure](measure.md): the length of a line. A paragraph with clear characters can still be tiring when its lines are too long
* [Readability](readability.md): how comfortably a reader moves through a block of text. Clear characters help, and they are not enough

</details>

<details>

<summary>Backlinks: 10 pages that link to Legibility</summary>

**Typography (6):** [Figure styles](figure-styles.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Tracking](tracking.md) · [x-height](x-height.md)

**Font terms (3):** [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)
* Resource library: [How to pick a Typeface for User Interface and App Design? (Pimp my Type)](https://pimpmytype.com/functional-text/)

## Cited sources

1. "Legibility is the lowest-level consideration in content usability: it's whether people are able to see, distinguish, and recognize the characters and words in your text" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
2. "Use a reasonably large default font size and allow users to change the font size. Tiny text dooms legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
3. "Have high contrast between characters and background" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
4. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, at 14 and 16 pixels, in a box one line tall with `overflow: hidden`. With a line height of `1`, ที่ and ที in Noto Sans Thai were painted with the same pixels. हैं lost its dot in Noto Sans Devanagari, and was painted like है, with at most one pixel of difference. With `1.5`, no mark was cut off in these fonts. Meanings of the Thai words: [ที่](https://en.wiktionary.org/wiki/ที่) and [ที](https://en.wiktionary.org/wiki/ที), Wiktionary
5. "Identification in the decreased spacing condition was slower than identification of normally spaced strings" - The effect of decreased interletter spacing on orthographic processing, by Montani, Facoetti and Zorzi, Psychonomic Bulletin & Review, 2015, summary [https://doi.org/10.3758/s13423-014-0728-9](https://doi.org/10.3758/s13423-014-0728-9)
6. Our own test, December 2026: the letters rn in 14 fonts, in Chrome 159 and Firefox 162 on a Mac. With a letter spacing of `-0.05em`, the gap between them closed in Arial, Georgia, Lora and EB Garamond. It stayed open in Inter, Open Sans, Roboto, Lato, Montserrat, Source Sans 3, Raleway, Merriweather, Poppins and DM Sans
7. "strangely shaped fonts (e.g., emulating handwriting or gothic style) have reduced legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
8. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
9. "For bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop)
10. "Increased stroke width (bold) improved threshold legibility but only at the thinnest width tested" - Text legibility and the letter superiority effect, by Sheedy, Subbaram, Zimmerman and Hayes, Human Factors, 2005, summary [https://doi.org/10.1518/001872005775570998](https://doi.org/10.1518/001872005775570998)
11. 'zero': "Some fonts contain both a default form of zero, and an alternative form which uses a diagonal slash through the counter. Especially in condensed designs, it can be difficult to distinguish between 0 and O (zero and capital O)" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
12. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
13. "mountain" - [جبل](https://en.wiktionary.org/wiki/جبل), and "a rope, a cable" - [حبل](https://en.wiktionary.org/wiki/حبل), Wiktionary
14. "first/third-person plural present indicative" - [हैं](https://en.wiktionary.org/wiki/हैं), and "third-person singular present indicative" - [है](https://en.wiktionary.org/wiki/है), Wiktionary
15. "to have not; not yet" - [未](https://en.wiktionary.org/wiki/未), and "tip; end" - [末](https://en.wiktionary.org/wiki/末), Wiktionary
16. "The acuity size of Chinese characters increased steadily with stimulus complexity" - Legibility Variations of Chinese Characters and Implications for Visual Acuity Measurement in Chinese Reading Population, by Zhang and others, Investigative Ophthalmology & Visual Science, 2007. Acuity size is the smallest size that people could still read [https://doi.org/10.1167/iovs.06-1195](https://doi.org/10.1167/iovs.06-1195)
17. "The SSE data identifies the pairs of code points which are similar, as determined by script experts" - String Similarity Evaluation, ICANN [https://www.icann.org/resources/pages/string-similarity-evaluation-2026-07-22-en](https://www.icann.org/resources/pages/string-similarity-evaluation-2026-07-22-en)
18. Our own test, December 2026: I, l and 1 in the full files of 19 fonts from the [Google Fonts repository](https://github.com/google/fonts), in Chrome 159 and Firefox 162 on a Mac, with `font-feature-settings`. The normal I and l were both plain lines in Inter, Figtree, Montserrat, Open Sans, DM Sans, Lato, Poppins and Roboto. A stylistic set made them different in the first four, such as `"ss01"` in Open Sans. The last four have no second I or l. Some sets leave letters out, such as the Polish ł in Raleway and the Ukrainian І in Montserrat. In Noto Sans, Nunito Sans, Public Sans, Raleway and Work Sans, the normal I and l were different, and a stylistic set made them alike, such as `"ss05"` in Raleway
19. Our own test, December 2026: the digit 0 with and without `font-variant-numeric: slashed-zero`, in Chrome 159 and Firefox 162 on a Mac. With the full files from the [Google Fonts repository](https://github.com/google/fonts), a line appeared in Inter, Source Sans 3, Source Code Pro, JetBrains Mono, IBM Plex Mono and Open Sans, the line went away in Red Hat Mono, and it became a dot in Fira Code. Nothing changed in Roboto Mono, DM Mono and Space Mono. With the copies that the Google Fonts service sent, nothing changed in any of the eleven
20. "Click to open the Type menu and select the Details tab" - Use OpenType features, Figma Learn [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features). "The properties in this section will depend on the font family you are using", about Numbers - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
21. "a Character Variant feature should apply only to one character or a set of characters closely related in this way, while Stylistic Set features are intended for broader sets of characters" - 'cv01' to 'cv99', Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
22. "slashed-zero Enables display of slashed zeros (OpenType feature: zero)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
23. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with files from the [Google Fonts repository](https://github.com/google/fonts). With `"ss01"`, Open Sans changed I, J and g, Mukta changed ल and श, and Vazirmatn, a font for Persian and Arabic, showed the digits 2450 as Persian digits. With `"ss03"`, Open Sans changed I and J. Noto Sans SC, a font for Chinese, has no sets or character variants, and nothing changed. In Inter, `"cv05"` changed the l and `"cv08"` the I, and both worked together
24. Our own test, December 2026: the copies of the same 19 fonts that the Google Fonts service sent to Chrome for English text. None of the files held a second I, l, 1 or zero, and in Chrome 159 and Firefox 162 on a Mac nothing changed when we asked for one. In January 2027, the same was true of character variants: none of the copies of Inter, Source Sans 3, Andika, Gentium Plus and Scheherazade New held one, and the full files of all five do
25. "non-essential OpenType features aren’t included in web fonts served via Google Fonts’ API; however, the OpenType features are still present in the downloadable fonts" - OpenType features in practice, Google Fonts Knowledge [https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice](https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice)
26. Our own test, December 2026: Open Sans and Inter, downloaded from the Google Fonts website and loaded with `@font-face`, in Chrome 159 and Firefox 162 on a Mac. With `"ss01"` and `"ss02"`, both browsers showed the second shapes. When the page also kept the link to Google Fonts, for a font with the same name, one or both browsers often went on showing the normal I. It depended on the order of the two, and on the weights that each one named (January 2027). The package of Open Sans from Fontsource, which hosts copies of these fonts, had no second I either
27. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Inter, version 4.001, and Wakamai Fondue. Its page on Google Fonts has no switch for features. The licence of Inter is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/inter](https://github.com/google/fonts/tree/main/ofl/inter). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/)
28. "When a font lacks support for a given underlying font feature, text is simply rendered as if that font feature was not enabled" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 7.2 Feature and variation precedence [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#feature-variation-precedence](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#feature-variation-precedence)
