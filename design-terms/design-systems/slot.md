---
term: Slot
slug: slot
aliases:
  - slots
  - slot property
  - component slot
  - content slot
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

### Why it matters in design systems

Look at the cards on a shopping site and the cards on a news site. The outside is often the same, with the same corners and the same [spacing](../design-tokens/spacing.md), and what is inside is different every time. A slot is how one component can do both.

Before slots, a team had to guess what people would need. A list with three items and a list with four items needed two different [variants](variant.md), or a row of hidden items to switch on. If your content was not on the list, you broke the link to the original and lost its updates. With a slot you can add as many items as you need, and the component does not have to change.

That freedom has a cost. The component can suggest what goes inside, but there may be nothing to stop someone from putting in something else. In Figma you can set how many layers (the pieces of a design) a slot should hold, and that limit is there to guide people rather than restrict them.<sup>2</sup> So the rules still have to be written down where people will see them.

### Example

The `form-radio-group` component in Future Friendly UI, Sam Gordashko's [design system](../design-system.md), is a set of choices where you can pick one. It has a slot called `group`. A question with two answers and a question with six answers use the same component. The designer adds or removes the choices inside the slot, and the title, the help text and the spacing stay the same.

`button-neutral` has both kinds of space. Its slot, `slot-start`, is for other content. The icon before the label is kept out of the slot and has its own property that swaps one icon for another, so the button can go on deciding the icon's colour.

### Also called

Figma: slot, or slot property · HTML (the code that gives a web page its structure): the `<slot>` element, a placeholder inside a custom-made element that you fill with your own code<sup>3</sup> · Vue: slot.<sup>4</sup> In React the usual way is a prop called `children`, which the React documentation describes as a "hole" that can be "filled in".<sup>5</sup>

The way you write it is different in each one, but the goal is the same.<sup>6</sup>

### Common mistake

Using a slot for everything. A slot is a good place for content that is designed somewhere else. It is a poor place for something the component has to style. Say the icon in a button should turn blue when the button turns blue. If the icon is in a slot and you swap it for another one, the new icon may keep its old colour when you switch the button to a different variant. Figma also says that component properties can't be applied to layers inside a slot.<sup>7</sup> Use an instance swap property for the icon. It changes which icon is shown and leaves the styling to the component.

### In practice

* **Use one for repeating items and open content.** Lists, groups of checkboxes, cards and tables are good candidates.
* **Suggest what belongs inside.** In Figma you can set preferred instances for a slot, so people start from a short list and not from the whole library.
* **Say the rules in the component's description.** Slots are new in design tools, and some plugins and AI agents may not be able to read what is inside one. Write down what is allowed and what must always be there, such as at least two choices.

***

### Related terms and mentions

[Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Component](../component.md) · [Component library](component-library.md) · [Component property](component-property.md) · [Design system](../design-system.md) · [Instance](instance.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Main component](main-component.md) · [Spacing](../design-tokens/spacing.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Create and use slots to build flexible components (Figma Learn)](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
* Code & specs: [The slot element (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot)
* Foundations: [Slots in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/slots-in-design-systems)

### Sources

1. "Slots, a type of component property, are flexible areas placed inside main components that let you freely add, resize, and arrange content within an instance without having to detach it." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
2. "Layer count limits are designed to guide your team, not restrict them." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
3. "The `<slot>` HTML element is a placeholder inside a Web Component that you can fill with your own markup when the component is used." - The slot element, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot)
4. "The `<slot>` element is a slot outlet that indicates where the parent-provided slot content should be rendered." - Slots, Vue.js documentation [https://vuejs.org/guide/components/slots.html](https://vuejs.org/guide/components/slots.html)
5. "You can think of a component with a children prop as having a “hole” that can be “filled in” by its parent components with arbitrary JSX." - Passing Props to a Component, React [https://react.dev/learn/passing-props-to-a-component](https://react.dev/learn/passing-props-to-a-component)
6. "Different platforms (like iOS and Android) and frameworks (like React, Web Components and Vue) use different syntax to accomplish the same goals." - Slots in Design Systems, Nathan Curtis [https://nathanacurtis.substack.com/p/slots-in-design-systems](https://nathanacurtis.substack.com/p/slots-in-design-systems)
7. "Component properties cannot be applied to layers from inside a slot." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
