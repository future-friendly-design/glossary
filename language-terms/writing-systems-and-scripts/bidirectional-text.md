---
term: Bidirectional text
slug: bidirectional-text
aliases:
  - bidi
  - bidi text
keywords:
  - bidi
  - bidi text
level: advanced
depth: deep
summary: >-
  Bidirectional text refers to both left-to-right (LTR) and right-to-left (RTL)
  text appearing in the same line.
related:
  - text-direction
  - unicode
  - complex-text-layout
  - left-to-right
  - right-to-left
child_of: text-direction
status: voice-passed
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: unicode-bidi (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi
    type: code
  - title: Unicode Bidirectional Algorithm basics (W3C)
    url: https://www.w3.org/International/articles/inline-bidi-markup/uba-basics
    type: authority
  - title: Bidirectionality and RTL (Material Design 3)
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
  - i18n-engineering
---

# Bidirectional text

## Definition

Bidirectional text refers to both [left-to-right (LTR)](left-to-right.md) and [right-to-left (RTL)](right-to-left.md) text appearing in the same line. This happens when content following one [text direction](text-direction.md) [script rule](script-rules.md), such as right-to-left Arabic, shares a line with content running the opposite direction, such as a Latin-script brand name or a number.

For example, a line like "مرحبا iPhone 2026" mixes an Arabic greeting (right to left) with a Latin-script brand name and [digits](digit.md) (left to right).

### Why it matters in design systems

[Scripts](script.md) like [Arabic](arabic-script.md) and [Hebrew](hebrew-script.md) run right to left, but numbers and embedded [Latin-script](latin-script.md) text run left to right. So the order the [characters](../../programming-terms/text-in-software/character.md) are stored in, called the logical order, is not the order they are displayed in, called the visual order.

A computer cannot guess that order. [Unicode](../../programming-terms/text-in-software/unicode.md), the standard that gives every character a unique number, has a Bidirectional Algorithm that considers each character's direction property and the base direction of the line to resolve neutral characters like spaces and punctuation that sit between text of opposite directions.<sup>1</sup> Setting that base direction correctly is what keeps mixed text from coming out scrambled.

Bidirectional text is a property of your content, not a mode you switch on. The moment a right-to-left interface shows a Latin-script brand name, a username, a URL, or a price, a single line of text carries both directions, and that turns up in real data whether or not anyone planned for it.

So in a [design system](../../design-terms/design-system.md), [components](../../design-terms/component.md) and content [slots](../../design-terms/design-systems/slot.md) have to hold mixed, and often unknown, text direction: text inputs, list rows, tables, breadcrumbs, tags, anything that displays user data or identifiers. Ideally these components get designed and reviewed with the bidirectional text content, and their [spacing](../../design-terms/design-tokens/spacing.md) and alignment design decisions are given names that refer to a logical position (for example, start and end) rather than left and right, and are built on logical CSS properties, so one layout serves both directions.

Bidirectional text is only the content-level reality here; mirroring the wider layout and flipping directional icons is the system-level response, which makes bidirectional text part of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md).

### Example

Take an English sentence with an Arabic phrase dropped into it, such as "The title is مفتاح معايير الويب in Arabic". Its base direction is left to right, so the line reads left to right overall, but the embedded Arabic phrase مفتاح معايير الويب runs right to left inside it.<sup>2</sup>

That reordering is also why punctuation can land in the wrong spot. A comma that belongs to the English sentence correctly sits to the right of the Arabic, because as a neutral character between opposite-direction runs it takes on the left-to-right base direction.<sup>3</sup> The trap is punctuation that belongs to the embedded run itself: if the Arabic phrase ended with an exclamation mark you would expect it at the left edge of the Arabic, but by default it is treated the same way and lands on the right instead.<sup>4</sup> Setting the base direction correctly, and isolating each embedded run, is what keeps the brand name, the digits, and the punctuation in the right place.

### Common mistake

Assuming that marking the block right to left is enough, and the algorithm will handle whatever goes inside it. The real trap is concatenation: building a string from data whose direction you do not control, a user name, a file path, a URL, or a translated label, and inserting it without isolating it. A run whose direction disagrees with the surrounding line reorders against its neighbours, and the block direction you set does nothing to contain it; each inserted run of unknown direction has to be isolated on its own.

### In practice

* **Set base direction; do not fight the algorithm:** use the HTML `dir` attribute (or `dir="auto"` for data whose direction you do not know), not the CSS `direction` property, to set the text direction.<sup>5</sup> Avoid manually overriding `unicode-bidi`, which MDN flags as not intended for web authors.
* **Isolate embedded runs:** wrap inserted opposite- or unknown-direction content (user names, brands, paths) in a `<bdi>` element<sup>6</sup> or `unicode-bidi: isolate`<sup>7</sup> so it cannot disturb the surrounding text. A phone number in the digits ٠ to ٩ needs `<bdo dir="ltr">` instead. See [Digit](digit.md).
* **Use logical CSS properties:** `margin-inline`, `text-align: start`, and the like let a layout flip correctly between left-to-right and right-to-left instead of being pinned to physical sides. This is part of complex text layout. Confirm right-to-left behaviour with readers of those [languages](../linguistics/language.md).

