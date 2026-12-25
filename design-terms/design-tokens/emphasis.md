---
term: Emphasis
slug: emphasis
aliases:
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
  - naming-convention
  - scale
  - component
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

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, needs more than one version of a button. If everything on a page is loud, nothing stands out. So you make a small set of versions that go from quiet to loud, and you name them.

Three words are often enough: `subtle`, `standard` and `strong`. Your team can choose others. They are a [scale](scale.md), a range of steps in order. The words describe how much something stands out, and that stays true wherever you put it. Words like `primary` and `secondary` describe importance, and importance changes with what is around them. [Hierarchy](hierarchy.md) shows what goes wrong when the two get mixed up.

Emphasis is relative. A strong button is strong compared with the rest of the system, and against the background it is made for.

### Example

These are three versions of the neutral button in Future Friendly UI, Sam Gordashko's design system, when nobody is touching them. The last two columns are parts of the names of the [decision tokens](decision-token.md) behind them, the choices the team has already made and named.

| Emphasis | Token for the background | Styling it uses | Shadow it uses |
| --- | --- | --- | --- |
| `strong` | `action.button.neutral.strong.rest.root.background-color` | `solid-saturated-styling`, a solid fill | `standard` |
| `standard` | `action.button.neutral.standard.rest.root.background-color` | `outlined-styling`, an outline | `standard` |
| `subtle` | `action.button.neutral.subtle.rest.root.background-color` | `ghost-styling`, where you can't really see the container, the shape behind the label | `none` |

One word, such as `strong`, brings a fill, a border, a text colour and a shadow with it. That is what "a combination of design decisions" means. The shadow has levels of its own, called [elevation](elevation.md).

A [text style](../design-systems/text-style.md), a saved set of choices for text, can use the same words. `font.body.md-standard` and `font.body.md-strong` are the same size, and the second one stands out more. It doesn't matter whether the typeface gives you semi-bold, bold or black for it. The name still says that it is the stronger one.

### Also called

You may hear visual emphasis or visual prominence. Carbon, IBM's design system, uses "visual prominence" when it compares its buttons,<sup>1</sup> and it talks about high-emphasis, medium-emphasis and low-emphasis ones.<sup>2</sup> Some people say visual hierarchy, which can also mean the order of a whole page. [Hierarchy](hierarchy.md) covers that. In Primer, GitHub's design system, `emphasis` is itself a word in a token name, for a stronger version of a colour.<sup>3</sup> On its own, that word can be hard to read. Someone may guess that it means italics, or that it is the name of a [brand](brand.md).

In HTML, the language that structures web pages, the `em` element is also about emphasis. It means stress emphasis,<sup>4</sup> the way you say one word more strongly in a sentence. Moving it changes the meaning of the sentence,<sup>5</sup> not only how it looks.

### Common mistake

Naming the level for how it looks. A `solid` button and a `ghost` button are easy to picture, but the look can change. In one brand, the strong button may be a solid fill. In another, it may be a soft tint, because that is what stands out there. If the name is `strong`, a [theme](../theme.md), which sets the styling for a context such as a brand, can change the look, and the name stays true. If you only have one brand and the look is never going to vary, names like `solid`, `outlined` and `ghost` can work. Agree on it with your developers and write it down.

### In practice

* **Start with three steps.** Add a fourth, stronger than strong, only when you need it. Tags and badges often do, because they come in so many versions. Future Friendly UI uses `highlight` for some colours. For text its fourth word is `expressive`, which is no heavier than `strong`. In English it stands out by being italic. Not every [script](../../language-terms/writing-systems-and-scripts/script.md) has [italics](../../programming-terms/fonts/faux-italic.md), so another language may need another way to show it.
* **Pick words that can describe a combination.** `bold` is only about weight, and `large` is only about size. A word for emphasis has to cover all of the decisions together. Write the words and their order into your [naming convention](naming-convention.md).
* **Keep the quiet one readable.** Subtle means it stands out less, not that it is hard to see. Text still needs enough contrast with its background for people to read it. [Colour ramp](colour-ramp.md) covers how much, and [accessibility](../design-systems/accessibility.md) covers why.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Brand](brand.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Colour ramp](colour-ramp.md) · [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Elevation](elevation.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Hierarchy](hierarchy.md) · [Naming convention](naming-convention.md) · [Scale](scale.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md) · [Design tokens](./)

### Further reading

* Foundations: [Visual Hierarchy in UX: Definition (Nielsen Norman Group)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### Sources

1. "Although secondary buttons have less visual prominence because they are less saturated than their primary counterparts, they are still tonally heavy." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
2. "A high-emphasis button can be accompanied by medium- and low-emphasis buttons that perform less important actions." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
3. "The opposite of "muted", emphasis is a stronger color variant." - Token names, Primer (GitHub) [https://primer.style/foundations/primitives/token-names](https://primer.style/foundations/primitives/token-names)
4. "The em element represents stress emphasis of its contents." - HTML Standard, 4.5.2 The em element, WHATWG [https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element)
5. "The placement of stress emphasis changes the meaning of the sentence." - HTML Standard, 4.5.2 The em element, WHATWG [https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-em-element)
