---
term: Component library
slug: component-library
aliases:
  - component libraries
  - UI library
  - design library
  - Figma library
keywords:
  - component libraries
  - UI library
  - design library
  - Figma library
  - Library
  - Shared library
tags:
  - design-system
level: foundational
depth: core
summary: "A component library is the part of a design system that holds the components a team publishes for other people to use."
tool_names:
  figma: Library
  penpot: Shared library
related:
  - component
  - design-system
  - main-component
  - instance
child_of: design-system
contrasts_with:
  - design-system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Guide to libraries in Figma (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma
    type: design-tool
  - title: "Design Systems 101 (Nielsen Norman Group)"
    url: https://www.nngroup.com/articles/design-systems-101/
    type: authority
license: CC-BY-4.0
---

# Component library

## Definition

A component library is the part of a design system that holds the components a team publishes for other people to use.

A [design system](../design-system.md) is a set of related systems, and the library is one of its parts. A [component](../component.md) is a reusable piece of a user interface, such as a button. There are often two libraries that belong together. One is in a design tool, for people who draw screens, and the other is in code, for people who build them. When a team has both, the one in the design tool is often meant to represent the one in code. Some teams make their own, and others build on a library that someone else has made.

### Why it matters in design systems

You see the same buttons, menus and forms on every page of a product. If each designer and each developer made their own, they would not stay the same for long. A component library gives everyone the finished ones, so people can spend their time on what is new.

Two things decide how well it works.

* **The two sides match.** When a screen is made with [components](../component.md), the reusable pieces, that also exist in code, a developer can recognize them and build it quickly. When a component exists on one side only, someone finds out late.
* **People can find what they need.** A library is for the people who use it, not only for those who build it. If your team calls a small rounded label a chip and a designer searches for "pill", they may find nothing and draw a new one.

A change to the library also has to reach the people who use it. In a design tool, publishing can be a step of its own. In Figma, a change to a published component reaches other files only after you publish it again,<sup>1</sup> and the people who use the library can then accept or ignore the update.<sup>2</sup> That is why a [breaking change](../breaking-change.md), an update that other people have to fix in the code or in their designs, needs a warning before it goes out.

### How teams do it

These published libraries reach people in different ways.

| Library | What you get |
| --- | --- |
| [Material UI](https://mui.com/material-ui/getting-started/installation/) | A package of finished code components that a developer installs<sup>3</sup> |
| [Base UI](https://base-ui.com/react/overview/about) | Code components with no styling. Each team adds its own look<sup>4</sup> |
| [shadcn/ui](https://ui.shadcn.com/docs) | The code of each component, which you can then change yourself.<sup>5</sup> It says it is not a component library, but a way to build your own<sup>6</sup> |
| [U.S. Web Design System](https://designsystem.digital.gov/documentation/getting-started-for-designers/), by the United States government | Design files for Figma and Sketch, two design tools.<sup>7</sup> The website also shows the components in code |

In a design tool, a library can hold more than components. A Figma library is a collection of design assets, like components, [styles](style.md) and [variables](../figma-variable.md).<sup>8</sup>

### Future friendly approach to component libraries

**Keep the design library and the code library telling the same story, and make the right component easy to find.** Material Design is a good one to look at. It is Google's design system, and [Nielsen Norman Group](https://www.nngroup.com/articles/design-systems-101/) describes its component library.<sup>9</sup> The version of it in Figma represents a package of code that is available to developers. If you make a screen for an Android app from those components, and don't change them very much, a developer can use the matching code to build it.

To try this with your own library, start here.

* **Put the finished components where people look first.** Keep the small internal pieces out of the way, but still publish them, because the finished components depend on them.
* **Add the other names people might search for.** Put them in the component's description, so a search for "pill" can find the component your team calls a chip.
* **Warn people before a breaking change.** Tell them before you publish it, so nobody is surprised by the update.

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Shared library: the name in [Penpot](https://help.penpot.app/user-guide/design-systems/libraries/), a design tool
* Design library: also used by [Nielsen Norman Group](https://www.nngroup.com/articles/design-systems-101/)
* Pattern library: the main name in [Atomic Design](https://atomicdesign.bradfrost.com/chapter-1/), a method by Brad Frost. Other people use it for a library that shows how the single pieces combine, so ask what a team means

### Related terms and mentions

<details>

<summary>To fill a library: what goes in, and what do people see first? (7)</summary>

* [Child component](child-component.md): a piece made only to go inside a bigger one. You can keep it out of the way and still publish it, because the finished component depends on it
* [Component](../component.md): a reusable piece of an interface. When one exists only in the design library and not in the code library, somebody finds out late
* [Design token](../design-token.md): a design decision written down with a name. A Figma library can share the variables and styles that bring it into Figma
* [Figma variable](../figma-variable.md): a value saved under a name in Figma. A Figma library can share variables too
* [Main component](main-component.md): the original of a component in a design tool. When it is in a library, the copies in other files are linked to it
* [Sibling component](sibling-component.md): a separate component of the same family. Each one has its own place in the list, so people can see that it exists
* [Style](style.md): a set of settings saved in Figma, such as those for a heading. A Figma library can share styles too

</details>

<details>

<summary>To change something in a library: how does the change reach people? (4)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. Tell people before you publish one, so that nobody is surprised
* [Deprecation](deprecation.md): marks a part as no longer recommended while it still works. In the library, the mark helps people to choose the new button and not the old one
* [Governance](governance.md): how a team decides who can change the design system. A team can limit who may publish the library
* [Versioning](versioning.md): giving each release a number. Some teams give the whole library one number, and others number each component

</details>

<details>

<summary>To help people find and trust a library: where do they look? (3)</summary>

* [Documentation](documentation.md): shows people how to use the design system. The library holds the button, and the documentation says when to choose it
* [Platform](platform.md): an environment that apps are built for, such as Android or iOS. When each has code of its own, a separate library for each can help developers find theirs
* [Source of truth](../source-of-truth.md): the place a team trusts for the current version of a decision. If the design library and the code library disagree, it tells people which one to follow

</details>

<details>

<summary>Backlinks: 16 pages that link to Component library</summary>

**Design systems (15):** [Breaking change](../breaking-change.md) · [Child component](child-component.md) · [Component](../component.md) · [Composed component](composed-component.md) · [Deprecation](deprecation.md) · [Design system](../design-system.md) · [Documentation](documentation.md) · [Governance](governance.md) · [Instance](instance.md) · [Main component](main-component.md) · [Platform](platform.md) · [Sibling component](sibling-component.md) · [Source of truth](../source-of-truth.md) · [Style](style.md) · [Versioning](versioning.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md)

</details>

### Further learning

* Design tools: [Guide to libraries in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma)
* Foundations: [Design Systems 101 (Nielsen Norman Group)](https://www.nngroup.com/articles/design-systems-101/)

## Cited sources

1. "If you want those changes to be reflected in your library, you will also need to publish those changes to the library." - Guide to libraries in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma](https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma)
2. "Anyone with can edit access to a file can review and accept or ignore the changes." - Guide to libraries in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma](https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma)
3. "Run one of the following commands to add Material UI to your project" - Installation, Material UI [https://mui.com/material-ui/getting-started/installation/](https://mui.com/material-ui/getting-started/installation/)
4. "Base UI is an unstyled React component library for building accessible user interfaces." - About Base UI [https://base-ui.com/react/overview/about](https://base-ui.com/react/overview/about)
5. "shadcn/ui hands you the actual component code. You have full control to customize and extend the components to your needs." - Introduction, shadcn/ui [https://ui.shadcn.com/docs](https://ui.shadcn.com/docs)
6. "This is not a component library. It is how you build your component library." - Introduction, shadcn/ui [https://ui.shadcn.com/docs](https://ui.shadcn.com/docs)
7. "USWDS 3 design assets are maintained in Figma and Sketch formats." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
8. "In Figma, a library is a collection of design assets, like components, styles, and variables." - Guide to libraries in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma](https://help.figma.com/hc/en-us/articles/360041051154-Guide-to-libraries-in-Figma)
9. "Google’s Material 3 Design system features a component library, which includes implementation guidelines and resources for specific development frameworks" - Design Systems 101, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-101/](https://www.nngroup.com/articles/design-systems-101/)
