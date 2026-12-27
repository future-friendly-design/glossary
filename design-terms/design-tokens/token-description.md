---
term: Token description
slug: token-description
aliases:
  - design token description
  - "$description"
keywords:
  - design token description
  - $description
tags:
  - design-token
level: foundational
depth: deep
summary: "The token description is an optional part of a design token, a set of mini instructions baked into the design decision."
related:
  - design-token
  - token-name
  - token-value
  - token-type
  - decision-token
child_of: design-token
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
license: CC-BY-4.0
---

# Token description

## Definition

The token description is an optional part of a design token, a set of mini instructions baked into the design decision.

A [design token](../design-token.md) has four main parts, and the [name](token-name.md), [value](token-value.md) and [type](token-type.md) are the other three. Optional means you can leave it out and still have a token. Baked in means the note is stored with the token, so it can travel wherever the token goes.

### Why it matters in design systems

You have probably opened a file, found two things that look the same and wondered which one to use. A token description answers that. It is a short note stored with a [design token](../design-token.md), which is a design decision written down with a name, such as a colour or a border thickness. The token description says something like "use this for that".

Say a [design system](../design-system.md), the set of related systems that manage a team's design decisions, has two border thicknesses. One is `1px` and the other is `4px`. The numbers don't tell you when to pick the thicker one. A token description can: "For selected items." Without it, people guess, or ask someone, or use the wrong one, and the borders in the product stop matching.

A token description helps more than one kind of reader. Designers and developers can read it while they are choosing a token. An AI tool that turns designs into code can read it as a small set of instructions. And in a tool that searches descriptions, people can find a token by a word that isn't in its name.

### How teams do it

These design systems write down what a token is for, and they keep the note in different places. A design tool can have a place for it too.

