---
term: Slot
slug: slot
aliases:
  - slots
  - slot property
  - component slot
  - content slot
keywords:
  - slots
  - slot property
  - component slot
  - content slot
  - slot element
tags:
  - design-system
level: intermediate
depth: deep
summary: "A slot is a placeholder box inside a component where you can put whatever you need."
tool_names:
  figma: Slot
  html: slot element
related:
  - component
  - component-property
  - instance
  - main-component
  - variant
child_of: component-property
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Create and use slots to build flexible components (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma
    type: design-tool
  - title: "The slot element (MDN Web Docs)"
    url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot
    type: code
  - title: "Slots in Design Systems (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/slots-in-design-systems
    type: authority
license: CC-BY-4.0
---

# Slot

## Definition

A slot is a placeholder box inside a component where you can put whatever you need.

The rest of the [component](../component.md) stays as it was designed, and only the inside of the box is open. In Figma, a slot is one type of [component property](component-property.md), the settings you are allowed to change on a component. You fill it on an [instance](instance.md), a linked copy of the component, and the copy stays linked.<sup>1</sup>

Some code libraries use the word slot for something else, such as a part of the component that a developer can replace.

### Why it matters in design systems

Look at the cards on a shopping site and the cards on a news site. The outside is often the same, with the same corners and the same [spacing](../design-tokens/spacing.md), and what is inside is different every time. A slot is an open space inside a [component](../component.md), a reusable piece of the interface such as that card. It is how one component can do both.

Without slots, a team has to guess what people will need. A list with three items and a list with four items need two different [variants](variant.md), which are versions of the same component, or a row of hidden items to switch on. If your content is not one of the choices, you may break the link to the original and lose its updates. With a slot you can add as many items as you need, and the component does not have to change.

That freedom has a cost. The component can suggest what goes inside, but there may be nothing to stop someone from putting in something else. In Figma you can set how many layers (the pieces of a design) a slot should hold, and that limit is there to guide people rather than restrict them.<sup>2</sup> So a team still needs to write the rules down where people will see them.

### How teams do it

These tools and code libraries don't all mean the same thing by slot, and some use another word for the same idea.

| Who | Its word | What it means there |
| --- | --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties), a design tool | Slot | An area in a component where you can add, edit and rearrange content<sup>3</sup> |
| [Angular](https://angular.dev/guide/components/content-projection), a set of code for building interfaces | `<ng-content>` | The same idea with another name. It marks where the content should go<sup>4</sup> |
| [Svelte](https://svelte.dev/docs/svelte/snippet), another set of code for building interfaces | Snippet | Pieces of content you hand to a component. They replace slots, which Svelte no longer recommends<sup>5</sup> |
| [Material UI](https://mui.com/material-ui/customization/overriding-component-structure/), a library of code components | Slot | A part the component is built from.<sup>6</sup> A developer can replace the part with another one |
| [Radix Primitives](https://www.radix-ui.com/primitives/docs/utilities/slot), a library of code components | Slot | A helper that passes its own settings on to the element inside it<sup>7</sup> |

If a developer and a designer both say "slot", check whether they mean an open space for content or a part that can be replaced.

### Common mistake

Using a slot for everything. A slot is a good place for content that is designed somewhere else. It is a poor place for something the component has to style. Say the icon in a button should turn blue when the button turns blue. If the icon is in a slot and you swap it for another one, the new icon may keep its old colour when you switch the button to a different variant. Figma also says that component properties can't be applied to layers inside a slot.<sup>8</sup> Use an instance swap property for the icon. It changes which icon is shown and leaves the styling to the component.

### Future friendly approach to slots

**Use a slot when you can't know ahead of time what, or how much, will go inside.** The `form-radio-group` component in Future Friendly UI, Sam Gordashko's [design system](../design-system.md), is a set of choices where you can pick one. It has a slot called `group`. A question with two answers and a question with six answers use the same component. The designer adds or removes the choices inside the slot, and the title, the help text and the spacing stay the same.

`button-neutral` has a slot and also a separate spot for its icon. Its slot, `slot-start`, is for other content. The icon before the label is kept out of the slot and has its own property that swaps one icon for another, so the button can go on deciding the icon's colour.

To try slots in your own components, start here.

* **Use one for repeating items and open content.** Lists, groups of checkboxes, cards and tables are good candidates.
* **Suggest what belongs inside.** In Figma you can set preferred instances for a slot, so people start from a short list and not from the whole library.
* **Say the rules in the component's description.** Slots are new in Figma, and some plugins and AI agents may not be able to read what is inside one. Write down what is allowed and what must always be there, such as at least two choices.

***

### Also called

Figma: slot, or slot property · HTML (the code that gives a web page its structure): the `<slot>` element, a placeholder inside a custom-made element that you fill with your own code<sup>9</sup> · Vue: slot.<sup>10</sup> In React the usual way is a prop called `children`, which the React documentation describes as a "hole" that can be "filled in".<sup>11</sup>

The way you write it is different in each one, but the goal is the same.<sup>12</sup>

### Related terms and mentions

[Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Component](../component.md) · [Component library](component-library.md) · [Component property](component-property.md) · [Design system](../design-system.md) · [Instance](instance.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Main component](main-component.md) · [Spacing](../design-tokens/spacing.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Create and use slots to build flexible components (Figma Learn)](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
* Code & specs: [The slot element (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot)
* Foundations: [Slots in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/slots-in-design-systems)

### Sources

1. "Slots, a type of component property, are flexible areas placed inside main components that let you freely add, resize, and arrange content within an instance without having to detach it." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
2. "Layer count limits are designed to guide your team, not restrict them." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
3. "Create a flexible area in a component where you can add, edit, and rearrange content." - Explore component properties, Figma Learn [https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
4. "You can use the `<ng-content>` element as a placeholder to mark where content should go" - Content projection with ng-content, Angular [https://angular.dev/guide/components/content-projection](https://angular.dev/guide/components/content-projection)
5. "Snippets are more powerful and flexible, and so slots have been deprecated in Svelte 5." - Snippets, Svelte documentation [https://svelte.dev/docs/svelte/snippet](https://svelte.dev/docs/svelte/snippet)
6. "A component's structure is determined by the elements that fill that component's slots." and "Use the slots prop to replace a component's interior slots." - Overriding component structure, Material UI [https://mui.com/material-ui/customization/overriding-component-structure/](https://mui.com/material-ui/customization/overriding-component-structure/)
7. "Merges its props onto its immediate child." - Slot, Radix Primitives [https://www.radix-ui.com/primitives/docs/utilities/slot](https://www.radix-ui.com/primitives/docs/utilities/slot)
8. "Component properties cannot be applied to layers from inside a slot." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
9. "The `<slot>` HTML element is a placeholder inside a Web Component that you can fill with your own markup when the component is used." - The slot element, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot)
10. "The `<slot>` element is a slot outlet that indicates where the parent-provided slot content should be rendered." - Slots, Vue.js documentation [https://vuejs.org/guide/components/slots.html](https://vuejs.org/guide/components/slots.html)
11. "You can think of a component with a children prop as having a “hole” that can be “filled in” by its parent components with arbitrary JSX." - Passing Props to a Component, React [https://react.dev/learn/passing-props-to-a-component](https://react.dev/learn/passing-props-to-a-component)
12. "Different platforms (like iOS and Android) and frameworks (like React, Web Components and Vue) use different syntax to accomplish the same goals." - Slots in Design Systems, Nathan Curtis [https://nathanacurtis.substack.com/p/slots-in-design-systems](https://nathanacurtis.substack.com/p/slots-in-design-systems)
