---
term: Validation state
slug: validation-state
aliases:
  - validation states
  - validation status
  - error state
tags:
  - design-system
level: foundational
depth: deep
summary: "Validation states communicate the system status of user input and form data without affecting interaction capability."
related:
  - component
  - interaction-state
  - selection-state
  - accessibility
child_of: component
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Client-side form validation (MDN Web Docs)"
    url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation
    type: code
  - title: "Error message (GOV.UK Design System)"
    url: https://design-system.service.gov.uk/components/error-message/
    type: authority
license: CC-BY-4.0
---

# Validation state

## Definition

Validation states communicate the system status of user input and form data without affecting interaction capability.

In other words, the system has checked what someone entered, and the state tells them the result. Whether they can still use the field is a separate question. A field that failed the check can still be pointed at, reached with the keyboard and typed in. A validation state is one of the kinds of state a [component](../component.md), a reusable piece of an interface, can have. An [interaction state](interaction-state.md) shows what someone is doing right now, and a [selection state](selection-state.md) shows a choice that stays.

### Why it matters in design systems

You type your password, press the button, and a message comes back to say that it is not correct. You have met a validation state, even if you did not know there was a word for it.

Something has to do the checking. Some checks happen in the browser and some happen on the server, the computer that the website runs on.<sup>1</sup> The component starts out fine, the information is checked, and the answer changes how it looks. So a field needs more than one design, and the person designing it needs to know which answers can come back.

A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, can settle this once for every form: what each result looks like, where the message goes and what it sounds like. Otherwise each team invents its own.

### Example

Think about choosing a new password. These four states are common.

| State | What happened | What the person can do |
| --- | --- | --- |
| `valid` | Nothing is wrong, or nothing has been checked yet | Carry on |
| `invalid` | It is missing something, such as a number | Fix it and try again |
| `warning` | It meets the rules, but it is easy to guess | Change it, or keep going |
| `success` | It was saved | Move on |

You may not need all of them. Future Friendly UI, Sam Gordashko's design system, uses only one in its form fields so far, `invalid`. One of its [token names](../design-tokens/token-name.md) is `form.input.invalid.hover.input-group.border`, the border of a text field that failed its check while the pointer is over it. In the light [theme](../theme.md), one set of styling decisions, that border is `#d1415d`, a strong red.

The result can change what happens next. A form can clear the message when the person starts to type again, because the person is already fixing it and the old answer is no longer about what is in the field.

The words can mean something else on another component. A field moves to `success` by itself, after a check. A green "success" label is a style that someone chose when they made the page, and it stays that way. Ask whether the component changes between the values, or a person picks one.

### Also called

Many people say error state. IBM's Carbon uses it for a field whose input is invalid, with a red border, an icon and a message,<sup>2</sup> and keeps warning for a condition that might not be an error but can cause problems.<sup>3</sup> `invalid` is the better name for the state, because it describes the information that was entered. The error is the message you show about it.

It is also closer to code. WAI-ARIA, the W3C specification for describing controls to assistive technologies such as screen readers, has `aria-invalid`.<sup>4</sup> CSS, the language that styles web pages, has `:user-invalid`, which waits until the person has interacted with the field.<sup>5</sup>

### Common mistake

Remembering only the interaction states. They are the ones everybody thinks of, so validation gets added to the same list as `hover` and `disabled`, if it gets added at all. Then a field can be invalid or hovered, but not both, even though people point at an invalid field all the time. One way around it is to give validation a setting of its own.

### In practice

* **Write the message, not only the colour.** A red border shows that something is wrong, but not what, and someone who cannot see the red may not notice it. The Web Content Accessibility Guidelines (WCAG) 2.2 require, at Level A, that the item with the error is identified and that the error is described in text.<sup>6</sup> At Level AA, when a way to fix it is known, the page has to suggest it, unless that would harm security or the purpose of the content.<sup>7</sup> The GOV.UK Design System gives the same idea as plain advice for writing the message: explain what went wrong and how to fix it.<sup>8</sup> "Enter a full email address" is more help than "Invalid".
* **Learn what comes back.** Ask your developers which results the system can return, and when the check runs. Then name the states to match.
* **Keep what the person typed.** The GOV.UK Design System advises against clearing the fields when the error message appears.<sup>9</sup>
* **Leave out what cannot happen.** Most fields that have just failed a check are not also disabled, because the person needs to fix them. There are exceptions, such as an account that is locked after too many tries. The [state matrix](interaction-state.md#the-state-matrix) helps you find them.
* **Check more than the colour.** [Accessibility](accessibility.md) has the requirements for contrast and for not relying on colour.

***

### Related terms and mentions

[Accessibility](accessibility.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Design system](../design-system.md) · [Interaction state](interaction-state.md) · [Selection state](selection-state.md) · [Theme](../theme.md) · [Token name](../design-tokens/token-name.md) · [Design systems](./)

### Further reading

* Code & specs: [Client-side form validation (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
* Foundations: [Error message (GOV.UK Design System)](https://design-system.service.gov.uk/components/error-message/)

### Sources

1. "Validation done in the browser is called client-side validation, while validation done on the server is called server-side validation." - Client-side form validation, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
2. "Error states have three visual indicators to signify invalid content: a red border, an error icon indicator, and an error message." - Text input usage, IBM Carbon Design System [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
3. "The condition might not be an error but can cause problems if not resolved." - Text input usage, IBM Carbon Design System, on the warning state [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
4. "Indicates the entered value does not conform to the format expected by the application." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-invalid [https://www.w3.org/TR/wai-aria-1.2/#aria-invalid](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid)
5. "The :user-invalid CSS pseudo-class represents any validated form element whose value isn't valid based on their validation constraints, after the user has interacted with it." - :user-invalid, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
6. "If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 3.3.1 Error Identification (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#error-identification](https://www.w3.org/TR/WCAG22/#error-identification)
7. "If an input error is automatically detected and suggestions for correction are known, then the suggestions are provided to the user, unless it would jeopardize the security or purpose of the content." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 3.3.3 Error Suggestion (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#error-suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion)
8. "In the error message explain what went wrong and how to fix it." - Error message, GOV.UK Design System (advice) [https://design-system.service.gov.uk/components/error-message/](https://design-system.service.gov.uk/components/error-message/)
9. "Do not clear any form fields when showing the Error message component." - Error message, GOV.UK Design System (advice) [https://design-system.service.gov.uk/components/error-message/](https://design-system.service.gov.uk/components/error-message/)
