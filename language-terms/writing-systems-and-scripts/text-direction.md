---
term: Text direction
slug: text-direction
aliases:
  - writing direction
  - base direction
  - directionality
keywords:
  - writing direction
  - base direction
  - directionality
level: foundational
depth: deep
summary: >-
  Text direction is a script rule that defines the intended direction of reading
  and writing the symbols in the script, such as left to right, right to left,
  or top to bottom.
related:
  - bidirectional-text
  - complex-text-layout
  - left-to-right
  - right-to-left
  - tategaki
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: dir (MDN HTML global attribute)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir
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
  - shaping-layout
---

# Text direction

## Definition

Text direction is a script rule that defines the intended direction of reading and writing the symbols in the script, such as left to right, right to left, or top to bottom.

For example, the [Latin script](latin-script.md) runs [left to right](left-to-right.md), the [Arabic](arabic-script.md) and [Hebrew](hebrew-script.md) scripts run [right to left](right-to-left.md), and Japanese can be set top to bottom in vertical columns.

Like all script rules, text direction applies to any [language](../linguistics/language.md) using the [script](script.md) in its [writing system](writing-system.md).

While this glossary doesn't cover every script, here are some of the scripts to explore, organized by text direction. You can select a linked term to navigate to its glossary page.

| Direction                                                     | How it runs                                                                                                                                                                                                                            | Example scripts                                                                                                        |
| ------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| [Left to right](left-to-right.md) (LTR)                       | Horizontal, starting at the left edge; lines stack down the page.                                                                                                                                                                      | [Latin script](latin-script.md), [Greek script](greek-script.md), [Cyrillic](cyrillic.md), [Devanagari](devanagari.md) |
| [Right to left](right-to-left.md) (RTL)                       | Horizontal, starting at the right edge; lines stack down the page.                                                                                                                                                                     | [Arabic script](arabic-script.md), [Hebrew script](hebrew-script.md), Thaana, Syriac, N'Ko, Adlam                      |
| Top to bottom ([Vertical Text](../../terms/vertical-text.md)) | Stacked in vertical columns. CJK usually runs horizontally but can be set vertically, its columns advancing right to left ([tategaki](tategaki.md)); traditional Mongolian is written vertically, its columns advancing left to right. | [CJK](cjk.md), [Mongolian script (traditional)](mongolian-script.md)                                                   |

### Why it matters in design systems

A script's text direction reaches across the [design system](../../design-terms/design-system.md): [typography](../../terms/typography.md) and [font](../../programming-terms/fonts/font.md) styling, text and icon layers, [component](../../design-terms/component.md) and page layouts, and code and functional systems. For multi-language design systems, adding support for a new language with the same text direction is a much smaller scope of work than adding one with a different text direction.

If you suspect your design system will support languages with more than one text direction at any point in the future, there are a few things you can do now to prevent rework later.

#### Typography and font styling

For typography and font styling, it's generally a good idea to choose a [typeface](../../programming-terms/fonts/typeface.md) that explicitly supports the script you are working in, so the symbol shapes and shaping instructions its script rules call for are in the font. For example, a typeface built specifically for the Latin script won't have the [glyphs](../../programming-terms/fonts/glyph.md) required to support Arabic [symbols](symbol.md), and vice versa.

Once you have script-specific typefaces, font styling also has to account for how spacing changes with direction. In a horizontal script the space between lines runs vertically ([line height](../../design-terms/typography/line-height.md)); set the same text top to bottom and that [line spacing](../../design-terms/typography/leading.md) runs horizontally instead, as the gap between columns. So the axis your spacing applies to flips with the direction.

#### Text and icon layers

Looking at text layers, the [spacing](../../design-terms/design-tokens/spacing.md) around the bounding box holding the text changes with each text direction, as does the alignment of the text within it. By default, text in a left-to-right direction aligns left, and text in a right-to-left direction aligns right.

Icons that communicate direction, like arrows and chevrons, need to be considered alongside the text direction and re-oriented to match it: mirrored between left to right and right to left, or rotated for vertical text, so their meaning holds. The position of an icon next to its text label may also need to move.

For example, an arrow communicating the next step in a user onboarding flow appears to the right of the label in a left-to-right direction, pointing right: `Save and continue →`. Translate the label to a right-to-left language and the arrow has to flip to ← and move to the other side of the label; leave it as → and it now points backward, reading as "go back" instead of "continue."

So mirror icons whose direction tracks reading order,<sup>1</sup> but leave icons whose direction is a fixed convention, like a media player's fast-forward and rewind buttons ⏩ ⏪, which keep the same orientation in both left-to-right and right-to-left layouts.<sup>2</sup>

#### Components, patterns, and page layouts

Zooming out from individual elements to components, patterns, and whole pages, text direction sets the reading flow, which in turn influences where key interface elements sit across a layout: navigation, forms, buttons, and icons.

When naming design system components, patterns, and [design elements](../../design-terms/design-systems/design-element.md), prefer logical names like `icon-start` or `padding-end` over physical names like `icon-left` and `padding-right`, and build them on logical CSS properties, so a component follows the reading direction instead of being pinned to one side.

