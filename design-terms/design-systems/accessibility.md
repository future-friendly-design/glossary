---
term: Accessibility
slug: accessibility
aliases:
  - a11y
  - web accessibility
  - digital accessibility
tags:
  - design-system
level: foundational
depth: deep
summary: "Accessibility means that people with disabilities can use what you design and build."
related:
  - design-system
  - component
  - interaction-state
  - selection-state
  - validation-state
  - readability
child_of: design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Web Content Accessibility Guidelines (WCAG) 2.2 (W3C)"
    url: https://www.w3.org/TR/WCAG22/
    type: code
  - title: "Introduction to Web Accessibility (W3C)"
    url: https://www.w3.org/WAI/fundamentals/accessibility-intro/
    type: authority
license: CC-BY-4.0
---

# Accessibility

## Definition

Accessibility means that people with disabilities can use what you design and build.

This follows the way the W3C, which publishes the main standards for the web, describes web accessibility.<sup>1</sup> It covers the whole experience: seeing or hearing the content, finding your way around it, understanding it, and being able to do what you came to do. In a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, accessibility is not one [component](../component.md) or one [theme](../theme.md). It is a quality that every part has to carry.

### Why it matters in design systems

Think of someone reading an insurance policy on a phone, who needs larger text to do it. Or someone who uses a keyboard because a mouse hurts their hand. They should not have to hope that the team behind each page thought of them.

A design system is a good place to do that thinking, because it is reused. Fix the colours of one button, and every product that uses the button gets the fix. The opposite is also true. One grey that is too light goes everywhere the system goes.

There are limits to what it can promise. The GOV.UK Design System tells its own users that using it does not immediately make a service accessible.<sup>2</sup> A system can build in the parts. It cannot see the page that someone makes with them. The Web Content Accessibility Guidelines (WCAG), the W3C standard for accessible web content, are met by whole pages and not by parts of one,<sup>3</sup> so a component can make it easier for a page to pass, and cannot pass for it.

### What a system can build in, and what it cannot check for you

Each row starts from a requirement in WCAG 2.2. The standard gives sizes in CSS pixels, the unit that sizes on the web are written in. Every requirement has a level. A is the minimum, and meeting AA means meeting everything at A as well.<sup>4</sup> The highest is AAA. The last two columns are this page's own suggestion for sharing the work, not wording from the standard. Some of what is left for you to check is required by WCAG as well.

| Requirement in WCAG 2.2 | What the system can build in | What is still yours to check |
| --- | --- | --- |
| Text has a contrast of at least 4.5:1 with its background, or 3:1 when it is large, which means 18 point or 14 point bold (24 or about 18.5 CSS pixels), or the equivalent size in Chinese, Japanese and Korean fonts (AA).<sup>5</sup> Contrast is how much lighter one colour is than the other. Disabled controls are exempt | Pairs of text and background colours that were measured together, in every theme | Text placed on a photo, or on a colour the pair was not made for |
| The parts you need to see to recognize a control and its state have a contrast of at least 3:1 with the colours next to them (AA).<sup>6</sup> Disabled controls are exempt | Borders, icons and check marks that were measured in each state | The same component on a different background |
| Colour is never the only way to say something (A)<sup>7</sup> | An icon, a check mark or a line as well as the colour | Charts, and anything you colour yourself |
| Everything works with a keyboard, with rare exceptions such as drawing by hand (A)<sup>8</sup> | The keys that open a menu, move through it and close it | Whether the order makes sense on your page |
| You can see where the keyboard is (AA)<sup>9</sup> | One focus indicator, the outline that shows where the keyboard is, shared by every component | Whether something on the page covers it or cuts it off |
| Targets, the areas you click or tap, are at least 24 by 24 CSS pixels, with exceptions (AA)<sup>10</sup> | A large enough area around small controls | How close you place them to each other |
| Software can read the name and the role of each control, and can tell when its state changes (A)<sup>11</sup> | The role, such as "button", and a place to write the name | The words. Only you know what your icon means |
| Text can be enlarged to 200 percent and nothing is lost, except for captions and pictures of text (AA)<sup>12</sup> | Text and [spacing](../design-tokens/spacing.md) that grow together | Whether your longest text still fits |

### Example

A checkbox in Future Friendly UI, Sam Gordashko's design system, is 18 by 18 CSS pixels. On its own that is smaller than 24 by 24. WCAG 2.2 allows a smaller target when there is enough room around it: a circle 24 CSS pixels wide, centred on each small target, must not overlap another target or another small target's circle.<sup>13</sup> Two of these checkboxes, with no label that you can also click, pass with 6 pixels between them, because 18 and 6 make 24. With 4 pixels between them, they do not.

That is why both halves of the table matter. The system decides the size of the checkbox. The person laying out the page decides the gap.

### Also called

A11y is a short way to write it. The 11 stands for the letters between the a and the y.<sup>14</sup> It is handy in a file name or a hashtag, and it is not easy to read for someone who has never seen it, so write the full word in anything you publish.

Usability and inclusive design are neighbours. The W3C describes accessibility, usability and inclusion as closely related.<sup>15</sup> They are not the same, because accessibility keeps its focus on people with disabilities.

### Common mistake

Leaving the focus indicator until the end. A focus indicator is the visible outline that shows where the keyboard is, and it is one of the things that needs fixing on almost every project. Often it is drawn as one item in the list of states, so it is missing whenever a component is focused and something else at the same time. Someone who uses a keyboard is then left guessing where they are. The page about [interaction states](interaction-state.md) shows a way to set it up.

### In practice

