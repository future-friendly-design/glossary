---
term: Text expansion
slug: text-expansion
aliases:
  - string expansion
keywords:
  - string expansion
level: foundational
depth: deep
summary: >-
  Text expansion is the growth in the space a piece of text needs when it is
  translated into another language.
related:
  - localization
  - internationalization
  - pseudolocalization
child_of: internationalization
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Text size in translation (W3C)
    url: https://www.w3.org/International/articles/article-text-size
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Text expansion

## Definition

Text expansion is the growth in the space a piece of text needs when it is translated into another language.<sup>1</sup>

For example, a link that says FAQ in English says "Häufig gestellte Fragen" ("frequently asked questions") in German, on the same website.<sup>2</sup> That is 23 [characters](../text-in-software/character.md) in place of 3. A button can cut such a label, grow with it, or let it wrap, which means that the text continues on the next line:

<figure><img src="../../.gitbook/assets/text-expansion-three-buttons.png" alt="Four blue buttons. In English, the button says FAQ. In German with the same fixed width, only the start of the label is visible, and it is cut in the middle of a letter. In the third, the button is wide enough for the whole German label. In the fourth, the German label is on two lines and the button is taller."><figcaption><p>One label in English and in German, in Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Short texts grow the most.<sup>3</sup> These are average lengths for text translated from English into European [languages](../../language-terms/linguistics/language.md). W3C, a group for web standards, quotes them from IBM:<sup>4</sup>

| Characters in the English text | Average length of the translation |
| --- | --- |
| Up to 10 | 2 to 3 times as long |
| 11 to 20 | 1.8 to 2 times |
| 21 to 30 | 1.6 to 1.8 times |
| 31 to 50 | 1.4 to 1.6 times |
| 51 to 70 | 1.3 to 1.4 times |
| Over 70 | 1.3 times |

When a label of 5 characters becomes 15, this page calls it 3 times as long. Other guides call the same thing 300%, or "200% longer".

Some labels grow much more: FAQ became more than 7 times as long. And longer is not the only change:

| What changes | An example | What can go wrong |
| --- | --- | --- |
| Several words become one long word | "Privacy Policy" is "Datenschutzerklärung" in German<sup>5</sup> | The long word may not wrap onto a second line<sup>6</sup> |
| The characters are wider | "desktop" is デスクトップ in Japanese: one character fewer, and wider<sup>7</sup> | A box sized by counting characters is too narrow |
| The text gets shorter | "Technologies" is 기술 in Korean<sup>8</sup> | Too much empty space<sup>9</sup> |
| The text gets taller | Arabic, Hindi, Japanese and [Tibetan](../../language-terms/writing-systems-and-scripts/tibetan-script.md) text needs more height than English<sup>10</sup> | A row with a fixed height cuts off [marks](../../language-terms/writing-systems-and-scripts/mark.md) above or below. [Line height](../../design-terms/typography/line-height.md) says what to change |
| The line starts on the other side | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) runs from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md) | Free room on the right of a label does not help, because it grows to the left |

Text expansion is one of the things [internationalization (i18n)](internationalization.md) has to plan for. That is the work that makes a product able to be adapted to other languages and places.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), text expansion is part of content, the words in your product, and is related to the [components](../../design-terms/component.md) that hold them and to the languages you support. It matters because a label that fits its button in English can stick out of the button, or lose its end, in German. So your team has to decide how long a label may get in each component, and what the component does then: wrap or grow. Then people can read the whole label in their own language.

Say your product has a button for FAQ, and it adds German. The button has a fixed width, so the German label is cut off. The team looks at the English screens, and does not notice. When the button can grow, people see the whole label, but there may be no room left for the button beside it. So the row of buttons needs a rule too.

Before there is a translation, the team takes these steps:

