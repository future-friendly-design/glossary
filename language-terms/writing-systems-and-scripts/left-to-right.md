---
term: Left-to-right
slug: left-to-right
aliases:
  - ltr
keywords:
  - ltr
level: foundational
depth: core
summary: >-
  Left-to-right (LTR) is a text direction where a script is written and read
  from the left edge of the line to the right.
related:
  - text-direction
  - right-to-left
  - bidirectional-text
child_of: text-direction
status: voice-passed
updated: 2026-06-26T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: dir (MDN HTML global attribute)
    url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir
    type: code
  - title: Structural markup and right-to-left text in HTML (W3C)
    url: https://www.w3.org/International/questions/qa-html-dir
    type: authority
  - title: Bidirectionality and RTL (Material Design 3)
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Left-to-right

## Definition

Left-to-right (LTR) refers to the text direction script rule that defines reading and writing the script in horizontal lines running from left to right.

For example, the [Latin](latin-script.md) script used for English runs left to right.

### Why it matters in design systems

Most of the world's [scripts](script.md) run left to right,<sup>1</sup> and on the web left to right is the default [base direction](text-direction.md) when none is set.<sup>2</sup> Because it is the default, LTR rarely asks you to make a decision, which is exactly why it is easy to bake in by accident.

So for a [design system](../../design-terms/design-system.md), the risk is building as if LTR is the only direction. A layout pinned to the left edge breaks the moment it meets a [right-to-left](right-to-left.md) script. Building the layout with logical CSS properties (such as `text-align: start` and `margin-inline`) lets the same layout serve both directions, so supporting LTR is necessary but not sufficient on its own.

When you add a right-to-left script later and a developer sets the direction, the browser mirrors a layout built this way.<sup>3</sup> Your team still has to flip the icons that follow the reading direction, such as a "next" arrow,<sup>4</sup> so write down now which ones those are. [Text direction](text-direction.md) shows what is not flipped.

***

## References

**Parent:** [Text direction](text-direction.md)

**Also called:**

* LTR: the short form, used in code as the value `ltr`. [W3C](https://www.w3.org/International/questions/qa-html-dir) gives both the short form and the full name

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (2)</summary>

* [Script](script.md): most of the world's scripts run left to right, but their other rules can differ. Devanagari has this direction, and its text still needs more shaping work than Latin
* [Text direction](text-direction.md): the script rule that says which way text runs. The web uses left to right when no direction is set, so a missing setting is easy to overlook

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (4)</summary>

* [Bidirectional text](bidirectional-text.md): text with both directions in one line. A left-to-right page gets it as soon as someone types an Arabic or Hebrew name
* [Design system](../../design-terms/design-system.md): left to right is the default, so nobody has to decide on it. That is how layouts fixed to the left edge get built in by accident
* [Latin script](latin-script.md): runs left to right, as in English. A design tested with Latin text alone will not show which parts depend on that direction
* [Right-to-left](right-to-left.md): breaks a layout that is fixed to the left edge. Use start and end in place of left and right, and the same layout can serve both directions

</details>

<details>

<summary>Backlinks: 33 pages that link to Left-to-right</summary>

**Writing systems & script terms (28):** [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Digit](digit.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Ol Chiki script](ol-chiki.md) · [Right-to-left](right-to-left.md) · [Script rules](script-rules.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Typography (1):** [Baseline](../../design-terms/typography/baseline.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [dir (MDN HTML global attribute)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)
* Foundations: [Structural markup and right-to-left text in HTML (W3C)](https://www.w3.org/International/questions/qa-html-dir)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. "When text is presented in horizontal lines, most scripts display characters from left to right." - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
2. "In HTML the base direction is either (a) set explicitly by the nearest parent element that uses the dir attribute (which could be the html element), or, (b) in the absence of such an attribute, left-to-right (LTR)." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
3. "If you write the style sheet correctly, CSS will automatically mirror the layout." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
4. Under "What to mirror": "Icons or animations that imply directionality or motion like back/forward buttons or progress bars" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
