---
term: Condition
slug: condition
aliases:
  - conditions
  - conditional state
  - conditional states
keywords:
  - conditions
  - conditional state
  - conditional states
tags:
  - design-system
level: intermediate
depth: core
summary: "Condition is a term used to describe the current state that an interactive component is in, which determines its visual presentation and behaviour."
related:
  - component
  - interaction-state
  - selection-state
  - validation-state
  - variation
  - naming-pattern
child_of: component
contrasts_with:
  - variation
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "State model, Spectrum Design Data (Adobe)"
    url: https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md
    type: code
license: CC-BY-4.0
---

# Condition

## Definition

Condition is a term used to describe the current state that an interactive component is in, which determines its visual presentation and behaviour.

A [component](../component.md) is a reusable piece of an interface, and an interactive one is something people can use, such as a button or a checkbox. Its visual presentation is how it looks. Condition is an umbrella term, a word that covers several smaller ideas. This glossary has a page for three of them.

* An [interaction state](interaction-state.md) shows what someone is doing right now, such as pointing at the component. Some design systems also list states that the product sets, such as disabled, here.
* A [selection state](selection-state.md) shows a choice that stays, such as a checkbox that is checked.
* A [validation state](validation-state.md) shows whether the information someone entered passed a check.

A condition is not the same as a [variation](variation.md), which is a way of setting up a component that someone picks when they make the page.

### Why it matters in design systems

Think of the box where you type your password. You point at it, and its border gets darker. You send the wrong password, and the border turns red. You point at it again. Now two things are true at the same moment, and somebody has to decide what the box looks like. Each of those things is a condition, something that is true about a component right now.

If a [design system](../design-system.md), the set of related systems that manage a team's design decisions, only plans for one kind, there are gaps. The hover look is designed and the error look is designed, and nobody has thought about both together. The developer has to guess.

Calling all of them conditions helps a team ask the whole question before anyone builds: what can be true about this component, and what can be true at the same time? Then each answer, and each pair, can get a design of its own.

### How teams do it

Design systems and tools don't agree on how much the word covers.

| Who | What a condition is |
| --- | --- |
| [Spectrum](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md), by Adobe, in the draft rules for its design data | The reason a component looks different from its starting look. Once it has a name, it is called a state<sup>1</sup> |
| [React Spectrum](https://react-spectrum.adobe.com/styling), Adobe's library of code | Wider. A style can depend on a state such as hover, and also on the size of the screen or on the variant<sup>2</sup> |
| [Panda CSS](https://panda-css.com/docs/styling/conditional-styles), a tool for styling web pages | Wider too. It counts the width of the screen, a state such as hover, and extra information written in the code<sup>3</sup> |
| [Figma](https://help.figma.com/hc/en-us/articles/15253220891799-Multiple-actions-and-conditionals), a design tool, in its prototypes (designs you can click through) | A test. If it is met, the prototype does something<sup>4</sup> |

### Future friendly approach to conditions

**Ask what is true right now, and give each kind of answer its own place.** A condition tells the system when a design decision should be used. A red border, for example, is for when the information is wrong.

These are from Future Friendly UI, Sam Gordashko's design system.

| Kind of condition | The question it answers | Examples |
| --- | --- | --- |
| Selection state | Is it chosen? | A checkbox can be `checked`, `unchecked` or `indeterminate` (only part of a group is chosen) |
| Validation state | Did it pass the check? | An input, a box you type in, can be `invalid` |
| Interaction state | What is happening to it? | `rest` (nothing), `hover` (a pointer is over it), `active` (it is being pressed), `disabled` (it can't be used) |

In a [naming pattern](../design-tokens/naming-pattern.md), the order of the parts in a name, the condition can have a place of its own, after the variation. When two are true together, we write the validation state first, then the selection state, and the interaction state last. Think of a select menu, a field that opens a list to choose from, that failed its check and is open. `open` is a selection state too, because it stays until the list is closed. `invalid` comes before it, because the menu can close and the field is still invalid.

* `form.checkbox.checked.hover.root.background-color` is the background of a checkbox that is checked, while a pointer is over it.
* `form.input.invalid.hover.input-group.border` is the border of an input that failed a check, while a pointer is over it.
* `form.input.hover.input-group.border` has only one condition. No check has failed, so there is nothing to say about it.

Another order can work too. Pick one, write it down and use it every time.

To try this with a component of your own, start here.

* **List what can be true.** Go through the three questions in the table. For many components, the answer to one or two of them is "that never happens here".
* **Look for the pairs.** Which conditions can happen together? A grid helps, and [Interaction state](interaction-state.md) has an example of one.
* **Ask who changes it.** If the component changes by itself, or because someone is using it, it is a condition. If a person picks it once, when they make the page, it is a [variation](variation.md).

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* State: the word in [Spectrum](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md), by Adobe, for a condition that has a name

### Related terms and mentions

<details>

<summary>To plan every look: what can be true at the same time? (4)</summary>

* [Design system](../design-system.md): if its team draws only one condition at a time, a developer has to guess what two together look like
* [Interaction state](interaction-state.md): how a component looks while somebody points at it or presses it. It is the condition teams think of first, and others can be true with it
* [Selection state](selection-state.md): a choice that stays. A checkbox is still checked while a pointer is over it, so that pair needs a look
* [Validation state](validation-state.md): the result of a check. A field that failed its check can still be pointed at and typed in

</details>

<details>

<summary>To name a condition: is it one, or something else? (3)</summary>

* [Naming pattern](../design-tokens/naming-pattern.md): the order of the parts in a name. A condition can come after the variation, as `hover` does in `danger.strong.hover`
* [Variant](variant.md): one version of a component in a design tool. Tailwind CSS, a set of ready-made styles, uses the same word for a condition written in front of a style
* [Variation](variation.md): a way of setting up a component that somebody picks when they make the page. A condition changes while the component is used

</details>

<details>

<summary>Backlinks: 8 pages that link to Condition</summary>

**Design systems (7):** [Component](../component.md) · [Design system](../design-system.md) · [Interaction state](interaction-state.md) · [Selection state](selection-state.md) · [Validation state](validation-state.md) · [Variant](variant.md) · [Variation](variation.md)

**Design tokens (1):** [Naming pattern](../design-tokens/naming-pattern.md)

</details>

### Further learning

* Code & specs: [State model, Spectrum Design Data (Adobe)](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md)

## Cited sources

1. "A component state is a named condition under which a component's visual presentation differs from its baseline." - State model, Spectrum Design Data (Adobe), a draft specification [https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md)
2. "Define conditional values such as media queries, UI states (e.g. hover, press), and style variants as objects." - Styling, React Spectrum (Adobe) [https://react-spectrum.adobe.com/styling](https://react-spectrum.adobe.com/styling)
3. "you might need to apply specific changes depending on a specific condition, whether it's based on breakpoint, css pseudo state, media query or custom data attributes" - Conditional Styles, Panda CSS [https://panda-css.com/docs/styling/conditional-styles](https://panda-css.com/docs/styling/conditional-styles)
4. "Check if a condition is met before performing an action by using an if/else conditional statement" - Multiple actions and conditionals, Figma Learn [https://help.figma.com/hc/en-us/articles/15253220891799-Multiple-actions-and-conditionals](https://help.figma.com/hc/en-us/articles/15253220891799-Multiple-actions-and-conditionals)