Zoom out further to the content itself, and a single line can hold more than one direction at once, known as [bidirectional text](bidirectional-text.md). For example, an Arabic sentence (RTL) that mentions an English brand name or a number (LTR).

Separately, one language may use more than one writing system, or a single script that can be written in more than one direction. For example, traditional Mongolian is written vertically (top to bottom), but can also be set left to right.

Be sure to consider the language-specific requirements, known as the [orthography](orthography.md), on top of script rules like text direction. You may discover that a language has more than one writing system, so rather than assuming the script by location, your site may need to offer a setting that lets a user choose between them. This is where the functional side of the system takes on [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) requirements.

#### Code and functional systems

In code, declaring the language or script does not set the text direction. A `lang="ar"` attribute, even one carrying a script subtag such as `-Arab`, has no effect on how the text is ordered, and the browser will not infer direction from the content. A script gives its [characters](../../programming-terms/text-in-software/character.md) an inherent direction, but the base direction of an element, the setting that makes bidirectional text resolve correctly, is something a developer declares on purpose. Leave it unset and right-to-left text can lay out left to right and align to the wrong edge.<sup>3</sup>

On the web you set base direction with the HTML `dir` attribute, not the CSS `direction` property.

Base direction is what makes mixed text (like an English brand name in an Arabic sentence) come out right. When one line holds both right-to-left and left-to-right text, the [Unicode](../../programming-terms/text-in-software/unicode.md) Bidirectional Algorithm uses the base direction to work out the visual order and to resolve neutral characters like spaces and punctuation that fall between the two directions.<sup>4</sup>

Direction is not only horizontal. Some scripts run top to bottom in vertical columns: Japanese, Chinese, and Korean can be set this way (the traditional Japanese mode is [tategaki](tategaki.md)), and traditional [Mongolian](mongolian-script.md) is written vertically. On the web this is the CSS `writing-mode` property, where `vertical-rl` sets the columns of [CJK](cjk.md) text to advance right to left and `vertical-lr` advances them left to right for Mongolian.<sup>5</sup>

Direction is just one of a script's [script rules](script-rules.md), and the same cross-level cascade applies to each of them, so check the others a script you support might have, such as [joining](joining.md) and [stacking](stacking-script.md). And on top of the script rules, each language that uses the script has its own orthography, the spelling and punctuation conventions that can add further requirements.

### In practice

* **Set base direction explicitly, do not rely on the language:** use the HTML `dir` attribute (or `dir="auto"` for content whose direction you do not know), not the CSS `direction` property. A `lang` attribute, even with a script subtag, does not set direction. The mixed-direction case is [bidirectional text](bidirectional-text.md).
* **Build layouts with logical CSS properties:** properties like `margin-inline` and `text-align: start` follow the text's direction instead of being pinned to the left or right edge, so one layout flips correctly between left to right and right to left.<sup>6</sup>
* **Test every direction you support with real content:** include a right-to-left paragraph with an embedded left-to-right run such as a brand name or a URL, and if you support vertical text, test the whole component in `writing-mode: vertical-rl`, not just the body copy. Confirm right-to-left and vertical behaviour with readers of those languages.

***

### Related terms and mentions

[Abjad](abjad.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Character](../../programming-terms/text-in-software/character.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](cjk.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](../../design-terms/component.md) · [Cyrillic script](cyrillic.md) · [Design element](../../design-terms/design-systems/design-element.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Font](../../programming-terms/fonts/font.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Latin script](latin-script.md) · [Leading](../../design-terms/typography/leading.md) · [Left-to-right](left-to-right.md) · [Line height](../../design-terms/typography/line-height.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Sign language](../linguistics/sign-language.md) · [Spacing](../../design-terms/design-tokens/spacing.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Tategaki](tategaki.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [dir (MDN HTML global attribute)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)
* Foundations: [Structural markup and right-to-left text in HTML (W3C)](https://www.w3.org/International/questions/qa-html-dir)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

### Sources

1. "Icons that communicate direction, like arrows, are mirrored" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
2. "Note that not all images and icons should be mirrored. For example, common icons such as the fast-forward and rewind icons in media players, use the same orientation in both LTR and RTL layouts" - Mirroring (Microsoft Learn, Globalization) [https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring](https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring)
3. "Even if the language declaration has a script subtag it won't affect the directionality of the text in the user agent. You must always declare the directionality using the dir attribute." ... "in the absence of such an attribute, left-to-right (LTR)" - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
4. "the order in which directional runs are displayed across the page depends on the prevailing base direction." ... "In such a case the neutral character (or characters) will be treated as if they have the same directionality as the prevailing base direction." - Unicode Bidirectional Algorithm basics (W3C) [https://www.w3.org/International/articles/inline-bidi-markup/uba-basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
5. "The primary mechanism for vertical layout is the CSS writing-mode property: use vertical-rl for Chinese/Japanese/Korean (lines top-to-bottom; columns progress right-to-left) and vertical-lr for Mongolian (columns progress left-to-right)." - Vertical text (W3C Internationalization) [https://www.w3.org/International/articles/vertical-text/](https://www.w3.org/International/articles/vertical-text/)
6. "The logical properties defined in this module enable defining properties relative to the content's writing direction, rather than a physical direction." - CSS logical properties and values (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical\_properties\_and\_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
