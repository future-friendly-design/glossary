---
term: Right-to-left
slug: right-to-left
aliases:
  - rtl
keywords:
  - rtl
level: foundational
depth: core
summary: >-
  Right-to-left (RTL) is a text direction where a script is written and read
  from the right edge of the line to the left.
related:
  - text-direction
  - left-to-right
  - bidirectional-text
  - arabic-script
  - hebrew-script
status: voice-passed
version_added: 0.1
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

# Right-to-left

## Definition

Right-to-left (RTL) refers to the text direction script rule that defines reading and writing the script in horizontal lines running from right to left.

For example, the [Arabic](arabic-script.md) and [Hebrew](hebrew-script.md) scripts run right to left.

### Why it matters in design systems

Several widely used [scripts](script.md) run right to left, including Arabic, Hebrew, Adlam, N'Ko, Syriac, and Thaana. On the web, right to left is never the default: you have to declare it with the `dir` attribute, because a [language](../linguistics/language.md) or script declaration alone does not set direction.<sup>1</sup>

So for a [design system](../../design-terms/design-system.md), supporting RTL is more than flipping the text. The whole layout mirrors, so [spacing](../../design-terms/design-tokens/spacing.md), alignment, and icons should be set with logical CSS properties rather than pinned to physical sides, and any [left-to-right](left-to-right.md) runs inside an RTL line, such as a brand name or a number, need the bidirectional algorithm to place them. That wider work is [bidirectional text](bidirectional-text.md), which is why declaring RTL is necessary but not sufficient on its own.

***

### Related terms and mentions

[Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component property](../../design-terms/design-systems/component-property.md) · [Cyrillic script](cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Katakana script](katakana.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Script](script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](script-rules.md) · [Spacing](../../design-terms/design-tokens/spacing.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [dir (MDN HTML global attribute)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)
* Foundations: [Structural markup and right-to-left text in HTML (W3C)](https://www.w3.org/International/questions/qa-html-dir)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

### Sources

1. "It is essential to support languages that use right-to-left scripts such as Adlam, Arabic, Hebrew, N'Ko, Syriac, and Thaana." ... "Even if the language declaration has a script subtag it won't affect the directionality of the text in the user agent. You must always declare the directionality using the dir attribute." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
