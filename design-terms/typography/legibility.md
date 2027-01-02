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
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Legibility, Readability, and Comprehension (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/legibility-readability-comprehension/
    type: authority
  - title: How to pick a Typeface for User Interface and App Design? (Pimp my Type)
    url: https://pimpmytype.com/functional-text/
    type: resource
  - title: Lists of look-alike shapes in more than 20 scripts, made for domain names (ICANN)
    url: https://www.icann.org/resources/pages/string-similarity-evaluation-2026-07-22-en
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

A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter or a [digit](../../language-terms/writing-systems-and-scripts/digit.md). Can a lowercase "l" be mistaken for a capital "I" or the digit "1"? Can a capital "O" pass for a zero? In the Arabic script, the digit ٥ (5) can look like ه, which is a letter.<sup>2</sup> The answer starts with the [typeface](../../programming-terms/fonts/typeface.md), which is the design that a set of letters and other [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) shares, and with the [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) file holds for each character. Fonts sometimes have settings that make similar characters more legible, such as one for a [slashed zero](figure-styles.md), a zero with a line through it.<sup>3</sup> A setting like this swaps in a second shape that the font file holds.

[Typefaces that look like handwriting](script-typeface.md) are usually less legible.<sup>4</sup> In [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md), the height of the lowercase letters, the [x-height](x-height.md), matters more at small sizes than the height of the capitals.<sup>5</sup> <sup>6</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md).

Legibility also depends on how the text is shown. Tiny text is harder to make out,<sup>7</sup> and so is text that does not stand out from its background.<sup>8</sup> The page on [accessibility](../design-systems/accessibility.md) says how much contrast text needs. [Bold](../../programming-terms/fonts/font-weight.md) does not always help: in a study of Latin letters, thicker strokes helped only where the strokes were the thinnest.<sup>9</sup> When a line of text has too little height, a [mark](../../language-terms/writing-systems-and-scripts/mark.md) above or below a letter, such as an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md), can be cut off, and the word can look like another word.<sup>10</sup> With too little [letter spacing](letter-spacing.md), an r and an n can look like an m in some fonts.<sup>11</sup>

Legibility is not the same as [readability](readability.md), which is how comfortably a reader can move through a whole block of text. Every character can be clear, and a paragraph can still be tiring to read.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), legibility is part of typography, and is related to your typefaces, to the languages you support, and to the [components](../component.md) that hold functional text, such as buttons and form fields. It matters because a typeface that suits a large heading can make two characters look alike in a small label. One typeface may not work for all your languages, so the typeface may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which typeface each kind of text gets, in each language, and test it at the smallest size that the text will have. Then people can read a password or a booking reference, and type it somewhere else without a mistake.

Not all text needs the same care. Decorative fonts and big sizes of fonts don't have to be so particular. But when you're getting into instructions, reports, paragraphs, medical text, buttons and other functional text, we really want to make sure that we can see. We want that text to be easy to see, easy to read, and easy to distinguish between all the different glyphs and characters that are in there.

So the job of the text decides which typeface can do it. A handwritten display font can be really okay for the welcome screen of an app. But we definitely don't want that on a label, or where somebody is entering a password. A language can need its own typeface too. The font Poppins has no ễ for Vietnamese, so a browser takes it from another font, which nobody tested. That is a signal that your tokens may need a language theme.

Sometimes the font can help. Maybe you want all of your zeros to have a line through them, so it's easier to tell 0 from an o. Before your team looks for another typeface, check if the font that you have has settings for this. The steps are under "[When two characters look alike](#when-two-characters-look-alike)".

### Do and don't

