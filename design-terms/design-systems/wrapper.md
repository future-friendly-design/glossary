---
term: Wrapper
slug: wrapper
aliases:
  - wrappers
  - wrapper container
  - wrapper element
keywords:
  - wrappers
  - wrapper container
  - wrapper element
tags:
  - design-system
level: foundational
depth: core
summary: "A wrapper is another way to describe a container element that was created to wrap around child elements to become the parent element."
related:
  - parent-component
  - child-component
  - component-anatomy
  - design-element
  - spacing
child_of: parent-component
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "The Best Way to Implement a “Wrapper” in CSS (CSS-Tricks)"
    url: https://css-tricks.com/best-way-implement-wrapper-css/
    type: code
license: CC-BY-4.0
---

# Wrapper

## Definition

A wrapper is another way to describe a container element that was created to wrap around child elements to become the parent element.

A container is a box that holds other things. The things inside it are its [children](child-component.md), and the box is their [parent](parent-component.md), which sets rules for them, such as how much space goes between them. So a wrapper is one kind of parent. People often use the word for a box that was added to help with the layout, and that you can't see in the finished design.

In code, it can also mean something that goes around a finished [component](../component.md), a reusable piece of an interface, to add to what it does.

### Why it matters in design systems

Look at a form field: a label, a line of help text and a box to type in. The label and the help text belong together, so they should sit close to each other, with more space before the box. If all three share one container, a box that holds other things, with one setting for the space between them, every gap is the same. Put a second container around the label and the help text, and that pair can have its own spacing. That second container is a wrapper.

Without it, someone may move the text by hand until it looks right, and the space can be wrong again as soon as the label gets longer.

Wrappers also have a cost. Each one is an extra layer, a named piece in the design file, that someone has to click through and that a developer has to understand. So give each one a clear name, to save people from asking what the extra box is for. That matters most in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, because many people open the same files.

### How teams do it

The word is used at different sizes, from a whole page to a single component.

| Who | What a wrapper goes around |
| --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/styles/layout/), by the UK government | The page. Its layout starts with two wrappers.<sup>1</sup> The first one limits how wide the content can get<sup>2</sup> |
| [React](https://react.dev/learn/passing-props-to-a-component), a common way of building interfaces | Any content. Its guide calls panels and grids visual wrappers<sup>3</sup> |
| [Material UI](https://mui.com/material-ui/guides/composition/), a library of code | One finished component, to add something to it<sup>4</sup> |

### Future friendly approach to wrappers

**Use the word as a message to your developer.** When a container is there only for spacing and alignment, put "wrapper" in its name. It says: this box is here to give its children some rules. If your developer can build it in a better way, they should.

**Some wrappers are only for the design tool, and some translate into code.** Design tools and code don't always align, so sometimes we have to add extra wrappers in Figma, for rules that aren't required in code. An `icon-wrapper` is one of those. It makes sure that an icon lines up with the text it sits next to. A `text-wrapper` is different. It sets the spacing and alignment of the text inside it, so it translates into code.

What a container is allowed to have helps you tell a wrapper from other parent containers.

| | Wrapper | Other parent containers |
| --- | --- | --- |
| Space between the children, and around them | Yes | Yes |
| Alignment | Yes | Yes |
| Background colour, border, round corners, shadow | Usually not | Yes |

These wrappers are in the form field of Future Friendly UI, Sam Gordashko's design system.

| Wrapper | The space it sets |
| --- | --- |
| `label-text-wrapper` | Between the words of the label and the mark that says the field is required |
| `label-wrapper` | Between the label and the description |
| `control-wrapper` | Between the box you type in and the error message |

These three translate into code, and the space they set is real. That is why each of these has a [design token](../design-token.md), a design decision written down with a name, such as `form.field.label-wrapper.gap`.

To try this in your own design file, start here.

* **Name it for what is inside.** `label-wrapper` says more than `wrapper` or `Frame 12`.
* **Rename it when it gets a look of its own.** Once you add a background or a border, people can see it. Give it a name that says what it is, such as `panel`.
* **Tell your developers what the word means to you.** The message only works if they know it. If your team already has another word for this, use that one.

***

### Also called

* **Container** is the closest word, and some people use the two for the same thing.<sup>5</sup> Others separate them. One writer on CSS-Tricks, a website about building web pages, uses wrapper for something that goes around a single thing.<sup>6</sup>
* **Div** is what a developer may say. In HTML, the code that gives a web page its structure, `<div>` is a general container with no meaning of its own.<sup>7</sup>
* **Wrap** is something else in Figma. It is a layout setting that moves things to a new row or column when they no longer fit.<sup>8</sup>

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Design element](design-element.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Parent component](parent-component.md) · [Spacing](../design-tokens/spacing.md) · [Design systems](./)

### Further reading

* Code & specs: [The Best Way to Implement a “Wrapper” in CSS (CSS-Tricks)](https://css-tricks.com/best-way-implement-wrapper-css/)

### Sources

1. "To set up your layout you will need to create 2 wrappers." - Layout, GOV.UK Design System [https://design-system.service.gov.uk/styles/layout/](https://design-system.service.gov.uk/styles/layout/)
2. "which sets the maximum width of the content but does not add any vertical margin or padding" - Layout, GOV.UK Design System [https://design-system.service.gov.uk/styles/layout/](https://design-system.service.gov.uk/styles/layout/)
3. "You will often use the children prop for visual wrappers: panels, grids, etc." - Passing Props to a Component, React [https://react.dev/learn/passing-props-to-a-component](https://react.dev/learn/passing-props-to-a-component)
4. "need to wrap a component in order to enhance it" - Composition, Material UI [https://mui.com/material-ui/guides/composition/](https://mui.com/material-ui/guides/composition/)
5. "The terms wrapper and container can also mean the same thing depending on the developer and what they intend." - The Best Way to Implement a “Wrapper” in CSS, CSS-Tricks [https://css-tricks.com/best-way-implement-wrapper-css/](https://css-tricks.com/best-way-implement-wrapper-css/)
6. "A wrapper, on the other hand, is something that wraps around a single object to provide more functionality and interface to it." - The Best Way to Implement a “Wrapper” in CSS, CSS-Tricks [https://css-tricks.com/best-way-implement-wrapper-css/](https://css-tricks.com/best-way-implement-wrapper-css/)
7. "The `<div>` HTML element is the generic container for flow content." - `<div>`, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div)
8. "Wrap moves child objects to a new row or column when they no longer fit in the frame." - Guide to auto layout, Figma Learn [https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout)