1. **Find a length to draw.** The designer takes the longest English label of each component, and counts its characters with the spaces. The first table says how much longer to draw it: take the higher number in its row. A label of 28 characters becomes about 50. Never draw less than 25 characters, because very short labels can grow far more: FAQ would get 9, and the German label has 23. At this length, the component has to look good. A longer label must still be readable.
2. **Choose what the component does, and write it in its specification,** the page that says how it looks and behaves. For example:
   * A button or a link grows. When it is as wide as the space around it, its text wraps.
   * A row of buttons continues on a second line.
   * A menu gets as wide as its longest item. When it reaches the edge of the screen, the item wraps.
   * The heading of a table column wraps, and the whole heading row gets taller.

   Cutting is the last choice. The page on [truncation](truncation.md) says which text may be cut.

3. **Draw both lengths.** The designer shows the component with the English label, and with a text of the length from step 1. The page on [pseudolocalization](pseudolocalization.md) has texts to copy.
4. **Build it.** The developer gives the button a minimum height, no fixed width or height, and lets it get as wide as the space around it. For long words, the developer adds the two settings under "[In practice](#in-practice)".
5. **Look at the finished screen,** at the width of a small phone (320 pixels). The designer first uses the fake text, and later the real translation, together with somebody who reads the language. The component passes when people can read every label to its end, unless your specification allows a cut there, and nothing covers its neighbour.

Room to grow also helps people who read your product in English. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires, at Level AA, that people can make text twice as large and lose nothing.<sup>11</sup>

### Common mistake

**Adding the same percentage to every label,** such as 40%. Microsoft suggests this number for making fake test text.<sup>12</sup> A short label gets far too little room, and a long paragraph more than it needs. Start as in step 1.

### In practice

* **Let long words break in the right place.** [CSS](../css.md), the code that styles web pages, has two settings for this, and the developer uses both:
  * `hyphens: auto` breaks a word by the rules of its language, and adds a hyphen. It needs the right [language tag](language-tag.md) on the text, and a browser that has the rules.<sup>13</sup> In our test, Chrome 159 and Firefox 162 did this for German and Finnish, and only Firefox for Hindi.<sup>14</sup>
  * `overflow-wrap: break-word` is for a word that still does not fit. It can break the word at any point, with no hyphen.<sup>15</sup> In a row made with flexbox, such as an icon and a label, the label needs `min-width: 0` too.<sup>16</sup>
* **Do not let `overflow-wrap` break words in the Arabic script.** Arabic text wraps between words,<sup>17</sup> and this setting can break a word in the middle.<sup>18</sup> So the developer switches it off for text that runs from right to left, also Urdu. For the class name `label`, this is `.label:dir(rtl) { overflow-wrap: normal; }`. To test it, the developer copies الاستخدامات ("the uses") into a much too narrow label. The word has to stay whole and stick out. If it breaks, often the direction is not set, or a stronger rule wins.<sup>19</sup> An English label on an Arabic page needs `dir="ltr"`, or its long words do not break either. The real box has to be as wide as its longest word. Names of people and files get another class name, and keep `break-word`, because a name that is cut off is worse than a broken one.
* **When a long word makes a table too wide,** the developer puts the table in a box of its own that scrolls sideways. A column is usually at least as wide as its longest word, also with `break-word`. WCAG 2.2 allows such scrolling for data tables.<sup>20</sup> In our test, all words then stayed whole.<sup>21</sup> Or the designer asks the translator for a shorter word.
* **Keep words out of pictures,** where a translation has no room.<sup>22</sup> And do not shorten English words to make them fit, because another language may have no short form.<sup>23</sup>

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To design a component: what happens when the text gets longer? (7)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. A button that grows for German also has room when somebody makes the text twice as large
* [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md): a language that builds words from many small parts, such as Turkish or Finnish. One long word may not wrap onto a second line, so extra lines do not always help
* [Component](../../design-terms/component.md): a reusable piece of an interface. Write down whether its text wraps or its box grows, and start with buttons and tabs, because the shortest labels tend to grow the most
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there how a component grows, so that each team does not have to do it again
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Do not plan one percentage for each, because the length of the original label changes the result a lot
* [Pseudolocalization](pseudolocalization.md): a test that swaps your text for a longer fake translation. It shows which components break before you have a real translation
* [Truncation](truncation.md): cutting text short to fit. It hides the end of a longer translation from the reader, so make it the last choice