| Do | Don't |
| --- | --- |
| Test every language, with words from your product, at their smallest size. Show them as a list of single words to people who read the language, such as your translator and somebody who finds small text hard to read. Ask them to type what they see, and to underline each word they guessed. Compare that with your list, both in large type. If a word is different, or underlined, use the next larger size of your [text styles](../design-systems/text-style.md), or try another typeface. If not, these readers can make out the words, but not everybody may. | Test with English only. It has almost no marks, so it cannot show that one is cut off. |
| Type people's names too, such as Illia and Nguyễn, because a font can lack a letter. The ễ can then look different from the letters beside it. [Font coverage](../../programming-terms/fonts/font-coverage.md) has a checker for each language, and says what to do then. | Test only the words in your design file. |
| If r and n look like an m, use the next larger size. If the text has to stay this small, start with a letter spacing of zero, and add `0.01em`, which is 1 percent of the [font size](font-size.md) (`1%` in Figma), at a time, until you see a gap at your smallest size. Stop at `0.04em`, as on [Letter spacing](letter-spacing.md#do-and-dont). If you see no gap then, try another typeface. | Add letter spacing in a script whose letters [connect](../../language-terms/writing-systems-and-scripts/joining.md), such as that of Arabic, because it can break the words. Or add it in Hindi before you [ask a reader](letter-spacing.md#definition). Most symbols there hang from a line that the space can break, so start at zero. |

#### What to check in each script

This table does not cover every script. Select a linked term to read more.

| Script | What to look at | What to do |
| --- | --- | --- |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), used for Arabic, Persian and Urdu | The dots. Many letters share one base form and are told apart by the number and position of their dots.<sup>12</sup> The words بيت ("house") and بنت ("daughter") differ only in the dots of the middle letter.<sup>13</sup> | Show a word with dots close together, such as بيت, large, and again at your smallest size. If you cannot count the same dots in both, raise the smallest size for Arabic until you can. |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), used for Hindi | The marks above and below the letters. Without its top mark, the Thai ที่ ("at") looks like ที ("time"). Without its dot, the Hindi हैं ("are") looks like है ("is").<sup>10</sup> <sup>14</sup> | Ask a developer to show these words on a web page, with the Thai ปั้น ("to shape"), which is high, and อยู่ ("to stay") and the Hindi पुल ("bridge"), which have a mark below.<sup>14</sup> Show them in your font for that language, at every size that your text styles use, in the box from the first row of "Do and don't" on [Line height](line-height.md#do-and-dont). If a mark is missing or cut off, set the line height to `1.69`, or higher if it is there already, until every mark is whole. Give the button or card around them a minimum height, and not a fixed one, which can still cut off a mark.<sup>10</sup> |
| [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md), used for Chinese | The length of a stroke: 未 ("not yet") and 末 ("tip") differ only in that.<sup>15</sup> In a study, more complex characters had to be larger before people could read them.<sup>16</sup> | Show 未 and 末, and a word with many strokes, such as 警察 ("police"),<sup>15</sup> at your smallest size, in your font for Chinese, to somebody who reads it. If they mix up the first two, or cannot read the word, use the next larger size for Chinese. |

#### When two characters look alike

**If I, l and 1 look alike, or O and 0,** more letter spacing cannot help. Take these steps:

1. **Test the normal shapes first, at your smallest size.** Give a few people a made-up code each, to read and type. Put I, l, 1, O and 0 in it, in another order for each person, such as 0lI1O and 1OIl0, so that nobody can guess the next one. If nobody makes a mistake, and no user has reported one, stop here. A second shape can be less clear: in Raleway, the second shape of the l is a plain line, like the capital I.<sup>17</sup>
2. **Look for a second shape in the same font.** In Figma, open the type settings, in the right sidebar under Typography, then the Details tab.<sup>18</sup> The zero is under Numbers, and letters are under Stylistic Sets and Character Variants. A stylistic set (`ss01` to `ss20`) can change several characters, also ones that you want to keep. A character variant (`cv01` to `cv99`) is made to change one, so try it first.<sup>19</sup> If you find nothing, test the font file, as under "[Try it in a free font](#try-it-in-a-free-font)".
3. **Ask a developer to turn the second shape on.** It is an [OpenType feature](../../programming-terms/fonts/opentype-features.md), a named group of instructions in the font file. In [CSS](../../programming-terms/css.md), the code that styles web pages, the zero is `font-variant-numeric: slashed-zero`.<sup>20</sup> <sup>21</sup> If the digits also have equal widths, write both: `font-variant-numeric: tabular-nums slashed-zero`. For the I and the l in Inter, it is `font-feature-settings: "cv08", "cv05"`.<sup>22</sup> Other fonts use other numbers, so look in the font's documentation. Then repeat step 1 on a test page. On the same page, show words in your other languages, with and without this CSS, because `cv08` can change something else in another font. If a word changes, the page on OpenType features shows how to limit the CSS to one font.
4. **If nothing changed, look for the cause.** Form fields and buttons need the CSS from step 3 too, and a later line that starts with `font:` undoes them. Or the font file has lost the second shapes in [font subsetting](../../programming-terms/fonts/font-subsetting.md), which makes a smaller copy of the file. Google Fonts, a service that hosts fonts, sends websites copies without them,<sup>23</sup> and keeps them in the files that you download.<sup>24</sup> Ask the developer to load the full file, and to remove the line of code that asks Google Fonts for the same font.<sup>25</sup> Then repeat step 1.
5. **If there is no second shape, or people still mix them up, choose another typeface.**

When the typeface changes, start again at step 1.

#### Try it in a free font

[Inter](https://fonts.google.com/specimen/Inter) is a free font with second shapes for I, l and zero. The preview on its page cannot switch them on, so try this:<sup>26</sup>

1. On that page, select "Get font". If a tip opens, select "Get font" again. Then select "Download all", and open the zip file.
2. Drag `Inter-VariableFont_opsz,wght.ttf`, and not the file with Italic in its name, onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Tester", select the text, and type Il1O0 Illia in its place. The I and the l look nearly the same.
4. Select the button beside `ss02`, a stylistic set named "Disambiguation" (making things easy to tell apart). It changes all three at once: the I gets short bars, the l gets a small tail, and the zero gets a line through it.

Then ask a developer for your own font file, and type the same text in it. Look for the buttons beside `zero` and `salt` (other shapes), and beside names that start with `ss` or `cv`. Select them one at a time, and set each one back to "Default", with two more clicks, before the next. If there are none, or none of them changes the I, the l or the zero, the font has no second shape for these. Then choose another typeface only if people mix the normal shapes up, as in step 1 above.

### Common mistake

**Approving a slashed zero that only the design file shows.** A designer turns it on in Figma to make the numbers more legible, and everybody signs it off. Then a developer finds that the product shows the plain zero. Figma can show a slashed zero that the code cannot, because the product's font files hold no such zero. The team has to find a copy of the font that has it, or choose another font for the numbers, and ask for the approvals again. So before anybody approves a second shape, ask a developer to show it on a test page, with the font files that the product will use.

### Future friendly approach to testing for legibility

**Keep one short test string, and try it in every font.** This is the one that Sam Gordashko always uses for technical apps. It is for the Latin script and the digits most easily mistaken for its letters. It shows how the characters that are easily mistaken for each other look at different font sizes and settings.

```
iIlL10oO8B
Il1 S5 esa eco 0Oc
turn tum
```

Set the string in the real font, at the smallest size your text will appear. We want to be sure that at small sizes similar letters don't blend into each other (the last line), and that for technical use cases it's easy to identify the difference between letters and numbers with similar shapes.

The groups "esa" and "eco" are part of the squint test, where you look with half-closed eyes: check if the openings in letters such as e, s and c close up when very small. In the last line, compare the "rn" in "turn" with the "m" in "tum". If the openings close up, or the two words look the same, try the next larger size, or another typeface. The idea of testing u, m and n comes from a talk by [Oliver Schöndorfer](https://pimpmytype.com/bio/), a typography consultant.

For another script or language, as in Arabic, Hindi, Chinese or Vietnamese text, the string is going to be different. Ask somebody who reads it: what are the little combinations of symbols that might look similar, if the font is not set up for this purpose?

It's very rare that one font does it all. So the system should support different fonts for specific use cases, to fill in the gaps.

If another string suits your text better, use it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose a typeface: is it clear enough for what people have to read? (9)</summary>

* [Accessibility](../design-systems/accessibility.md): whether people with disabilities can use what you make. Even a clear typeface is hard to read when the text has too little contrast with its background
* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand picks a typeface that looks like handwriting, labels and form fields need a second one
* [Component](../component.md): a reusable part of an interface, such as a button or a form field. Its text is often small, so test the typeface at that size
* [Design system](../design-system.md): may need one typeface for headings and a clearer one for buttons, form fields and other functional text
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Bold does not always make a small label clearer, so compare the weights at the real size
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. It is usually less legible, so keep it away from labels and passwords
* [Text style](../design-systems/text-style.md): saves the typeface and the size of a kind of text together. Test the one with the smallest size in each language
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. It decides whether l, I and 1 look alike
* [x-height](x-height.md): the height of the lowercase letters. At small sizes, it matters more for legibility than the height of the capitals

</details>

<details>

<summary>To tell similar characters apart: what can you check in the font? (8)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. Legibility asks whether a reader can tell one character from another
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Not every font has a second shape for the zero, the I or the l, so look at them again when the font changes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. One letter of a name can come from another font, so test real names
* [Font size](font-size.md): the number that sets how large text is. If people mix up characters at your smallest one, try the next larger
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. The copy can lose the slashed zero and other second shapes, so look at the finished page
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Two characters are easy to mix up when their glyphs are too alike
* [Letter spacing](letter-spacing.md): the space between characters. Too little of it can make an r and an n look like an m, and more of it cannot help when the shapes are the same
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions in a font file. They can swap in a slashed zero, or a clearer I or l. In some fonts the second shape is less clear than the normal one

</details>

<details>

<summary>To show numbers and codes: can people tell the zero from an O? (3)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. It can ask for the slashed zero, and nothing warns you when the font has none
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Some digits look like letters, such as 1 and l, or 0 and O, so test them together
* [Figure styles](figure-styles.md): the different designs for a whole set of digits, such as digits of equal width. A slashed zero is not one of them, and has a setting of its own

</details>

<details>

<summary>To test it in every script: which shapes are easy to mix up? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many letters share one base shape and differ only in their dots, so the dots have to stay clear in small text
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has uppercase and lowercase letters. A test string in Latin letters does not show all the Cyrillic letters that look alike
* [Design token](../design-token.md): a named design decision that tools and code share. The token for a typeface can hold another one for a language, so test the text of that language in its own typeface
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): some characters differ only in the length of one stroke, and some have many strokes, so they may need larger text
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that makes the letters of a word connect, as in Arabic. Added letter spacing can break the connections, so it is no way to tell letters apart there
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A new language can bring another script, and then the old test string does not test its text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): test l, I and 1, and O and 0. A test string in Latin letters is not a test of another script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The shapes that are easy to mix up can be different in each script, so ask somebody who reads it to write the test
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Test the symbols that look alike at the smallest size your text will have

</details>

<details>

<summary>To keep every mark whole: what can be cut off? (6)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): its marks stand above and below the letters, so look at them first when the line height is tight
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark, such as an accent. It can be cut off when the line has too little height
* [Line height](line-height.md): how much space each line takes up. Too little of it can cut off a mark, and the word can look like another word
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a symbol that modifies another symbol. When it is cut off, the meaning can change
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): one mark can stand on top of another above a letter, so test the highest ones
* [Theme](../theme.md): the styling decisions for one context, such as a language. It can give Thai or Hindi a taller line height than English

