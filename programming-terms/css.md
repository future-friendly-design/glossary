---
term: CSS
slug: css
aliases: [Cascading Style Sheets, style sheet, stylesheet, CSS3]
keywords:
  - Cascading Style Sheets
  - style sheet
  - stylesheet
  - CSS3
tags: [design-system]
level: foundational
depth: core
summary: CSS, short for Cascading Style Sheets, is the code that styles web pages, such as their colours, text, spacing and layout.
related: [design-token, style-dictionary, theme, handoff, platform, design-system]
status: voice-passed
updated: 2026-12-29
contributors: [sam-gordashko]
further_reading:
  - title: "What is CSS? (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS
    type: code
  - title: "Guide to inspecting (Figma Help)"
    url: https://help.figma.com/hc/en-us/articles/22012921621015-Guide-to-inspecting
    type: design-tool
  - title: "Cascading Style Sheets home page (W3C)"
    url: https://www.w3.org/Style/CSS/
    type: authority
license: CC-BY-4.0
---

# CSS

## Definition

CSS, short for Cascading Style Sheets, is the code that styles web pages, such as their colours, text, spacing and layout.<sup>1</sup>

It works together with HTML, the language web pages are written in. HTML holds the content of a page and its structure,<sup>2</sup> and CSS says how to show them.

For example, this piece of CSS gives the buttons on a page a blue background, and some space, called padding, around their labels:

```css
button {
  background-color: blue;
  padding: 8px;
}
```

This is called a rule. The first word says which part of the page the rule is for. Each line inside it has a property, such as `background-color`, and a value, such as `blue`.<sup>3</sup>

CSS belongs to the web. Other [platforms](../design-terms/design-systems/platform.md), such as iOS and Android, have their own ways to style the same button.

### Why it matters in design systems

A design file shows what a button should look like. On a website, it is the CSS that tells the browser how to draw that button. Pay attention to CSS when a design is [handed off](../design-terms/design-systems/handoff.md) to a developer, when a shared colour or size changes, and when a web page does not look like its design.

Follow one colour through a [design system](../design-terms/design-system.md). A [brand](../design-terms/design-tokens/brand.md) gets a new blue, and somebody changes the value of one [design token](../design-terms/design-token.md), a design decision saved under a name. A tool such as [Style Dictionary](../design-terms/design-tokens/style-dictionary.md) can write that token into a CSS file as a CSS variable, a value with a name,<sup>4</sup> and the name could be `--brand-signature`. (This name is made up. The signature colour is the one people know a brand by.) The tool has to run again, and the site has to be published again, before readers see the change. The rule for the button uses the name `--brand-signature`, so the button turns the new blue. So do the other parts of the site that get their colour from that name, because the value is stored in one place.<sup>5</sup> A [theme](../design-terms/theme.md), such as dark [mode](../design-terms/design-systems/mode.md), can give the same name a different value.

The change can also stop on the way. If a developer typed the old blue straight into a rule, that rule does not use the name, so the part of the page it styles stays the old blue. And two rules can give the same button different colours. The browser then has to choose one of the two colours. The steps it follows are called the cascade,<sup>6</sup> which is where the word "Cascading" in the name comes from, and the colour it chooses may not be the one you expect.<sup>7</sup> So a button can stay the old blue although the token is right.

When a button does not match its design, a designer can ask a developer three questions. Has the new value reached the CSS on the site? Which rule gives the button its colour? Does that rule use the token? The answers show the team where the change stopped, and what to fix.

### Examples

Many decisions in a design file are written in CSS as the value of a property, sometimes in a rule for one state, such as hover. These are some that are easy to mix up when a designer and a developer talk. Select a linked term to read more.

| What you decide | In CSS | Easy to miss |
| --- | --- | --- |
| The colour of the words | `color` | It is the colour of the text,<sup>8</sup> and not of the box behind it |
| The colour behind the words | `background-color`<sup>9</sup> | "The button colour" can mean the background or the text, so say which |
| [Line height](../design-terms/typography/line-height.md) | `line-height` | `150%` in Figma is `1.5` in CSS, with no unit |
| [Letter spacing](../design-terms/typography/letter-spacing.md) | `letter-spacing` | `5%` in Figma is `0.05em` in CSS, because `1em` is the font size |
| The shadow of a box, often used for [elevation](../design-terms/design-tokens/elevation.md) | `box-shadow` | In Figma, a shadow can be saved as an effect style, and a developer may not know that name. Say "box shadow" |
| The [spacing](../design-terms/design-tokens/spacing.md) inside a button, before its content | `padding-inline-start` | "Start" follows the [text direction](../language-terms/writing-systems-and-scripts/text-direction.md),<sup>10</sup> so it is on the left in English, and on the right in Arabic when the page is set to run right to left. The space between an icon and the label is a gap, and CSS has the property `gap` for it<sup>11</sup> |
| How a button looks when somebody points at it, an [interaction state](../design-terms/design-systems/interaction-state.md) | `:hover`, added to the first part of a rule, as in `button:hover` | `:hover` is not reliable on a touchscreen,<sup>12</sup> so nothing important should appear only on hover |

