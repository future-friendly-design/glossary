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
updated: 2026-12-30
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

It works together with HTML, the language web pages are written in. HTML holds the content of a page and its structure,<sup>2</sup> and CSS says how to show that content.

For example, this piece of CSS gives the buttons on a page a blue background, and some space, called padding, around their labels:

```css
button {
  background-color: blue;
  padding: 8px;
}
```

This whole block is called a rule. The first word says which part of the page the rule is for, here every button. Each line between `{` and `}` has a property, such as `background-color`, and a value, such as `blue`.<sup>3</sup>

A CSS variable is a value saved under a name, and the name starts with two hyphens.<sup>4</sup> A rule asks for the value with `var()`:

```css
:root {
  --brand-signature: blue;
}

button {
  background-color: var(--brand-signature);
}
```

`:root` stands for the whole page. (The name `--brand-signature` is made up. The signature colour is the one people know a brand by.) When this value changes, every rule that uses the name gets the new one.<sup>5</sup>

Two rules can give the same button different colours, such as a rule for all buttons and a rule for the buttons in a menu. The browser then chooses one of them, by fixed steps called the cascade,<sup>6</sup> the "Cascading" in the name.

CSS belongs to the web. Other [platforms](../design-terms/design-systems/platform.md), such as iOS and Android, have their own ways to style the same button.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-terms/design-system.md), CSS is part of the code, and is related to your [design tokens](../design-terms/design-token.md) and to your [themes](../design-terms/theme.md), such as light and dark. It matters because a browser takes the colours and sizes of a button from the CSS, and not from your design file. A token is a design decision saved under a name. So your team has to decide which values in the CSS have to come from a token, and who compares the finished page with the design. Then people see the right blue on every button, in each theme.

Say your team has decided that brand colours always come from a token. At [handoff](../design-terms/design-systems/handoff.md), the designer gives the developer the name of the token, and not only a colour code. The developer uses this name in the rule for the button. Later the [brand](../design-terms/design-tokens/brand.md) gets a new blue, and somebody changes the token in the token file, where the team stores its tokens. Then a tool, such as [Style Dictionary](../design-terms/design-tokens/style-dictionary.md), writes the new value into a CSS file, as the variable `--brand-signature`.<sup>7</sup> When the site is published again, every part that uses the name turns the new blue.

The change can also stop on the way. The new CSS may not be published yet. A developer may have typed the old blue into a rule, so that rule does not use the name. Or another rule wins, one that you did not expect.<sup>8</sup>

**When a button does not match its design,** the designer first looks alone, in Chrome or Firefox:

1. **Select the button.** Right-click it, and select Inspect. A panel opens, with one line of the HTML marked. If that line is only the label, point at the lines above it until the whole button is highlighted on the page, and select that line.<sup>9</sup>
   * **If the button was in a menu that closed,** go by the marked line instead. If it still has the words of your button, select the nearest line, from this one up, that starts with `<button`, or with `<a` for a link. If it has other words, a developer has to look.<sup>10</sup>
2. **Read the value.** Open the tab Computed, and type `background-color` in its search field. You see the colour that the browser uses,<sup>11</sup> such as `rgb(0, 0, 255)`, the `blue` of the example in red, green and blue. Compare it with the RGB in Figma's colour picker.<sup>12</sup> If you see another form, such as `oklch`, ask the developer for the RGB. If you see no colour, or `rgba(0, 0, 0, 0)`, which is transparent, go back to step 1, because you may have selected only the label. If it was the whole button, tell the developer.
3. **Find the rule.** Open the tab Styles in Chrome, or Rules in Firefox. Type only `background` in the search field, because a rule can also use this shorter property. Of the lines that start with `background-color:` or `background:`, the browser uses the first from the top that is not crossed out.<sup>13</sup> Copy that line. It has one of these:
   * **A name,** such as `var(--brand-signature)`. Even a name that you do not know may lead to your token.
   * **A colour,** such as `#0000ff` or `blue`. Somebody may have typed it, or a tool replaced a name with its value before the site was published.<sup>14</sup>

The designer sends the developer the line, the colour from step 2 and the name of the token, and asks three questions. Has the new value reached the CSS on the site? Which rule gives the button its colour? Does that rule use the token? The answers show where the change stopped, and what to fix.

**When the developer has repaired it,** check the repair together, because a blue that somebody typed looks right only until the token changes again:

