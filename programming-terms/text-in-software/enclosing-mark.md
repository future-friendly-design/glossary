---
term: Enclosing mark
slug: enclosing-mark
aliases: []
level: advanced
depth: core
summary: An enclosing mark is a character that is shown as a shape around the character it is attached to, such as a circle or a box.
related:
  - combining-mark
  - mark
  - character
  - spacing-combining-mark
  - grapheme-cluster
  - unicode
child_of: combining-mark
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Enclosing Mark (Unicode Glossary)
    url: https://www.unicode.org/glossary/#enclosing_mark
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Enclosing mark

## Definition

An enclosing mark is a [character](character.md) that is shown as a shape around the character it is attached to, such as a circle or a box.

For example, the box of the keycap 1️⃣, an emoji that looks like a key, is an enclosing mark. The keycap looks like one thing, and it is stored as three characters: the digit 1, an invisible character that asks for the colourful emoji style, and the enclosing mark (`U+20E3`).<sup>1</sup>

An enclosing mark is one of the three kinds of [combining mark](combining-mark.md), a character that attaches to one before it. The difference is where each kind goes. A nonspacing [mark](../../language-terms/writing-systems-and-scripts/mark.md), such as most [accents](../../language-terms/writing-systems-and-scripts/diacritic.md), usually sits above, below or through the character. A [spacing combining mark](spacing-combining-mark.md) often stands beside it in the line. An enclosing mark goes around it. [Unicode](unicode.md), the standard that aims to give every character a number, gives this kind the short name `Me`.<sup>2</sup>

Many [fonts](../fonts/font.md) cannot draw an enclosing mark around another character.<sup>3</sup> When a font can, the shape may be bigger than the character inside it,<sup>4</sup> so leave room for it. There are also ready-made characters, such as ①, which is one character with the circle already in it. For software, ① and a 1 with an enclosing circle are different text.

The character and its enclosing mark count as one [grapheme cluster](grapheme-cluster.md), roughly what a reader counts as one character.<sup>5</sup> So the cursor should pass both in one step, and code that cuts a text should keep them together.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), an enclosing mark is part of content, the words and numbers that your team writes, and is related to the [components](../../design-terms/component.md) that show numbers, such as a list of steps, and to fonts. It matters because a circle that a writer types may not appear around the number, or may not take your colours. So your team has to decide who draws the circle or the box around a number: the writer, with a character, or the component. When the component draws it, people see the number in its circle, in your own font and colour.

Say a writer numbers the steps in a help page, and types a 1 with an enclosing circle. In our test with ten fonts on a Mac (December 2026), Chrome 159 drew the circle around the 1 in only one of them, Inter. In eight fonts it showed an empty box, called [tofu](../fonts/tofu.md), or a gap beside the 1, and in the last one the circle stood beside the 1. Firefox 162 drew the circle around the 1 in nine of the ten.<sup>6</sup> So the writer can see a circle in one browser, and a reader an empty box in another.

Then the writer tries the keycap 1️⃣. It appears in both browsers. But in our test, the digit and the box came from Apple's emoji font, and neither turned red in a label that we made red.<sup>7</sup> So when a designer changes the [design token](../../design-terms/design-token.md) for the colour of the label, the number may not change with it.

The ready-made ① does better, and it is still not a good choice for steps. In our test it appeared with all ten fonts, and it turned red in a red label. But with eight of them, Chrome took it from another font. And when our code searched the page for 1, Chrome found the ① and Firefox did not.<sup>8</sup>

So the team gives this job to the component. The writer types an ordinary 1. The designer decides the size and the colour of the circle, and a developer builds the component so that it draws the circle around the number, with the colours of both from your design tokens. Then a new colour in those tokens reaches them too. To check it, put the steps 1 and 10 in the list, and change both colours in the tokens: 10 has to fit inside its circle, and the number and the circle have to take the new colours.

This rule is for the steps that your team writes. When a customer types 1️⃣ in a message, keep it as they typed it.

