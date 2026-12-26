---
term: Vertical text
slug: vertical-text
aliases:
  - vertical writing
  - top to bottom
keywords:
  - vertical writing
  - top to bottom
level: foundational
depth: core
summary: >-
  Vertical text refers to the text direction script rule that defines reading
  and writing the script in columns running from top to bottom.
related:
  - text-direction
  - tategaki
  - left-to-right
  - right-to-left
status: voice-passed
version_added: 0.1
updated: 2026-06-29T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: writing-mode (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode
    type: code
  - title: Vertical text (W3C Internationalization)
    url: https://www.w3.org/International/articles/vertical-text/
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Vertical text

## Definition

Vertical text refers to the text direction script rule that defines reading and writing the script in columns running from top to bottom.

For example, Japanese can be set vertically (tategaki), and traditional Mongolian is written vertically.

### Why it matters in design systems

Several East Asian [scripts](../language-terms/writing-systems-and-scripts/script.md) can be set vertically, including Chinese, Japanese, and Korean, the traditional Japanese mode being [tategaki](../language-terms/writing-systems-and-scripts/tategaki.md), as well as traditional [Mongolian](../language-terms/writing-systems-and-scripts/mongolian-script.md). On the web you set vertical text with the CSS `writing-mode` property: `vertical-rl` stacks lines top to bottom with columns advancing right to left, as in [CJK](../language-terms/writing-systems-and-scripts/cjk.md), and `vertical-lr` advances them left to right, as in Mongolian.<sup>1</sup>

So for a [design system](../design-terms/design-system.md), vertical text is more than turning a horizontal block on its side. The [font](../programming-terms/fonts/font.md) has to provide vertical forms and spacing for its [symbols](../language-terms/writing-systems-and-scripts/symbol.md), not only the horizontal ones,<sup>2</sup> and the rest of the [component](../design-terms/component.md) shifts with the text: scroll direction, form controls, and line breaking. Like the other directions, setting it is necessary but not sufficient on its own. It is one way a script's [text direction](../language-terms/writing-systems-and-scripts/text-direction.md) can run, alongside [left to right](../language-terms/writing-systems-and-scripts/left-to-right.md) and [right to left](../language-terms/writing-systems-and-scripts/right-to-left.md).

***

### Related terms and mentions

[Baseline](../design-terms/typography/baseline.md) · [CJK](../language-terms/writing-systems-and-scripts/cjk.md) · [Component](../design-terms/component.md) · [Descender](../design-terms/typography/descender.md) · [Design system](../design-terms/design-system.md) · [Font](../programming-terms/fonts/font.md) · [Han characters script](../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../language-terms/writing-systems-and-scripts/hangul.md) · [Hiragana script](../language-terms/writing-systems-and-scripts/hiragana.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Joining](../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../language-terms/writing-systems-and-scripts/katakana.md) · [Kerning](../design-terms/typography/kerning.md) · [Leading](../design-terms/typography/leading.md) · [Left-to-right](../language-terms/writing-systems-and-scripts/left-to-right.md) · [Line height](../design-terms/typography/line-height.md) · [Measure](../design-terms/typography/measure.md) · [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Readability](../design-terms/typography/readability.md) · [Right-to-left](../language-terms/writing-systems-and-scripts/right-to-left.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Tategaki](../language-terms/writing-systems-and-scripts/tategaki.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Text shaping](../programming-terms/text-shaping-and-layout/text-shaping.md) · [Truncation](../programming-terms/internationalization-and-localization/truncation.md) · [x-height](../design-terms/typography/x-height.md) · [Writing systems & scripts](../language-terms/writing-systems-and-scripts/)

### Further reading

* Code & specs: [writing-mode (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode)
* Foundations: [Vertical text (W3C Internationalization)](https://www.w3.org/International/articles/vertical-text/)

### Sources

1. Vertical text is set with the CSS `writing-mode` property: `vertical-rl` lays out lines top to bottom with columns advancing right to left, and `vertical-lr` advances columns left to right; Chinese, Japanese, Korean, and Mongolian are written vertically - writing-mode (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode)
2. To be set vertically a font must supply vertical glyph forms (the `vert` and `vrt2` features transform or rotate default glyphs for upright vertical presentation) and vertical metrics, which a font built only for horizontal text does not include - OpenType feature registry (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