***

## References

**Parent:** [Text direction](text-direction.md)

**Also called:**

* Bidi: the short form, used in "bidi text" and "bidi algorithm". The [Unicode glossary](https://www.unicode.org/glossary/#BIDI) gives it as an abbreviation of bidirectional

### Related terms and mentions

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (7)</summary>

* [Arabic script](arabic-script.md): Arabic digits run left to right inside right-to-left text, so an Arabic line with a price or a date in it is bidirectional even with no English
* [Digit](digit.md): a symbol for a whole number from zero to nine. Digits run left to right inside Arabic and Hebrew text, and the page shows how to keep the parts of an Arabic phone number in their places
* [Hebrew script](hebrew-script.md): a line of Hebrew often holds a web address or a brand name. Test with real ones, because Hebrew words alone will not show a problem with the order
* [Latin script](latin-script.md): an English product can have bidirectional text too. One Arabic or Hebrew name in a list is enough, so test for it before you add a new language
* [Left-to-right](left-to-right.md): what a web page uses when no direction is set. A right-to-left line with English in it can then come out in the wrong order
* [Right-to-left](right-to-left.md): setting this for a whole page is not enough. A name or a web address inside the line can still move the text around it, so isolate each of those in the code
* [Text direction](text-direction.md): the script rule that says which way text runs. In a mixed line, the main direction decides where spaces and punctuation go, so a wrong setting moves them

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The stored order and the order on screen are different here, so text that looks scrambled can still be saved correctly
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Putting two directions in order is a separate job, so test both
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. Its steps for ordering mixed text need to know the main direction of the line, which a developer has to set

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (3)</summary>

* [Language](../linguistics/language.md): naming the language in the code does not set the direction. Developers have to set both, and a reader of the language should check the result
* [Script](script.md): brings its own direction with it. Any place that shows names people type in can receive a script you did not plan for
* [Script rules](script-rules.md): say how the symbols of a script behave. Direction is just one of them, so Arabic in the right order can still have letters that do not join

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (4)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a table row or a tag. Review it with mixed text inside, because text in one direction hides the problem
* [Design system](../../design-terms/design-system.md): the place to write down which parts of the product show names, prices or web addresses, so that each team tests them with mixed text
* [Slot](../../design-terms/design-systems/slot.md): an open space inside a component. You may not know what text goes in it, so ask for its direction to be worked out from the content
* [Spacing](../../design-terms/design-tokens/spacing.md): the empty space between and around things. Name its sides start and end, not left and right, so that one layout works for both directions

</details>

<details>

<summary>Backlinks: 40 pages that link to Bidirectional text</summary>

**Writing systems & script terms (30):** [Abjad](abjad.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Digit](digit.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Punctuation mark](punctuation-mark.md) · [Right-to-left](right-to-left.md) · [Script rules](script-rules.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Font terms (1):** [OpenType](../../programming-terms/fonts/opentype.md)

**Internationalization & localization terms (3):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [unicode-bidi (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)
* Foundations: [Unicode Bidirectional Algorithm basics (W3C)](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. "the order of characters in memory (logical) is not the same as the order in which they are displayed (visual)." ... "each character in Unicode has an associated directional property." ... "When the bidi algorithm encounters characters with neutral directional properties (such as spaces and punctuation) it works out how to handle them by looking at the surrounding characters." ... "In such a case the neutral character (or characters) will be treated as if they have the same directionality as the prevailing base direction." - Unicode Bidirectional Algorithm basics (W3C) [https://www.w3.org/International/articles/inline-bidi-markup/uba-basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
2. "A sequence of strongly-typed RTL characters will be displayed from right to left. This is independent of the surrounding base direction." ... "the order in which directional runs are displayed across the page depends on the prevailing base direction." - Unicode Bidirectional Algorithm basics (W3C) [https://www.w3.org/International/articles/inline-bidi-markup/uba-basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
3. "if we add a comma after the last Arabic character in the example above it will be regarded as LTR (the direction of the base direction) and will therefore be displayed to the right of the Arabic text, ie. as part of the right-hand directional run." - Unicode Bidirectional Algorithm basics (W3C) [https://www.w3.org/International/articles/inline-bidi-markup/uba-basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
4. "Punctuation that trails embedded RTL text needs to appear on the left." ... "The exclamation mark will be treated just like the comma, and will end up in the same location, ie. to the right of the Arabic title." - Unicode Bidirectional Algorithm basics (W3C) [https://www.w3.org/International/articles/inline-bidi-markup/uba-basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
5. "Do not use CSS to apply base direction in HTML pages." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
6. "The \<bdi> element is used to wrap a span of text and instructs the bidirectional algorithm to treat this text in isolation from its surroundings." - bdi (MDN) [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)
7. "This keyword indicates that the element's container directionality should be calculated without considering the content of this element. The element is therefore isolated from its siblings." - unicode-bidi (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)
