# Design tokens

### Terms by topic

{% hint style="info" %}
This glossary does not cover every design token term. Select a linked term to navigate to its glossary page to learn more.

If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}



#### Design tokens and how they are organized

Design token is the parent of every term in this section. Token structure is how the design tokens in a design system are organized and named, and the next three terms are its tiers.

[**Design token**](../design-token.md)

A design token expresses a design decision in a common language that is platform agnostic and sharable across disciplines, tools and technologies.

[**Token structure**](token-structure.md)

Token structure is how your design decisions are organized and named to support scaling, automation, and adoption across cross-functional teams in the tools and technology of their choice.



#### The parts of a token

A design token has four main parts.

[**Token name**](token-name.md)

The token name is the most important part of a design token, because it is the ID of the design decision.

[**Token value**](token-value.md)

The token value is the part of a design token that tells us what was actually decided.

[**Token type**](token-type.md)

The token type is the part of a design token that tells the system what design property the decision can be applied to.

[**Token description**](token-description.md)

The token description is an optional part of a design token, a set of mini instructions baked into the design decision.



#### How names are written

A naming convention is made of three sets of rules. The controlled vocabulary is about the words, the naming pattern is about their order, and the syntax is about the formatting. Separators and casing are parts of the syntax.

[**Naming convention**](naming-convention.md)

A naming convention is the full set of rules a team uses to create names: which words to use, what order they go in, and how they are written.

[**Controlled vocabulary**](controlled-vocabulary.md)

A controlled vocabulary defines the semantic rules and vocabulary choices that ensure names are meaningful, consistent, and aligned with design intent across the system.

[**Naming pattern**](naming-pattern.md)

A naming pattern is the structural template that defines how different parts combine to create a complete name in a consistent, repeatable order.

[**Syntax**](syntax.md)

Syntax defines the technical formatting rules for how names are written and structured in a system.

[**Separator**](separator.md)

A separator is a character used to divide words in multi-word names for readability.

[**Casing**](casing.md)

Casing is the part of syntax that sets how capital and small letters are used in a name, and how its words are joined.



#### What stands out, and what comes first

These two are easy to mix up, and names are often where it happens. Emphasis is defined for a component. Hierarchy is decided on the page it is used on.

[**Emphasis**](emphasis.md)

In design systems, emphasis refers to a combination of design decisions that draws attention to a specific part of the design to create a focal point that guides user behaviour.

[**Hierarchy**](hierarchy.md)

In design systems, hierarchy defines the order of importance of each element, guiding users through related content in a meaningful order.



#### The three tiers

A token structure is usually described as three tiers, with information flowing from the first to the last.

[**Option token**](option-token.md)

When it comes to describing token structure (also known as token architecture), option tokens are the first tier, the options you have to choose from when working on a project.

[**Decision token**](decision-token.md)

When it comes to describing token structure (also known as token architecture), decision tokens are the middle tier, the decisions you make about how you intend things to work in your system once you start to narrow down your options.

[**Component-specific token**](component-specific-token.md)

When it comes to describing token structure (also known as token architecture), component-specific tokens are the last tier, the tokens that tell the system where and when to use your decision tokens.



#### Across the tiers

An alias token is not a tier. A token in any tier can be one.

[**Alias token**](alias-token.md)

An alias token has a value referencing another token and a unique name.



#### How tokens combine

Tokens can hold several values, sit in groups, line up on a scale, and change their names on the way into code.

[**Composite token**](composite-token.md)

If a token is a design decision, a composite token is a composite design decision, meaning its value requires more than just one property.

[**Token group**](token-group.md)

A token group holds related design tokens together, and the periods or dots in a token's name are the notation for it.

[**Scale**](scale.md)

A scale represents a range of design decisions, organized and named to communicate a progressional relationship.

[**Token flattening**](token-flattening.md)

Token flattening is when developers remove the groups from token names as they transform tokens, based on their programming needs and preferences.



#### Brands and theming

These terms build on [Theme](../theme.md), the styling decisions for a specific context. They describe what can be switched, and what a brand brings with it.

[**Theme dimension**](theme-dimension.md)

A theme dimension is one of the switches in a design system's theming, such as which brand is active, light or dark mode, or density.

[**Brand**](brand.md)

In a design system, a brand is an optional theme that brings together the decisions that make a product look and feel unique.

[**White-label**](white-label.md)

A white-label design system is one that could work for any brand, with one set of components that you theme for every new client.

[**Density**](density.md)

Density is how tight or roomy the spacing in an interface is, which decides how much people can see at one time.



#### What tokens describe

These are some of the design decisions that tokens hold.

[**Colour ramp**](colour-ramp.md)

A colour ramp is a scale for one hue, such as blue, narrowed down to a short list of steps you have to choose from.

[**Elevation**](elevation.md)

Elevation is how far something looks lifted off the page, or pressed into it.

[**Spacing**](spacing.md)

Spacing is the empty space between things on a page, and around the things inside a container.

[**Breakpoint**](breakpoint.md)

A breakpoint is the width at which a design changes to suit a smaller or larger screen.



#### The shared format and the tools

Here are the group behind the shared format for token files, and a tool that turns those files into code.

[**Design Tokens Community Group**](design-tokens-community-group.md)

The Design Tokens Community Group (DTCG) is the group that writes and looks after the common language for design tokens, which people call the spec.

[**Style Dictionary**](style-dictionary.md)

Style Dictionary is a tool engineers use to transform design tokens from their platform-agnostic format into whatever programming needs are required to use them in code.



#### From the Design systems section

These terms live in the [Design systems](../design-systems/) section, and the pages above lean on them.

[**Design system**](../design-system.md)

A design system is a set of related systems that support an organization's growth by creating, managing, and evolving design decisions shared across teams, tools and technologies.

[**Component**](../component.md)

A component is a reusable piece of a user interface with specific properties defined to support its function.

[**Source of truth**](../source-of-truth.md)

A source of truth is the place a team trusts for the current version of a design decision, shared across all the touch points for the team.

[**Architecture decision record**](../architecture-decision-record.md)

An architecture decision record (ADR) is a living decision log (basically a "why we did this" diary) and template you (or an LLM) can complete each time you make a decision about a part of your design system.

[**Breaking change**](../breaking-change.md)

A breaking change is an update to a design system that requires an engineer to manually update the code.



#### Where tokens are used

These terms live in the [Design systems](../design-systems/) section.

[**Theme**](../theme.md)

A theme defines the styling decisions applied to the graphic elements of an interface that shape the look and feel of websites and software applications within a specific context, such as a brand, platform, or user preference.

[**Figma variable**](../figma-variable.md)

A Figma variable is a named, reusable value in Figma that can change based on a condition, such as light or dark mode.



#### Terms being written

These pages are placeholders for terms the pages above lean on. They are the list of what comes next.

[**Pure alias**](pure-alias.md)

Entry in progress.
