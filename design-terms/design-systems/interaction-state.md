---
term: Interaction state
slug: interaction-state
aliases:
  - interaction states
  - interactive state
  - component state
  - button state
tags:
  - design-system
level: foundational
depth: deep
summary: "Interaction states are temporary changes to a component triggered by user input that provide feedback."
related:
  - component
  - selection-state
  - validation-state
  - accessibility
  - component-specific-token
child_of: component
contrasts_with:
  - selection-state
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Pseudo-classes (MDN Web Docs)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes
    type: code
  - title: "Button States: Communicate Interaction (Nielsen Norman Group)"
    url: https://www.nngroup.com/articles/button-states-communicate-interaction/
    type: authority
license: CC-BY-4.0
---

# Interaction state

## Definition

Interaction states are temporary changes to a component triggered by user input that provide feedback.

User input is what a person does, such as moving a mouse over something, tapping it, or reaching it with the keyboard. An AI agent, software that does tasks for someone, can do the same. A [component](../component.md) is a reusable piece of an interface, such as a button, and a state is how that component looks because a condition has changed. Two other kinds of state can be on at the same time. A [selection state](selection-state.md) shows a choice that stays, such as a switch that is on. A [validation state](validation-state.md) shows whether the information someone entered passed a check.

### Why it matters in design systems

You press a button and nothing seems to happen, so you press it again. Was it broken, or was it working on it? States answer that question. A button that changes when you point at it, press it or wait for it is telling you that it noticed.

In a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, every state is a set of design decisions: a background colour, a text colour, perhaps a shadow. Someone has to make those decisions for each state, or the code gets whatever the browser does by itself. Many systems write them down as [component-specific tokens](../design-tokens/component-specific-token.md), which are names that tell a developer where and when to use a design decision. The state is the "when" in that name.

What the interaction does decides which states are possible. A button that sends a form may need a state for waiting. A link that only opens a page may not.

### Example

These are the states of the strong neutral button in Future Friendly UI, Sam Gordashko's design system, with its background colour in the light [theme](../theme.md), one set of styling decisions. The full name of the first token is `action.button.neutral.strong.rest.root.background-color`.

| State | What is happening | Background |
| --- | --- | --- |
| `rest` | Nothing yet. Nobody is pointing at it or pressing it | `#1c1e31`, a very dark blue-grey |
| `hover` | The pointer is over it | `#202020`, a very dark grey |
| `active` | It is being held down | `#202020`, the same as `hover` |
| `loading` | It was pressed and is waiting for a result | `#202020`, the same as `hover` |
| `inactive` | It cannot be used yet, but you can still reach it with the keyboard and find out why | `#1c1e31`, the same as `rest` |
| `disabled` | It cannot be used, and the keyboard skips it | `#e0e0e0`, a light grey |

`hover` and `active` come from the person and end when the action ends. `rest` is what is left when nothing is happening. The last three are usually set by the product, for example while an account is locked, and stay until the product changes them. They sit in the same list because they answer the same question: what can I do with this right now?

Some states share a colour here, and each still has its own token. If the team later wants `active` to look different from `hover`, they change one value and no names.

### The state matrix

Interaction, selection and validation states can and often do happen at the same time. You can point at a switch that is already on. A state matrix is a grid where the kinds of state cross each other, so you can see every combination that needs a design. It breaks a big problem into smaller ones.

| Interaction state | Off | On |
| --- | --- | --- |
| `rest` | off, nothing happening | on, nothing happening |
| `hover` | off, pointer over it | on, pointer over it |
| `active` | off, held down | on, held down |

Give each kind of state its own [component property](component-property.md), which is a setting on the component. The other way is one long list, such as "hover selected, hover not selected", and it gets longer with every state you add. State matrix is Sam Gordashko's own general term for the combination of states. It is not a feature of a design tool.

Not every square in the grid is real. A disabled menu cannot be open, so nobody has to design that one.

### Also called

You may also read component states, button states or interactive states. IBM's Carbon uses "interactive states" for a wider group that includes error and warning,<sup>1</sup> which this glossary calls validation states. In CSS, the language that styles web pages, a state is often reached with a pseudo-class, a keyword such as `:hover` that picks out an element in a specific state.<sup>2</sup>

The names of the states vary more than the name of the group:

| In this example | You may also see | What to know |
| --- | --- | --- |
| `rest` | default, enabled | Nielsen Norman Group says enabled, and notes that it is sometimes called default.<sup>3</sup> "Default" can be wrong, because some components start out inactive |
| `active` | pressed | CSS uses `:active` while something is being activated,<sup>4</sup> and other teams call that moment pressed.<sup>5</sup> In Future Friendly UI, `pressed` is saved for a toggle button that is switched on |
| `inactive` | disabled | The Web Content Accessibility Guidelines use inactive for a control that cannot be used, and give a disabled one as the example.<sup>6</sup> That is a wider meaning than `inactive` has in this example |

