---
term: Variation
slug: variation
aliases:
  - variations
  - component variation
  - component variations
keywords:
  - variations
  - component variation
  - component variations
tags:
  - design-system
level: foundational
depth: core
summary: "Variation is a term used to describe an alternate configuration of a component that exists in the design system for a specific use case."
related:
  - component
  - variant
  - condition
  - sibling-component
  - emphasis
  - naming-pattern
child_of: component
contrasts_with:
  - variant
  - condition
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Glossary (Semantic UI)"
    url: https://semantic-ui.com/introduction/glossary.html
    type: code
license: CC-BY-4.0
---

# Variation

## Definition

Variation is a term used to describe an alternate configuration of a component that exists in the design system for a specific use case.

A [component](../component.md) is a reusable piece of an interface, such as a button, and its configuration is how it has been set up. A button for deleting things is one variation of the button. A small button is another. Variation is an umbrella term, a word that covers several smaller ideas, such as size, shape and [emphasis](../design-tokens/emphasis.md), which is how much something stands out.

Someone picks a variation when they make the page. A [condition](condition.md) is different, because it changes while the component is being used, such as when a pointer is over it.

### Why it matters in design systems

Ask three people for "the red button", "the delete button" and "the danger one", and they may all mean the same thing. A variation is one way of setting up a component, such as a button for deleting things. When each variation has a name and a reason to exist, people can ask for the one they need and know when to use it.

Without that, a [design system](../design-system.md), the set of related systems that manage a team's design decisions, collects versions that nobody can explain. A designer finds two blue buttons, can't tell them apart and makes a third.

"Variation" also gives designers and developers one word to share. A design tool may keep all the variations of a button together in one group, or a team may split them into separate components. In code, they may be options on one button. The delete button is the same variation in all three, so everyone can talk about it by the same name.

### How teams do it

These published design systems and tools all have a way to offer more than one kind of a component. They use different words, and they group the choices differently.

