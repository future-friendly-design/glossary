---
term: Casing
slug: casing
aliases:
  - case style
  - kebab-case
  - kebab case
  - camelCase
  - camel case
  - PascalCase
  - Pascal case
  - snake_case
  - snake case
keywords:
  - case style
  - kebab-case
  - kebab case
  - camelCase
  - camel case
  - PascalCase
  - Pascal case
  - snake_case
  - snake case
tags:
  - design-token
level: foundational
depth: deep
summary: "Casing is the part of syntax that sets how capital and small letters are used in a name, and how its words are joined."
related:
  - syntax
  - separator
  - token-name
  - case-mapping
child_of: syntax
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Kebab case (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case
    type: code
license: CC-BY-4.0
---

# Casing

## Definition

Casing is the part of syntax that sets how capital and small letters are used in a name, and how its words are joined.

[Syntax](syntax.md) is the set of formatting rules for how names are written. Casing works closely with the [separator](separator.md), the character that divides the words. There are four common styles, and each one has a name.

| Style | How it is written | Example | Where you often see it |
| --- | --- | --- | --- |
| kebab-case | All small letters, words separated by hyphens | `background-color` | Property names in CSS, the language that styles web pages<sup>1</sup> |
| camelCase | First word in small letters, each word after it starts with a capital, no separators | `backgroundColor` | JavaScript and Java<sup>2</sup> |
| PascalCase | Every word starts with a capital, no separators | `BackgroundColor` | [Component](../component.md) names in React, a tool for building interfaces, which must start with a capital<sup>3</sup> |
| snake_case | All small letters, words separated by underscores | `background_color` | Python and Rust<sup>4</sup> |

Capital and small letters exist only in certain scripts,<sup>5</sup> including the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) that English uses. [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) covers what happens when software changes the case of text that people read.

### Why it matters in design systems

Casing is about capital and small letters in a name, and about how its words are joined. You can read `background-color`, `backgroundColor`, `BackgroundColor` and `background_color` as the same two words, each with different casing. To a computer, they are four different names.

The names in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, are shared by design files, code and AI agents, which are software that does tasks for you. If the design file says `backgroundColor` and the code says `background-color`, a tool that looks for one won't find the other. When the team agrees on one casing, the names match, and people don't have to stop and wonder whether two spellings are two different things.

You don't have to write names the way the code does. Changing the casing and punctuation is one of the most common things engineers do to a [token name](token-name.md) on its way into code.<sup>6</sup> So you can choose a casing that people find easy to read and let a tool do the rest.

### How teams do it

These published design systems use different casing for the names of their [design tokens](../design-token.md), the design decisions they write down and share.

| Design system | Casing | An example |
| --- | --- | --- |
| [Fluent](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js), by Microsoft | camelCase | `colorBrandBackgroundHover`<sup>7</sup> |
| [Material Design](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml) on Android, by Google | snake_case | `m3_sys_color_dark_primary`<sup>8</sup> |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | A mix. Hyphens go between the parts, and camelCase is used inside a part<sup>9</sup> | `control-danger-borderColor-rest`<sup>10</sup> |

### Common mistake

Looking for the one correct casing. One developer writes in camel case, another in kebab case, and both are valid in code. What causes trouble is mixing them for the same kind of thing. If one layer, a piece inside a design file, is called `Label` and another is called `label`, someone has to work out whether that was on purpose.

### Future friendly approach to casing

**Try small letters with hyphens between the words.** That is kebab case, and it is a happy medium. It is friendly for designers, and it translates nicely into code. It doesn't work everywhere as it is. In many programming languages a hyphen means subtraction, so kebab casing is not an option there.<sup>11</sup> A tool can change it on the way.

In version 2 of Future Friendly UI, Sam Gordashko's design system, every token name uses one rule: small letters, with hyphens inside a part.

`action.button.neutral.strong.hover.root.background-color`

The periods divide the name into its parts. Only `background-color` joins two words without a period, and it does that in kebab case.

If another casing suits your team better, use it. These help with any of them.

* **Pick one casing for each kind of thing.** All tokens one way, and all [component properties](../design-systems/component-property.md) one way. They can be the same way, which is simpler.
* **Look at the library you build on.** If the code library your components come from already has a casing for its names and values, using the same one saves you translating.
* **Show it, don't debate it.** Write the names for one simple component and one complicated component in each casing. Show them to a few designers and developers, and ask which one they can read.

