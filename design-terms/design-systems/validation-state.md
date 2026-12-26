---
term: Validation state
slug: validation-state
aliases:
  - validation states
  - validation status
  - error state
keywords:
  - validation states
  - validation status
  - error state
tags:
  - design-system
level: foundational
depth: deep
summary: "Validation states communicate the system status of user input and form data without affecting interaction capability."
related:
  - condition
  - component
  - interaction-state
  - selection-state
  - accessibility
child_of: condition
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

In other words, the system has checked what someone entered, and the state tells them the result. Whether they can still use the field is a separate question. A field that failed the check can still be pointed at, reached with the keyboard and typed in. The form around it may still refuse to be sent until the field is fixed.<sup>1</sup> A validation state is one of the kinds of state, or [condition](condition.md), a [component](../component.md), a reusable piece of an interface, can have. An [interaction state](interaction-state.md) shows what someone is doing right now, and a [selection state](selection-state.md) shows a choice that stays.

### Why it matters in design systems

You type your password, press the button, and a message comes back to say that it is not correct. You have met a validation state, which shows the result of a check, even if you did not know there was a word for it.

Something has to do the checking. Some checks happen in the browser and some happen on the server, the computer that the website runs on.<sup>2</sup> The component starts out fine, the information is checked, and the answer changes how it looks. So a field needs more than one design, and the person designing it needs to know which answers can come back.

Without a shared answer, each team invents its own. One form shows a red border, another shows a message at the top of the page, and a third only says "Invalid". A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, can settle this once for every form: what each result looks like, where the message goes and what it sounds like.

Some of it is already settled. The Web Content Accessibility Guidelines (WCAG) 2.2, the W3C standard for web content that people with disabilities can use, have two requirements for errors that are found automatically.

* **Say which item has the error, and describe the error in text (Level A).**<sup>3</sup> A red border shows that something is wrong, but not what, and someone who cannot see the red may not notice it.
* **Suggest a way to fix it when one is known (Level AA).**<sup>4</sup> The exception is when that would harm security or the purpose of the content.

[Accessibility](accessibility.md) has the requirements for contrast and for not relying on colour.

### How teams do it

These published design systems have different sets of results, and they show them at different times.

