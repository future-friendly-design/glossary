---
term: Readability
slug: readability
aliases: []
level: foundational
depth: deep
summary: In typography, readability is how comfortably a reader can move through a block of text.
related:
  - legibility
  - leading
  - line-height
  - line-length
  - measure
  - tracking
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'Understanding Success Criterion 1.4.8: Visual Presentation (W3C)'
    url: https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html
    type: code
  - title: Legibility, Readability, and Comprehension (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/legibility-readability-comprehension/
    type: authority
child_of: typography
contrasts_with:
  - legibility
license: CC-BY-4.0
tags:
  - typography
---

# Readability

## Definition

In [typography](../../terms/typography.md), readability is how comfortably a reader can move through a block of text.<sup>1</sup>

A block of text is a paragraph or more. For example, picture a long help article on a wide screen. The lines run from one edge to the other, and there is little space between them. You can make out every word, but the text is tiring. The long lines make it harder to keep track of where you are,<sup>2</sup> and some people find it difficult to follow lines that are close together.<sup>3</sup>

Readability is a different question from [legibility](legibility.md), which is how easily a reader can see and recognise [characters](../../programming-terms/text-in-software/character.md), and tell one from another. Text that is hard to make out is also harder to read. But every character can be clear, and the paragraph can still be tiring to read.

Readability also depends on the person, on the words, and on how the text is laid out. Here are four things that a designer can change:

* **How large the text is,** set with the [font size](font-size.md).<sup>4</sup>
* **The length of each line,** called the [line length](line-length.md), or the [measure](measure.md).<sup>5</sup>
* **The [line height](line-height.md),** which is how much room each line takes up. More of it puts more space between the lines. [Leading](leading.md) is an older word for it, or for only the extra space.
* **The space between the characters,** called [letter spacing](letter-spacing.md). Changing it evenly is called [tracking](tracking.md). In a paragraph, leave letter spacing at zero, in Figma and in CSS. That keeps the spacing that comes with the [font](../../programming-terms/fonts/font.md).

Further down this page, [Do and don't](#do-and-dont) has a line height and a maximum width to start from. The steps to check a font size are on [Font size](font-size.md#check-a-size-with-people-who-read-the-language). When readers have trouble with a text, [look here](#when-a-text-is-hard-to-read).

Some people change the spacing of text themselves, because more space helps them read.<sup>6</sup> WCAG 2.2, the standard for [accessible](../design-systems/accessibility.md) web content, requires that your page still shows everything, and still works, when they add space (requirement 1.4.12, Level AA).<sup>7</sup> The [test](#test-a-website-with-a-readers-spacing) on this page adds as much as WCAG asks for.

The word also has a second meaning, used in writing and content work. There, readability is a score for how complex the words and sentences are, and it is usually reported as a reading level.<sup>8</sup> Formulas such as Flesch-Kincaid give the score.<sup>9</sup> This page is about how the text looks, and not about the wording.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), readability is part of typography, and is related to your [text styles](../design-systems/text-style.md), to the [components](../component.md) that hold longer text, such as a card, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because the size, the line height and the line length work together, so a change to one can make a page tiring to read, even when every [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) is clear. One line height may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide these three settings for each kind of text, and check them again for a new [typeface](../../programming-terms/fonts/typeface.md) or language. Then people can read a long page in comfort.

Say your help pages use Open Sans at `1rem` (16px), and your team changes the typeface to EB Garamond. A [`rem`](font-size.md#definition) is the reader's base text size, usually 16 pixels. The lowercase letters are now shorter, and each line holds more characters. So the team raises the size to `1.25rem` (20px). A line then holds about as many characters as before, and the letters are almost as tall. The line height is saved as 1.5 times the font size, so it grows from 24 to 30 pixels, and the page gets longer.<sup>10</sup> The team could also keep the size and make the column narrower, as on [Line length](line-length.md#why-it-matters-in-design-systems), but then the letters stay small.

### Do and don't

| Do | Don't |
| --- | --- |
| Start long pages in English at a line height of `1.5` (`150%` in Figma) and, for each paragraph, a maximum width of `36rem` (576px). For example, a line of Open Sans at `1rem` (16px) then holds about 73 characters.<sup>11</sup> | Use `36rem` for every [typeface](../../programming-terms/fonts/typeface.md) and [font size](font-size.md). In a narrower typeface, more characters fit in a line, and in larger text, fewer. The steps to find your width, and to set it in Figma and in code, are on [Line length](line-length.md#in-your-tools-and-code). |
| Start each language at its line height in [the table below](#line-heights-to-start-from). In Figma, type it as a percentage: `1.69` is `169%`. | Use the English line height for every language. In [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), Hindi, [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), Urdu and Vietnamese, [marks](../../language-terms/writing-systems-and-scripts/mark.md), small symbols above or below others, can be cut off. |
| Start English headings of one or two lines at `1.25`, as in the table. | Give them the `1.5` of a paragraph without looking. Lines too far apart can look as if they do not belong together.<sup>12</sup> |
| Put your product's own text in the page or card where people will read it, and test its paragraphs and headings for marks that are cut off, as on [Line height](line-height.md#do-and-dont). | Judge by placeholder text, such as "Lorem ipsum". |
| Show two versions to somebody who reads the language, on a phone and on a wide screen: your old page, and the same page with the new size, line height and width. Ask: "Which one is easier to read? Did you lose your place?" Use the one they choose, also if it is the old one, as long as no mark is cut off in it. If they see no difference, keep the old page, or the line height you started with. | Judge by a single line. One line cannot show that lines are too close. |
| Line paragraphs up where each line starts: on the left in English, Hindi, Thai and horizontal Chinese, and on the right in Arabic. In [CSS](../../programming-terms/css.md), the code that styles web pages, `text-align: start` does both, if the code also marks Arabic as [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md), with `dir="rtl"`.<sup>13</sup> | Justify English text. That stretches each line so that both edges are straight, and the uneven spaces can join up into "rivers of white" down the page.<sup>14</sup> Chinese is different: the text of a book is normally justified.<sup>15</sup> For a web page, show both ways to somebody who reads Chinese, and ask which one is easier to read. |

#### Line heights to start from

Each number is multiplied by the font size. The last column is a second value for paragraphs on a new page, so that a reader can compare two. This table does not cover every language.

| Language | Paragraphs | Headings, table rows and small labels | New page: second value |
| --- | --- | --- | --- |
| English | `1.5`<sup>16</sup> <sup>17</sup> | Headings of one or two lines: `1.25`.<sup>18</sup> Small labels, and rows of a table with a lot of data, of four lines at most: `1.2858`<sup>19</sup> | None |
| French, German, Polish, Swedish, Russian and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) | `1.5` | As in English | `1.8` |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), [Hindi](../../language-terms/writing-systems-and-scripts/devanagari.md), [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) and Vietnamese | `1.69`<sup>20</sup> | `1.69` | `2` |
| Arabic with [vowel marks](../../language-terms/writing-systems-and-scripts/harakat.md) | `2.5`<sup>20</sup> | `2.5` | `2.8` |
| Urdu in the Nastaliq style, in the font [Noto Nastaliq Urdu](../../programming-terms/fonts/noto-fonts.md) | `3.5`<sup>20</sup> | `3.5`, or `4` in [semi-bold or bold](../../programming-terms/fonts/font-weight.md) | `3.8` |
| [Chinese and Japanese](../../language-terms/writing-systems-and-scripts/cjk.md) | `1.69`<sup>20</sup> | `1.5`<sup>20</sup> | `2` |
| [Korean](../../language-terms/writing-systems-and-scripts/hangul.md) | `1.5`<sup>21</sup> | `1.5`<sup>21</sup> | `1.8` |

* **The words of your own product decide.** In Urdu, 5 of the 11,885 words that we measured were cut off at `3.5`, and 7 in bold at `4`.<sup>20</sup> If one of your words is cut off, raise the number until it is whole.
* **Some fonts need more,** so test your own, as on [Line height](line-height.md#do-and-dont). For example, in Arabic, Amiri starts at `2`, and at `2.6` with vowel marks. In Hindi, the name गुड्डू was cut off in Poppins at `2`, and whole at `2.3`.<sup>20</sup>
* **In the first two rows,** raise a value if a part of a letter, such as É, Å, Ё or g, is cut off. At `1.5`, none was.<sup>20</sup>
* **In Chinese and Japanese,** `1.5` is the low end of what is common for paragraphs: line heights run from `1.5` to `2`.<sup>22</sup> <sup>23</sup> For Japanese lines of more than 35 characters, a W3C document asks for a value close to `2`,<sup>23</sup> so [keep those to 35](line-length.md#in-your-tools-and-code). Headings start at `1.5` because at `1.25`, an English g beside the characters was cut off.<sup>20</sup>
* **In Korean,** the design system of the South Korean government asks for at least `1.5`.<sup>21</sup>

A new page in another language has no old version. So show it at the first and the last number of its row, and ask the same two questions. If your font starts higher, as Amiri does, show that number and `0.3` more. Take the width from [the steps on Line length](line-length.md#in-your-tools-and-code).

#### When a text is hard to read

| What you see or hear | What to check |
| --- | --- |
| Readers lose their place | The [line length](line-length.md) and the [line height](line-height.md). Limit the length first. A longer line often, and not always, reads better with a little more line height, because the eye has a longer way back.<sup>24</sup> Check it with a reader. |
| Text looks too small, also after a new [typeface](../../programming-terms/fonts/typeface.md) | The [font size](font-size.md#check-a-size-with-people-who-read-the-language). At the same number, one typeface can look much bigger than another.<sup>25</sup> Then check the line height and the line length again. |
| [Marks](../../language-terms/writing-systems-and-scripts/mark.md) touch or are cut off in a new language | The line height. Start at the number in [the table above](#line-heights-to-start-from), and raise it until no mark is cut off or touches another line. If that does not help, take [the next checks](line-height.md#common-mistake). [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) needs a higher line height, because its consonants and marks reach further than [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) ones.<sup>26</sup> |

#### Test a website with a reader's spacing

1. On a computer, show the bookmarks bar of Chrome or Firefox. Open this [list by Dylan Barrell](https://dylanb.github.io/bookmarklets.html), and drag "1.4.12 Text Spacing" onto the bar. This short piece of code only changes the spacing on a page, until you load that page again.
2. Open a page of your product. If all its text is in English, go on to step 3. In another language, a line height can be more than `1.5` times the font size, such as `1.69` in Thai. The bookmark lowers them to `1.5`, and that can cut off marks that are safe on your page.<sup>27</sup> So first ask a developer for a copy of the bookmark that changes every line height below `1.5` to `1.5`, and leaves the higher ones as they are. Where the line height is `normal`, the font decides it, so the code has to measure a line first. Try the copy on a page with all your languages. It is right when lines of English at `1.2` and at `normal` move apart, and no lines in any language move closer together.
3. Select the bookmark, or the copy. The code sets the space between lines, paragraphs, characters and words to the values in WCAG.<sup>28</sup> It worked if the space between characters or words changes. If a language does not use one of these, WCAG asks only for the others.<sup>29</sup> So when an Arabic word comes apart in this test, that is not a failure.
4. Look at all the text, and first at buttons, menus, cards and table headings, in a window as wide as your screen and in one as narrow as you can make it. It fails if words are cut off or cover each other, and the reader has no other way to see them.<sup>30</sup> Open each menu, dialog and error message too, and select the bookmark again while it is open, because the code changes only what is on the page at that moment.<sup>31</sup> In a language that you cannot read, open the page in a second window too, without the bookmark, and compare. In our test, a button with a fixed width showed "Change your booki".<sup>32</sup>
5. Ask a developer to replace the fixed `width` with a `min-width`, or the fixed `height` with a `min-height`, and to keep its number. For example, `width: 170px` becomes `min-width: 170px`. Then the box can grow. Load the page again, and repeat steps 3 and 4.

### Common mistake

**Reading the WCAG numbers as a recipe,** as in "set the line height to `1.5` and the text passes". Your own design does not have to use these numbers.<sup>33</sup> With a line height of `1.5`, a page still fails if a button cuts off its text when a reader adds space.

### Future friendly approach to readability

**Work out the longest line, the line heights and the font sizes once, and save them in the design system.** These are three ways to work on readability, and you can start with one of them. The examples come from Future Friendly UI, Sam Gordashko's design system, in English and in the typeface Inter.

| What to save | How to work it out | Example | Token name |
| --- | --- | --- | --- |
| [A maximum line length](line-length.md#future-friendly-approach-to-line-length) | Measure a test sentence in the boldest text that your paragraphs use, and round its width up to a whole `rem`. | For text of 16px, the sentence gives `39rem`. | `brand-calculated.line-length-max.body-md` |
| [Line heights that follow the font size](line-height.md#future-friendly-approach-to-line-height) | Save a percentage in Figma, and a number with no unit in the code. When the text gets larger or smaller, the space for each line does too. | At `1.25`, a heading of 32px has lines of 40px, and a heading of 40px has lines of 50px. Both are whole pixels. At `1.2`, the larger one would have lines of 48px, but the smaller one 38.4px. | `brand-calculated.line-heights.statement-2xl-comfortable` |
| [Font sizes for large and small screens](../design-tokens/breakpoint.md#future-friendly-approach-to-breakpoints) | Give large headings two sizes, because a desktop heading crowds a phone. Keep paragraphs at one size. | The same heading is 40px on screens from 768px wide, and 32px on smaller ones. Paragraphs are 16px on both. | `responsive.font-size.statement-2xl` |

In these names, `body-md` is the medium size for paragraphs, and `statement-2xl` is a large heading. `comfortable` is the name of its line height. `brand-calculated` means that the value was worked out for one [brand](../design-tokens/brand.md), and `responsive` that it changes with the screen. The heading keeps its [text style](../design-systems/text-style.md#future-friendly-approach-to-text-styles) on both screens, and only the size in it changes.

Between two paragraphs, leave the height of one line.

`39rem` is wider than the `36rem` under "[Do and don't](#do-and-dont)", for two reasons. The test sentence has 78 characters, and `36rem` holds about 73. It is also measured in semi-bold, the widest text in these paragraphs. In the regular [weight](../../programming-terms/fonts/font-weight.md), the sentence would give `38rem`. At `39rem`, a line of regular text holds about 80 characters.<sup>34</sup> If you do not know yet how many characters you want in a line, start with `36rem`. For another typeface, measure the sentence again. For another language, take the line height from "[Do and don't](#do-and-dont)", and the width from [the steps on Line length](line-length.md#in-your-tools-and-code).

If another way suits your team, use it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To make a paragraph comfortable to read: which settings work together? (8)</summary>

* [Font size](font-size.md): the number that sets how large text is. Larger text needs a wider column to keep as many characters in a line
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Bold text is usually wider, so a maximum width that fits it also fits regular text
* [Leading](leading.md): an older word for line height. It can also mean only the extra space between lines, so ask which one a piece of advice is about
* [Letter spacing](letter-spacing.md): the setting for tracking in Figma and CSS. Some readers change it themselves to make text easier to read
* [Line height](line-height.md): how much space each line takes up. Lines that are too close are hard to follow, and lines that are too far apart stop looking like a paragraph
* [Line length](line-length.md): how far a line runs. When a line is too long, the start of the next one is hard to find
* [Measure](measure.md): the typographer's word for line length. Its page has a sentence that helps you turn a number of characters into a width
* [Tracking](tracking.md): an even change to the space between characters. Very small lowercase text often gets a little more space, to keep the letters apart

</details>

<details>

<summary>To save the settings: where do they live, and what changes them? (6)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. Each brand can have its own typeface, so work out the values for each one
* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes for a smaller or larger screen. Large headings can get another size there, while paragraphs keep theirs
* [Design token](../design-token.md): a named design decision that tools and code share. When a token holds the line height, one change makes text easier or harder to read in every component that uses it
* [Text style](../design-systems/text-style.md): saves the size and the line height together. In Figma it does not save the line length, so save that beside it
* [Token name](../design-tokens/token-name.md): what a token is called. On this page it says which text the value is for, such as `body-md`
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. A new one can look bigger or smaller, so check the size, the line height and the measure again

</details>

<details>

<summary>To include more readers: what do they need, or change for themselves? (5)</summary>

* [Accessibility](../design-systems/accessibility.md): some people change the spacing of text themselves. The WCAG 2.2 standard requires that nothing is lost when they do, up to set values
* [Component](../component.md): a reusable part of an interface, such as a card. Let it grow with its text, or text may be cut off when a reader adds space
* [CSS](../../programming-terms/css.md): the code that styles web pages. A box with a `min-height` in place of a `height` can grow when a reader adds space
* [Design system](../design-system.md): is shared by many teams. Save the size, the line height and the line length for each kind of text once, so that every page is as comfortable to read
* [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md): people who read in a language they learned later. For them, choose plain words as well as comfortable type

</details>

<details>

<summary>To add a language: which limits change with the script? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its letters reach further than Latin ones, and vowel marks add more height, so its line heights start higher
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean characters are about twice as wide as others, so a comfortable line holds about half as many
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used for Hindi. Its marks need more room than English, so start at `1.69`, and test your font, because some need more
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): its paragraphs can start at the same line height as English ones
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): one vowel can carry two marks in Vietnamese, so a line height that is comfortable in English can be too tight
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. Marks above and below the other symbols can need more space between lines
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The comfortable number of characters in a line, and the space between lines, can change with it
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): needs more space between lines than Latin text, because its consonants and marks reach further

</details>

<details>

<summary>To set up a page in another language: what do you choose again? (7)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. A new language may be shown in another font, and the default space between lines comes from the font, so check the line height again
* [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md): the script of Korean. Paragraphs, headings and labels all start at a line height of `1.5`
* [Harakat](../../language-terms/writing-systems-and-scripts/harakat.md): the vowel marks of Arabic. Text that shows them starts at `2.5`, and not at `1.69`
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, so show your own text to somebody who reads the language, and ask which line height is easier to read
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a collection of free fonts for many scripts. Some of the line heights on this page were tested in them, so test yours
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic. Lines start on the right there, so line the paragraphs up on that side
* [Theme](../theme.md): the styling decisions for one context, such as a language. A theme for Thai can hold a higher line height, and the English text stays as it is

</details>

<details>

<summary>To name the problem: are the characters unclear, or is the text tiring? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Every character can be clear while the paragraph is still tiring to read
* [Legibility](legibility.md): how easily a reader can tell one character from another. If the characters are hard to tell apart, a better line height does not fix that
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Each one can be clear while the lines are too long or too close together

</details>

<details>

<summary>Backlinks: 13 pages that link to Readability</summary>

**Typography (7):** [Font size](font-size.md) · [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Line length](line-length.md) · [Measure](measure.md) · [Tracking](tracking.md)

**Language & linguistic terms (1):** [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md)

**Design tokens (1):** [Breakpoint](../design-tokens/breakpoint.md)

**Design systems (2):** [Accessibility](../design-systems/accessibility.md) · [Text style](../design-systems/text-style.md)

**Font terms (1):** [Noto fonts](../../programming-terms/fonts/noto-fonts.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Understanding Success Criterion 1.4.8: Visual Presentation (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)

## Cited sources

1. "Readability describes how comfortable it is for a person to engage with text created with legible type" - Readability, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/readability](https://fonts.google.com/knowledge/glossary/readability)
2. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
3. "People with some cognitive disabilities find it difficult to track text where the lines are close together" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
4. "Typesetting controls the readability of a text with the size, style, and spacing of its type" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
5. "Controlling the length of lines of text (also known as measure) helps readers' attention flow easily from one line to the next, making reading more natural and comfortable" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
6. "People with low vision who require increased space between lines, words, and letters are able to read text" - Understanding Success Criterion 1.4.12: Text Spacing, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
7. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
8. "Readability measures the complexity of the words and sentence structure in a piece of content" and "It's usually reported as the reading level" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
9. "Readability is usually scored by computer" and "a common formula is built into Microsoft Word: in Word 2013, the Flesch-Kincaid reading level is available under Review > Spelling & Grammar" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
10. Our own test, December 2026: an English text of 1,459 characters, in Chrome 159 and Firefox 162 on a Mac. In a column of 590 pixels, a full line has room for about 80 characters in Open Sans at 16px, 99 in EB Garamond at 16px and 80 in EB Garamond at 20px. The x-height was 8.6, 6.4 to 6.5 and 8 to 8.1 pixels
11. Our own test, January 2027: the English text of the Universal Declaration of Human Rights at 16px, in Chrome 159 and Firefox 162 on a Mac. With a maximum of `36rem`, a line held 73 characters on average in Open Sans. Another text gives different numbers
12. "Small line heights can make text difficult to read. Large line heights can make text look messy and disjointed" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
13. start is "The same as left if direction is left-to-right and right if direction is right-to-left" - text-align, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-align](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-align)
14. "The uneven spacing between words in fully justified text can cause "rivers of white" space to run down the page making reading difficult and in some cases impossible" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
15. "In contrast to Western typesetting, the body text in Chinese books are rarely left-aligned, and instead should be justified" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
16. The table on the page gives `font.body.large` as "1 rem / 16 px" with a line height of "1.5 rem / 24 px", and says "Body L is the default size for long-form content" - Typography, Atlassian Design System [https://atlassian.design/foundations/typography](https://atlassian.design/foundations/typography)
17. The page gives `body-02` as "Size: 16px / 1rem" and "Line height: 24px / 1.5rem" - Type sets, Carbon Design System, IBM [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
18. "Headings and other content elements no longer than a line or two can have a line height between 1 (line-height 1) and 1.35 (line-height 3)" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
19. The page gives `body-compact-01` as "Size: 14px / .875rem" and "Line height: 18px / 1.125rem", and says "This is for short paragraphs with no more than four lines" - Type sets, Carbon Design System, IBM. Carbon uses it for the label of its [button](https://carbondesignsystem.com/components/button/style/), and for the row text of its [data table](https://carbondesignsystem.com/components/data-table/style/) [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
20. The token `md.ref.typeface.body-large.line-height` is 27, with the language height set to medium, and `md.sys.typescale.body-large.size` is 16. Arabic, Chinese, Hindi, Japanese, Korean, Thai and Vietnamese are in that group, "Medium (~7% taller)". In our own test in December 2026, a few words in Arabic, Hindi, Thai and Vietnamese, in Noto Sans at 16px, were not cut off at 1.69 in Chrome 159 and Firefox 162 on a Mac. In January 2027, an Arabic word with vowel marks, اللُّغَةُ (the language), was cut off at 1.69 and not at 2, in Noto Sans Arabic at 16px - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens). In January 2027, we measured lists of common words in regular, semi-bold and bold, in the same browsers: how far each word reaches up and down, and from that the line height that it needs. The words come from film subtitles ([FrequencyWords](https://github.com/hermitdave/FrequencyWords)), and in Urdu and Hindi also from Wikipedia, both CC BY-SA 4.0. All of the 20,000 most common Arabic words without vowel marks need less than 1.69 in Noto Sans Arabic, Noto Naskh Arabic, Noto Kufi Arabic and Cairo. So do 23,011 words in Hindi, in Noto Sans Devanagari and Noto Serif Devanagari, and the 20,000 most common in Thai, in Noto Sans Thai, Noto Sans Thai Looped and Noto Serif Thai, apart from one that was typed with a mark too many. In Amiri, the Arabic words need up to 1.82, and in Tajawal 1.84. Of 20,000 Arabic words with vowel marks, all need less than 2.4 in the first four fonts, and less than 2.6 in Amiri. These numbers are calculated from the shapes. On the screen a word can take up to 1.5 pixels more, such as التَرَأُّس at 2.4 in bold Noto Sans Arabic. ٱللَّٰهِ is not on that list. It needs up to 2.5 in Noto Sans Arabic, Noto Naskh Arabic and Cairo, and 2.6 in Amiri. In Noto Nastaliq Urdu, 99% of 11,885 words need less than 2.6 in regular and 3 in bold. All of them need about 4.5 and 5.2, so our numbers are a compromise. At eleven sizes from 11 to 48px, 5 words were cut off at 3.5 in regular, 4 at 4 in semi-bold and 7 at 4 in bold, such as ایکسچینج ("exchange"). In Noto Sans Thai Looped, ฎู, which is in none of the Thai words, was cut off at 1.69, and whole at 2. Our words in Vietnamese were whole at 1.69 in Noto Sans and Inter, in regular and bold, and some were cut off at 1.5. Chinese, Japanese and Korean characters in Noto Sans SC, JP and KR fitted at 1.25 and at 1.2858. The letters gjp in the same fonts were cut off at 1.25 in most sizes, and fitted at 1.5. Words in Korean, Chinese and Japanese were whole at 1.5 in bold too. In full lines of text at 16px, the empty space between two lines, compared with the height of the lines, was smaller in Arabic with vowel marks at 2.4 than in Thai at 2. In Poppins at 14, 16 and 20px, in regular and bold, गुड्डू was cut off at 1.69 and at 2, and whole at 2.3. In Hind it was cut off at 1.69 in bold only, and in Noto Sans Devanagari and Noto Serif Devanagari it was whole. Capitals with marks, such as É, Å, Ç, Ё and Ά, in seven fonts at eight sizes from 12 to 40px, lost up to 1.5 pixels at 1.25 and at 1.2858, mostly Å in Inter, and so did some English letters, such as g. At 1.5 all were whole
21. "줄 간격(line-height)은 가독성과 접근성을 위해 최소 150% 이상으로 설정하여" (set the line height to at least 150%, for readability and accessibility). Its tables give 150% for headings too - 타이포그래피, KRDS, the design system of the South Korean government, read 1 January 2027 [https://www.krds.go.kr/html/site/style/style_03.html](https://www.krds.go.kr/html/site/style/style_03.html)
22. "The line gap for the type area is commonly set to a value between 50% and 100% of the height of the character frame used for the type area". With the size of the character added, that is a line height between 1.5 and 2 - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
23. "It is common that the line gap for the kihon-hanmen is set to a value between half-em spacing and the one em spacing of the character frame used for the kihon-hanmen". On longer lines: "one em spacing or close to it is more appropriate when the line length is longer than 35 characters". The kihon-hanmen is the basic layout of a page. With the size of the character added, that is a line height between 1.5 and 2 - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
24. "Longer lines usually require more line height. Distinguishing between lines of text can be difficult when the eye has to travel from the end of one long line to the beginning of the next". The same paragraph adds: "long lines of text can benefit from slightly less line height than usual, as too much line height can make each individual line appear too prominent" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
25. "A typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
26. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
27. Our own test, January 2027: the code of this bookmarklet on text of 16px in Thai, Vietnamese and Arabic, in Noto fonts, in Chrome 159 and Firefox 162 on a Mac. Line heights of 1.69 and 2 became 1.5, and the marks of an Arabic word were cut off. In the copy, the code set 1.5 only where the line height was lower than 1.5 times the font size. Then no mark was cut off, and a box with a fixed height still lost its last lines. A copy that did nothing where the line height was `normal` left English text at 1.2 to 1.3, so it missed text that a card of 40 pixels cut off. A copy that set 1.5 on all text with `normal` lowered Urdu in Noto Nastaliq Urdu from about 2.5 to 1.5. So our last copy measured one line of such text first, and then gave each element its own line height
28. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
29. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Exception [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
30. "some types of failures when authors do not take into consideration that users may override spacing to the metrics specified in this success criterion" and "Vertical text cut off is a failure" - Understanding Success Criterion 1.4.12: Text Spacing, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
31. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with the code of this bookmarklet. A menu that was hidden on the page got the new spacing, and a menu that the page made only when it opened did not. It did after the code ran again
32. Our own test, January 2027: the same label, "Change your booking", in two buttons, before and after the script of this bookmarklet ran, in Chrome 159 and Firefox 162 on a Mac. The button with a fixed width of 170 pixels cut off the end of the label. The button with a minimum height and no fixed width got wider
33. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
34. Our own test, January 2027: 29 paragraphs of this glossary in English, in Inter at 16px, in Chrome 159 and Firefox 162 on a Mac. With a maximum of `39rem`, a line held 79 characters on average. The test sentence was 603 pixels wide in regular, 611 in regular italic and 614 in semi-bold. Another text gives different numbers
