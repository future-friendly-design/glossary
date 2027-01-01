# Design systems

### Terms by topic

{% hint style="info" %}
This glossary does not cover every design system term. Select a linked term to navigate to its glossary page to learn more.

If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}



#### Design systems and what they are made of

Design system is the parent of every term in this section except CSS, the code that styles web pages, and Script (programming), a set of instructions that a computer follows. Components are one of the systems inside it, and design tokens, another one, have [a section of their own](../design-tokens/).

[**Design system**](../design-system.md)

A design system is a set of related systems that support an organization's growth by creating, managing, and evolving design decisions shared across teams, tools and technologies.

[**Component**](../component.md)

A component is a reusable piece of a user interface with specific properties defined to support its function.



#### How a component is set up and shared

A component has an original, linked copies of it, and settings that people can change. A component library is where a team shares the finished ones.

[**Main component**](main-component.md)

The main component is where you assign the properties that can be configured when someone uses an instance of that component.

[**Instance**](instance.md)

An instance is a linked copy of a component that you can use in your designs.

[**Component property**](component-property.md)

A component property is something you are allowed to change on a component, such as its size, its label or whether it shows an icon.

[**Variant**](variant.md)

If you have many versions of a component inside of a set, it's called a component set, and each one of the items in the component set is called a variant.

[**Variation**](variation.md)

Variation is a term used to describe an alternate configuration of a component that exists in the design system for a specific use case.

[**Slot**](slot.md)

A slot is a placeholder box inside a component where you can put whatever you need.

[**Component library**](component-library.md)

A component library is the part of a design system that holds the components a team publishes for other people to use.



#### How components fit together

A component is made of parts, and it can be a part of something bigger. These terms name the parts and the ways components relate to each other.

[**Component anatomy**](component-anatomy.md)

Component anatomy is the parts that live inside a component and how we understand the relationships between them.

[**Design element**](design-element.md)

Design elements refer to the anatomic parts used by designers in their tool of choice.

[**Parent component**](parent-component.md)

A parent component defines the boundaries and the rules for all the children within it.

[**Child component**](child-component.md)

A child component is created as a dedicated part of a composed component (its parent component).

[**Wrapper**](wrapper.md)

A wrapper is another way to describe a container element that was created to wrap around child elements to become the parent element.

[**Composed component**](composed-component.md)

When a component is built by combining other parts from the system, it is referred to as being composed.

[**Nested component**](nested-component.md)

A nested component is any standalone component that is currently being used within a composed component.

[**Sibling component**](sibling-component.md)

When a component has many variations, it can be split into sibling components.



#### How components change, and who can use them

A state is how a component looks because a condition has changed. Accessibility is about whether people with disabilities can use what you make.

[**Condition**](condition.md)

Condition is a term used to describe the current state that an interactive component is in, which determines its visual presentation and behaviour.

[**Interaction state**](interaction-state.md)

Interaction states are temporary changes to a component triggered by user input that provide feedback.

[**Selection state**](selection-state.md)

Selection states define styling changes due to persistent behaviours that require state management between interactions.

[**Validation state**](validation-state.md)

Validation states communicate the system status of user input and form data without affecting interaction capability.

[**Accessibility**](accessibility.md)

Accessibility means that people with disabilities can use what you design and build.



#### Looking after a design system

These terms are about where decisions live, why they were made and what happens when they change.

[**Source of truth**](../source-of-truth.md)

A source of truth is the place a team trusts for the current version of a design decision, shared across all the touch points for the team.

[**Architecture decision record**](../architecture-decision-record.md)

An architecture decision record (ADR) is a living decision log (basically a "why we did this" diary) and template you (or an LLM) can complete each time you make a decision about a part of your design system.

[**Breaking change**](../breaking-change.md)

A breaking change is an update to a design system that requires an engineer to manually update the code.

[**Documentation**](documentation.md)

Documentation is the part of a design system that shows people how to use it.

[**Handoff**](handoff.md)

Handoff is when a design goes from the people who designed it to the people who will build it.

[**CSS**](../../programming-terms/css.md)

CSS, short for Cascading Style Sheets, is the code that styles web pages, such as their colours, text, spacing and layout.

[**Script (programming)**](../../programming-terms/script-programming.md)

In programming, a script is a set of written instructions that a computer follows to do a task, such as turning a file of design tokens into CSS.

[**Versioning**](versioning.md)

Versioning is giving each release of a design system its own number, so people know which snapshot in time they are using.

[**Deprecation**](deprecation.md)

Deprecation is marking a part of a design system as no longer recommended while it still works, so people have time to move to its replacement.

[**Governance**](governance.md)

Governance is how a team decides who can change a design system, and how each change is asked for, approved and shared.



#### Themes and how Figma switches them

A theme is a set of design decisions, and a mode is how you switch between them. The other terms are Figma features for storing those decisions and choosing where they show up.

[**Theme**](../theme.md)

A theme defines the styling decisions applied to the graphic elements of an interface that shape the look and feel of websites and software applications within a specific context, such as a brand, platform, or user preference.

[**Platform**](platform.md)

A platform is a foundational environment or framework to build and run applications and services that have specific requirements.

[**Mode**](mode.md)

A mode is one of the sets of values you can switch between, where the names stay the same and the values change.

[**Figma variable**](../figma-variable.md)

A Figma variable is a named, reusable value in Figma that can change based on a condition, such as light or dark mode.

[**Variable collection**](variable-collection.md)

A variable collection is a group of related variables in Figma.

[**Extended collection**](extended-collection.md)

An extended collection is a variable collection in Figma that keeps its connection to a parent collection and changes only the values that are different.

[**Scoping**](scoping.md)

Scoping is a setting on a Figma variable that limits where it shows up, so that people don't see it when they don't need it.

[**Style**](style.md)

A style is a set of properties or attributes that you define once in Figma and reuse across your design.

[**Text style**](text-style.md)

A text style combines a lot of different properties and attributes into one composite style for text.
