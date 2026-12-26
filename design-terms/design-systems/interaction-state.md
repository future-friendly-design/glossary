---
term: Interaction state
slug: interaction-state
aliases:
  - interaction states
  - interactive state
  - component state
  - button state
keywords:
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
  - condition
  - component
  - selection-state
  - validation-state
  - accessibility
  - component-specific-token
child_of: condition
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

User input is what a person does, such as moving a mouse over something, tapping it, or reaching it with the keyboard. An AI agent, software that does tasks for someone, can do the same. A [component](../component.md) is a reusable piece of an interface, such as a button, and a state is how that component looks because a [condition](condition.md) has changed. Some design systems also put states that the product sets, such as disabled, in the same group. Two other kinds of state can be on at the same time. A [selection state](selection-state.md) shows a choice that stays, such as a switch that is on. A [validation state](validation-state.md) shows whether the information someone entered passed a check.

### Why it matters in design systems

You press a button and nothing seems to happen, so you press it again. Was it broken, or was it working on it? An interaction state answers that question. It is how a component, such as a button, looks while someone points at it, presses it or reaches it with the keyboard. A button that changes when you do one of those things is telling you that it noticed.

In a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, every state is a set of design decisions: a background colour, a text colour, perhaps a shadow. If nobody makes those decisions for a state, the developer has to guess, or the code gets whatever the browser does by itself. Then the same button can react one way in one product and another way in the next.

When the states are designed and named, everyone builds the same reaction. Some systems write them down as [component-specific tokens](../design-tokens/component-specific-token.md), which are names that tell a developer where and when to use a design decision. The state is the "when" in that name.

What the interaction does decides which states are possible. A button that sends a form may need a state for waiting. A link that only opens a page may not.

### How teams do it

These published design systems use different words for the same moments. They also draw the line around "interaction state" in different places.

