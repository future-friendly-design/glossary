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
updated: 2027-01-02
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

One component can often work in two directions too. When a product in English adds Arabic, which is written right to left, the icon and the label of a button change places. Once a developer sets the direction, the browser moves them, and the space between them, if the button is built with start and end instead of left and right.<sup>1</sup> Your team still has to flip an arrow that means next or back.<sup>2</sup> [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) shows what else changes sides, and what is not flipped.

A component is also something people can talk about. In a [design system](design-system.md), the set of related systems that manage a team's design decisions, designers and developers can use the same name for the same thing, such as "button", and the same names for its settings, such as "small". If the design file says one thing and the code says another, someone has to translate every time.

### How teams do it

These teams, tools and guides all describe components. They draw the line in different places.

| Who | What counts as a component |
| --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/components/), by the UK government | A reusable part of an interface.<sup>3</sup> A solution for a whole task or page is a [pattern](https://design-system.service.gov.uk/patterns/) instead<sup>4</sup> |
| [components.build](https://www.components.build/definitions), a published guide to building them | A piece that comes with styling.<sup>5</sup> It calls an unstyled piece a primitive<sup>6</sup> |
| [Base UI](https://base-ui.com/react/overview/about), a library of code | Pieces with no styling at all. Each team adds its own<sup>7</sup> |
| [Figma](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma), a design tool | Almost anything you want to reuse, such as a button, an icon or a layout<sup>8</sup> |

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

## References

**Parent:** [Design system](design-system.md)

### Related terms and mentions

<details>

<summary>To decide what to build: a new component, a version of one, or a part of one? (6)</summary>

* [Child component](design-systems/child-component.md): a component made only to go inside one kind of parent, such as a menu row. If people need the row somewhere else too, build one that works alone
* [Composed component](design-systems/composed-component.md): a component built from other parts, such as a form field with a label and a box. The label and the box can be used again in other components
* [Nested component](design-systems/nested-component.md): a component that works on its own and is used inside another one. A close button in a window is still the same close button
* [Sibling component](design-systems/sibling-component.md): a separate component of the same family. Splitting a component can help when the parts inside are different, or when designers would never swap one version for the other
* [Variant](design-systems/variant.md): one item in a set of versions in a design tool. A new size can be one of these, and does not have to be a new component
* [Variation](design-systems/variation.md): one way of setting up a component for a use, such as a button for deleting things. In a design file it can be a variant, or a component of its own

</details>

<details>

<summary>To build a component: what is inside, and what can people change? (7)</summary>

* [Component anatomy](design-systems/component-anatomy.md): the parts inside a component and how they are related. When a button looks wrong, the names of the parts help you say where
* [Component property](design-systems/component-property.md): one thing people are allowed to change, such as the size. If it has the same name in the design file and in code, nobody has to match two names
* [Instance](design-systems/instance.md): a linked copy of a component. A change to the original can reach it, until somebody breaks the link
* [Main component](design-systems/main-component.md): the original in a design tool. A change to it can reach every linked copy, so try it in a copy of the file first
* [Parent component](design-systems/parent-component.md): holds other things and sets rules for them. When a label sits too close to an icon, the rule is often on the container around both
* [Slot](design-systems/slot.md): an open space inside a component. With one, a list can hold three items or four without a new variant
* [Spacing](design-tokens/spacing.md): the empty space inside a component and around it. It can come from a token, so that several components change together

</details>

<details>

<summary>To change the look and keep the component: where do the colours and sizes come from? (6)</summary>

* [Brand](design-tokens/brand.md): one kind of theme. A new brand can change the typeface and the corners of the button you already have, and not only its colours
* [Component-specific token](design-tokens/component-specific-token.md): a token usually made for one part of a component. It says which part gets the colour, such as a button's background. Not every system needs these
* [Decision token](design-tokens/decision-token.md): named for how a value is meant to be used. A component can ask for it by that name, and does not need to know which blue it is
* [Design token](design-token.md): a design decision written down with a name. When a button and a menu use the same token, one new value changes both
* [Theme](theme.md): the styling decisions for one context, such as dark mode. One button can change its colours with the theme, so nobody builds a second button
* [Typography](../terms/typography.md): every choice about how text looks. The line height of a button's label can come from a token too, so check it again when the typeface changes

</details>

<details>

<summary>To plan every look of a component: what can happen while somebody uses it? (5)</summary>

* [Accessibility](design-systems/accessibility.md): whether people with disabilities can use what you make. A component that people reach with the keyboard needs a visible focus indicator, the sign that shows where the keyboard is (WCAG 2.2, Level AA)
* [Condition](design-systems/condition.md): what is true about a component right now, such as a pointer over it. It changes while somebody uses the component, and a variation does not
* [Interaction state](design-systems/interaction-state.md): how a component looks while somebody points at it, presses it or waits for it. Ask the developer which of these the component can really have
* [Selection state](design-systems/selection-state.md): a choice that stays, such as a checked box. It needs a look of its own together with hover
* [Validation state](design-systems/validation-state.md): the result of a check, such as a wrong password. The field needs a look for that, and room for a message

</details>

<details>

<summary>To use a component in more languages: what has to be able to change? (4)</summary>

* [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md): making a product ready for other languages. When the words are kept apart from the component, a translation can be put in without building it again
* [Line height](typography/line-height.md): how much space each line takes up. Some languages need taller lines, and then the button may have to grow too
* [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md): text in some scripts runs from right to left, so the parts of a component may have to change sides
* [Text expansion](../programming-terms/internationalization-and-localization/text-expansion.md): a translation can need more space than the original, so a button that fits the word "Views" may not fit the same word in the next language

</details>

<details>

<summary>To share a component with other people: how do they find it, and what happens when it changes? (7)</summary>

* [Breaking change](breaking-change.md): an update that makes an engineer change the code by hand. A new name for a component can be one
* [Component library](design-systems/component-library.md): the collection of components a team publishes. The other names people use can go in the component's description, so that a search finds it
* [Deprecation](design-systems/deprecation.md): marks a component as no longer recommended while it still works. Its description can say what replaces it
* [Documentation](design-systems/documentation.md): shows people how to use a component, and when to choose another one
* [Handoff](design-systems/handoff.md): when a design goes to the people who build it. If the component has the same name in code, they know which one to use
* [Naming convention](design-tokens/naming-convention.md): a team's rules for names. With one rule for design and code, nobody has to work out that two names mean the same button
* [Versioning](design-systems/versioning.md): giving each release a number. If two people see two different buttons, compare the numbers first

</details>

<details>

<summary>Backlinks: 130 pages that link to Component</summary>

**Design systems (33):** [Accessibility](design-systems/accessibility.md) · [Architecture decision record](architecture-decision-record.md) · [Breaking change](breaking-change.md) · [Child component](design-systems/child-component.md) · [Component anatomy](design-systems/component-anatomy.md) · [Component library](design-systems/component-library.md) · [Component property](design-systems/component-property.md) · [Composed component](design-systems/composed-component.md) · [Condition](design-systems/condition.md) · [Deprecation](design-systems/deprecation.md) · [Design element](design-systems/design-element.md) · [Design system](design-system.md) · [Documentation](design-systems/documentation.md) · [Figma variable](figma-variable.md) · [Handoff](design-systems/handoff.md) · [Instance](design-systems/instance.md) · [Interaction state](design-systems/interaction-state.md) · [Main component](design-systems/main-component.md) · [Mode](design-systems/mode.md) · [Nested component](design-systems/nested-component.md) · [Parent component](design-systems/parent-component.md) · [Scoping](design-systems/scoping.md) · [Selection state](design-systems/selection-state.md) · [Sibling component](design-systems/sibling-component.md) · [Slot](design-systems/slot.md) · [Source of truth](source-of-truth.md) · [Theme](theme.md) · [Validation state](design-systems/validation-state.md) · [Variable collection](design-systems/variable-collection.md) · [Variant](design-systems/variant.md) · [Variation](design-systems/variation.md) · [Versioning](design-systems/versioning.md) · [Wrapper](design-systems/wrapper.md)

**Writing systems & script terms (10):** [Abjad](../language-terms/writing-systems-and-scripts/abjad.md) · [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md) · [Bidirectional text](../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Hebrew script](../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Tategaki](../language-terms/writing-systems-and-scripts/tategaki.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Vertical text](../terms/vertical-text.md)

**Language & linguistic terms (16):** [Agglutinative language](../language-terms/linguistics/agglutinative-language.md) · [Autonym](../language-terms/linguistics/autonym.md) · [Creole](../language-terms/linguistics/creole.md) · [Dialect](../language-terms/linguistics/dialect.md) · [Endangered language](../language-terms/linguistics/endangered-language.md) · [Ethnologue](../language-terms/linguistics/ethnologue.md) · [Exonym](../language-terms/linguistics/exonym.md) · [Glottolog](../language-terms/linguistics/glottolog.md) · [L1 speakers (first language)](../language-terms/linguistics/l1-speakers.md) · [L2 speakers (second language)](../language-terms/linguistics/l2-speakers.md) · [Language](../language-terms/linguistics/language.md) · [Macrolanguage](../language-terms/linguistics/macrolanguage.md) · [Phoneme](../language-terms/linguistics/phoneme.md) · [Pidgin](../language-terms/linguistics/pidgin.md) · [Sign language](../language-terms/linguistics/sign-language.md) · [UNESCO endangerment scale](../language-terms/linguistics/unesco-endangerment-scale.md)

**Typography (13):** [Ascender](typography/ascender.md) · [Baseline](typography/baseline.md) · [Cap height](typography/cap-height.md) · [Descender](typography/descender.md) · [Figure styles](typography/figure-styles.md) · [Font size](typography/font-size.md) · [Leading](typography/leading.md) · [Legibility](typography/legibility.md) · [Line height](typography/line-height.md) · [Line length](typography/line-length.md) · [Measure](typography/measure.md) · [Readability](typography/readability.md) · [Vertical trim](typography/vertical-trim.md)

**Design tokens (19):** [Alias token](design-tokens/alias-token.md) · [Brand](design-tokens/brand.md) · [Casing](design-tokens/casing.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composite token](design-tokens/composite-token.md) · [Controlled vocabulary](design-tokens/controlled-vocabulary.md) · [Density](design-tokens/density.md) · [Design token](design-token.md) · [Emphasis](design-tokens/emphasis.md) · [Hierarchy](design-tokens/hierarchy.md) · [Naming convention](design-tokens/naming-convention.md) · [Naming pattern](design-tokens/naming-pattern.md) · [Separator](design-tokens/separator.md) · [Spacing](design-tokens/spacing.md) · [Token description](design-tokens/token-description.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [White-label](design-tokens/white-label.md)

**Systems thinking (3):** [Relationship](systems-thinking/relationship.md) · [Scaling](systems-thinking/scaling.md) · [System](systems-thinking/system.md)

**Programming Terms (1):** [CSS](../programming-terms/css.md)

**Font terms (3):** [Ascent and descent](../programming-terms/fonts/ascent-and-descent.md) · [Font coverage](../programming-terms/fonts/font-coverage.md) · [GPOS](../programming-terms/fonts/gpos.md)

**Internationalization & localization terms (13):** [Case mapping](../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../programming-terms/internationalization-and-localization/collation.md) · [ICU](../programming-terms/internationalization-and-localization/icu.md) · [Input method editor (IME)](../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Keyboard layout](../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language tag](../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../programming-terms/internationalization-and-localization/localization.md) · [Pseudolocalization](../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (2):** [Reordering](../programming-terms/text-shaping-and-layout/reordering.md) · [Text shaping](../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (16):** [Character](../programming-terms/text-in-software/character.md) · [Character encoding](../programming-terms/text-in-software/character-encoding.md) · [Code point](../programming-terms/text-in-software/code-point.md) · [Code unit](../programming-terms/text-in-software/code-unit.md) · [Enclosing mark](../programming-terms/text-in-software/enclosing-mark.md) · [Full-width](../programming-terms/text-in-software/full-width.md) · [Grapheme](../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../programming-terms/text-in-software/grapheme-cluster.md) · [Normalization](../programming-terms/text-in-software/normalization.md) · [Precomposed character](../programming-terms/text-in-software/precomposed-character.md) · [Segmentation](../programming-terms/text-in-software/segmentation.md) · [Spacing combining mark](../programming-terms/text-in-software/spacing-combining-mark.md) · [Surrogate pair](../programming-terms/text-in-software/surrogate-pair.md) · [Unicode](../programming-terms/text-in-software/unicode.md) · [UTF-16](../programming-terms/text-in-software/utf-16.md) · [UTF-8](../programming-terms/text-in-software/utf-8.md)

**Browse by topic (1):** [Typography](../terms/typography.md)

</details>

### Further learning

* Code & specs: [Web Components (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)
* Foundations: [Atomic Design, chapter 2 (Brad Frost)](https://atomicdesign.bradfrost.com/chapter-2/)

## Cited sources

1. "If you write the style sheet correctly, CSS will automatically mirror the layout." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
2. Under "What to mirror": "Icons or animations that imply directionality or motion like back/forward buttons or progress bars" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
3. "Components are reusable parts of a user interface." - Components, GOV.UK Design System [https://design-system.service.gov.uk/components/](https://design-system.service.gov.uk/components/)
4. "Patterns are best practice design solutions for specific user-focused tasks and page types." - Patterns, GOV.UK Design System [https://design-system.service.gov.uk/patterns/](https://design-system.service.gov.uk/patterns/)
5. "A component is a styled, reusable UI unit that adds visual design to primitives" - Definitions, components.build [https://www.components.build/definitions](https://www.components.build/definitions)
6. "A primitive (or, unstyled component) is the lowest‑level building block that provides behavior and accessibility without any styling." - Definitions, components.build [https://www.components.build/definitions](https://www.components.build/definitions)
7. "Base UI components are unstyled, don’t bundle CSS, and don’t prescribe a styling solution." - About Base UI [https://base-ui.com/react/overview/about](https://base-ui.com/react/overview/about)
8. "These could be a whole range of things like buttons, icons, layouts, and more." - Guide to components in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)
