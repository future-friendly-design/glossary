---
term: Variant
slug: variant
aliases:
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
  - component
  - component-property
  - main-component
  - instance
  - figma-variable
  - mode
  - sibling-component
child_of: component
contrasts_with:
  - figma-variable
  - mode
  - sibling-component
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

A [component](../component.md) is a reusable piece of a user interface, such as a button. Each variant has its own combination of choices, such as a small button that is switched off. A thing you can choose, such as the size, is a [component property](component-property.md), and each choice inside it, such as small or medium, is a value. Not every property makes variants. The ones that do are called variant properties. The set is a feature of design tools such as Figma.<sup>1</sup> When you place a copy of the component in a design, called an [instance](instance.md), you pick the variant you need.

### Why it matters in design systems

A button rarely looks only one way. It changes when you point at it, when you press it and when you can't use it yet. Without variants, each of those looks would be a separate component with its own name, and you would have to find the right one every time. With variants there is one button, and you choose.

Each variant has to be a unique combination of values,<sup>2</sup> so the number can grow by multiplying. If you make every combination, three choices for one property and six for another are eighteen variants. Add one more property with two choices and there are thirty-six. This matters because of what the design tool has to load. When you add an instance to a Figma file, Figma brings in every variant in the set, and a large set makes the file slower.<sup>3</sup>

### Example

This is the `button-neutral` component in Future Friendly UI, Sam Gordashko's [design system](../design-system.md). It has two properties that make variants.

| Property | Values | How many |
| --- | --- | --- |
| `emphasis` (how much it stands out) | `strong`, `standard`, `subtle` | 3 |
| `interaction-state` (what is happening to it) | `rest`, `hover`, `active`, `loading`, `inactive`, `disabled` | 6 |

Three times six is 18 variants. `strong` with `rest` (nobody is pointing at it or pressing it) is one of them, and `strong` with `hover` is another. The button can also show or hide an icon, but that property only turns a layer on or off, so it does not add to the count.

### Also called

Figma: variant · Penpot: variant, also defined as one unique combination of values.<sup>4</sup>

Two other uses are easy to mix up with this one.

* **Variation** is the idea, and variant is what a design tool calls the item in the set. A variation is an alternate configuration of a component for a specific use case, such as a button for deleting things. In Figma, that one variation can be several variants, one for each [state](interaction-state.md). It can also be a [separate component of the same family](sibling-component.md), and then it is not a variant any more.
* **`variant` in code** is often the name of a single property. In Material UI, a library of ready-made components for developers who use React, a common way of building interfaces, `variant` on a button only chooses between `text`, `contained` and `outlined`.<sup>5</sup> In Figma's sense, that is one property with three values.

A variant is not a [Figma variable](../figma-variable.md) either. A variable stores a value, such as a colour. A variant is a version of a component.

### Common mistake

Naming a property "variant". A developer asks for the name used in code, so the design file ends up with a variant property called variant, and one of its values is `danger`. Now nobody can tell which "variant" you mean. If the team wants to keep the word, add another word to it, such as "styling variant", so it still matches the code and people can still talk about it.

### In practice

* **Don't make variants for things that only appear or disappear.** If an icon is there or not there and nothing else changes, a true or false property does the job without adding variants. When the layout changes too, such as an icon that moves above the title once there is a description, make it a variant.
* **Start to question the set at about 25 variants.** That is a baseline, not a limit. For a simple button 25 is fine. A full table should have far fewer, because every layer inside is multiplied too.
* **Put the most used variant first.** In Figma, the one at the top left is the default. It is what people see in the preview and what they get when they add the component.

***

### Related terms and mentions

[Component](../component.md) · [Component property](component-property.md) · [Design system](../design-system.md) · [Figma variable](../figma-variable.md) · [Instance](instance.md) · [Interaction state](interaction-state.md) · [Main component](main-component.md) · [Mode](mode.md) · [Nested component](nested-component.md) · [Sibling component](sibling-component.md) · [Slot](slot.md) · [Versioning](versioning.md) · [Design systems](./)

### Further reading

* Design tools: [Create and use variants (Figma Learn)](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)

### Sources

1. "Figma places variants in a single container called a component set." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
2. "All variants within the component set should use the same properties and values, but each variant needs to be a unique combination of them." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
3. "When you add an instance with variants to a file, Figma will import every variant in that component set. Importing large component sets will impact Figma's speed and performance." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
4. "Each variant is simply one unique combination of values across all properties (for example, Color=Primary + Size=Small + State=Hover)." - Variants, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/variants/](https://help.penpot.app/user-guide/design-systems/variants/)
5. "The Button comes with three variants: text (default), contained, and outlined." - React Button component, Material UI [https://mui.com/material-ui/react-button/](https://mui.com/material-ui/react-button/)