| Who | What they do | An example |
| --- | --- | --- |
| [Polaris](https://github.com/Shopify/polaris/blob/main/polaris-tokens/README.md), by Shopify | Stores a description with the token, in the code | "For use as a background color, in components such as Page and Frame backgrounds."<sup>1</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/tokens/), by IBM | Prints a short "Role" beside each colour token on its website | `$layer-01`: "Container color on $background"<sup>2</sup> |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | Lists usage descriptions with its tokens,<sup>3</sup> and asks people to choose by the name and the description<sup>4</sup> | |
| [Penpot](https://help.penpot.app/user-guide/design-systems/design-tokens/), a design tool | Lets you add a description to a token if you want one<sup>5</sup> | |

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a format for token files that writes the description as `$description`. It is optional plain text explaining the token's purpose.<sup>6</sup> What happens to it next depends on the tool. The format says design tools may show it where tokens are picked,<sup>7</sup> and a tool that turns tokens into code may write it into the code as a comment, a note for people that the computer skips.<sup>8</sup> A [group](token-group.md), a folder-like set of tokens that belong together, can have a description too.<sup>9</sup>

### Common mistake

Repeating the name or the value in the token description. "Small space, 0.5rem" on a small space token tells nobody anything new, and it makes your files bigger. It gets worse on a colour [decision token](decision-token.md), a token for how you intend a colour to be used. Its value changes with the [theme](../theme.md), the set of styling decisions for a context such as [dark mode](../design-systems/mode.md). A note that says "dark grey" is wrong as soon as the theme switches, so never state a value there.

### Future friendly approach to token descriptions

**Write what a person or an agent needs beyond the name and the value.** That could be how to use the token, or a word people will search for. If there is nothing like that to say, leave it empty.

If you are working towards an AI-assisted design-to-development workflow, where AI tools help turn designs into code, descriptions come in super handy. They work like a set of mini instructions for the LLM (large language model, the kind of AI that reads and writes text). Before those workflows, you used descriptions for things you wanted surfaced to developers, designers and the other people on your team who use these tokens. That still matters.

A description can also help people search. Say one colour is always used for the confetti when someone finishes something. You may not have a token with "confetti" in its name. But if you put it in the description, then in a tool that searches descriptions, someone looking for the confetti colour will find it.

These come from Future Friendly UI, Sam Gordashko's design system. The descriptions are quoted exactly as stored.

| Token name | Its description |
| --- | --- |
| `dimension.stroke-width.standard` | "Default border thickness, for inputs, cards and dividers." |
| `dimension.stroke-width.highlight` | "For critical UI, selected states and navigation indicators." |
| `elevation.small-container.on-theme.standard` | "Ideal amount of visual lift for small panel components that overlay the UI, such as a menu, hover card, tooltip, or popover." |
| `colors.light.gray.12` | none |

The first two are both border thicknesses. One is `1px` and the other is `4px`. The numbers alone don't tell you when to pick the thicker one, and the descriptions do. The third says which [components](../component.md), the parts you reuse such as a menu, the shadow is meant for. The last one is an [option token](option-token.md), one of all the colours there are to choose from, and it has nothing extra to say.

To try this in your own system, start here.

* **Write how to use it.** Keep it short and about that one token, and choose the words people will search by.
* **Use the same words for the same use.** If two tokens are used the same way, give them the same description, so nobody hunts for a difference that isn't there.
* **Put shared notes on the group.** When something is true for every token in a group, write it once on the group and keep each token's note for what is special about it. Descriptions at the group level could help agents (software that does tasks for you) and developers without cluttering the experience for designers in Figma.

***

## References

**Parent:** [Design token](../design-token.md)

**Also called:**

* `$description`: how the description is labelled in the [shared format for token files](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
* Usage description: the name in [Atlassian](https://atlassian.design/foundations/tokens/design-tokens), a design system

### Related terms and mentions

<details>

<summary>To write a useful note: what do the other parts of the token say already? (4)</summary>

* [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md): how software changes text from one letter case to another. If a style uses all capitals, the note can say what to do in scripts that have none
* [Token name](token-name.md): how people and code ask for the token. A note that repeats the name adds nothing, so use words that people may search for and the name does not have
* [Token type](token-type.md): says what kind of value the token holds. It does not say when to use the token, and the description can
* [Token value](token-value.md): the answer itself, such as a colour. Written in the note as well, it can go out of date there when the token changes

</details>

<details>

<summary>To decide which tokens need a note: where does it help most? (6)</summary>

* [Component](../component.md): a part you reuse, such as a menu. A note can say which components a token is meant for
* [Decision token](decision-token.md): named for how a value is meant to be used. A note can add what the name leaves out, such as which of two border widths is for selected items
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as light and dark. The same token can be a dark grey in one and a light grey in the other, so a colour in the note can be wrong
* [Option token](option-token.md): a value you can choose from. Its description can often stay empty, because there is nothing to add to the name and the value
* [Theme](../theme.md): the styling decisions for one context, such as a brand. A note that says how to use the token, and not its value, can fit every theme
* [Token group](token-group.md): holds related tokens together, like a folder. It can have a description too, for a note that is true for every token in the group

</details>

<details>

<summary>To get the note to the people and tools that need it: where will they see it? (3)</summary>

* [Design system](../design-system.md): its team shares tokens with designers and developers, who can read the note while they choose one. An AI tool that turns designs into code can read it too
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. Its format lets a tool show the note beside a token, or write it into the code, and does not require either
* [Documentation](../design-systems/documentation.md): the part of a design system that shows people how to use it. The description is short and stays with the token, so longer guidance needs another place

</details>

<details>

<summary>Backlinks: 14 pages that link to Token description</summary>

**Design tokens (8):** [Decision token](decision-token.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Option token](option-token.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token type](token-type.md) · [Token value](token-value.md)

**Design systems (5):** [Component](../component.md) · [Design system](../design-system.md) · [Documentation](../design-systems/documentation.md) · [Mode](../design-systems/mode.md) · [Theme](../theme.md)

**Internationalization & localization terms (1):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

## Cited sources

1. "For use as a background color, in components such as Page and Frame backgrounds." - Polaris Tokens README, Polaris (Shopify) [https://github.com/Shopify/polaris/blob/main/polaris-tokens/README.md](https://github.com/Shopify/polaris/blob/main/polaris-tokens/README.md)
2. "$layer-01 Container color on $background" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
3. "Find all of our available design tokens and their usage descriptions in all tokens" - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
4. "Use design tokens with names and descriptions that fit your specific situation." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
5. "Description: You can also choose to add a description to your token." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
6. "A plain text description explaining the token's purpose can be provided via the optional $description property." - Design Tokens Format Module 2025.10, 5.2.1 Description [https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
7. "Design tools MAY display the description as a tooltip or alongside tokens wherever they can be selected" - Design Tokens Format Module 2025.10, 5.2.1 Description [https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
8. "Translation tools MAY render the description to a source code comment alongside the variable or constant they export." - Design Tokens Format Module 2025.10, 5.2.1 Description [https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
9. "A plain JSON string describing the group's purpose" - Design Tokens Format Module 2025.10, 6.3 Group Properties [https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties](https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties)