| Who | The word | What it covers |
| --- | --- | --- |
| [Semantic UI](https://semantic-ui.com/introduction/glossary.html), a library of code | Variation | Qualities such as size or colour.<sup>1</sup> States, such as loading or disabled, are a separate group<sup>2</sup> |
| [WordPress](https://developer.wordpress.org/block-editor/reference-guides/block-api/block-variations/), a tool for making websites | Variation | A version of a block, which is a piece of a page.<sup>3</sup> One block for showing content from other websites has a variation for each kind, such as YouTube<sup>4</sup> |
| [Carbon](https://www.carbondesignsystem.com/building-blocks/core/components/button/guidelines), by IBM | Variant | On a button, each one has its own function, and its look tells people what that is<sup>5</sup> |
| [GitLab](https://design.gitlab.com/components/button) | Category and variant | Two choices on one button. The category is about emphasis,<sup>6</sup> and the variant is about the type of action<sup>7</sup> |

### Future friendly approach to variations

**Name what makes each one different, and be able to say what it is for.** A variation tells the system why a design decision was made. The button is red because it deletes something.

These are some kinds of variation in Future Friendly UI, Sam Gordashko's design system.

| Kind of variation | The question it answers | Example |
| --- | --- | --- |
| Intention | What is it for? | A button can be `neutral`, `signature` (the brand's colour) or `danger` |
| Emphasis | How much does it stand out? | `strong`, `standard`, `subtle` |
| Size | How big is it? | `sm`, `md` (small and medium) |
| Layout direction | Which way is it laid out? | A form field can be `vertical` or `horizontal` |

Shape and [density](../design-tokens/density.md), how tight or roomy something is, are two more that you may need. You get to choose what you call each of these.

A component can have several kinds at once, and not every mix has to exist. Three intentions and three emphasis levels could make nine buttons. Future Friendly UI has eight, because `danger` comes only as `strong` and `subtle`.

In a [naming pattern](../design-tokens/naming-pattern.md), the order of the parts in a name, the variation can have a place of its own. In `action.button.danger.strong.hover.root.background-color`, the variation is `danger.strong`. The condition, `hover`, comes right after it.

To try this with a component of your own, start here.

* **Ask what each one is for.** If nobody can name the use case, you may not need that variation.
* **Ask who changes it.** Does a person pick it when they make the page? It is a variation. Does the component change by itself while someone uses it? It is a condition. The word `success` can be either one. On a label that someone placed, it is a variation. On a form field that has just been checked, it is a condition.
* **Try to use each word for one kind.** If `standard` is a level of emphasis, choose a different word for the middle size.
* **Split it when there are too many.** A component with many variations can become [sibling components](sibling-component.md), separate components of the same family.

***

### Also called

* **Variant** is the word you will probably see most. In a design tool such as Figma, it has a narrower meaning, one item in a component set. [Variant](variant.md) compares the two.
* **Appearance** is the name of the setting in Atlassian's button, such as `appearance="primary"`.<sup>8</sup> It chooses the look.
* **Version** can be confusing, because it usually means a release, such as version 2.0. See [Versioning](versioning.md).
* **Variation in fonts** is something else. CSS, the code that styles web pages, has `font-variation-settings` for [variable fonts](../../programming-terms/fonts/variable-font.md), single font files that hold many styles.<sup>9</sup>

### Related terms and mentions

[Component](../component.md) · [Component-specific token](../design-tokens/component-specific-token.md) · [Condition](condition.md) · [Density](../design-tokens/density.md) · [Design system](../design-system.md) · [Emphasis](../design-tokens/emphasis.md) · [Naming pattern](../design-tokens/naming-pattern.md) · [Sibling component](sibling-component.md) · [Token structure](../design-tokens/token-structure.md) · [Validation state](validation-state.md) · [Variable font](../../programming-terms/fonts/variable-font.md) · [Variant](variant.md) · [Versioning](versioning.md) · [Design systems](./)

### Further reading

* Code & specs: [Glossary (Semantic UI)](https://semantic-ui.com/introduction/glossary.html)

### Sources

1. "Variations modify qualities of an element like size, or color." - Glossary, Semantic UI [https://semantic-ui.com/introduction/glossary.html](https://semantic-ui.com/introduction/glossary.html)
2. "States are modifications to an element that help indicate a change in affordances. Common states include loading, disabled, and active." - Glossary, Semantic UI [https://semantic-ui.com/introduction/glossary.html](https://semantic-ui.com/introduction/glossary.html)
3. "The Block Variations API allows you to define multiple versions (variations) of a block." - Variations, WordPress Block Editor Handbook [https://developer.wordpress.org/block-editor/reference-guides/block-api/block-variations/](https://developer.wordpress.org/block-editor/reference-guides/block-api/block-variations/)
4. "This block contains numerous variations for each type of embeddable content (WordPress, Youtube, etc.)." - Variations, WordPress Block Editor Handbook [https://developer.wordpress.org/block-editor/reference-guides/block-api/block-variations/](https://developer.wordpress.org/block-editor/reference-guides/block-api/block-variations/)
5. "Each button variant has a particular function and its design signals that function to the user." - Button, Carbon Design System (IBM) [https://www.carbondesignsystem.com/building-blocks/core/components/button/guidelines](https://www.carbondesignsystem.com/building-blocks/core/components/button/guidelines)
6. "Use categories to bring varying action hierarchy and emphasis that guide the user when performing tasks." - Button, GitLab Pajamas [https://design.gitlab.com/components/button](https://design.gitlab.com/components/button)
7. "Use the visual style (variant) in combination with an icon or label to identify the type of action performed" - Button, GitLab Pajamas [https://design.gitlab.com/components/button](https://design.gitlab.com/components/button)
8. `appearance="primary"` - Button, Atlassian Design System [https://atlassian.design/components/button/examples](https://atlassian.design/components/button/examples)
9. "The font-variation-settings CSS property provides low-level control over variable font characteristics" - font-variation-settings, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings)
