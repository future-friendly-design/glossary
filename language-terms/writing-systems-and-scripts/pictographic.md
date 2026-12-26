---
term: Pictographic
slug: pictographic
aliases:
  - pictogram
  - pictograph
keywords:
  - pictogram
  - pictograph
level: foundational
depth: deep
summary: >-
  A pictographic symbol conveys meaning through a stylized picture of the thing
  it represents, rather than by spelling out sounds.
related:
  - ideographic
  - logographic
  - script
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Pictogram (Wikipedia)
    url: https://en.wikipedia.org/wiki/Pictogram
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Pictographic

## Definition

A pictographic symbol conveys meaning through a stylized picture of the thing it represents, rather than by spelling out sounds. [Unicode](../../programming-terms/text-in-software/unicode.md)'s example is `✈`, which denotes an airplane by a conventional visual likeness.<sup>1</sup> As a [script](script.md) category it is the historical precursor to writing, and it is distinct from an [ideographic](ideographic.md) [symbol](symbol.md) (an idea, shown more abstractly) and a [logographic](logographic.md) character (a specific word or morpheme of a [language](../linguistics/language.md)).

### Why it matters in design systems

In the usual account of how writing developed, a picture of an ox meaning "ox" comes before any system that records the sounds of a word. As full [writing systems](writing-system.md) pictographs are limited, because not everything has a picture, which is why scripts moved toward representing sound. For design work, though, the idea is alive and well: icons, wayfinding symbols, and signage are modern pictograms. Keeping the vocabulary straight, a pictogram resembles its meaning, an ideographic symbol represents an idea more abstractly, and a logographic character stands for a specific word, is what stops the common "icons are a universal language" overclaim.

### Common mistake

Assuming a picture is universally understood. Pictographic legibility is cultural, not automatic: a symbol obvious to one audience can be opaque or misleading to another. That is why mature wayfinding systems test their icons with the people who will use them rather than trusting that the picture speaks for itself.

### In practice

* **Treat an icon as a pictogram, not a caption:** lead with widely recognized conventions, and pair an icon with a text label wherever comprehension matters, because a picture carries meaning reliably only when the audience already shares it.
* **Test unfamiliar symbols before you ship them:** run new UI or wayfinding icons past real users from the audience you are serving, the way signage systems do, instead of assuming the drawing is self-evident.
* **Do not overclaim universality:** a pictogram is not automatically language-independent, so avoid dropping the last text label on the strength of "everyone will get the picture" without evidence that they do.

***

## References

**Parent:** [Script](script.md)

**Also called:**

* Pictogram: the word for one pictographic symbol. The [Unicode glossary](https://www.unicode.org/glossary/#pictograph) gives it as another word for "pictograph"
* Pictograph: the main word in the [Unicode glossary](https://www.unicode.org/glossary/#pictograph) for a symbol that looks like the thing it stands for

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (5)</summary>

* [Ideographic](ideographic.md): describes a symbol that stands for an idea in a more abstract way, such as `♻` for recycling. A pictographic symbol looks like the thing it stands for
* [Logographic](logographic.md): the type of script whose symbols stand for words of a language. Do not call Chinese characters pictograms, because each one stands for a word or a part of one
* [Script](script.md): a set of symbols, marks and rules for writing. "Pictographic" is listed among the types, but pictures came before full writing
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. Its example of a pictographic symbol is `✈`, for an airplane
* [Writing system](writing-system.md): the symbols and rules for writing one language. Not everything has a picture, so icons alone cannot replace text

</details>

<details>

<summary>To make text readable for everyone: what do readers need? (2)</summary>

* [Language](../linguistics/language.md): a system of words and grammar. An icon is not automatically understood in every language, so keep a text label beside it
* [Symbol](symbol.md): icons and the symbols that help people find their way are modern pictograms. Test a new one with the people who will use it, because its meaning can depend on their culture

</details>

<details>

<summary>Backlinks: 4 pages that link to Pictographic</summary>

**Writing systems & script terms (3):** [Han characters script](han-characters.md) · [Ideographic](ideographic.md) · [Script](script.md)

**Text encoding & character terms (1):** [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Foundations: [Pictogram (Wikipedia)](https://en.wikipedia.org/wiki/Pictogram)

## Cited sources

1. "Any symbol that denotes an object by means of a more or less conventional visual likeness" (the entry's example is ✈, an airplane) - Unicode Glossary: Pictograph [https://www.unicode.org/glossary/#pictograph](https://www.unicode.org/glossary/#pictograph)
