---
term: Design token
slug: design-token
aliases:
  - token
  - design tokens
keywords:
  - token
  - design tokens
tags:
  - design-token
level: foundational
depth: deep
summary: "A design token expresses a design decision in a common language that is platform agnostic and sharable across disciplines, tools and technologies."
related:
  - token-structure
  - option-token
  - decision-token
  - component-specific-token
  - alias-token
  - figma-variable
  - design-system
child_of: design-system
contrasts_with:
  - figma-variable
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
  - title: "Guide to variables in Figma (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma
    type: design-tool
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Design token

## Definition

A design token expresses a design decision in a common language that is platform agnostic and sharable across disciplines, tools and technologies.

Platform agnostic means it does not belong to any one tool or programming language, and sharable across disciplines means designers, engineers and others can all use the same one. How your tokens are organized and named is your [token structure](design-tokens/token-structure.md), often sorted into tiers, or levels. In this glossary they are called [option tokens](design-tokens/option-token.md), [decision tokens](design-tokens/decision-token.md) and [component-specific tokens](design-tokens/component-specific-token.md). A token whose [value](design-tokens/token-value.md) references another token is an [alias token](design-tokens/alias-token.md).

### Why it matters in design systems

Anyone who has handed a design to an engineer knows the back and forth about which blue, how much space and which corner. A design token ends a lot of it. It is one design decision written down with a name and a value, such as `page-background` and the exact white it uses. (This name is made up.) The designer uses the name, the engineer uses the same name, and nobody has to measure a picture or copy a colour code by hand.

Without design tokens, the same blue is typed into the website, the phone app and the design file separately. When it changes, somebody has to find every copy, and the ones they miss stay the old blue. With design tokens, the decision is stored once. Tools can turn it into the code each [platform](design-systems/platform.md) needs, so the website and the app get the same change.

Design tokens are a big part of a [design system](design-system.md), a set of related systems that manage the design decisions shared across teams, tools and technologies. They give designers and engineers a common language, so engineers can build [components](component.md) with the same decisions designers used. A component is a part you reuse, such as a button.

### How teams do it

These published design systems all use design tokens. Each one stresses a different part of the idea.