</details>

<details>

<summary>To break a long word: where may the line end? (2)</summary>

* [CSS](../css.md): the code that styles web pages. `overflow-wrap` can break a word at any point, so switch it off for text from right to left, because a break in an Arabic word separates letters that connect
* [Language tag](language-tag.md): a short code that says which language a text is in. Without it, the browser does not know how to break a German word, and the word sticks out of its box

</details>

<details>

<summary>To plan for taller text: will the height still fit? (7)</summary>

* [Design token](../../design-terms/design-token.md): a design decision saved under a name. Save line height in one, so that a theme can give it another value for a language that needs more height
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. A translation in another script often needs another font, and that font can need more height at the same size
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A value chosen for Latin letters can be too tight for a translation
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. Marks can stand above or below, so a row with a fixed height cuts them off first
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Arabic, Chinese and Korean text needs more height than Latin text, even when the translation is not longer
* [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md): a type of script that puts consonants above and below each other. A row with a fixed height can cut off a word that is short but tall
* [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md): used to write Tibetan and Dzongkha. Its tallest stacks need the most room, so test a row with a real word such as རྒྱུད

</details>

<details>

<summary>To plan for other changes: what if the text is wider, shorter or runs the other way? (4)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages. A translation into Arabic changes height and direction at the same time, so test both together
* [Character](../text-in-software/character.md): the basic unit of text that software stores. デスクトップ has six, one fewer than "desktop", and is much wider, so do not size a box by counting them
* [Locale](locale.md): a code for a language, and often a place, such as `en-IN`. Software uses it to format dates, numbers and prices, so these can come out longer or shorter although nobody on your team translated a word. Test a table column or a price label with real values, formatted for each locale you support
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. Space that you left to the right of a label for a longer translation has to be on its left

</details>

<details>

<summary>Backlinks: 11 pages that link to Text expansion</summary>

**Internationalization & localization terms (6):** [Case mapping](case-mapping.md) · [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Localization (l10n)](localization.md) · [Pseudolocalization](pseudolocalization.md) · [Truncation](truncation.md)

**Language & linguistic terms (3):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Exonym](../../language-terms/linguistics/exonym.md) · [Language](../../language-terms/linguistics/language.md)

**Typography (1):** [Line height](../../design-terms/typography/line-height.md)

**Design systems (1):** [Component](../../design-terms/component.md)

</details>

### Further learning

