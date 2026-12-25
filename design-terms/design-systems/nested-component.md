---
term: Nested component
slug: nested-component
aliases:
  - nested components
  - nested instance
  - nested instances
tags:
  - design-system
level: intermediate
depth: core
summary: "A nested component is any standalone component that is currently being used within a composed component."
tool_names:
  figma: Nested instance
related:
  - composed-component
  - child-component
  - parent-component
  - component
child_of: component
contrasts_with:
  - child-component
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Explore component properties: expose nested instances (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties
    type: design-tool
license: CC-BY-4.0
---

# Nested component

## Definition

A nested component is any standalone component that is currently being used within a composed component.

Standalone means it works without the others. A [composed component](composed-component.md) is one that is built from other parts. So "nested" only tells you where a [component](../component.md) is right now, not what it is. The same button is nested when it sits in a pop-up window, and it is just a button when it sits on a page.

A nested component is different from a [child component](child-component.md). A child is created with the sole purpose of being placed within its [parent](parent-component.md).

### Why it matters in design systems

You have probably seen a small "x" that closes a window, and the same "x" that clears a search box. A team doesn't need to design it twice. It can put the one it already has inside both.

Nesting is how a system stays small. It also tells you where to make a change. A nested component keeps its own settings and its own styling, so if every close button should be rounder, you change the button, and every place where it is nested can follow.

The cost is weight. In Figma, a component brings all of its [variants](variant.md) with it, which are the versions you can choose from.<sup>1</sup> If a button has 100 variants, a table row with one small button in it brings all 100 along. Check what is inside a component before you nest it many times.

### Example

In Future Friendly UI, Sam Gordashko's [design system](../design-system.md), `form-number-field` is a box for typing a number, with a minus and a plus beside it. The minus and the plus are both the system's icon-only button, placed inside the field. In the field's layers, the named pieces inside it, they are called `decrement` and `increment`, for the job they do there.

They are nested because the icon-only button has a life of its own. It also closes a pop-up window, for example, or sits alone on a page. Each one also keeps its own [state](interaction-state.md), so when the number reaches its limit, the plus can be switched off while the minus still works.

### Also called

Figma: nested instance, because what you place inside is an [instance](instance.md), a linked copy. There it means an instance inside another component, so a child component placed this way is a nested instance too. You can "expose" a nested instance, which shows its properties together with the properties of the component around it.<sup>2</sup>

***

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Composed component](composed-component.md) · [Design system](../design-system.md) · [Instance](instance.md) · [Interaction state](interaction-state.md) · [Parent component](parent-component.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Explore component properties: expose nested instances (Figma Learn)](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)

### Sources

1. "When you add an instance with variants to a file, Figma will import every variant in that component set." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
2. "Expose specific nested instances to reveal their component properties alongside those of the top-level instance." - Explore component properties, Figma Learn [https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