| Design system | How it describes a design token |
| --- | --- |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | A name and a value, for a small design decision you can repeat<sup>1</sup> |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | A link between a use, such as text that should stand out, and a value<sup>2</sup> |
| [Fluent 2](https://fluent2.microsoft.design/design-tokens), by Microsoft | A stored value, so that nobody types in pixels and colour codes<sup>3</sup> |
| [USWDS](https://designsystem.digital.gov/design-tokens/), the U.S. government's design system | A fixed set of values that all of its visual design is built from<sup>4</sup> |

Salesforce originally introduced design tokens to make it easier to update designs across several platforms.<sup>5</sup>

The [Design Tokens Community Group](design-tokens/design-tokens-community-group.md), a W3C community group, publishes a format for writing tokens in files that tools can read. The group says it is not a W3C standard.<sup>6</sup> In that format, a token needs a [name](design-tokens/token-name.md) and a value.<sup>7</sup> It can also have a [type](design-tokens/token-type.md), which says what kind of value it is. A token without its own type takes one from the token it [references](design-tokens/alias-token.md),<sup>8</sup> or else from the [group](design-tokens/token-group.md) of tokens it sits in,<sup>9</sup> and a token whose type cannot be worked out is not valid.<sup>10</sup> A [description](design-tokens/token-description.md), a short note on what the token is for, is optional.<sup>11</sup>

### Common mistake

Treating a design token and a Figma variable as the same thing. A design token does not belong to any one tool. A Figma variable or [style](design-systems/style.md) is a way to use a design token in Figma, and it is not the token. Figma describes variables as a way to implement design tokens.<sup>12</sup> The two can hold different things, so check what each tool supports before you assume a value will arrive unchanged in code.

### Future friendly approach to design tokens

**Treat the name as the ID of the design decision.** We think the name is the most important part. A token packages up the essential information about a design decision. It tells you who, what, where, when, why and sometimes how, in a way that can live in code.

A design token is a way of capturing and expressing your design decisions, written in a common language that engineers can transform, or turn into, whatever programming language they want. Designers and engineers then share a common language they can use in any tool and technology they choose, and the code becomes the [source of truth](source-of-truth.md), the one place everyone trusts for the current answer. Designers don't have to write code to produce engineer-ready code, and engineers can build components with tokens shared with designers.

The token in this table comes from Future Friendly UI, Sam Gordashko's design system.

| Part | In this token |
| --- | --- |
| Name | `colors.light.gray.12` |
| Value | `#202020`, a very dark grey |
| Type | `color` |
| Description | none, because it is optional |

The name reads from the widest group to the narrowest: `colors` for the kind of decision, `light` for the light set, `gray` for the family of colours, and `12` for the step on the [scale](design-tokens/scale.md). In a token file, `colors`, `light` and `gray` are groups and `12` is the token's own name. Written together with periods, they make the full name shown here.

To try this in your own system, start here.

* **Name with care.** The name is how a person, a tool or an agent (software that does tasks for you) finds the decision, so agree on its rules, called a [naming convention](design-tokens/naming-convention.md), with the people who will use it.
* **Record why, not only what.** A token can hint at why a decision exists, through its name or description. It does not hold the full reasoning behind it.<sup>13</sup> Why you chose it over something else belongs in an [architecture decision record](architecture-decision-record.md), a short note of a decision and its reasons.
* **Keep the source of truth in code.** Bring the tokens into design tools through an import, a plugin or an automation, so a change is made once and travels to everyone.

***

### Also called

People say "token" for short,<sup>14</sup> and "design tokens" for more than one. You may also hear "variable", as in [Figma variable](figma-variable.md), which is Figma's word for its own stored value,<sup>15</sup> and not another name for a token.

### Related terms and mentions

[Alias token](design-tokens/alias-token.md) · [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md) · [Architecture decision record](architecture-decision-record.md) · [Armenian script](../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Breaking change](breaking-change.md) · [Canadian Aboriginal Syllabics script](../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Case mapping](../programming-terms/internationalization-and-localization/case-mapping.md) · [Casing](design-tokens/casing.md) · [CJK](../language-terms/writing-systems-and-scripts/cjk.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Complex text layout](../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](component.md) · [Component anatomy](design-systems/component-anatomy.md) · [Component library](design-systems/component-library.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composite token](design-tokens/composite-token.md) · [Controlled vocabulary](design-tokens/controlled-vocabulary.md) · [Cyrillic script](../language-terms/writing-systems-and-scripts/cyrillic.md) · [Decision token](design-tokens/decision-token.md) · [Deprecation](design-systems/deprecation.md) · [Design element](design-systems/design-element.md) · [Design system](design-system.md) · [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) · [Devanagari script](../language-terms/writing-systems-and-scripts/devanagari.md) · [Dialect](../language-terms/linguistics/dialect.md) · [Documentation](design-systems/documentation.md) · [Elevation](design-tokens/elevation.md) · [Ethiopic script](../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Faux bold](../programming-terms/fonts/faux-bold.md) · [Faux italic](../programming-terms/fonts/faux-italic.md) · [Figma variable](figma-variable.md) · [Figure styles](typography/figure-styles.md) · [Font](../programming-terms/fonts/font.md) · [Font weight](../programming-terms/fonts/font-weight.md) · [Georgian script (Mkhedruli)](../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../language-terms/writing-systems-and-scripts/han-characters.md) · [Handoff](design-systems/handoff.md) · [Hanging baseline](../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../language-terms/writing-systems-and-scripts/hiragana.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Katakana script](../language-terms/writing-systems-and-scripts/katakana.md) · [Kerning](typography/kerning.md) · [Language](../language-terms/linguistics/language.md) · [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md) · [Letter spacing](typography/letter-spacing.md) · [Line height](typography/line-height.md) · [Mark](../language-terms/writing-systems-and-scripts/mark.md) · [Measure](typography/measure.md) · [Mode](design-systems/mode.md) · [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Naming convention](design-tokens/naming-convention.md) · [Naming pattern](design-tokens/naming-pattern.md) · [Ol Chiki script](../language-terms/writing-systems-and-scripts/ol-chiki.md) · [OpenType features](../programming-terms/fonts/opentype-features.md) · [Option token](design-tokens/option-token.md) · [Orthography](../language-terms/writing-systems-and-scripts/orthography.md) · [Platform](design-systems/platform.md) · [Readability](typography/readability.md) · [Relationship](systems-thinking/relationship.md) · [Scale](design-tokens/scale.md) · [Scaling](systems-thinking/scaling.md) · [Scoping](design-systems/scoping.md) · [Script (typeface)](typography/script-typeface.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Separator](design-tokens/separator.md) · [Shirorekha](../language-terms/writing-systems-and-scripts/shirorekha.md) · [Source of truth](source-of-truth.md) · [Spacing](design-tokens/spacing.md) · [Style](design-systems/style.md) · [Style Dictionary](design-tokens/style-dictionary.md) · [Syloti Nagri script](../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Syntax](design-tokens/syntax.md) · [System](systems-thinking/system.md) · [Tamil script](../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text expansion](../programming-terms/internationalization-and-localization/text-expansion.md) · [Text style](design-systems/text-style.md) · [Thai script](../language-terms/writing-systems-and-scripts/thai-script.md) · [Theme](theme.md) · [Theme dimension](design-tokens/theme-dimension.md) · [Tibetan script](../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Token description](design-tokens/token-description.md) · [Token flattening](design-tokens/token-flattening.md) · [Token group](design-tokens/token-group.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [Token type](design-tokens/token-type.md) · [Token value](design-tokens/token-value.md) · [Tracking](typography/tracking.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Variable font](../programming-terms/fonts/variable-font.md) · [Vertical trim](typography/vertical-trim.md) · [Wancho script](../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../language-terms/writing-systems-and-scripts/warang-citi.md) · [White-label](design-tokens/white-label.md) · [Wrapper](design-systems/wrapper.md) · [x-height](typography/x-height.md) · [Design tokens](design-tokens/)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)
* Design tools: [Guide to variables in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Design tokens are name and value pairings that represent small, repeatable design decisions." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
2. "At its simplest, a token connects a design use case to a value" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
3. "Design tokens are stored values used to assign Fluent styles like color, typography, spacing, or elevation, without hardcoding pixels and hex codes." - Design tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/design-tokens](https://fluent2.microsoft.design/design-tokens)
4. "the discrete palettes of values from which we base all our visual design." - Design tokens, U.S. Web Design System [https://designsystem.digital.gov/design-tokens/](https://designsystem.digital.gov/design-tokens/)
5. "Salesforce originally introduced design tokens to streamline design updates to multiple platforms." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html](https://martinfowler.com/articles/design-token-based-ui-architecture.html)
6. "It is not a W3C Standard nor is it on the W3C Standards Track." - Design Tokens Format Module 2025.10, Status of This Document [https://www.designtokens.org/tr/2025.10/format/#sotd](https://www.designtokens.org/tr/2025.10/format/#sotd)
7. "Name and value are both required." - Design Tokens Format Module 2025.10, 5.1 Name and value (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
8. "If the token's value is a reference, then its type is the resolved type of the token being referenced." - Design Tokens Format Module 2025.10, 5.2.2 Type (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
9. "if any of the token's parent groups have a $type property, then the token's type is inherited from the closest parent group with a $type property." - Design Tokens Format Module 2025.10, 5.2.2 Type (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
10. "the token's type cannot be determined and the token MUST be considered invalid." - Design Tokens Format Module 2025.10, 5.2.2 Type (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
11. "A plain text description explaining the token's purpose can be provided via the optional $description property." - Design Tokens Format Module 2025.10, 5.2.1 Description [https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
12. "Use variables and modes to implement design tokens for your design system" - Guide to variables in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)
13. "They describe WHAT the design decision is, but not WHY it was made." - Sam Gordashko, Design Tokens aren't enough [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
14. "A (Design) Token is information associated with a human readable name, at minimum a name/value pair." - Design Tokens Format Module 2025.10, 3.1 (Design) Token [https://www.designtokens.org/tr/2025.10/format/#x3-1-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-1-design-token)
15. "Variables in Figma Design store reusable values that can be applied to all kinds of design properties and prototyping actions." - Guide to variables in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)