1. **Try other colours.** On a test copy of the site, the developer gives the token a colour that nobody can miss for each theme, such as pink for light and orange for dark, in the token file, and runs the tool. The designer closes all private windows (Incognito in Chrome) and opens the test copy in a new one, so that the browser uses no old copy.<sup>15</sup> Then the designer looks at the button in each theme, also while pointing at it, and at other parts of the site. Whatever should use this token has to show the colour of that theme, and nothing else should. The designer says what may stay blue, because another token can hold a blue too. If something is wrong, the developer finds out why and repairs it, and you repeat this step. Change the theme on the site or, if it has no switch, in the settings of your computer.
2. **Publish the new blue.** The developer enters it in the token file, for each theme, runs the tool again, and publishes the site.
3. **Look at the published site.** The designer opens it in the same way, and reads the value again in each theme.

This check covers only the places that you looked at.

### Examples

These are easy to mix up when a designer and a developer talk.

| What you decide | In CSS | Easy to miss |
| --- | --- | --- |
| The colour of the words | `color`<sup>16</sup> | "The button colour" can mean this, or the colour behind the words, which is `background-color`,<sup>17</sup> so say which |
| [Line height](../design-terms/typography/line-height.md) | `line-height` | `150%` in Figma is `1.5` in CSS, with no unit. Text in Arabic, Hindi, Thai or Vietnamese can need more<sup>18</sup> |
| [Letter spacing](../design-terms/typography/letter-spacing.md) | `letter-spacing` | `2%` in Figma is `0.02em` in CSS, because `1em` is the font size. A label in Arabic<sup>19</sup> or Hindi<sup>20</sup> needs `0`, in Figma and in CSS |
| [Font weight](fonts/font-weight.md) | `font-weight` | Semi Bold in Figma is usually `600` in CSS. When the font does not have it, the browser takes a heavier weight, such as bold, so a heading can look bolder than its design. If there is no heavier one, the browser can make a [faux bold](fonts/faux-bold.md), an imitation. In Chrome, Rendered Fonts, at the end of the tab Computed, names the font that was really used.<sup>21</sup> "Local file" means that it came from your own computer, so other people may see another font |
| The [spacing](../design-terms/design-tokens/spacing.md) inside a button, before its content | `padding-inline-start` | "Start" follows the [text direction](../language-terms/writing-systems-and-scripts/text-direction.md):<sup>22</sup> on the left in English, and on the right in Arabic, once a developer sets the direction of the page |
| How a button looks when somebody points at it, an [interaction state](../design-terms/design-systems/interaction-state.md) | `:hover`, added to the first word of a rule, as in `button:hover` | On a touchscreen, this look may never show, or may stay after the tap,<sup>23</sup> so nothing important should appear only on hover |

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

<summary>To talk about one property with a developer: does the word mean the same in design and in code? (8)</summary>

* [Component property](../design-terms/design-systems/component-property.md): a setting on a component, such as its size. It is not a CSS property, which controls one part of how something looks
* [Elevation](../design-terms/design-tokens/elevation.md): how high something seems to sit. If you mean the shadow, call it a box shadow, as CSS does
* [Font weight](fonts/font-weight.md): the CSS can ask for a weight that the font does not have, and then the browser uses a nearby one, or fakes a bold
* [Letter spacing](../design-terms/typography/letter-spacing.md): Figma reads a number variable on it as pixels, and not as a percentage, so check the value that reaches the CSS
* [Line height](../design-terms/typography/line-height.md): in CSS, a line height with no unit grows with the font size, and one in pixels does not
* [Naming pattern](../design-terms/design-tokens/naming-pattern.md): a token name can end with the CSS property it is for, such as `background-color`
* [Spacing](../design-terms/design-tokens/spacing.md): CSS has margin, the space outside something. Figma's auto layout, the feature that arranges layers for you, has no margin
* [Vertical trim](../design-terms/typography/vertical-trim.md): the CSS that Figma shows for it uses names from an earlier draft of the CSS specification, so do not copy `leading-trim` and `text-edge`

</details>

<details>

<summary>To plan for every reader and screen: what else can change how a page looks? (5)</summary>