***

## References

**Also called:**

* Cascading Style Sheets: the full name, used by [W3C](https://www.w3.org/Style/CSS/), the organization that publishes the CSS specifications
* CSS3: an older name that you may still hear. [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS), a reference for people who build websites, says that everything is now just "CSS"

### Related terms and mentions

<details>

<summary>To take a design decision to a web page: how does it get into the CSS? (7)</summary>

* [Design system](../design-terms/design-system.md): holds the decisions that many pages share, and on a website CSS is where they become visible
* [Design token](../design-terms/design-token.md): one decision with a name. When a CSS rule uses the name, a new value reaches the page after a tool or a person writes it into the CSS and the site is published
* [Figma variable](../design-terms/figma-variable.md): can share a name and a value with a CSS variable, but changing it in Figma does not change the CSS by itself
* [Handoff](../design-terms/design-systems/handoff.md): for a website, this is when a design goes to the people who write the CSS. Somebody who copies a value by hand can copy it wrongly
* [Platform](../design-terms/design-systems/platform.md): CSS is for the web, so an iOS or Android app may need the same decision in other code
* [Style Dictionary](../design-terms/design-tokens/style-dictionary.md): a tool that can turn token files into CSS, so nobody has to copy the values by hand
* [Token flattening](../design-terms/design-tokens/token-flattening.md): why the name of a token in the CSS may not look like the name in the design file

</details>

<details>

<summary>To change the look and keep the same CSS rules: where do the new values come from? (3)</summary>

* [Brand](../design-terms/design-tokens/brand.md): two brands can share one button, when the rule uses a name and each brand gives that name its own colour
* [Mode](../design-terms/design-systems/mode.md): CSS can hold one set of values for light and one for dark, and when the CSS checks the reader's setting, the browser uses the set that matches it
* [Theme](../design-terms/theme.md): decides which value a name has in one context, such as dark mode, so the CSS rules can stay the same

</details>

<details>

<summary>To talk about one property with a developer: does the word mean the same in design and in code? (7)</summary>

* [Component property](../design-terms/design-systems/component-property.md): a setting on a component, such as its size. It is not a CSS property, which controls one part of how something looks
* [Elevation](../design-terms/design-tokens/elevation.md): how high something seems to sit. If you mean the shadow, call it a box shadow, as CSS does
* [Letter spacing](../design-terms/typography/letter-spacing.md): Figma reads a number variable on it as pixels, and not as a percentage, so check the value that reaches the CSS
* [Line height](../design-terms/typography/line-height.md): in CSS, a line height with no unit grows with the font size, and one in pixels does not
* [Naming pattern](../design-terms/design-tokens/naming-pattern.md): a token name can end with the CSS property it is for, such as `background-color`
* [Spacing](../design-terms/design-tokens/spacing.md): CSS has margin, the space outside something. Figma's auto layout, the feature that arranges layers for you, has no margin
* [Vertical trim](../design-terms/typography/vertical-trim.md): the CSS that Figma shows for it uses names from an earlier draft of the CSS specification, so do not copy those lines

</details>

<details>

<summary>To plan for every reader and screen: what else can change how a page looks? (4)</summary>

* [Breakpoint](../design-terms/design-tokens/breakpoint.md): the width where the layout changes. The design and the code need the same number
* [Fallback font](fonts/fallback-font.md): a developer lists the fonts in order in the CSS, and the browser usually tries the next one when the first is not available or has no shape for a character in the text
* [Interaction state](../design-terms/design-systems/interaction-state.md): if nobody designs a state, the page may show whatever the browser does by itself
* [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md): decides which side "start" is on. Set it in the HTML, although CSS has a property for it too

</details>

<details>

<summary>Backlinks: 53 pages that link to CSS</summary>

**Language & linguistic terms (2):** [Agglutinative language](../language-terms/linguistics/agglutinative-language.md) · [ISO 639](../language-terms/linguistics/iso-639.md)

**Typography (14):** [Ascender](../design-terms/typography/ascender.md) · [Descender](../design-terms/typography/descender.md) · [Figure styles](../design-terms/typography/figure-styles.md) · [Kerning](../design-terms/typography/kerning.md) · [Leading](../design-terms/typography/leading.md) · [Legibility](../design-terms/typography/legibility.md) · [Letter spacing](../design-terms/typography/letter-spacing.md) · [Line height](../design-terms/typography/line-height.md) · [Measure](../design-terms/typography/measure.md) · [Readability](../design-terms/typography/readability.md) · [Small caps](../design-terms/typography/small-caps.md) · [Tracking](../design-terms/typography/tracking.md) · [Vertical trim](../design-terms/typography/vertical-trim.md) · [x-height](../design-terms/typography/x-height.md)

**Design tokens (11):** [Breakpoint](../design-terms/design-tokens/breakpoint.md) · [Casing](../design-terms/design-tokens/casing.md) · [Controlled vocabulary](../design-terms/design-tokens/controlled-vocabulary.md) · [Design token](../design-terms/design-token.md) · [Elevation](../design-terms/design-tokens/elevation.md) · [Naming pattern](../design-terms/design-tokens/naming-pattern.md) · [Separator](../design-terms/design-tokens/separator.md) · [Spacing](../design-terms/design-tokens/spacing.md) · [Style Dictionary](../design-terms/design-tokens/style-dictionary.md) · [Token flattening](../design-terms/design-tokens/token-flattening.md) · [Token name](../design-terms/design-tokens/token-name.md)

**Design systems (6):** [Figma variable](../design-terms/figma-variable.md) · [Interaction state](../design-terms/design-systems/interaction-state.md) · [Mode](../design-terms/design-systems/mode.md) · [Scoping](../design-terms/design-systems/scoping.md) · [Selection state](../design-terms/design-systems/selection-state.md) · [Style](../design-terms/design-systems/style.md)

**Font terms (13):** [Ascent and descent](fonts/ascent-and-descent.md) · [Fallback font](fonts/fallback-font.md) · [Faux bold](fonts/faux-bold.md) · [Faux italic](fonts/faux-italic.md) · [Font](fonts/font.md) · [Font subsetting](fonts/font-subsetting.md) · [Font weight](fonts/font-weight.md) · [Ligature](fonts/ligature.md) · [Noto fonts](fonts/noto-fonts.md) · [OpenType features](fonts/opentype-features.md) · [SIL fonts](fonts/sil.md) · [Typeface](fonts/typeface.md) · [Variable font](fonts/variable-font.md)

**Internationalization & localization terms (5):** [Case mapping](internationalization-and-localization/case-mapping.md) · [Internationalization (i18n)](internationalization-and-localization/internationalization.md) · [Language tag](internationalization-and-localization/language-tag.md) · [Text expansion](internationalization-and-localization/text-expansion.md) · [Truncation](internationalization-and-localization/truncation.md)

**Text encoding & character terms (1):** [Full-width](text-in-software/full-width.md)

**Browse by topic (1):** [Typography](../terms/typography.md)

</details>

### Further learning

* Code & specs: [What is CSS? (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)
* Design tools: [Guide to inspecting (Figma Help)](https://help.figma.com/hc/en-us/articles/22012921621015-Guide-to-inspecting)
* Foundations: [Cascading Style Sheets home page (W3C)](https://www.w3.org/Style/CSS/)

## Cited sources

1. "Using CSS, you can control exactly how HTML elements look in the browser" - What is CSS?, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)
2. "An HTML document contains a web page's content and specifies its structure" - What is CSS?, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)
3. "We specify the property (for example, color in the above example) before the colon, and we specify the value of the property after the colon" - What is CSS?, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)
4. "Creates a CSS file with variable definitions based on the style dictionary" - Built-in formats, Style Dictionary [https://styledictionary.com/reference/hooks/formats/predefined/](https://styledictionary.com/reference/hooks/formats/predefined/)
5. "if the theme colors are ever changed, focuses the change on one simple spot (the custom property value) rather than requiring many edits across all stylesheets in the webpage" - CSS Custom Properties for Cascading Variables Module Level 1, W3C [https://www.w3.org/TR/css-variables-1/](https://www.w3.org/TR/css-variables-1/)
6. "The Cascade, and the closely-related concept of specificity, are mechanisms that control which rule applies when such a conflict occurs" - Handling conflicts, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts)
7. "The declaration that's styling your element may not be the one you expect" - Handling conflicts, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts)
8. "sets the foreground color value of an element's text and text decorations" - color, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color)
9. "sets the background color of an element" - background-color, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-color)
10. "defines the logical inline start padding of an element, which maps to a physical padding depending on the element's writing mode, directionality, and text orientation" - padding-inline-start, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)
11. "sets the gaps (also called gutters) between rows and columns on multi-column, flex, and grid containers" - gap, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap)
12. "The :hover pseudo-class is problematic on touchscreens" - :hover, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:hover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:hover)
