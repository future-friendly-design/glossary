---
term: Separator
slug: separator
aliases:
  - separators
  - delimiter
  - delimiters
  - divider
keywords:
  - separators
  - delimiter
  - delimiters
  - divider
tags:
  - design-token
level: foundational
depth: core
summary: "A separator is a character used to divide words in multi-word names for readability."
related:
  - syntax
  - casing
  - token-group
  - token-flattening
child_of: syntax
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
license: CC-BY-4.0
---

# Separator

## Definition

A separator is a character used to divide words in multi-word names for readability.

Common ones are the hyphen in `icon-start` and the underscore in `icon_start`. Some names have no separator, such as `iconStart`, where a capital letter shows where the next word begins. That choice is part of the [casing](casing.md).

Separators are part of [syntax](syntax.md), the rules for how names are written. In a [token name](token-name.md), they do a second job: they also divide the parts of the name from each other.

### Why it matters in design systems

Names in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, can be long. Without a separator, `buttonstronghovercolor` is hard to read. With separators, as in `button.strong.hover.color`, you can see each part.

Software reads separators too. A [design token](../design-token.md) is a design decision written down with a name. In a token file, tokens can sit inside groups. When the full name is written with periods, each period marks a [group](token-group.md), a bit like a folder. A hyphen doesn't. If you change the periods to hyphens, the name looks almost the same to a person, and the groups are gone.

The separator also changes what people see in a design tool. In Figma, a [component](../component.md), a reusable piece such as a button, often shows only the last part of a name with slashes. So a designer sees `neutral` where a developer sees `button/neutral`. A hyphen keeps the whole name together, as in `button-neutral`.

So a team has to agree on which separator to use, and where. If they don't, the same name can end up in different groups, or show up differently, depending on who wrote it.

### How teams do it

These published design systems separate the parts of a name in different ways.

| Design system | Separator between the parts | An example |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/foundations/color) | Period | `color.background.selected`<sup>1</sup> |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | Hyphen in CSS, the language that styles web pages. Inside a part, a capital letter starts each new word<sup>2</sup> | `control-danger-borderColor-rest`<sup>3</sup> |
| [Material Design](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml) on Android, by Google | Underscore | `m3_sys_color_dark_primary`<sup>4</sup> |
| [Fluent](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js), by Microsoft | None | `colorBrandBackgroundHover`<sup>5</sup> |

### Future friendly approach to separators

**Give each separator one job.** In Future Friendly UI, Sam Gordashko's design system, a period goes between parts you might want to filter by, and a hyphen joins words that always stay together. You might look for everything that is `hover`, so it has a period on each side. You would never look for the `background` half of `background-color`, so those two words share a hyphen.

That is also why the period can't be a decimal point. `spacing.1.5` is not one and a half. It is a token called `5`, in a group called `1`. Future Friendly UI writes the step halfway between `1` and `2` as `1-50`.

The same name gets a different separator in each place it is used.

| Where it is used | Separator between the parts | The name |
| --- | --- | --- |
| A token file | Period<sup>6</sup> | `action.button.neutral.strong.hover.root.background-color` |
| Figma | Forward slash<sup>7</sup> | `action/button/neutral/strong/hover/root/background-color` |
| CSS | Hyphen | `--toko-action-button-neutral-strong-hover-root-background-color` |

The words and their order stay the same in all three. In CSS, `--toko-` is added to the front by the tool that builds the code. Look at `background-color` there. The hyphen inside it now looks the same as the hyphens between the parts, so you can't always tell where one part stops and the next one starts. [Token flattening](token-flattening.md) has more on that.

Try it with one name from your own system. Mark every separator in it, and ask what job each one is doing. If one separator has two jobs, a person or a tool may read the name the wrong way.

***

## References

**Parent:** [Syntax](syntax.md)

**Also called:**

* Delimiter: the word in [Primer](https://primer.style/product/primitives/token-names/#token-name-block-delimiters), GitHub's design system

### Related terms and mentions

<details>

<summary>To choose a separator: what does it do besides dividing words? (5)</summary>

* [Casing](casing.md): how capital and small letters are used. In `iconStart` a capital letter shows where the next word begins, so there is no separator
* [Character](../../programming-terms/text-in-software/character.md): the basic unit of text in software. A separator is one of them, and code uses some for other jobs, such as slashes and colons
* [Naming pattern](naming-pattern.md): the order of the parts in a name. The separator shows where one part ends, and one part can be two words, such as `background-color`
* [Token group](token-group.md): holds related tokens together, like a folder. In a token file, a period in the full name marks a group and a hyphen does not, so changing one to the other can remove the groups
* [Token name](token-name.md): how people and code ask for a token. In the shared format a single name cannot contain a period, so `spacing.1.5` is not one and a half

</details>

<details>

<summary>To use the name in another tool: will it look the same there? (5)</summary>

* [Component](../component.md): a part you reuse. In Figma, a component with slashes in its name often shows only the last part, so `button/neutral` can look like `neutral`
* [CSS](../../programming-terms/css.md): the code that styles web pages. A token's name in CSS often has a hyphen between all the parts, so `background-color` at the end can look like two parts
* [Design system](../design-system.md): names are shared by many people. If each one picks a separator, the same name can end up in two different groups
* [Design token](../design-token.md): a design decision with a name. One token can have periods in its file, slashes in Figma and hyphens in the code
* [Token flattening](token-flattening.md): joins the groups and the name into one long name for code. With hyphens everywhere, you cannot always tell where one part stops

</details>

<details>

<summary>Backlinks: 7 pages that link to Separator</summary>

**Design tokens (4):** [Casing](casing.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Token flattening](token-flattening.md)

**Design systems (2):** [Component](../component.md) · [Design system](../design-system.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

## Cited sources

1. "color.background.selected" - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
2. "Use camelCase for multi-word properties." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
4. "m3_sys_color_dark_primary" - Material Components for Android, color tokens file (Google) [https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/color/res/values/tokens.xml)
5. "colorBrandBackgroundHover" - Fluent UI tokens 1.0.0-alpha.25, published package (Microsoft) [https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js)
6. "Token paths are constructed by concatenating group names and token names with periods (.)." - Design Tokens Format Module 2025.10, 6.7.2 Path Construction [https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction](https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction)
7. "When importing tokens, Figma will normalize the names of tokens in nested groups using forward slashes." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