* [Breakpoint](../design-terms/design-tokens/breakpoint.md): the width where the layout changes. The design and the code need the same number
* [Fallback font](fonts/fallback-font.md): a developer lists the fonts in order in the CSS, and the browser usually tries the next one when the first is not available or has no shape for a character in the text
* [Faux bold](fonts/faux-bold.md): when the font has no bold, the browser can make one by itself, and nobody is told
* [Interaction state](../design-terms/design-systems/interaction-state.md): if nobody designs a state, the page may show whatever the browser does by itself
* [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md): decides which side "start" is on. A developer sets it in the HTML, although CSS has a property for it too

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
4. "sometimes referred to as CSS variables" and "you can declare a custom property using two dashes as a prefix for the property name" - Using CSS custom properties (variables), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties)
5. "if the theme colors are ever changed, focuses the change on one simple spot (the custom property value) rather than requiring many edits across all stylesheets in the webpage" - CSS Custom Properties for Cascading Variables Module Level 1, W3C [https://www.w3.org/TR/css-variables-1/](https://www.w3.org/TR/css-variables-1/)
6. "The Cascade, and the closely-related concept of specificity, are mechanisms that control which rule applies when such a conflict occurs" - Handling conflicts, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts)
7. "Creates a CSS file with variable definitions based on the style dictionary" - Built-in formats, Style Dictionary [https://styledictionary.com/reference/hooks/formats/predefined/](https://styledictionary.com/reference/hooks/formats/predefined/)
8. "The declaration that's styling your element may not be the one you expect" - Handling conflicts, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts)
9. "right-click an element on a page and select Inspect" - Open Chrome DevTools, Chrome for Developers [https://developer.chrome.com/docs/devtools/open](https://developer.chrome.com/docs/devtools/open) ; "as you move the mouse around the elements listed in the HTML pane, the corresponding elements are highlighted in the page" - Select and highlight elements, Firefox Source Docs [https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/select_and_highlight_elements/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/select_and_highlight_elements/index.html). In our test in Chrome 159, December 2026, the element under the label was the label, and Computed showed no background colour for it
10. "If you switch focus from the page to DevTools, some overlay elements automatically hide if they are triggered by focus" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects). In our test in Chrome 159, December 2026, a menu that was only hidden left the marked line in place, and the steps still worked. When the page took the menu out of the HTML, the panel marked the line of another button
11. "lists resolved CSS values that Chrome uses to render an element" - Find invalid, overridden, inactive, and other CSS, Chrome for Developers [https://developer.chrome.com/docs/devtools/css/issues](https://developer.chrome.com/docs/devtools/css/issues) ; "Typing in the search box performs a live filtering of the list" - Examine and edit CSS, Firefox Source Docs [https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html)
12. "Use the dropdown menu to choose between RGB, HEX, CSS, HSL, or HSB" - Update fills using the color picker, Figma Learn [https://help.figma.com/hc/en-us/articles/360041003774](https://help.figma.com/hc/en-us/articles/360041003774)
13. "lists all the rules that apply to the selected element, ordered from most-specific to least-specific" - Examine and edit CSS, Firefox Source Docs [https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html) ; "crosses out properties that are overridden by other properties according to the Cascading order" - Find invalid, overridden, inactive, and other CSS, Chrome for Developers [https://developer.chrome.com/docs/devtools/css/issues](https://developer.chrome.com/docs/devtools/css/issues). In our test in Chrome 159, December 2026, a `background` that lost against a `background-color` above it was not crossed out, so the order counts too. We did not try the panel in Firefox
14. "Sass variables are all compiled away by Sass" - Variables, Sass documentation [https://sass-lang.com/documentation/variables/](https://sass-lang.com/documentation/variables/). Sass is a tool that writes CSS
15. "Your Incognito session ends when you close all Incognito windows" - Browse in Incognito mode, Google Chrome Help [https://support.google.com/chrome/answer/95464?hl=en](https://support.google.com/chrome/answer/95464?hl=en) ; "clear our in-memory caches" - Private Browsing, MozillaWiki [https://wiki.mozilla.org/Private_Browsing](https://wiki.mozilla.org/Private_Browsing). In our test in Chrome 159 and Firefox 162, December 2026, a new private window showed the new CSS, also CSS that the page loaded later
16. "sets the foreground color value of an element's text and text decorations" - color, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color)
17. "sets the background color of an element" - background-color, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-color)
18. Material Design 3 gives these four languages a line height of 27 for a font size of 16. The token `md.ref.typeface.body-large.line-height` is 27, with the language height set to medium - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
19. "languages that use the Arabic script expect connected letters to remain visually connected" - letter-spacing, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
20. "When spacing is applied, the top bar appears broken" - Hindi orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
21. "open Elements > Computed, scroll all the way down, and, under Rendered Fonts, discover that Chrome found Courier New in local files" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects). In our test, December 2026, a heading in Verdana asked for 600. In Chrome 159, Computed said 600, and the font under Rendered Fonts was Verdana-Bold. A font from our own computer had the label "Local file"
22. "defines the logical inline start padding of an element, which maps to a physical padding depending on the element's writing mode, directionality, and text orientation" - padding-inline-start, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)
23. "might never match, match only for a moment after touching an element, or continue to match even after the user has stopped touching" - :hover, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:hover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:hover)