* **Put it in the design decisions.** When a colour is chosen, choose the colour that goes on top of it at the same time, and keep the two together. A [decision token](../design-tokens/decision-token.md), the name for a choice and its intended use, can come in pairs for this. If your [brand](../design-tokens/brand.md) colour is very bright, you may need a different button for each background it sits on.
* **Show every state.** Draw the focus indicator and the other [interaction states](interaction-state.md) in your design files, along with the [selection](selection-state.md) and [validation](validation-state.md) states. It is easier to scale back later than to find out that nobody designed them.
* **Read what your code library already does.** Many teams build on a package, which is ready-made code from someone else, that handles the keyboard and the roles. Its documentation tells you what is covered, and what it leaves for you, such as colours and names.
* **Label your rules.** Write "WCAG 2.2, Level AA" beside a requirement and "our advice" beside a choice your team made. People can then tell what they have to do from what they are being encouraged to do.
* **Test it, and say what you tested.** Automated checks can find some problems, but the W3C says that they cannot determine accessibility and can only assist.<sup>16</sup> Say what you tested, such as "the text and background were measured in light and dark", and what is left for the team to test. Ask people with disabilities to try the real thing. No table can tell you what that will.

***

### Related terms and mentions

[Brand](../design-tokens/brand.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Colour ramp](../design-tokens/colour-ramp.md) · [Component](../component.md) · [Decision token](../design-tokens/decision-token.md) · [Density](../design-tokens/density.md) · [Design system](../design-system.md) · [Documentation](documentation.md) · [Elevation](../design-tokens/elevation.md) · [Emphasis](../design-tokens/emphasis.md) · [Handoff](handoff.md) · [Interaction state](interaction-state.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Leading](../typography/leading.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Measure](../typography/measure.md) · [Mode](mode.md) · [Readability](../typography/readability.md) · [Selection state](selection-state.md) · [Spacing](../design-tokens/spacing.md) · [Style](style.md) · [Theme](../theme.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Validation state](validation-state.md) · [Design systems](./)

### Further reading

* Code & specs: [Web Content Accessibility Guidelines (WCAG) 2.2 (W3C)](https://www.w3.org/TR/WCAG22/)
* Foundations: [Introduction to Web Accessibility (W3C)](https://www.w3.org/WAI/fundamentals/accessibility-intro/)

### Sources

1. "Web accessibility means that websites, tools, and technologies are designed and developed so that people with disabilities can use them." - Introduction to Web Accessibility, W3C Web Accessibility Initiative [https://www.w3.org/WAI/fundamentals/accessibility-intro/](https://www.w3.org/WAI/fundamentals/accessibility-intro/)
2. "Using the GOV.UK Design System in a service does not immediately make that service accessible." - Accessibility, GOV.UK Design System [https://design-system.service.gov.uk/accessibility/](https://design-system.service.gov.uk/accessibility/)
3. "Conformance (and conformance level) is for full web page(s) only, and cannot be achieved if part of a web page is excluded." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, 5.2.2 Full pages (a requirement) [https://www.w3.org/TR/WCAG22/#cc2](https://www.w3.org/TR/WCAG22/#cc2)
4. "For Level A conformance (the minimum level of conformance)" and "the web page satisfies all the Level A and Level AA success criteria" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, 5.2.1 Conformance Level (a requirement) [https://www.w3.org/TR/WCAG22/#cc1](https://www.w3.org/TR/WCAG22/#cc1)
5. "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1" and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1" and "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts" and "Text or images of text that are part of an inactive user interface component" and "have no contrast requirement" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.3 Contrast (Minimum) (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#contrast-minimum](https://www.w3.org/TR/WCAG22/#contrast-minimum)
6. "The visual presentation of the following have a contrast ratio of at least 3:1 against adjacent color(s):" and "Visual information required to identify user interface components and states, except for inactive components" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.11 Non-text Contrast (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#non-text-contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
7. "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.1 Use of Color (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#use-of-color](https://www.w3.org/TR/WCAG22/#use-of-color)
8. "All functionality of the content is operable through a keyboard interface" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.1.1 Keyboard (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#keyboard](https://www.w3.org/TR/WCAG22/#keyboard)
9. "Any keyboard operable user interface has a mode of operation where the keyboard focus indicator is visible." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.4.7 Focus Visible (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#focus-visible](https://www.w3.org/TR/WCAG22/#focus-visible)
10. "The size of the target for pointer inputs is at least 24 by 24 CSS pixels" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.5.8 Target Size (Minimum) (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
11. "the name and role can be programmatically determined" and "notification of changes to these items is available to user agents, including assistive technologies" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 4.1.2 Name, Role, Value (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#name-role-value](https://www.w3.org/TR/WCAG22/#name-role-value)
12. "Except for captions and images of text, text can be resized without assistive technology up to 200 percent without loss of content or functionality" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.4 Resize Text (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#resize-text](https://www.w3.org/TR/WCAG22/#resize-text)
13. "Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the bounding box of each, the circles do not intersect another target or the circle for another undersized target" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.5.8 Target Size (Minimum), the Spacing exception [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
14. "“a11y” stands for “accessibility.”" and "It is a numeronym, with 11 representing the count of letters between the letter a and the letter y." - About, The A11Y Project [https://www.a11yproject.com/about/](https://www.a11yproject.com/about/)
15. "Accessibility, usability, and inclusion are closely related aspects in creating a web that works for everyone." - Accessibility, Usability, and Inclusion, W3C Web Accessibility Initiative [https://www.w3.org/WAI/fundamentals/accessibility-usability-inclusion/](https://www.w3.org/WAI/fundamentals/accessibility-usability-inclusion/)
16. "Web accessibility evaluation tools can not determine accessibility, they can only assist in doing so." - Selecting Web Accessibility Evaluation Tools, W3C Web Accessibility Initiative [https://www.w3.org/WAI/test-evaluate/tools/selecting/](https://www.w3.org/WAI/test-evaluate/tools/selecting/)
