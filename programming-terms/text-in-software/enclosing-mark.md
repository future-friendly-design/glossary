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
updated: 2026-12-27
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

For example, the keycap `1️⃣` is three characters: the digit `1`, an invisible character that asks for the emoji style (U+FE0F), and an enclosing mark (U+20E3) that adds the box around it.<sup>1</sup>

### Why it matters in design systems

Sometimes a ring or a box belongs to the character inside it: a digit inside a circle, a key on a keyboard drawn as a labelled square. One way the computer can store that is as separate characters: the thing being enclosed, and a second character whose only job is to wrap around the character it is attached to. The enclosing mark is that second character, and like any [combining mark](combining-mark.md) it is not meant to stand on its own. The other way is one ready-made character, such as `①`. Software sees `①` and a `1` with an enclosing circle as different text.

The enclosing mark is the third and last member of [Unicode](unicode.md)'s [Mark](../../language-terms/writing-systems-and-scripts/mark.md) category, alongside the nonspacing combining mark, which adds no width, and the [spacing combining mark](spacing-combining-mark.md), which does.<sup>2</sup> Its short name in Unicode is `Me`. Unicode also counts it as a kind of nonspacing mark, one that goes around its base rather than over, under, or through it.<sup>3</sup> It has no width of its own, and it can still make the text wider, because the shape has to fit around the base.<sup>4</sup> For software the same rule applies as for other combining marks: the base and the enclosing mark together are a single [grapheme cluster](grapheme-cluster.md), one unit as far as a reader is concerned, so cursor movement, selection, and counting should treat them as one.<sup>5</sup>

Suppose a writer starts a label with the keycap `1️⃣`. In our test in Chrome 159 on a Mac (December 2026), the digit and its box both came from Apple's emoji [font](../fonts/font.md), and neither turned red in a label that we made red. So when a team changes the font of its labels, or the [design token](../../design-terms/design-token.md) for their colour, the number may not change with them. A team that wants it to match has the [component](../../design-terms/component.md) draw the circle or the box, so the writer types an ordinary `1` and leaves the enclosing mark out.

***

## References

**Parent:** [Combining mark](combining-mark.md)

### Related terms and mentions

<details>

<summary>To count, cut or select it: what belongs together? (2)</summary>

* [Character](character.md): the basic unit of text that software stores. The keycap 1️⃣ is three of them, so a cut after the first leaves a plain `1`
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. It holds the mark and what is inside it, so cut and count by clusters, and the keycap stays whole

</details>

<details>

<summary>To number the steps in a design: will the number match the label? (3)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. If it draws the circle around a step number, the number stays ordinary text in the label's own font and colour
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. A new colour for the label may not reach a keycap such as 1️⃣, because an emoji can bring its own colours
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The keycap can come from the emoji font of the device, so it can look different on another one

</details>

<details>

<summary>To tell it from other marks: where does it go? (3)</summary>

* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. Most sit above, below or beside a symbol, and this one goes around it, so check that the line height does not cut the shape off
* [Spacing combining mark](spacing-combining-mark.md): sits beside its consonant and makes the text wider. An enclosing mark goes around, and its shape can be wider than the character inside it, so leave room for both kinds
* [Unicode](unicode.md): the standard that gives every character a number. It puts enclosing marks in a class of their own, `Me`, which a developer can use to find them in text

</details>

<details>

<summary>Backlinks: 2 pages that link to Enclosing mark</summary>

**Text encoding & character terms (1):** [Combining mark](combining-mark.md)

**Writing systems & script terms (1):** [Mark](../../language-terms/writing-systems-and-scripts/mark.md)

</details>

### Further learning

* Foundations: [Enclosing Mark (Unicode Glossary)](https://www.unicode.org/glossary/#enclosing_mark)

## Cited sources

1. An emoji keycap sequence is a digit (or `#` or `*`) followed by U+FE0F and U+20E3; U+FE0F is the emoji presentation selector, "used to request an emoji presentation for an emoji character" - Unicode Technical Standard #51: Unicode Emoji, definitions ED-9 and ED-14c [https://www.unicode.org/reports/tr51/#def\_emoji\_keycap\_sequence](https://www.unicode.org/reports/tr51/#def_emoji_keycap_sequence)
2. Unicode's Mark category (M) is "Mn | Mc | Me": Mn is "a nonspacing combining mark (zero advance width)", Mc "a spacing combining mark (positive advance width)" and Me "an enclosing combining mark" - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
3. "Enclosing marks are a subclass of nonspacing marks that surround a base character, rather than merely being placed over, under, or through it" - Unicode Glossary: Enclosing Mark [https://www.unicode.org/glossary/#enclosing\_mark](https://www.unicode.org/glossary/#enclosing_mark)
4. "Such characters may be large enough to affect the placement of their base character relative to preceding and succeeding base characters" - The Unicode Standard, Version 18.0, Core Specification, Chapter 3, definition D53, which names the enclosing circle as an example [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
5. Enclosing marks have the Grapheme\_Cluster\_Break value Extend, and the rule for that value begins "Do not break before extending characters", so an enclosing mark stays in the same grapheme cluster as its base - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