| Design system | Nobody is touching it | It is being held down | Where disabled goes |
| --- | --- | --- | --- |
| [Spectrum](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md), by Adobe | `default` | `down`<sup>1</sup> | In another group. Interaction states end when the interaction ends.<sup>2</sup> Disabled and selected are settings on the component, and stay until someone changes them<sup>3</sup> |
| [eBay](https://playbook.ebay.com/foundations/interaction-states) | Enabled | Press<sup>4</sup> | In the same list, and so is selected<sup>5</sup> |
| [Visa](https://design.visa.com/base-elements/states/usage/) | Default | Pressed<sup>6</sup> | In the same list, and so is error<sup>7</sup> |
| [Atlassian](https://atlassian.design/foundations/color) | No word. The name of the colour stops before the state<sup>8</sup> | `pressed`<sup>9</sup> | In the same list, and so is selected<sup>10</sup> |

Teams also handle a button that cannot be used in different ways. The [GOV.UK Design System](https://design-system.service.gov.uk/components/button/) advises people to avoid disabled buttons if possible.<sup>11</sup> [Primer](https://primer.style/product/components/button/guidelines/), by GitHub, has an inactive button as an alternative. It looks muted, and it can still respond, for example with a message that explains why it does not work.<sup>12</sup>

### Common mistake

Putting focus in the same list as the other states: rest, hover, focused, pressed, disabled. Focus means that the keyboard is on this component right now, and a focus indicator is the visible outline that shows it. Someone can press Tab to reach a button while their mouse is sitting on top of it, so it is focused and hovered together. You can press it while it is focused too. If focus is one more item in the list, you can only choose one of them.

A way around it is to make focus a separate on or off setting, so it combines with the others. That is closer to code, where `:focus-visible` applies whenever the browser decides that focus should be shown.<sup>13</sup> The web's accessibility standard requires, at Level AA, that the focus indicator can be seen, and [Accessibility](accessibility.md), the page about making things that people with disabilities can use, has the details.

### Future friendly approach to interaction states

**Give each kind of state a setting of its own, and use a grid to see how they combine.** Interaction, selection and validation states can and often do happen at the same time. You can point at a switch that is already on. We call the grid a state matrix. The kinds of state cross each other in it, so you can see every combination that needs a design. It breaks a big problem into smaller ones.

| Interaction state | Off | On |
| --- | --- | --- |
| `rest` | off, nothing happening | on, nothing happening |
| `hover` | off, pointer over it | on, pointer over it |
| `active` | off, held down | on, held down |

Not every square in the grid is real. A disabled menu cannot be open, so nobody has to design that one. State matrix is Sam Gordashko's own general term for the combination of states. It is not a feature of a design tool.

In a design file, each kind of state can be its own [component property](component-property.md), which is a setting on the component. The other way is one long list, such as "hover selected, hover not selected", and it gets longer with every state you add.

These are the states of the strong neutral button in Future Friendly UI, Sam Gordashko's design system, with its background colour in the `future-friendly-ui` brand and the light [theme](../theme.md), one set of styling decisions. The full name of the first token is `action.button.neutral.strong.rest.root.background-color`.

| State | What is happening | Background |
| --- | --- | --- |
| `rest` | Nothing yet. Nobody is pointing at it or pressing it | `#1c1e31`, a very dark blue-grey |
| `hover` | The pointer is over it | `#202020`, a very dark grey |
| `active` | It is being held down | `#202020`, the same as `hover` |
| `loading` | It was pressed and is waiting for a result | `#202020`, the same as `hover` |
| `inactive` | It cannot be used yet, but you can still reach it with the keyboard and find out why | `#1c1e31`, the same as `rest` |
| `disabled` | It cannot be used, and the keyboard skips it | `#e0e0e0`, a light grey |

`hover` and `active` come from the person and end when the action ends. `rest` is what is left when nothing is happening. The last three are usually set by the product, for example while an account is locked, and stay until the product changes them. We keep them in the same list because they answer the same question: what can I do with this right now?

Some states share a colour here, and each still has its own token. If the team later wants `active` to look different from `hover`, they change one value and no names.

If you want to try this with your own components, start here.

* **Ask which states are real.** Before you name anything, sit down with the people who build the component and ask what it can do. You will find states you missed, and a few you can drop.
* **Choose a word and use it everywhere.** "Hover", "hovered" and "hovering" in three components are three names for one thing. Whatever your words are, write them down so you can stay consistent.
* **Pick a word for "nothing is happening".** We use `rest`, because "default" can be wrong. Some components start out inactive. If the framework your developers use, the ready-made code they build on, already says "default", using the same word is fine. Keep it for that one meaning.
* **Keep "pressed" for one job.** In Future Friendly UI, `pressed` is saved for a toggle button that is switched on, and `active` is the moment a button is held down. If another set of words suits your team, use it.
* **Think twice before you disable something.** In HTML, the language web pages are written in, the `disabled` attribute, a setting written in the code, means the control cannot be focused.<sup>14</sup> W3C's guide for people who build components warns that people who use a screen reader, software that reads the screen aloud, are then far less likely to discover it.<sup>15</sup> When someone needs to know why a button is not available, let them reach it.

***

### Also called

You may also read component states, button states or interactive states. IBM's [Carbon](https://carbondesignsystem.com/components/text-input/usage/) uses "interactive states" for a wider group that includes error and warning,<sup>16</sup> which this glossary calls validation states. Some people also say component state for any kind of [condition](condition.md), including a choice that stays or the result of a check. In CSS, the language that styles web pages, a state is often reached with a pseudo-class, a keyword such as `:hover` that picks out an element in a specific state.<sup>17</sup>

The names of the states vary more than the name of the group:

| The moment | You may see | What to know |
| --- | --- | --- |
| Nobody is touching it | rest, default, enabled | [Nielsen Norman Group](https://www.nngroup.com/articles/button-states-communicate-interaction/) says enabled, and notes that it is sometimes called default<sup>18</sup> |
| It is being held down | active, pressed, down | CSS uses `:active` while something is being activated,<sup>19</sup> and Nielsen Norman Group calls that moment pressed<sup>20</sup> |
| It cannot be used | disabled, inactive | The Web Content Accessibility Guidelines use inactive for a control that cannot be used, and give a disabled one as the example.<sup>21</sup> The inactive button in [Primer](https://primer.style/product/components/button/guidelines/), by GitHub, is a narrower idea, because it can still respond<sup>22</sup> |

### Related terms and mentions

[Accessibility](accessibility.md) · [Component](../component.md) · [Component property](component-property.md) · [Component-specific token](../design-tokens/component-specific-token.md) · [Composite token](../design-tokens/composite-token.md) · [Condition](condition.md) · [Controlled vocabulary](../design-tokens/controlled-vocabulary.md) · [Design system](../design-system.md) · [Handoff](handoff.md) · [Naming convention](../design-tokens/naming-convention.md) · [Naming pattern](../design-tokens/naming-pattern.md) · [Nested component](nested-component.md) · [Selection state](selection-state.md) · [Sibling component](sibling-component.md) · [Theme](../theme.md) · [Validation state](validation-state.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Code & specs: [Pseudo-classes (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes)
* Foundations: [Button States: Communicate Interaction (Nielsen Norman Group)](https://www.nngroup.com/articles/button-states-communicate-interaction/)

### Sources

1. "No special state; baseline component appearance." and "Pointer button or activation key is currently held down." - State model, Spectrum Design Data (Adobe), a draft specification, on `default` and `down` [https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md)
2. "set by runtime user interaction (hover, focus, pressed)." and "The state is transient and is cleared when the interaction ends." - State model, Spectrum Design Data (Adobe), a draft specification [https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md)
3. "set by a persistent component API property (e.g. isDisabled, isSelected)." - State model, Spectrum Design Data (Adobe), a draft specification [https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md](https://github.com/adobe/spectrum-design-data/blob/main/packages/design-data-spec/spec/state-model.md)
4. "The enabled state indicates an interactive component." and "The press state indicates a tap or click is occurring." - Interaction states, eBay Playbook [https://playbook.ebay.com/foundations/interaction-states](https://playbook.ebay.com/foundations/interaction-states)
5. "The disabled state indicates a component isn’t interactive." and "The selected state indicates a static choice." - Interaction states, eBay Playbook [https://playbook.ebay.com/foundations/interaction-states](https://playbook.ebay.com/foundations/interaction-states)
6. "The default, enabled state for all interactive elements and components." and "The temporary state indicating a component is being tapped, clicked with a mouse, or triggered with a keyboard." - States, Visa Product Design System, on default and pressed [https://design.visa.com/base-elements/states/usage/](https://design.visa.com/base-elements/states/usage/)
7. "The inactive state of a component, indicating the action is not available and can’t be interacted with." and "State that uses color and an icon with text to indicate an error and provide user guidance." - States, Visa Product Design System, on disabled and error [https://design.visa.com/base-elements/states/usage/](https://design.visa.com/base-elements/states/usage/)
8. "Not every token has a modifier. For example, color.text is our default body text color." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
9. "Hovered and pressed states are temporary." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
10. "Use hovered, pressed, selected, focused, or disabled tokens to create visual changes related to interaction states." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
11. "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." - Button, GOV.UK Design System (advice) [https://design-system.service.gov.uk/components/button/](https://design-system.service.gov.uk/components/button/)
12. "An inactive Button is an accessible alternative to a disabled Button." and "Unlike a disabled Button, an inactive Button can respond to user input." - Button guidelines, Primer (GitHub) (advice) [https://primer.style/product/components/button/guidelines/](https://primer.style/product/components/button/guidelines/)
13. "The :focus-visible pseudo-class applies while an element matches the :focus pseudo-class and the UA (User Agent) determines via heuristics that the focus should be made evident on the element." - :focus-visible, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible)
14. "The Boolean disabled attribute, when present, makes the element not mutable, focusable, or even submitted with the form." - HTML attribute: disabled, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled)
15. "However, screen reader users are far less likely to discover disabled elements that are not focusable because moving focus is one of their primary methods of discovery." - Developing a Keyboard Interface, ARIA Authoring Practices Guide, W3C (advice) [https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
16. "The text input and text area have multiple interactive states: enabled, active, focus, error, warning, disabled, skeleton, and read-only." - Text input usage, IBM Carbon Design System [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
17. "A CSS pseudo-class is a keyword added to a selector that lets you select elements based on information that lies outside of the document tree, such as a specific state of the selected element(s)." - Pseudo-classes, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes)
18. "The enabled state, also sometimes called the default state, indicates that the button can be pressed or otherwise interacted with." - Button States: Communicate Interaction, Nielsen Norman Group [https://www.nngroup.com/articles/button-states-communicate-interaction/](https://www.nngroup.com/articles/button-states-communicate-interaction/)
19. "The :active CSS pseudo-class represents an element (such as a button) that is being activated by the user." - :active, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:active](https://developer.mozilla.org/en-US/docs/Web/CSS/:active)
20. "The pressed state indicates that the user has tapped or clicked a button." - Button States: Communicate Interaction, Nielsen Norman Group [https://www.nngroup.com/articles/button-states-communicate-interaction/](https://www.nngroup.com/articles/button-states-communicate-interaction/)
21. "User Interface Components that are not available for user interaction (e.g., a disabled control in HTML) are not required to meet contrast requirements." and "An inactive user interface component is visible but not currently operable." - Understanding Success Criterion 1.4.3: Contrast (Minimum), W3C (an explanation, not a requirement) [https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
22. "Unlike a disabled Button, an inactive Button can respond to user input." - Button guidelines, Primer (GitHub) [https://primer.style/product/components/button/guidelines/](https://primer.style/product/components/button/guidelines/)