If the framework your developers use, the ready-made code they build on, already says "default", using the same word is fine. Keep it for that one meaning.

### Common mistake

Putting focus in the same list as the other states: rest, hover, focused, pressed, disabled. Focus means that the keyboard is on this component right now, and a focus indicator is the visible outline that shows it. Someone can press Tab to reach a button while their mouse is sitting on top of it, so it is focused and hovered together. You can press it while it is focused too. If focus is one more item in the list, you can only choose one of them.

A way around it is to make focus a separate on or off setting, so it combines with the others. That is closer to code, where `:focus-visible` applies whenever the browser decides that focus should be shown.<sup>7</sup> The web's accessibility standard requires, at Level AA, that the focus indicator can be seen, and [Accessibility](accessibility.md), the page about making things that people with disabilities can use, has the details.

### In practice

* **Ask which states are real.** Before you name anything, sit down with the people who build the component and ask what it can do. You will find states you missed, and a few you can drop.
* **Choose a word and use it everywhere.** "Hover", "hovered" and "hovering" in three components are three names for one thing. Whatever your words are, write them down so you can stay consistent.
* **Think twice before you disable something.** In HTML, the language web pages are written in, the `disabled` attribute, a setting written in the code, means the control cannot be focused.<sup>8</sup> W3C's guide for people who build components warns that people who use a screen reader, software that reads the screen aloud, are then far less likely to discover it.<sup>9</sup> When someone needs to know why a button is not available, let them reach it.

***

### Related terms and mentions

[Accessibility](accessibility.md) · [Component](../component.md) · [Component property](component-property.md) · [Component-specific token](../design-tokens/component-specific-token.md) · [Composite token](../design-tokens/composite-token.md) · [Controlled vocabulary](../design-tokens/controlled-vocabulary.md) · [Design system](../design-system.md) · [Handoff](handoff.md) · [Naming convention](../design-tokens/naming-convention.md) · [Naming pattern](../design-tokens/naming-pattern.md) · [Nested component](nested-component.md) · [Selection state](selection-state.md) · [Sibling component](sibling-component.md) · [Theme](../theme.md) · [Validation state](validation-state.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Code & specs: [Pseudo-classes (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes)
* Foundations: [Button States: Communicate Interaction (Nielsen Norman Group)](https://www.nngroup.com/articles/button-states-communicate-interaction/)

### Sources

1. "The text input and text area have multiple interactive states: enabled, active, focus, error, warning, disabled, skeleton, and read-only." - Text input usage, IBM Carbon Design System [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
2. "A CSS pseudo-class is a keyword added to a selector that lets you select elements based on information that lies outside of the document tree, such as a specific state of the selected element(s)." - Pseudo-classes, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes)
3. "The enabled state, also sometimes called the default state, indicates that the button can be pressed or otherwise interacted with." - Button States: Communicate Interaction, Nielsen Norman Group [https://www.nngroup.com/articles/button-states-communicate-interaction/](https://www.nngroup.com/articles/button-states-communicate-interaction/)
4. "The :active CSS pseudo-class represents an element (such as a button) that is being activated by the user." - :active, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:active](https://developer.mozilla.org/en-US/docs/Web/CSS/:active)
5. "The pressed state indicates that the user has tapped or clicked a button." - Button States: Communicate Interaction, Nielsen Norman Group [https://www.nngroup.com/articles/button-states-communicate-interaction/](https://www.nngroup.com/articles/button-states-communicate-interaction/)
6. "User Interface Components that are not available for user interaction (e.g., a disabled control in HTML) are not required to meet contrast requirements." and "An inactive user interface component is visible but not currently operable." - Understanding Success Criterion 1.4.3: Contrast (Minimum), W3C (an explanation, not a requirement) [https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
7. "The :focus-visible pseudo-class applies while an element matches the :focus pseudo-class and the UA (User Agent) determines via heuristics that the focus should be made evident on the element." - :focus-visible, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible)
8. "The Boolean disabled attribute, when present, makes the element not mutable, focusable, or even submitted with the form." - HTML attribute: disabled, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled)
9. "However, screen reader users are far less likely to discover disabled elements that are not focusable because moving focus is one of their primary methods of discovery." - Developing a Keyboard Interface, ARIA Authoring Practices Guide, W3C (advice) [https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
