---
term: Accessibility
slug: accessibility
aliases:
  - a11y
  - web accessibility
  - digital accessibility
keywords:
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

This follows the way the W3C, which publishes the main standards for the web, describes web accessibility.<sup>1</sup> Some people use the word more widely, for making something that as many people as possible can use.<sup>2</sup> It covers the whole experience: seeing or hearing the content, finding your way around it, understanding it, and being able to do what you came to do. In a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, accessibility is not one [component](../component.md) or one [theme](../theme.md). It is a quality of every part, and of how the parts are put together.

### Why it matters in design systems

Think of someone reading an insurance policy on a phone, who needs larger text to do it. Or someone who uses a keyboard because a mouse hurts their hand. Accessibility means that both of them can use what you made. They should not have to hope that the team behind each page thought of them.

A design system, the shared decisions and parts that a team's products are made from, is a good place to do that thinking, because it is reused. Fix the colours of one button, and every product that uses the button can get the fix. The opposite is also true. One grey that is too light goes everywhere the system goes.

There are limits to what it can promise. The [GOV.UK Design System](https://design-system.service.gov.uk/accessibility/) tells its own users that using it does not immediately make a service accessible.<sup>3</sup> A system can build in the parts. It cannot see the page that someone makes with them. The Web Content Accessibility Guidelines (WCAG), the W3C standard for accessible web content, are met by whole pages and not by parts of one,<sup>4</sup> so a component can make it easier for a page to pass, and cannot pass for it.

WCAG is the same for every team. These are some of the requirements in version 2.2 that touch a design system most often. Every requirement has a level. A is the minimum, and meeting AA means meeting everything at A as well.<sup>5</sup> The highest is AAA. The standard gives sizes in CSS pixels, the unit that sizes on the web are written in.

| Topic | Level | What WCAG 2.2 requires |
| --- | --- | --- |
| Text contrast | AA | Contrast is how much lighter one colour is than the other. Text has a contrast of at least 4.5:1 with its background, or 3:1 when it is large, which means 18 point or 14 point bold (24 or about 18.5 CSS pixels), or the equivalent size in Chinese, Japanese and Korean fonts.<sup>6</sup> Disabled controls are exempt |
| Contrast of controls | AA | The parts you need to see to recognize a control and its state have a contrast of at least 3:1 with the colours next to them.<sup>7</sup> Disabled controls are exempt |
| Use of colour | A | Colour is never the only way to say something<sup>8</sup> |
| Keyboard | A | Everything works with a keyboard, with rare exceptions such as drawing by hand<sup>9</sup> |
| Visible focus | AA | You can see where the keyboard is.<sup>10</sup> The part it is on is not completely hidden behind something else on the page<sup>11</sup> |
| Target size | AA | Targets, the areas you click or tap, are at least 24 by 24 CSS pixels, with exceptions<sup>12</sup> |
| Name, role and state | A | Software can read the name and the role of each control, and can tell when its state changes<sup>13</sup> |
| Larger text | AA | Text can be enlarged to 200 percent and nothing is lost, except for captions and pictures of text<sup>14</sup> |

### How teams do it

The requirements are the same for everyone. What a design system says it aims for, what it tests and what it leaves to you are not. These are three published ones.

| Design system | What it says about WCAG | What it says it tests | What it leaves to you |
| --- | --- | --- | --- |
| [USWDS](https://designsystem.digital.gov/documentation/accessibility/), the U.S. government's design system | It works to achieve version 2.1 at Level AA<sup>15</sup> | Automated checks on every change to the code, and tests with screen readers and with only a keyboard<sup>16</sup> | Your own research and testing<sup>17</sup> |
| GOV.UK Design System, by the UK government | Its [accessibility statement](https://design-system.service.gov.uk/accessibility-statement/) says its code fully meets version 2.2 at Level AA<sup>18</sup> | Its components with screen magnifiers, screen readers and speech recognition<sup>19</sup> | [More research, design, development and testing](https://design-system.service.gov.uk/accessibility/) for your service<sup>20</sup> |
| Carbon, by IBM | Its [colour themes](https://carbondesignsystem.com/guidelines/accessibility/overview/) aim to meet the contrast rules in version 2.1 at Level AA<sup>21</sup> | Automated tests on each change, and some tests by hand. It [publishes the result for each component](https://carbondesignsystem.com/components/overview/accessibility-status/)<sup>22</sup> | The words. For example, you write the label for a [button that only has an icon](https://carbondesignsystem.com/components/button/accessibility/)<sup>23</sup> |

A screen reader is software that reads the screen aloud.

### Common mistake

Leaving the focus indicator until the end. A focus indicator is the visible outline that shows where the keyboard is, and it is one of the things that needs fixing on almost every project. Often it is drawn as one item in the list of states, so it is missing whenever a component is focused and something else at the same time. Someone who uses a keyboard is then left guessing where they are. The page about [interaction states](interaction-state.md) shows a way to set it up.

### Future friendly approach to accessibility

**Build as much as you can into the shared parts, and tell people what is still theirs to check.** This table is one way to share the work. The first column is a reminder of what WCAG 2.2 requires, with its level. The other two columns are our suggestion, not wording from the standard. Some of what is left for you to check is required by WCAG as well.

| Requirement in WCAG 2.2 | What the system can build in | What is still yours to check |
| --- | --- | --- |
| Text contrast (AA) | Pairs of text and background colours that were measured together, in every theme | Text placed on a photo, or on a colour the pair was not made for |
| Contrast of controls (AA) | Borders, icons and check marks that were measured in each state | The same component on a different background |
| Use of colour (A) | An icon, a check mark or a line as well as the colour | Charts, and anything you colour yourself |
| Keyboard (A) | The keys that open a menu, move through it and close it | Whether the order makes sense on your page |
| Visible focus (AA) | One focus indicator, the outline that shows where the keyboard is, shared by every component | Whether something on the page covers it or cuts it off |
| Target size (AA) | A large enough area around small controls | How close you place them to each other |
| Name, role and state (A) | The role, such as "button", and a place to write the name | The words. Only you know what your icon means |
| Larger text (AA) | Text and [spacing](../design-tokens/spacing.md) that grow together | Whether your longest text still fits |

A checkbox in Future Friendly UI, Sam Gordashko's design system, shows why both halves matter. It is 18 by 18 CSS pixels. On its own that is smaller than 24 by 24. The target size requirement (WCAG 2.2, Level AA) allows a smaller target when there is enough room around it: a circle 24 CSS pixels wide, centred on each small target, must not overlap another target or another small target's circle.<sup>24</sup> Two of these checkboxes, with no label that you can also click, pass with 6 pixels between them, because 18 and 6 make 24. With 4 pixels between them, they do not. The system decides the size of the checkbox. The person laying out the page decides the gap.

To try this in your own system, start here.

* **Put it in the design decisions.** When a colour is chosen, choose the colour that goes on top of it at the same time, and keep the two together. A [decision token](../design-tokens/decision-token.md), the name for a choice and its intended use, can come in pairs for this. If your [brand](../design-tokens/brand.md) colour is very bright, you may need a different button for each background it sits on.
* **Show every state.** Draw the focus indicator and the other [interaction states](interaction-state.md) in your design files, along with the [selection](selection-state.md) and [validation](validation-state.md) states. It is easier to scale back later than to find out that nobody designed them.
* **Read what your code library already does.** Some teams build on a package, which is ready-made code from someone else, that handles the keyboard and the roles. Its documentation tells you what is covered, and what it leaves for you, such as colours and names.
* **Label your rules.** Write "WCAG 2.2, Level AA" beside a requirement and "our advice" beside a choice your team made. People can then tell what they have to do from what they are being encouraged to do.
* **Test it, and say what you tested.** Automated checks can find some problems, but the W3C says that they cannot determine accessibility and can only assist.<sup>25</sup> Say what you tested, such as "the text and background were measured in light and dark", and what is left for the team to test. The component's [documentation](documentation.md) is a good place for that, because people read it when they are choosing the component. Ask people with disabilities to try the real thing. No table can tell you what that will.

***

### Also called

A11y is a short way to write it. The 11 stands for the letters between the a and the y.<sup>26</sup> It is handy in a file name or a hashtag, and it is not easy to read for someone who has never seen it, so write the full word in anything you publish.

Usability and inclusive design are neighbours. The W3C describes accessibility, usability and inclusion as closely related.<sup>27</sup> They are not the same, because accessibility keeps its focus on people with disabilities.

### Related terms and mentions

[Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Autonym](../../language-terms/linguistics/autonym.md) · [Brand](../design-tokens/brand.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Colour ramp](../design-tokens/colour-ramp.md) · [Component](../component.md) · [Creole](../../language-terms/linguistics/creole.md) · [Decision token](../design-tokens/decision-token.md) · [Density](../design-tokens/density.md) · [Design system](../design-system.md) · [Documentation](documentation.md) · [Elevation](../design-tokens/elevation.md) · [Emphasis](../design-tokens/emphasis.md) · [Handoff](handoff.md) · [Interaction state](interaction-state.md) · [L2 speakers](../../language-terms/linguistics/l2-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Leading](../typography/leading.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Measure](../typography/measure.md) · [Mode](mode.md) · [Phoneme](../../language-terms/linguistics/phoneme.md) · [Readability](../typography/readability.md) · [Selection state](selection-state.md) · [Sign language](../../language-terms/linguistics/sign-language.md) · [Spacing](../design-tokens/spacing.md) · [Style](style.md) · [Theme](../theme.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [UNESCO endangerment scale](../../language-terms/linguistics/unesco-endangerment-scale.md) · [Validation state](validation-state.md) · [Design systems](./)

### Further reading

* Code & specs: [Web Content Accessibility Guidelines (WCAG) 2.2 (W3C)](https://www.w3.org/TR/WCAG22/)
* Foundations: [Introduction to Web Accessibility (W3C)](https://www.w3.org/WAI/fundamentals/accessibility-intro/)

### Sources

1. "Web accessibility means that websites, tools, and technologies are designed and developed so that people with disabilities can use them." - Introduction to Web Accessibility, W3C Web Accessibility Initiative [https://www.w3.org/WAI/fundamentals/accessibility-intro/](https://www.w3.org/WAI/fundamentals/accessibility-intro/)
2. "means enabling as many people as possible to use websites" - Accessibility, MDN Web Docs Glossary [https://developer.mozilla.org/en-US/docs/Glossary/Accessibility](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility)
3. "Using the GOV.UK Design System in a service does not immediately make that service accessible." - Accessibility, GOV.UK Design System [https://design-system.service.gov.uk/accessibility/](https://design-system.service.gov.uk/accessibility/)
4. "Conformance (and conformance level) is for full web page(s) only, and cannot be achieved if part of a web page is excluded." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, 5.2.2 Full pages (a requirement) [https://www.w3.org/TR/WCAG22/#cc2](https://www.w3.org/TR/WCAG22/#cc2)
5. "For Level A conformance (the minimum level of conformance)" and "the web page satisfies all the Level A and Level AA success criteria" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, 5.2.1 Conformance Level (a requirement) [https://www.w3.org/TR/WCAG22/#cc1](https://www.w3.org/TR/WCAG22/#cc1)
6. "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1" and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1" and "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts" and "Text or images of text that are part of an inactive user interface component" and "have no contrast requirement" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.3 Contrast (Minimum) (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#contrast-minimum](https://www.w3.org/TR/WCAG22/#contrast-minimum)
7. "The visual presentation of the following have a contrast ratio of at least 3:1 against adjacent color(s):" and "Visual information required to identify user interface components and states, except for inactive components" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.11 Non-text Contrast (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#non-text-contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
8. "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.1 Use of Color (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#use-of-color](https://www.w3.org/TR/WCAG22/#use-of-color)
9. "All functionality of the content is operable through a keyboard interface" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.1.1 Keyboard (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#keyboard](https://www.w3.org/TR/WCAG22/#keyboard)
10. "Any keyboard operable user interface has a mode of operation where the keyboard focus indicator is visible." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.4.7 Focus Visible (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#focus-visible](https://www.w3.org/TR/WCAG22/#focus-visible)
11. "When a user interface component receives keyboard focus, the component is not entirely hidden due to author-created content." - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.4.11 Focus Not Obscured (Minimum) (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)
12. "The size of the target for pointer inputs is at least 24 by 24 CSS pixels" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.5.8 Target Size (Minimum) (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
13. "the name and role can be programmatically determined" and "notification of changes to these items is available to user agents, including assistive technologies" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 4.1.2 Name, Role, Value (a requirement, Level A) [https://www.w3.org/TR/WCAG22/#name-role-value](https://www.w3.org/TR/WCAG22/#name-role-value)
14. "Except for captions and images of text, text can be resized without assistive technology up to 200 percent without loss of content or functionality" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.4 Resize Text (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#resize-text](https://www.w3.org/TR/WCAG22/#resize-text)
15. "USWDS works to achieve the higher standard of WCAG 2.1 AA" - Accessibility, U.S. Web Design System [https://designsystem.digital.gov/documentation/accessibility/](https://designsystem.digital.gov/documentation/accessibility/)
16. "Scan with automated tools, like pa11y and aXe, on every code change." and "Test with screen readers (VoiceOver, JAWS)" and "Test with keyboard-only navigation" - Accessibility, U.S. Web Design System [https://designsystem.digital.gov/documentation/accessibility/](https://designsystem.digital.gov/documentation/accessibility/)
17. "to ensure full WCAG compliance, you need to conduct your own research and testing." - Accessibility, U.S. Web Design System [https://designsystem.digital.gov/documentation/accessibility/](https://designsystem.digital.gov/documentation/accessibility/)
18. "The GOV.UK Frontend codebase at github.com/alphagov/govuk-frontend is fully compliant with the Web Content Accessibility Guidelines (WCAG) version 2.2 AA standard." - Accessibility statement, GOV.UK Design System [https://design-system.service.gov.uk/accessibility-statement/](https://design-system.service.gov.uk/accessibility-statement/)
19. "The team also tests components to make sure they work with a broad range of browsers, devices and assistive technologies – including screen magnifiers, screen readers and speech recognition tools." - Accessibility statement, GOV.UK Design System [https://design-system.service.gov.uk/accessibility-statement/](https://design-system.service.gov.uk/accessibility-statement/)
20. "You’ll need additional research, design, development and testing work to make sure your service is accessible, even when using accessible styles, components and patterns." - Accessibility, GOV.UK Design System [https://design-system.service.gov.uk/accessibility/](https://design-system.service.gov.uk/accessibility/)
21. "Carbon color themes strive to comply with the WCAG 2.1 AA guidelines for contrast" - Accessibility, Carbon Design System (IBM) [https://carbondesignsystem.com/guidelines/accessibility/overview/](https://carbondesignsystem.com/guidelines/accessibility/overview/)
22. "Automated accessibility verification tests (AVT) are run for each change proposed to the Carbon codebase." and "Additional manual tests are done periodically, such as screenreader testing." - Accessibility status, Carbon Design System (IBM) [https://carbondesignsystem.com/components/overview/accessibility-status/](https://carbondesignsystem.com/components/overview/accessibility-status/)
23. "When buttons do not have a persistently displayed label, they must be annotated with a label that will be exposed on hover or focus." - Button accessibility, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/accessibility/](https://carbondesignsystem.com/components/button/accessibility/)
24. "Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the bounding box of each, the circles do not intersect another target or the circle for another undersized target" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 2.5.8 Target Size (Minimum), the Spacing exception [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
25. "Web accessibility evaluation tools can not determine accessibility, they can only assist in doing so." - Selecting Web Accessibility Evaluation Tools, W3C Web Accessibility Initiative [https://www.w3.org/WAI/test-evaluate/tools/selecting/](https://www.w3.org/WAI/test-evaluate/tools/selecting/)
26. "“a11y” stands for “accessibility.”" and "It is a numeronym, with 11 representing the count of letters between the letter a and the letter y." - About, The A11Y Project [https://www.a11yproject.com/about/](https://www.a11yproject.com/about/)
27. "Accessibility, usability, and inclusion are closely related aspects in creating a web that works for everyone." - Accessibility, Usability, and Inclusion, W3C Web Accessibility Initiative [https://www.w3.org/WAI/fundamentals/accessibility-usability-inclusion/](https://www.w3.org/WAI/fundamentals/accessibility-usability-inclusion/)
