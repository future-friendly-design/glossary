---
term: Variant
slug: variant
aliases:
  - variants
  - component variant
  - component variants
keywords:
  - variants
  - component variant
  - component variants
tags:
  - design-system
level: intermediate
depth: deep
summary: "If you have many versions of a component inside of a set, it's called a component set, and each one of the items in the component set is called a variant."
tool_names:
  figma: Variant
related:
  - variation
  - component
  - component-property
  - main-component
  - instance
  - figma-variable
  - mode
  - sibling-component
child_of: component
contrasts_with:
  - variation
  - figma-variable
  - mode
  - sibling-component
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Create and use variants (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants
    type: design-tool
license: CC-BY-4.0
---

# Variant

## Definition

If you have many versions of a component inside of a set, it's called a component set, and each one of the items in the component set is called a variant.

A [component](../component.md) is a reusable piece of a user interface, such as a button. Each variant has its own combination of choices, such as a small button that can't be used. A thing you can choose, such as the size, is a [component property](component-property.md), and each choice inside it, such as small or medium, is a value. The set is a feature of design tools such as Figma.<sup>1</sup> In Figma, not every property makes variants, and the ones that do are called variant properties. When you place a copy of the component in a design, called an [instance](instance.md), you pick the variant you need.

In code, people also say "variant", and they often mean something narrower, such as only the look of a button.

### Why it matters in design systems

A button rarely looks only one way. It changes when you point at it, when you press it and when you can't use it yet. In a design tool, a variant is one of those versions, kept together with the others as one [component](../component.md), a reusable piece of the interface. Without variants, each version would be a separate component with its own name, and you would have to find the right one every time. With variants there is one button, and you choose.

The number of variants can grow by multiplying. In Figma, for example, each variant is a unique combination of values,<sup>2</sup> which are the choices you can make, such as small or medium. If you make every combination, three choices for one property and six for another are eighteen variants. Add one more property with two choices and there are thirty-six.

A big set is harder to look after, and it can slow people down. When you add a copy of a component to a Figma file, Figma brings in every variant in the set, and a large set makes the file slower.<sup>3</sup>

### How teams do it

These design tools and code libraries all use the word variant, and they don't all mean the same thing.

| Who | What a variant is | What it covers on a button |
| --- | --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties), a design tool | One version of a component, inside a component set | States, sizes or colours, for example<sup>4</sup> |
| [Sketch](https://www.sketch.com/docs/components-and-styles/variants/), a design tool | One version of a component, inside a variant set | State, theme and size, for example<sup>5</sup> |
| [Radix Themes](https://www.radix-ui.com/themes/docs/components/button), a library of code components | One choice in a single property called `variant`, such as `solid` or `outline` | Only the visual style.<sup>6</sup> Size and colour have properties of their own |
| [Tailwind CSS](https://tailwindcss.com/docs/hover-focus-and-other-states), a set of small ready-made styles for web pages | A condition written in front of a style<sup>7</sup> | When the style is used. `hover:bg-sky-700` changes the background only while someone points at the button |

### Common mistake

Naming a property "variant". A developer asks for the name used in code, so the design file ends up with a variant property called variant, and one of its values is `danger`. Now nobody can tell which "variant" you mean. If the team wants to keep the word, add another word to it, such as "styling variant", so it still matches the code and people can still talk about it.

### Future friendly approach to variants

**Save variants for the versions people really swap between, and keep an eye on how many there are.** This is the `button-neutral` component in Future Friendly UI, Sam Gordashko's [design system](../design-system.md). It has two properties that make variants.

| Property | Values | How many |
| --- | --- | --- |
| `emphasis` (how much it stands out) | `strong`, `standard`, `subtle` | 3 |
| `interaction-state` (what is happening to it) | `rest`, `hover`, `active`, `loading`, `inactive`, `disabled` | 6 |

Three times six is 18 variants. `strong` with `rest` (nobody is pointing at it or pressing it) is one of them, and `strong` with `hover` is another. The button can also show or hide an icon, but that property only turns a layer on or off, so it does not add to the count.

To try this in your own design file, start here.

* **Look for things that only appear or disappear.** If an icon is there or not there and nothing else changes, a true or false property does the job without adding variants. When the layout changes too, such as an icon that moves above the title once there is a description, a variant is a better fit. You will also see the icon made into a variant property, as in one of Figma's own examples.<sup>8</sup> If that suits your team, use it, and remember that it doubles the count.
* **Start to question the set at about 25 variants.** That is a baseline, not a limit. For a simple button 25 is fine. For a full table, aim for far fewer, because every layer inside is multiplied too.
* **Put the most used variant first.** In Figma, the one at the top left is the default. It is what people see in the preview and what they get when they add the component.

***

## References

**Parent:** [Component](../component.md)

### Related terms and mentions

<details>

<summary>To decide what to build: a variant, a new component, or neither? (5)</summary>

* [Component](../component.md): a reusable piece of an interface. If only the content is different, you probably already have the one you need. If the job is different, it can be a new one
* [Condition](condition.md): what is true about a component right now, such as a pointer over it. Nobody picks that when they make the page, but it can still need a variant in the design file
* [Mode](mode.md): a set of values for variables, such as the colours for dark mode. When a button's colours are variables with a value for each mode, one button can work in both without a dark variant
* [Sibling component](sibling-component.md): a separate component of the same family. Versions that people often swap, such as small and medium, can stay variants, and versions that nobody swaps can be split off
* [Variation](variation.md): one way of setting up a component for a use, such as a button for deleting things. In Figma, it can be several variants, one for each state, or a component of its own

</details>

<details>

<summary>To keep a set of variants small: what adds variants, and what does a big set cost? (4)</summary>

* [Design system](../design-system.md): shares its components with many people. In Figma, a large set can slow down the file of everybody who adds a copy
* [Interaction state](interaction-state.md): how a component looks while somebody points at it or presses it. Six states and three levels of emphasis already make 18 variants
* [Nested component](nested-component.md): a component used inside another one. In Figma, a table row with one small button brings all of that button's variants into the file, even if there are 100
* [Slot](slot.md): an open space for your own content. With a slot, a list of three items and a list of four do not need two variants

</details>

<details>

<summary>To use a variant in a design: what do you pick, and what can go wrong? (2)</summary>

* [Instance](instance.md): a linked copy of a component. You choose the variant on the copy, so nobody has to change the original
* [Main component](main-component.md): the original that the copies are linked to. When its layers get new names, somebody who switches to another variant can lose the changes they made

</details>

<details>

<summary>To talk about variants with a developer: do you both mean the same thing? (3)</summary>

* [Component property](component-property.md): something you are allowed to change on a component. In code, `variant` is often the name of one of these, for how a button looks, and `size` is another
* [Figma variable](../figma-variable.md): a stored value, such as a colour. The word looks like "variant", which is a version of a component
* [Versioning](versioning.md): giving each release a number. If you call a variant "the small version", a developer can think of a release

</details>

<details>

<summary>Backlinks: 14 pages that link to Variant</summary>

**Design systems (13):** [Component](../component.md) · [Component property](component-property.md) · [Condition](condition.md) · [Design system](../design-system.md) · [Figma variable](../figma-variable.md) · [Instance](instance.md) · [Main component](main-component.md) · [Mode](mode.md) · [Nested component](nested-component.md) · [Sibling component](sibling-component.md) · [Slot](slot.md) · [Variation](variation.md) · [Versioning](versioning.md)

**Language & linguistic terms (1):** [Language](../../language-terms/linguistics/language.md)

</details>

### Further learning

* Design tools: [Create and use variants (Figma Learn)](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)

## Cited sources

1. "Figma places variants in a single container called a component set." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
2. "All variants within the component set should use the same properties and values, but each variant needs to be a unique combination of them." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
3. "When you add an instance with variants to a file, Figma will import every variant in that component set. Importing large component sets will impact Figma's speed and performance." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
4. "Define the different variations of a component, such as its different states, sizes, or colors." - Explore component properties, Figma Learn [https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
5. "For example, you can make a single button component with variants organized by properties like State (Default, Hover, Pressed), Theme (Dark, Light), and Size (Regular, Large)." - Variants, Sketch documentation [https://www.sketch.com/docs/components-and-styles/variants/](https://www.sketch.com/docs/components-and-styles/variants/)
6. "Use the size prop to control the size of the button." and "Use the variant prop to control the visual style of the button." and "Use the color prop to assign a specific color." - Button, Radix Themes [https://www.radix-ui.com/themes/docs/components/button](https://www.radix-ui.com/themes/docs/components/button)
7. "Every utility class in Tailwind can be applied conditionally by adding a variant to the beginning of the class name that describes the condition you want to target." - Hover, focus, and other states, Tailwind CSS [https://tailwindcss.com/docs/hover-focus-and-other-states](https://tailwindcss.com/docs/hover-focus-and-other-states)
8. "Icon property has True and False values." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