* Foundations: [Text size in translation (W3C)](https://www.w3.org/International/articles/article-text-size)

## Cited sources

1. "The general message is that text will normally expand" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
2. The link "FAQ" in the menu of Google's Privacy & Terms pages in English [https://policies.google.com/privacy?hl=en](https://policies.google.com/privacy?hl=en) is "Häufig gestellte Fragen" in German [https://policies.google.com/privacy?hl=de](https://policies.google.com/privacy?hl=de), both read 30 December 2026
3. "note carefully how the smaller the source message, the higher the likely translation length" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
4. "The following are average expected expansion rates for text translated from English into European languages, as published by IBM" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size). The table there, read 30 December 2026, gives percentages: 200–300%, 180–200%, 160–180%, 140–160%, 131–140% and 130%. On the same page, "views" and "visualizzazioni", 5 and 15 characters, are "300%", so 300% means three times as long
5. "Privacy Policy" [https://policies.google.com/privacy?hl=en](https://policies.google.com/privacy?hl=en) and "Datenschutzerklärung" [https://policies.google.com/privacy?hl=de](https://policies.google.com/privacy?hl=de), read 30 December 2026
6. "the German may not wrap automatically, and may pose a challenge for your layout" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
7. "The Japanese has one less character, but will typically take up much more horizontal space" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
8. "Technologies" [https://policies.google.com/privacy?hl=en](https://policies.google.com/privacy?hl=en) and "기술" [https://policies.google.com/privacy?hl=ko](https://policies.google.com/privacy?hl=ko), read 30 December 2026
9. "smaller translations can be as problematic as bigger ones if they leave too much white space on the page" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
10. "There are numerous scripts which require much more height than Latin text, including Arabic (especially in Nastaliq fonts), Chinese, Devanagari (used for Hindi), Japanese, Korean, Tibetan, etc." - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
11. "text can be resized without assistive technology up to 200 percent without loss of content or functionality" - Success Criterion 1.4.4 Resize Text (Level AA), WCAG 2.2, W3C [https://www.w3.org/TR/WCAG22/#resize-text](https://www.w3.org/TR/WCAG22/#resize-text). Captions and images of text are excepted
12. "When the source language is English, a good heuristic is to lengthen the text by 40%" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
13. "Browsers will only hyphenate if this attribute is present and the appropriate hyphenation dictionary is available" - hyphens, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)
14. Our test, on a Mac, December 2026: narrow boxes with Eingabeverarbeitungsfunktionen and Datenschutzerklärung (German), tietosuojakäytäntö and käyttöoikeussopimus (Finnish), and अंतर्राष्ट्रीयकरण (Hindi). Without a language tag, no word was broken
15. "an otherwise unbreakable string of characters — like a long word or URL — may be broken at any point if there are no otherwise-acceptable break points in the line. No hyphenation character is inserted at the break point" - overflow-wrap, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-wrap)
16. Our test, December 2026, in Chrome 159 and Firefox 162: a long fake word and a long German word, beside an icon in a button of 200 pixels, stuck out with `break-word` alone, and fitted with `min-width: 0`. `overflow-wrap: anywhere` needs no `min-width`, but in a table it breaks words that have room
17. "When Arabic text doesn't fit within the available line width, the text is wrapped to the next line between words" - Arabic & Persian Layout Requirements, W3C [https://www.w3.org/TR/alreq/](https://www.w3.org/TR/alreq/). Some other languages in the Arabic script do hyphenate: "Arabic language content doesn't usually permit hyphenation, but Uighur does" - Approaches to line breaking, W3C Internationalization [https://www.w3.org/International/articles/typography/linebreak.en](https://www.w3.org/International/articles/typography/linebreak.en)
18. Our test, December 2026, with الاستخدامات in a box of 60 pixels. Chrome 159 put the last three characters on the second line, and Firefox 162 the last two
19. Our test, December 2026, in Chrome 159 and Firefox 162, with one word each in Arabic, Urdu, Persian, Uyghur, Central Kurdish, Pashto and Sindhi. All stayed in one piece. With `:lang(ar)` in place of `:dir(rtl)`, only the Arabic word did. A word broke when the text had no `dir`, and when a later rule with two classes set `break-word`. "The :dir() CSS pseudo-class matches elements based on the directionality of the text contained in them" - :dir(), MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir)
20. "Examples of content which requires two-dimensional layout are images required for understanding (such as maps and diagrams), video, games, presentations, data tables (not individual cells)" - Success Criterion 1.4.10 Reflow (Level AA), Note 2, WCAG 2.2, W3C [https://www.w3.org/TR/WCAG22/#reflow](https://www.w3.org/TR/WCAG22/#reflow)
21. Our test, December 2026, in Chrome 159 and Firefox 162: a table with four Arabic headings in a box of 288 pixels with `overflow-x: auto`. No word was broken or cut, and only the box scrolled
22. "Be especially careful about fitting text snugly into graphic designs" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
23. "Other languages may not be able to replicate such an abbreviation, and the text may need to be bigger in translation" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