| Design system | Results it has a design for | When it shows them |
| --- | --- | --- |
| Carbon, by IBM | [Text input](https://carbondesignsystem.com/components/text-input/usage/): error, warning<sup>5</sup> | [Forms](https://carbondesignsystem.com/patterns/forms-pattern/): it recommends checking as soon as the person leaves the field<sup>6</sup> |
| [GOV.UK Design System](https://design-system.service.gov.uk/patterns/validation/), by the UK government | Error, with a red border and a message<sup>7</sup> | Not when the person leaves a field. It waits until they try to go to the next part<sup>8</sup> |
| GitLab | [Form group](https://design.gitlab.com/components/form-group): valid, invalid, or no result yet.<sup>9</sup> Most of the time, it does not show a success message<sup>10</sup> | [Forms](https://design.gitlab.com/patterns/forms): while the person is typing, or when the form is sent<sup>11</sup> |
| [USWDS](https://designsystem.digital.gov/components/text-input/), the U.S. government's design system | Error, success<sup>12</sup> | Only after the person has used that field<sup>13</sup> |

### Common mistake

Remembering only the interaction states. They are the ones everybody thinks of, so validation gets added to the same list as `hover` and `disabled`, if it gets added at all. Then a field can be invalid or hovered, but not both, even though people point at an invalid field all the time. One way around it is to give validation a setting of its own.

### Future friendly approach to validation states

**Name the state for what the check found, and write a message that says how to fix it.** We call the state `invalid`, because it describes the information that was entered. The error is the message you show about it. `invalid` is also closer to the words in code. If your team already says `error`, that can work too, as long as everyone uses the same one.

Think about choosing a new password. You can start with these four states.

| State | What happened | What the person can do |
| --- | --- | --- |
| `valid` | Nothing is wrong, or nothing has been checked yet | Carry on |
| `invalid` | It is missing something, such as a number | Fix it and try again |
| `warning` | It meets the rules, but it is easy to guess | Change it, or keep going |
| `success` | It was saved | Move on |

You may not need all of them. Future Friendly UI, Sam Gordashko's design system, uses only one in its form fields so far, `invalid`. One of its [token names](../design-tokens/token-name.md) is `form.input.invalid.hover.input-group.border`, the border of a text field that failed its check while the pointer is over it. In the light [theme](../theme.md), one set of styling decisions, that border is `#d1415d`, a strong red. `invalid` and `hover` each have their own place in the name, so both can be true at once.

When you plan your own, try this.

* **Learn what comes back.** Ask your developers which results the system can return, and when the check runs. Then name the states to match.
* **Write the message together with the colour.** WCAG 2.2 requires the text at Level A, so it is part of the design. The [GOV.UK Design System](https://design-system.service.gov.uk/components/error-message/) has plain advice for writing it: explain what went wrong and how to fix it.<sup>14</sup> "Enter a full email address" is more help than "Invalid".
* **Keep what the person typed.** The GOV.UK Design System advises against clearing the fields when the error message appears.<sup>15</sup>
* **Decide what happens next.** A form can clear the message when the person starts to type again, because the person is already fixing it and the old answer is no longer about what is in the field.
* **Leave out what cannot happen.** Most fields that have just failed a check are not also disabled, because the person needs to fix them. There are exceptions, such as an account that is locked after too many tries. A [state matrix](interaction-state.md#future-friendly-approach-to-interaction-states), a grid where the kinds of state cross each other, helps you find them.

***

### Also called

Many people say error state. IBM's [Carbon](https://carbondesignsystem.com/components/text-input/usage/) uses it for a field whose input is invalid, with a red border, an icon and a message,<sup>16</sup> and keeps warning for a condition that might not be an error but can cause problems.<sup>17</sup>

In code, the word is often invalid. WAI-ARIA, the W3C specification for describing controls to assistive technologies such as screen readers, has `aria-invalid`.<sup>18</sup> CSS, the language that styles web pages, has `:user-invalid`, which waits until the person has interacted with the field.<sup>19</sup>

The words can mean something else on another component. A field moves to `success` by itself, after a check. A green "success" label is a [variation](variation.md), a style that someone chose when they made the page, and it stays that way. Ask whether the component changes between the values, or a person picks one.

### Related terms and mentions

[Accessibility](accessibility.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Condition](condition.md) · [Design system](../design-system.md) · [Interaction state](interaction-state.md) · [Selection state](selection-state.md) · [Theme](../theme.md) · [Token name](../design-tokens/token-name.md) · [Variation](variation.md) · [Design systems](./)

### Further reading

* Code & specs: [Client-side form validation (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
* Foundations: [Error message (GOV.UK Design System)](https://design-system.service.gov.uk/components/error-message/)

### Sources

1. "By default, invalid fields block forms from being submitted." - Forms, React Aria (Adobe) [https://react-spectrum.adobe.com/react-aria/forms.html](https://react-spectrum.adobe.com/react-aria/forms.html)
2. "Validation done in the browser is called client-side validation, while validation done on the server is called server-side validation." - Client-side form validation, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
3. "If an input error is automatically detected, the item that is in error is identified and the error is described to the user in text." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 3.3.1 Error Identification (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#error-identification](https://www.w3.org/TR/WCAG22/#error-identification)
4. "If an input error is automatically detected and suggestions for correction are known, then the suggestions are provided to the user, unless it would jeopardize the security or purpose of the content." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 3.3.3 Error Suggestion (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#error-suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion)
5. "The text input and text area have multiple interactive states: enabled, active, focus, error, warning, disabled, skeleton, and read-only." - Text input usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
6. "We recommend validating the user’s data before form submission." and "should happen as soon as the field loses focus." - Forms pattern, Carbon Design System (IBM) (advice) [https://carbondesignsystem.com/patterns/forms-pattern/](https://carbondesignsystem.com/patterns/forms-pattern/)
7. "use a red border to visually connect the message and the question it belongs to" - Error message, GOV.UK Design System [https://design-system.service.gov.uk/components/error-message/](https://design-system.service.gov.uk/components/error-message/)
8. "Do not validate when the user moves away from a field." and "Wait until they try to move to the next part of the service" - Recover from validation errors, GOV.UK Design System (advice) [https://design-system.service.gov.uk/patterns/validation/](https://design-system.service.gov.uk/patterns/validation/)
9. "`true` for valid, `false` for invalid, or `null` for no validation state." - Form group, GitLab Pajamas [https://design.gitlab.com/components/form-group](https://design.gitlab.com/components/form-group)
10. "In most cases a success message isn't shown." - Forms, GitLab Pajamas (advice) [https://design.gitlab.com/patterns/forms](https://design.gitlab.com/patterns/forms)
11. "Validation is shown inline and may happen in real-time or on form submission." - Forms, GitLab Pajamas [https://design.gitlab.com/patterns/forms](https://design.gitlab.com/patterns/forms)
12. "The error state of the text input." and "The success state of the text input." - Text input, U.S. Web Design System [https://designsystem.digital.gov/components/text-input/](https://designsystem.digital.gov/components/text-input/)
13. "Only show error validation messages or stylings after a user has interacted with a particular field." - Text input, U.S. Web Design System (advice) [https://designsystem.digital.gov/components/text-input/](https://designsystem.digital.gov/components/text-input/)
14. "In the error message explain what went wrong and how to fix it." - Error message, GOV.UK Design System (advice) [https://design-system.service.gov.uk/components/error-message/](https://design-system.service.gov.uk/components/error-message/)
15. "Do not clear any form fields when showing the Error message component." - Error message, GOV.UK Design System (advice) [https://design-system.service.gov.uk/components/error-message/](https://design-system.service.gov.uk/components/error-message/)
16. "Error states have three visual indicators to signify invalid content: a red border, an error icon indicator, and an error message." - Text input usage, IBM Carbon Design System [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
17. "The condition might not be an error but can cause problems if not resolved." - Text input usage, IBM Carbon Design System, on the warning state [https://carbondesignsystem.com/components/text-input/usage/](https://carbondesignsystem.com/components/text-input/usage/)
18. "Indicates the entered value does not conform to the format expected by the application." - Accessible Rich Internet Applications (WAI-ARIA) 1.2, W3C Recommendation, aria-invalid [https://www.w3.org/TR/wai-aria-1.2/#aria-invalid](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid)
19. "The :user-invalid CSS pseudo-class represents any validated form element whose value isn't valid based on their validation constraints, after the user has interacted with it." - :user-invalid, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
