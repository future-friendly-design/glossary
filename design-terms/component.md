---
term: Component
slug: component
aliases:
  - UI component
  - components
  - design system component
keywords:
  - UI component
  - components
  - design system component
tags:
  - design-system
level: foundational
depth: deep
summary: "A component is a reusable piece of a user interface with specific properties defined to support its function."
related:
  - design-system
  - component-specific-token
  - design-token
  - breaking-change
child_of: design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Web Components (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/API/Web_components
    type: code
  - title: "Atomic Design, chapter 2 (Brad Frost)"
    url: https://atomicdesign.bradfrost.com/chapter-2/
    type: authority
license: CC-BY-4.0
---

# Component

## Definition

A component is a reusable piece of a user interface with specific properties defined to support its function.

A user interface is the part of a product that people see and use, and properties are the settings a component comes with, such as its size. Components are often referred to as the building blocks of a [design system](design-system.md) that can be combined to create larger, more complex parts of the system or application. A design system is a set of related systems that manage design decisions shared across teams, tools and technologies. A button, a text field and a card are all components. The design decisions inside one, such as its colours and [spacing](design-tokens/spacing.md), can each be written down as a [design token](design-token.md), which expresses a design decision in a common language.

### Why it matters in design systems

You press the same kind of button many times a day, and you expect it to look and work the same way each time. A component is how a team makes that happen. The button is designed and built once, then reused.

Without components, each page gets its own button. One has a slightly different colour, and another doesn't work with a keyboard. When the team finds a problem, it has to be fixed on every page, one at a time. With a component, the team fixes it in one place, and the pages that use the component get the fix when they update.

A component is also something people can talk about. In a [design system](design-system.md), the set of related systems that manage a team's design decisions, designers and developers can use the same name for the same thing, such as "button", and the same names for its settings, such as "small". If the design file says one thing and the code says another, someone has to translate every time.

### How teams do it

These teams, tools and guides all describe components. They draw the line in different places.

| Who | What counts as a component |
| --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/components/), by the UK government | A reusable part of an interface.<sup>1</sup> A solution for a whole task or page is a [pattern](https://design-system.service.gov.uk/patterns/) instead<sup>2</sup> |
| [components.build](https://www.components.build/definitions), a published guide to building them | A piece that comes with styling.<sup>3</sup> It calls an unstyled piece a primitive<sup>4</sup> |
| [Base UI](https://base-ui.com/react/overview/about), a library of code | Pieces with no styling at all. Each team adds its own<sup>5</sup> |
| [Figma](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma), a design tool | Almost anything you want to reuse, such as a button, an icon or a layout<sup>6</sup> |

### Common mistake

Naming a component for how it looks. A component called "Pill" is named for its shape, not for what it is or what it does. The day the corners become square, the name is wrong, and changing it is a [breaking change](breaking-change.md), an update that requires an engineer to manually update the code. Name it for its job instead.

### Future friendly approach to components

**Give the design and the code the same names, and let the decisions flow in from above.** The names of a component, its properties and its parts become part of an API, the agreed way one piece of software asks another for something. That agreement is shared with developers, with machines and with agents, which are software that does tasks for you.

Components also sit at the end of the flow of decisions. They are always getting their information from what is happening above them. A [theme](theme.md), the styling decisions for a context such as a [brand](design-tokens/brand.md), can change a colour, and the component picks it up without being rebuilt. A [component-specific token](design-tokens/component-specific-token.md) is a token that tells the system where and when to use your [decision tokens](design-tokens/decision-token.md), the choices your team has made and named for their intended use.

This is the `button` component in Future Friendly UI, Sam Gordashko's design system. In the design file, its neutral colour has a component of its own, `button-neutral`, a [sibling component](design-systems/sibling-component.md). The table shows the whole family.

| What you can name | In this button |
| --- | --- |
| Its parts | `root` (the outer container), `label` (the text), `icon`, `loader` (shown while something is loading) |
| Its colour variations | `neutral`, `signature`, `danger` |
| How much it stands out | `strong`, `standard`, `subtle` |
| Its size | `sm`, `md` (small and medium) |
| Its state | `rest`, `hover`, `active`, `loading`, `inactive`, `disabled` |

The parts are called its [anatomy](design-systems/component-anatomy.md), and they have a family relationship. The `root` is the [parent](design-systems/parent-component.md), a container that sets the rules for what is inside it, such as the space between the icon and the text. The `label`, the `icon` and the `loader` are its [children](design-systems/child-component.md), and they provide the content. When a component does not behave the way you expect, look here first. Most of the time, the rules set by the parent are not cooperating with the children.

The rows for colour, how much it stands out and size are choices. A combination of them, such as a small neutral subtle button, is a [variation](design-systems/variation.md), which is an alternate configuration of the component for a specific use case. [State](design-systems/interaction-state.md) is different. It shows how one variation changes as it is used.

To try this with your own components, start here.

* **Define each name with an example.** Show a picture of the thing and write what the name means to your team. People can disagree about words, and it is fine as long as everyone knows what you are talking about.
* **Let code break the tie.** When two names are both reasonable, align with the one in code as much as possible.
* **Ask whether it needs to be a new component.** If the spacing and the [typography](../terms/typography.md) are the same and only the content is different, you probably already have it.
* **Split one when it has a different job.** A component with many variations can become [sibling components](design-systems/sibling-component.md), which are separate components of the same family. Good reasons are different parts inside, or a purpose of its own, where a designer would never swap one for the other. Splitting can also keep a design file fast. In code, the same family may be fine as one component.

***

### Also called

The word covers more or less depending on who is speaking. In code, a component is the actual thing that does the job in the interface. In a design tool, a team may call anything it publishes in its shared library a component, and that could be a pattern, a template or a whole page. Agree on which one you mean.

* **Pattern** is a close neighbour. Nathan Curtis separates the two. For him, a component is how something does work, and a pattern describes how something should work.<sup>7</sup>
* **Atom, molecule and organism** come from Brad Frost's Atomic Design. Atoms are the basic elements,<sup>8</sup> molecules are simple groups of them,<sup>9</sup> and organisms are relatively complex components made of those smaller pieces.<sup>10</sup> This glossary calls both molecules and organisms [composed components](design-systems/composed-component.md).
* **Web Components** is the name of a set of web technologies for making reusable custom elements.<sup>11</sup> A component does not have to be built with them.

### Related terms and mentions

[Abjad](../language-terms/writing-systems-and-scripts/abjad.md) · [Accessibility](design-systems/accessibility.md) · [Agglutinative language](../language-terms/linguistics/agglutinative-language.md) · [Alias token](design-tokens/alias-token.md) · [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md) · [Architecture decision record](architecture-decision-record.md) · [Autonym](../language-terms/linguistics/autonym.md) · [Bidirectional text](../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brand](design-tokens/brand.md) · [Breaking change](breaking-change.md) · [Case mapping](../programming-terms/internationalization-and-localization/case-mapping.md) · [Casing](design-tokens/casing.md) · [Child component](design-systems/child-component.md) · [Collation](../programming-terms/internationalization-and-localization/collation.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Component anatomy](design-systems/component-anatomy.md) · [Component library](design-systems/component-library.md) · [Component property](design-systems/component-property.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composed component](design-systems/composed-component.md) · [Composite token](design-tokens/composite-token.md) · [Condition](design-systems/condition.md) · [Controlled vocabulary](design-tokens/controlled-vocabulary.md) · [Decision token](design-tokens/decision-token.md) · [Density](design-tokens/density.md) · [Deprecation](design-systems/deprecation.md) · [Design element](design-systems/design-element.md) · [Design system](design-system.md) · [Design token](design-token.md) · [Dialect](../language-terms/linguistics/dialect.md) · [Documentation](design-systems/documentation.md) · [Emphasis](design-tokens/emphasis.md) · [Exonym](../language-terms/linguistics/exonym.md) · [Figma variable](figma-variable.md) · [Handoff](design-systems/handoff.md) · [Hebrew script](../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hierarchy](design-tokens/hierarchy.md) · [ICU](../programming-terms/internationalization-and-localization/icu.md) · [Instance](design-systems/instance.md) · [Interaction state](design-systems/interaction-state.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [L1 speakers](../language-terms/linguistics/l1-speakers.md) · [L2 speakers](../language-terms/linguistics/l2-speakers.md) · [Language](../language-terms/linguistics/language.md) · [Language tag](../programming-terms/internationalization-and-localization/language-tag.md) · [Line height](typography/line-height.md) · [Locale](../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../programming-terms/internationalization-and-localization/localization.md) · [Macrolanguage](../language-terms/linguistics/macrolanguage.md) · [Main component](design-systems/main-component.md) · [Mode](design-systems/mode.md) · [Naming convention](design-tokens/naming-convention.md) · [Naming pattern](design-tokens/naming-pattern.md) · [Nested component](design-systems/nested-component.md) · [Parent component](design-systems/parent-component.md) · [Phoneme](../language-terms/linguistics/phoneme.md) · [Pidgin](../language-terms/linguistics/pidgin.md) · [Pseudolocalization](../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Readability](typography/readability.md) · [Relationship](systems-thinking/relationship.md) · [Scaling](systems-thinking/scaling.md) · [Scoping](design-systems/scoping.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Selection state](design-systems/selection-state.md) · [Separator](design-tokens/separator.md) · [Sibling component](design-systems/sibling-component.md) · [Sign language](../language-terms/linguistics/sign-language.md) · [Slot](design-systems/slot.md) · [Source of truth](source-of-truth.md) · [Spacing](design-tokens/spacing.md) · [Style Dictionary](design-tokens/style-dictionary.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [System](systems-thinking/system.md) · [Tategaki](../language-terms/writing-systems-and-scripts/tategaki.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Text expansion](../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../programming-terms/text-shaping-and-layout/text-shaping.md) · [Theme](theme.md) · [Token description](design-tokens/token-description.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [Truncation](../programming-terms/internationalization-and-localization/truncation.md) · [Typography](../terms/typography.md) · [UNESCO endangerment scale](../language-terms/linguistics/unesco-endangerment-scale.md) · [Validation state](design-systems/validation-state.md) · [Variable collection](design-systems/variable-collection.md) · [Variant](design-systems/variant.md) · [Variation](design-systems/variation.md) · [Versioning](design-systems/versioning.md) · [Vertical text](../terms/vertical-text.md) · [Vertical trim](typography/vertical-trim.md) · [White-label](design-tokens/white-label.md) · [Wrapper](design-systems/wrapper.md) · [Design systems](design-systems/)

### Further reading

* Code & specs: [Web Components (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)
* Foundations: [Atomic Design, chapter 2 (Brad Frost)](https://atomicdesign.bradfrost.com/chapter-2/)

### Sources

1. "Components are reusable parts of a user interface." - Components, GOV.UK Design System [https://design-system.service.gov.uk/components/](https://design-system.service.gov.uk/components/)
2. "Patterns are best practice design solutions for specific user-focused tasks and page types." - Patterns, GOV.UK Design System [https://design-system.service.gov.uk/patterns/](https://design-system.service.gov.uk/patterns/)
3. "A component is a styled, reusable UI unit that adds visual design to primitives" - Definitions, components.build [https://www.components.build/definitions](https://www.components.build/definitions)
4. "A primitive (or, unstyled component) is the lowest‑level building block that provides behavior and accessibility without any styling." - Definitions, components.build [https://www.components.build/definitions](https://www.components.build/definitions)
5. "Base UI components are unstyled, don’t bundle CSS, and don’t prescribe a styling solution." - About Base UI [https://base-ui.com/react/overview/about](https://base-ui.com/react/overview/about)
6. "These could be a whole range of things like buttons, icons, layouts, and more." - Guide to components in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)
7. "Components are how something DOES work, inclusive of tradeoffs and constraints realized through a build process. Patterns describe how something SHOULD work" - Nathan Curtis, Patterns ≠ Components [https://nathanacurtis.substack.com/p/patterns-components-2ce778cbe4e8](https://nathanacurtis.substack.com/p/patterns-components-2ce778cbe4e8)
8. "These atoms include basic HTML elements like form labels, inputs, buttons, and others that can't be broken down any further without ceasing to be functional." - Brad Frost, Atomic Design, chapter 2 [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
9. "In interfaces, molecules are relatively simple groups of UI elements functioning together as a unit." - Brad Frost, Atomic Design, chapter 2 [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
10. "Organisms are relatively complex UI components composed of groups of molecules and/or atoms and/or other organisms." - Brad Frost, Atomic Design, chapter 2 [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
11. "Web Components is a suite of different technologies allowing you to create reusable custom elements" - Web Components, MDN [https://developer.mozilla.org/en-US/docs/Web/API/Web_components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)