</details>

<details>

<summary>To make a whole page easy to read: what is left when every character is clear? (2)</summary>

* [Line length](line-length.md): how far a line runs. A paragraph with clear characters can still be tiring when its lines are too long
* [Readability](readability.md): how comfortably a reader moves through a block of text. Clear characters help, and they are not enough

</details>

<details>

<summary>Backlinks: 12 pages that link to Legibility</summary>

**Typography (7):** [Figure styles](figure-styles.md) · [Font size](font-size.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Tracking](tracking.md) · [x-height](x-height.md)

**Writing systems & script terms (1):** [Digit](../../language-terms/writing-systems-and-scripts/digit.md)

**Font terms (3):** [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)
* Resource library: [How to pick a Typeface for User Interface and App Design? (Pimp my Type)](https://pimpmytype.com/functional-text/)
* Resource library: [Lists of look-alike shapes in more than 20 scripts, made for domain names (ICANN)](https://www.icann.org/resources/pages/string-similarity-evaluation-2026-07-22-en)

## Cited sources

1. "Legibility is the lowest-level consideration in content usability: it's whether people are able to see, distinguish, and recognize the characters and words in your text" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
2. "misidentifying heh as U+0665 ٥ ARABIC-INDIC DIGIT FIVE, which has a very similar shape" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, Arabic [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
3. 'zero': "Some fonts contain both a default form of zero, and an alternative form which uses a diagonal slash through the counter. Especially in condensed designs, it can be difficult to distinguish between 0 and O (zero and capital O)" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
4. "strangely shaped fonts (e.g., emulating handwriting or gothic style) have reduced legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
5. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
6. "For bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop)
7. "Use a reasonably large default font size and allow users to change the font size. Tiny text dooms legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
8. "Have high contrast between characters and background" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
9. "Increased stroke width (bold) improved threshold legibility but only at the thinnest width tested" - Text legibility and the letter superiority effect, by Sheedy, Subbaram, Zimmerman and Hayes, Human Factors, 2005. We read only the summary [https://doi.org/10.1518/001872005775570998](https://doi.org/10.1518/001872005775570998)
10. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, at 14 and 16 pixels, in a box one line tall with `overflow: hidden`. With a line height of `1`, ที่ and ที in Noto Sans Thai were painted with the same pixels. हैं lost its dot in Noto Sans Devanagari, and was painted like है, with at most one pixel of difference. With `1.5`, no mark was cut off in these fonts. In a box with a fixed height of 14 pixels, line heights of `1.5` and `1.69` showed the top mark of ที่ and cut off the bottom of อยู่. Meanings of the Thai words: [ที่](https://en.wiktionary.org/wiki/ที่) and [ที](https://en.wiktionary.org/wiki/ที), Wiktionary
11. Our own test, December 2026: the letters rn in 14 fonts, in Chrome 159 and Firefox 162 on a Mac. With a letter spacing of `-0.05em`, the gap between them closed in Arial, Georgia, Lora and EB Garamond. It stayed open in Inter, Open Sans, Roboto, Lato, Montserrat, Source Sans 3, Raleway, Merriweather, Poppins and DM Sans
12. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
13. "house, building" - [بيت](https://en.wiktionary.org/wiki/بيت), and "daughter" - [بنت](https://en.wiktionary.org/wiki/بنت), Wiktionary
14. "first/third-person plural present indicative" - [हैं](https://en.wiktionary.org/wiki/हैं), and "third-person singular present indicative" - [है](https://en.wiktionary.org/wiki/है), Wiktionary. "to shape or form by kneading" - [ปั้น](https://en.wiktionary.org/wiki/ปั้น), "to remain, to stay" - [อยู่](https://en.wiktionary.org/wiki/อยู่), and "bridge" - [पुल](https://en.wiktionary.org/wiki/पुल), Wiktionary
15. "to have not; not yet" - [未](https://en.wiktionary.org/wiki/未), "tip; treetop" - [末](https://en.wiktionary.org/wiki/末), and "police; police force" - [警察](https://en.wiktionary.org/wiki/警察), Wiktionary
16. "The acuity size of Chinese characters increased steadily with stimulus complexity" - Legibility Variations of Chinese Characters and Implications for Visual Acuity Measurement in Chinese Reading Population, by Zhang and others, Investigative Ophthalmology & Visual Science, 2007. Acuity size is the smallest size that people could still read [https://doi.org/10.1167/iovs.06-1195](https://doi.org/10.1167/iovs.06-1195)
17. Our own test, December 2026: I, l and 1 in the full files of 19 fonts from the [Google Fonts repository](https://github.com/google/fonts), in Chrome 159 and Firefox 162 on a Mac, with `font-feature-settings`. The normal I and l were both plain lines in Inter, Figtree, Montserrat, Open Sans, DM Sans, Lato, Poppins and Roboto. A stylistic set made them different in the first four, such as `"ss01"` in Open Sans. The last four have no second I or l. Some sets leave letters out, such as the Polish ł in Raleway and the Ukrainian І in Montserrat. In Noto Sans, Nunito Sans, Public Sans, Raleway and Work Sans, the normal I and l were different, and a stylistic set made them alike, such as `"ss05"` in Raleway
18. "Click to open the Type menu and select the Details tab" - Use OpenType features, Figma Learn [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features). "The properties in this section will depend on the font family you are using", about Numbers - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
19. "a Character Variant feature should apply only to one character or a set of characters closely related in this way, while Stylistic Set features are intended for broader sets of characters" - 'cv01' to 'cv99', Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
20. "slashed-zero Enables display of slashed zeros (OpenType feature: zero)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
21. Our own test, December 2026: the digit 0 with and without `font-variant-numeric: slashed-zero`, in Chrome 159 and Firefox 162 on a Mac. With the full files from the [Google Fonts repository](https://github.com/google/fonts), a line appeared in Inter, Source Sans 3, Source Code Pro, JetBrains Mono, IBM Plex Mono and Open Sans, the line went away in Red Hat Mono, and it became a dot in Fira Code. Nothing changed in Roboto Mono, DM Mono and Space Mono. With the copies that the Google Fonts service sent, nothing changed in any of the eleven. In January 2027, digits in Inter with `tabular-nums` lost their equal widths when a part inside had only `slashed-zero`, and kept them with both words in one line
22. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with files from the [Google Fonts repository](https://github.com/google/fonts). With `"ss01"`, Open Sans changed I, J and g, Mukta changed ल and श, and Vazirmatn, a font for Persian and Arabic, showed the digits 2450 as Persian digits. With `"ss03"`, Open Sans changed I and J. Noto Sans SC, a font for Chinese, has no sets or character variants, and nothing changed. In Inter, `"cv05"` changed the l and `"cv08"` the I, and both worked together
23. Our own test, December 2026: the copies of the same 19 fonts that the Google Fonts service sent to Chrome for English text. None of the files held a second I, l, 1 or zero, and in Chrome 159 and Firefox 162 on a Mac nothing changed when we asked for one. In January 2027, the same was true of character variants: none of the copies of Inter, Source Sans 3, Andika, Gentium Plus and Scheherazade New held one, and the full files of all five do
24. "non-essential OpenType features aren’t included in web fonts served via Google Fonts’ API; however, the OpenType features are still present in the downloadable fonts" - OpenType features in practice, Google Fonts Knowledge [https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice](https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice)
25. Our own test, December 2026: Open Sans and Inter, downloaded from the Google Fonts website and loaded with `@font-face`, in Chrome 159 and Firefox 162 on a Mac. With `"ss01"` and `"ss02"`, both browsers showed the second shapes. When the page also kept the link to Google Fonts, for a font with the same name, one or both browsers often went on showing the normal I. It depended on the order of the two, and on the weights that each one named (January 2027). The package of Open Sans from Fontsource, which hosts copies of these fonts, had no second I either
26. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Inter, version 4.001, and Wakamai Fondue. Its page on Google Fonts has no switch for features. The licence of Inter is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/inter](https://github.com/google/fonts/tree/main/ofl/inter). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/)