***

## References

**Parent:** [Combining mark](combining-mark.md)

### Related terms and mentions

<details>

<summary>To count, cut or select it: what belongs together? (2)</summary>

* [Character](character.md): the basic unit of text that software stores. The keycap 1️⃣ is three of them, so a cut after the first leaves a plain 1
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. It holds the mark and what is inside it, so cut and count by clusters, and the keycap stays whole

</details>

<details>

<summary>To number the steps in a design: will the number match the label? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. If it draws the circle around a step number, the number stays ordinary text in the label's own font and colour
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there who draws the circle around a number, so that every list of steps looks the same
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. A new colour for the label may not reach a keycap such as 1️⃣, because an emoji can bring its own colours
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The keycap can come from the emoji font of the device, so it can look different on another one
* [Tofu](../fonts/tofu.md): the empty box that a browser can show in place of a character. It can appear beside a number when the font you chose has no enclosing circle, even if another font on the device has one, so test the finished page in more than one browser

</details>

<details>

<summary>To tell it from other marks: where does it go? (4)</summary>

* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. It sits above, below or through the symbol. A font that places accents well may have no circle to put around a symbol, so test both
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. Most sit above, below or beside a symbol, and this one goes around it, so check that the line height does not cut the shape off
* [Spacing combining mark](spacing-combining-mark.md): sits beside its consonant and makes the text wider. An enclosing mark goes around, and its shape can be wider than the character inside it, so leave room for both kinds
* [Unicode](unicode.md): the standard that gives every character a number. It puts enclosing marks in a class of their own, `Me`, so a developer can find the labels that have one

</details>

<details>

<summary>Backlinks: 3 pages that link to Enclosing mark</summary>

**Text encoding & character terms (2):** [Combining mark](combining-mark.md) · [Spacing combining mark](spacing-combining-mark.md)

**Writing systems & script terms (1):** [Mark](../../language-terms/writing-systems-and-scripts/mark.md)

</details>

### Further learning

* Foundations: [Enclosing Mark (Unicode Glossary)](https://www.unicode.org/glossary/#enclosing_mark)

## Cited sources

1. An emoji keycap sequence is a digit (or # or \*) followed by U+FE0F and U+20E3; U+FE0F is the emoji presentation selector, "used to request an emoji presentation for an emoji character" - Unicode Technical Standard #51: Unicode Emoji, definitions ED-9 and ED-14c [https://www.unicode.org/reports/tr51/#def\_emoji\_keycap\_sequence](https://www.unicode.org/reports/tr51/#def_emoji_keycap_sequence)
2. Unicode's Mark category (M) is "Mn | Mc | Me": Mn is "a nonspacing combining mark (zero advance width)", Mc "a spacing combining mark (positive advance width)" and Me "an enclosing combining mark" - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
3. "is beyond the capability of most fonts and simple rendering processes", about drawing enclosing marks around other characters - The Unicode Standard, Version 18.0, Core Specification, Chapter 3, section 3.6 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
4. "Such characters may be large enough to affect the placement of their base character relative to preceding and succeeding base characters" - The Unicode Standard, Version 18.0, Core Specification, Chapter 3, definition D53, which names the enclosing circle as an example [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
5. Enclosing marks have the Grapheme\_Cluster\_Break value Extend, and the rule for that value begins "Do not break before extending characters", so an enclosing mark stays in the same grapheme cluster as its base - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
6. Our own test, December 2026, with a 1 followed by U+20DD in the fonts Arial, Open Sans, Noto Sans, Times New Roman, Georgia, Inter, Helvetica Neue, Menlo, Arial Unicode MS and Apple Symbols. In Arial Unicode MS, both browsers drew the circle beside the 1
7. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: 1️⃣ in red text had no red in it in either browser. Chrome's developer tools name its font as Apple Color Emoji
8. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with the same ten fonts. Inter and Arial Unicode MS have a ① of their own. The search was the function `window.find("1")`
