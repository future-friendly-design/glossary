---
term: Emphasis
slug: emphasis
aliases:
  - visual emphasis
  - emphasis scale
  - emphasis level
  - visual prominence
keywords:
  - visual emphasis
  - emphasis scale
  - emphasis level
  - visual prominence
tags:
  - design-token
level: foundational
depth: deep
summary: "In design systems, emphasis refers to a combination of design decisions that draws attention to a specific part of the design to create a focal point that guides user behaviour."
related:
  - hierarchy
  - controlled-vocabulary
  - scale
  - component
  - design-system
child_of: design-system
contrasts_with:
  - hierarchy
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Visual Hierarchy in UX: Definition (Nielsen Norman Group)"
    url: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
    type: authority
license: CC-BY-4.0
---

# Emphasis

## Definition

In design systems, emphasis refers to a combination of design decisions that draws attention to a specific part of the design to create a focal point that guides user behaviour.

A focal point is the place your eye goes first. The decisions that work together to create one include colour, [font weight](../../programming-terms/fonts/font-weight.md), the thickness of a line and size. Emphasis is what you define for a [component](../component.md), a reusable piece of the interface such as a button. This is different from [hierarchy](hierarchy.md), which is the order of importance on a page.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, needs more than one version of a button. If every button on a page is loud, nothing stands out, and people don't know where to look first. Emphasis is how you decide which ones are loud and which ones are quiet.

When a design system has levels of emphasis with names, such as a strong button and a subtle one, a designer can choose the right one without inventing a new style. Each level can bring its colour, border and shadow with it, so two designers who both choose "strong" get the same button. Without named levels, every team makes its own loud button, and a product ends up with several that don't match.

Emphasis is relative. A strong button is strong compared with the rest of the design system, and against the background it is made for.

### How teams do it

These published design systems all have levels of emphasis, and they use different words for them.

| Design system | Its words for emphasis |
| --- | --- |
| [Atlassian](https://atlassian.design/foundations/color) | A long range, from `subtlest` to `boldest`<sup>1</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-reading) | `default`, `subtle` and `strong`<sup>2</sup> |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | `default`, then `muted` for the quieter version of a colour and `emphasis` for the stronger one<sup>3</sup> |
| [Carbon](https://carbondesignsystem.com/components/button/usage/), by IBM | High, medium and low emphasis when it describes its buttons.<sup>4</sup> The buttons themselves are named `primary`, `secondary` and `tertiary`. Its border colours use `subtle` and `strong`<sup>5</sup> |

### Common mistake

Naming the level for how it looks. A `solid` button and a `ghost` button are easy to picture, but the look can change. In one brand, the strong button may be a solid fill. In another, it may be a soft tint, because that is what stands out there. If the name is `strong`, a [theme](../theme.md), which sets the styling for a context such as a brand, can change the look, and the name stays true. If you only have one brand and the look is never going to vary, names like `solid`, `outlined` and `ghost` can work. Agree on it with your developers and write it down.

### Future friendly approach to emphasis

**Start with three steps, and name them for how much they stand out.** We use `subtle`, `standard` and `strong`. They are a [scale](scale.md), a range of steps in order. The words stay true wherever you put the button. Words like `primary` and `secondary` describe importance, and importance changes with what is around them. [Hierarchy](hierarchy.md) shows what goes wrong when the two get mixed up.

These are three versions of the neutral button in Future Friendly UI, Sam Gordashko's design system, when nobody is touching them. The last two columns are parts of the names of the [decision tokens](decision-token.md) behind them, the choices the team has already made and named.

| Emphasis | Token for the background | Styling it uses | Shadow it uses |
| --- | --- | --- | --- |
| `strong` | `action.button.neutral.strong.rest.root.background-color` | `solid-saturated-styling`, a solid fill | `standard` |
| `standard` | `action.button.neutral.standard.rest.root.background-color` | `outlined-styling`, an outline | `standard` |
| `subtle` | `action.button.neutral.subtle.rest.root.background-color` | `ghost-styling`, where you can't really see the container, the shape behind the label | `none` |

One word, such as `strong`, brings a fill, a border, a text colour and a shadow with it. That is what "a combination of design decisions" means. The shadow has levels of its own, called [elevation](elevation.md).

A [text style](../design-systems/text-style.md), a saved set of choices for text, can use the same words. `font.body.md-standard` and `font.body.md-strong` are the same size, and the second one stands out more. It doesn't matter whether the typeface gives you semi-bold, bold or black for it. The name still says that it is the stronger one.

When you choose your own levels, try this.

* **Add a fourth step only when you need it.** Tags and badges often do, because they come in so many versions. Future Friendly UI uses `highlight` for some colours. For text its fourth word is `expressive`, which is no heavier than `strong`. In English it stands out by being italic. Not every [script](../../language-terms/writing-systems-and-scripts/script.md) has [italics](../../programming-terms/fonts/faux-italic.md), so another language may need another way to show it.
* **Pick words that can describe a combination.** `bold` is only about weight, and `large` is only about size. A word for emphasis has to cover all of the decisions together. Write the words and their order into your [controlled vocabulary](controlled-vocabulary.md), the list of words your team has agreed on.
* **Keep the quiet one readable.** Subtle means it stands out less, not that it is hard to see. Text still needs enough contrast with its background for people to read it. [Colour ramp](colour-ramp.md) covers how much, and [accessibility](../design-systems/accessibility.md) covers why.

***

### Also called

You may hear visual emphasis or visual prominence. [Carbon](https://carbondesignsystem.com/components/button/usage/) uses "visual prominence" when it compares its buttons.<sup>6</sup> Some people say visual hierarchy, which can also mean the order of a whole page. [Hierarchy](hierarchy.md) covers that.

When `emphasis` is itself a word in a name, as it is in Primer, it can be hard to read on its own. Someone may guess that it means italics, or that it is the name of a [brand](brand.md).

In HTML, the language that structures web pages, the `em` element is also about emphasis. It means stress emphasis,<sup>7</sup> the way you say one word more strongly in a sentence. Moving it changes the meaning of the sentence,<sup>8</sup> not only how it looks.

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Brand](brand.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Colour ramp](colour-ramp.md) · [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Component-specific token](component-specific-token.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Elevation](elevation.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Hierarchy](hierarchy.md) · [Naming convention](naming-convention.md) · [Scale](scale.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md) · [Variation](../design-systems/variation.md) · [Design tokens](./)

### Further reading

* Foundations: [Visual Hierarchy in UX: Definition (Nielsen Norman Group)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### Sources

1. "Emphasis can range from subtlest to boldest." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
2. "Example ordinal scale are default, subtle, strong and sm, md, lg." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
3. "The secondary color variant for a given token." and "The opposite of "muted", emphasis is a stronger color variant." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
4. "A high-emphasis button can be accompanied by medium- and low-emphasis buttons that perform less important actions." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
5. "$border-subtle-01", "$border-strong-01" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
6. "Although secondary buttons have less visual prominence because they are less saturated than their primary counterparts, they are still tonally heavy." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
7. "The em element represents stress emphasis of its contents." - HTML Standard, 4.5.2 The em element, WHATWG [https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element)
8. "The placement of stress emphasis changes the meaning of the sentence." - HTML Standard, 4.5.2 The em element, WHATWG [https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element)