***

## References

**Parent:** [Syntax](syntax.md)

**Also called:**

* Case style: the name in [Wikipedia's article about letter case](https://en.wikipedia.org/wiki/Letter_case), which is about all kinds of writing
* Hyphen case: another name for kebab case in [Eufemia](https://unpkg.com/@dnb/eufemia@11.8.2/docs/contribute/style-guides/naming.md), the design system of the bank DNB
* Upper camel case: another name for Pascal case in [MDN](https://developer.mozilla.org/en-US/docs/Glossary/Camel_case), a reference for web developers

### Related terms and mentions

<details>

<summary>To choose a casing: what has to match? (6)</summary>

* [Component](../component.md): a part you reuse. In React, a component's name in code has to start with a capital, so it can differ from the name in the design file
* [Component property](../design-systems/component-property.md): a setting on a component, such as its size. Look at the names in the code library first, because the same casing there saves translating. For tokens, a tool can change the casing
* [CSS](../../programming-terms/css.md): the code that styles web pages. CSS writes the names of its properties in kebab case, such as `background-color`, so a token name in kebab case can use them as they are
* [Design token](../design-token.md): a design decision with a name. Published design systems use different casings for their tokens, so there is no single right one
* [Naming convention](naming-convention.md): a team's rules for words, order and formatting. Casing is one part of the formatting, so agreeing on it leaves the words and the order open
* [Separator](separator.md): the character that divides words, such as a hyphen. In many programming languages a hyphen means subtraction, so a name there needs another way to join its words

</details>

<details>

<summary>To move names between design and code: what can go wrong? (3)</summary>

* [Design system](../design-system.md): its names are shared by design files, code and AI agents. One casing for each kind of thing saves people from asking if `Label` and `label` are different
* [Token flattening](token-flattening.md): joins the groups and the name into one long name for code. Two names that differ only in capital letters can come out the same
* [Token name](token-name.md): how people and code ask for a token. A tool that looks for `background-color` does not find `backgroundColor`

</details>

<details>

<summary>To work with other languages: does the text have capitals at all? (2)</summary>

* [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md): how software changes the case of text that people read. Casing is about names in files and code, and not about that text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the letters that English uses. It has capital and small letters, and many scripts do not

</details>

<details>

<summary>Backlinks: 8 pages that link to Casing</summary>

**Design tokens (4):** [Naming convention](naming-convention.md) · [Separator](separator.md) · [Syntax](syntax.md) · [Token flattening](token-flattening.md)

**Design systems (3):** [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Design system](../design-system.md)

**Internationalization & localization terms (1):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md)

</details>

### Further learning

* Code & specs: [Kebab case (MDN)](https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case)

## Cited sources

1. "CSS properties such as background-color and font-family are in kebab case, and so are HTML attributes such as aria-label and data-*." - Kebab case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case](https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case)
2. "Camel case is the most popular convention in JavaScript, Java, and various other languages." - Camel case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Camel_case](https://developer.mozilla.org/en-US/docs/Glossary/Camel_case)
3. "React components are regular JavaScript functions, but their names must start with a capital letter or they won’t work!" - Your First Component, React [https://react.dev/learn/your-first-component](https://react.dev/learn/your-first-component)
4. "Snake case is the most popular convention in Python, Rust, and various other languages." - Snake case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Snake_case](https://developer.mozilla.org/en-US/docs/Glossary/Snake_case)
5. "Other modern scripts with case include Georgian, Cherokee, Adlam, Garay, and Beria Erfe." and "The vast majority of scripts, modern or archaic, do not have case distinctions." - FAQ: Character Properties, Case Mappings and Names, Unicode [https://www.unicode.org/faq/casemap_charprop.html](https://www.unicode.org/faq/casemap_charprop.html)
6. "Most common token name modifications: Change casing and punctuation" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
7. "colorBrandBackgroundHover" - Fluent UI tokens 1.0.0-alpha.25, published package (Microsoft) [https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js)
8. "m3_sys_color_dark_primary" - Material Components for Android, color tokens file (Google) [https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml)
9. "Use camelCase for multi-word properties." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
10. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
11. "However, in many languages, hyphens represent subtraction, so kebab casing is not an option." - Kebab case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case](https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case)
