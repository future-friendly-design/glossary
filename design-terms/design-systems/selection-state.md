---
term: Selection state
slug: selection-state
aliases:
  - selection states
  - selected state
  - checked state
tags:
  - design-system
level: foundational
depth: deep
summary: "Selection states define styling changes due to persistent behaviours that require state management between interactions."
related:
  - component
  - interaction-state
  - validation-state
  - accessibility
child_of: component
contrasts_with:
  - interaction-state
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "States and properties (WAI-ARIA 1.2, W3C)"
    url: https://www.w3.org/TR/wai-aria-1.2/#state_prop_def
    type: code
license: CC-BY-4.0
---

# Selection state

## Definition

Selection states define styling changes due to persistent behaviours that require state management between interactions.

Persistent means that it stays. State management is the work of keeping track of it, so the code remembers your choice after you have moved on to something else. Think of anything with an on and an off, such as a switch for dark mode. A selection state is one of the kinds of state a [component](../component.md), a reusable piece of an interface, can have. An [interaction state](interaction-state.md) is temporary, and shows what someone is doing right now. A [validation state](validation-state.md) shows whether the information they entered passed a check.

### Why it matters in design systems

You turn on dark mode, close the settings and come back a week later. The switch is still on. If it looked the same on and off, you would have to try it to find out.

Selection is also more than checkboxes. In a menu that takes you around a website, the page you are on is a selection state too, and so is a section that you have opened. These are easy to miss when a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, only has "states" for hovering and pressing.

A choice does not end when the pointer moves away, so it has to be designed together with everything else that can happen. A switch that is on still needs a look for when you point at it, when you hold it down and when it cannot be used. The [state matrix](interaction-state.md#the-state-matrix) is a way to see those combinations.

### Example

These come from Future Friendly UI, Sam Gordashko's design system.

| Component | The choices | One token name | What stays |
| --- | --- | --- | --- |
| Checkbox | `checked`, `unchecked`, `indeterminate` | `form.checkbox.checked.hover.root.background-color` | Your answer. `indeterminate` is for a "Select all" box when only some of the list is chosen |
| Toggle button | `pressed`, `not-pressed` | `action.toggle-button.neutral.subtle.pressed.rest.root.background-color` | A button that stays on after you let go, such as bold in a text editor |
| Tab | `current`, `not-current` | `layout.tabs-tab.current.rest.label.color` | Which tab you are looking at |
| Select menu | `open`, `not-open` | `form.select.subtle.open.rest.trigger.background-color` | Whether the list is showing |

Read the checkbox [token name](../design-tokens/token-name.md) from left to right. `form` is the group of components, `checkbox` is the component, `checked` is the selection state, `hover` is the interaction state, `root` is the outer part and `background-color` is what gets coloured. The state that stays comes before the one that is temporary.

### Also called

Many people say selected state. Developers may not use one word for all of these, because WAI-ARIA, the W3C specification for describing controls to assistive technologies such as screen readers, has a separate attribute, a setting written in the code, for each meaning:

| Attribute | What it is for |
| --- | --- |
| `aria-checked` | Checkboxes, radio buttons and similar controls<sup>1</sup> |
| `aria-pressed` | Toggle buttons<sup>2</sup> |
| `aria-current` | The current item in a set, such as the page you are on<sup>3</sup> |
| `aria-selected` | The tab that is showing, in a set of tabs, and the selected state of various other controls<sup>4</sup> |
| `aria-expanded` | Whether a group is expanded or collapsed<sup>5</sup> |

Your design file can use other names, as long as you and your developers know which one matches which.

### Common mistake

Putting every combination in one long list. It starts with "hover". Then someone adds "hover selected" and "hover not selected", then the same for every other state, and soon the list is so long that nobody can find the one they need. It works, and it gets out of hand quickly. A way around it is to keep selected as a setting of its own beside the interaction states. Each list stays short, you can combine them, and it is closer to how code works.

### In practice

* **Give each word one job.** "Pressed" can mean that a finger is on the button right now, or that a toggle button is switched on. "Active" can mean held down, or the page you are on. Nielsen Norman Group includes the selected state in its article about buttons because it sometimes gets confused with the pressed state.<sup>6</sup> One way to avoid that is to save each word for one meaning and write down which.
* **Design both sides.** "Off" is a state as well. Give it a name, such as `not-selected`, so nobody has to guess whether it was forgotten.
* **Do not rely on colour alone.** This is a requirement of the Web Content Accessibility Guidelines (WCAG) 2.2, at Level A.<sup>7</sup> A check mark, a line under the current tab or a switch that moves to the other side says it without colour. At Level AA, the mark also has to stand out from the colours next to it, unless the control is disabled.<sup>8</sup> That second requirement does not ask the on and off colours to reach a set contrast with each other when they are not side by side.<sup>9</sup> [Accessibility](accessibility.md) has the numbers.

***

### Related terms and mentions

[Accessibility](accessibility.md) · [Child component](child-component.md) · [Component](../component.md) · [Design system](../design-system.md) · [Interaction state](interaction-state.md) · [Token name](../design-tokens/token-name.md) · [Validation state](validation-state.md) · [Design systems](./)

### Further reading

* Code & specs: [States and properties (WAI-ARIA 1.2, W3C)](https://www.w3.org/TR/wai-aria-1.2/#state_prop_def)

### Sources

1. "Indicates the current "checked" state of checkboxes, radio buttons, and other widgets." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-checked [https://www.w3.org/TR/wai-aria-1.2/#aria-checked](https://www.w3.org/TR/wai-aria-1.2/#aria-checked)
2. "Indicates the current "pressed" state of toggle buttons." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-pressed [https://www.w3.org/TR/wai-aria-1.2/#aria-pressed](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed)
3. "Indicates the element that represents the current item within a container or set of related elements." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-current [https://www.w3.org/TR/wai-aria-1.2/#aria-current](https://www.w3.org/TR/wai-aria-1.2/#aria-current)
4. "Indicates the current "selected" state of various widgets." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-selected [https://www.w3.org/TR/wai-aria-1.2/#aria-selected](https://www.w3.org/TR/wai-aria-1.2/#aria-selected). On tabs: "in a tablist, aria-selected is used on a tab to indicate the currently-displayed tabpanel" - aria-current [https://www.w3.org/TR/wai-aria-1.2/#aria-current](https://www.w3.org/TR/wai-aria-1.2/#aria-current)
5. "Indicates whether a grouping element owned or controlled by this element is expanded or collapsed." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-expanded [https://www.w3.org/TR/wai-aria-1.2/#aria-expanded](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded)
6. "Note that this state is not a button state, but we include it here because sometimes it is confused with the button pressed state." - Button States: Communicate Interaction, Nielsen Norman Group [https://www.nngroup.com/articles/button-states-communicate-interaction/](https://www.nngroup.com/articles/button-states-communicate-interaction/)
7. "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.1 Use of Color (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#use-of-color](https://www.w3.org/TR/WCAG22/#use-of-color)
8. "non-text indicators such as the check in a checkbox, or an arrow graphic indicating a menu is selected or open must have sufficient contrast to the adjacent colors." and "does not apply to inactive user interface components" - Understanding Success Criterion 1.4.11: Non-text Contrast, W3C, explaining a Level AA requirement [https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
9. "This success criterion does not require that changes in color that differentiate between states of an individual component meet the 3:1 contrast ratio when they do not appear next to each other." - Understanding Success Criterion 1.4.11: Non-text Contrast, W3C (an explanation, not a requirement) [https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
