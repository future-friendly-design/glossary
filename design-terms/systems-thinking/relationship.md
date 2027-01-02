---
term: Relationship
slug: relationship
aliases:
  - relationships
  - connection
  - dependency
keywords:
  - relationships
  - connection
  - dependency
tags:
  - systems-thinking
level: foundational
depth: deep
summary: "A relationship is the connection between two parts of a system, and how a change to one influences the other."
related:
  - system
  - systems-thinking
  - systems-map
  - breaking-change
  - design-system
child_of: system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Apply overrides to instances (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances
    type: design-tool
license: CC-BY-4.0
---

# Relationship

## Definition

A relationship is the connection between two parts of a system, and how a change to one influences the other.

A [system](system.md) is a set of related parts that work together within a specific context to achieve a goal. The word "related" does a lot of work in that sentence. The relationships are what make it a system. Take them away, and what is left is a pile of parts. On a [systems map](systems-map.md), the relationships are the lines.

### Why it matters in design systems

A relationship is what carries a change from one part of a [design system](../design-system.md), the set of related systems that manage a team's design decisions, to another. If two parts have a relationship, changing one can change the other.

Often that is what you want. A [design token](../design-token.md) is a design decision written down with a name, and many [components](../component.md), such as a button and a menu, can point to the same one. Change its value once and they all follow.

The same connection can also surprise you. Say a teammate tidies up a component in a design file and renames its layers, the named pieces inside it. The new names are better. In other files, people have made changes to their own copies of that component. When someone in Figma swaps one copy for another, the names of the layers have to match for those changes to be kept.<sup>1</sup> The teammate changed a name. The next time somebody in another file swaps that component, the changes that person made can be lost.

Nobody can avoid that by looking at one part. You have to know what it is connected to.

### Common mistake

Changing a name without knowing what depends on it. One renamed design token, sent straight to the code, can break a live website, because the code is still asking for the old name. The person who did it was only tidying. That kind of update is called a [breaking change](../breaking-change.md), and it is easy to make by accident when the relationship isn't written down anywhere.

### Future friendly approach to relationships

**Before you change a part, look one step out.** You don't have to hold the whole design system in your head. Find the part you want to change, and ask what is touching it. One step out can take you past the [system boundary](system-boundary.md), the line between what is inside your system and what is outside it, to something another team looks after.

This relationship comes from Future Friendly UI, Sam Gordashko's design system. The size of a small label and the size of the icon beside it are connected, so that they look right together.

| Step | Token | What it holds |
| --- | --- | --- |
| The [font size](../typography/font-size.md) of the text | `brand-calculated.font-sizes.label-sm` | `0.75rem`, which is 12 pixels in most browsers |
| The size of the icon beside it | `brand-calculated.icon.label-sm.size-standard` | A reference to the font size above |
| The name that components use | `dimension.size.icon.label-sm.size-standard` | A reference to the icon size above |
| One place it is used | `action.button.sm.icon.width` | A reference to the name above |

Make the text bigger, and the icon in the small button gets bigger too. So do the icons in the menu, the select and several other components, because they use the same token. Somebody who came to change "only the text" needs to know that.

To find the relationships in your own system, try these.

* **Ask what passes between two parts.** Parts that belong to the same system usually share something, such as a value, a name or a file. If nothing passes between them, they may not be related.
* **Follow a colour home.** Pick one colour on a screen and ask where it comes from. Which file does it live in? Who owns that file? Who has permission to change it? Each answer is a relationship.
* **Write down a connection that surprises you.** Say you made the text of a label bigger, and the icons in a menu grew too. Add a note beside the text's token, such as "changing this also changes the icon sizes". The next person can read it before they change anything.

***

## References

**Parent:** [System](system.md)

**Also called:**

* Interconnection: the word Donella Meadows uses in *Thinking in Systems*, quoted in [a review of the book](https://www-users.cs.york.ac.uk/ss44/books/pages/m/DonellaHMeadows.htm)
* Connection: also used in [a course on system mapping](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml) by Policy Horizons Canada, a government team that studies possible futures

### Related terms and mentions

<details>

<summary>To see what a change can reach, or what caused a problem: where do you look? (5)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. A token's name is connected to all the code that asks for it, so a new name can be one
* [System boundary](system-boundary.md): the line between what is inside your system and what is outside it. A change can cross that line, to or from something another team looks after
* [Systems map](systems-map.md): a picture of the parts, often with lines for the relationships. If you cannot draw the line between two parts, you have found a question to ask before the change
* [Systems thinking](systems-thinking.md): looking at how parts are connected. DSRP, one framework for it, asks "What is connected to what?", and you can ask that before any change
* [Versioning](../design-systems/versioning.md): giving each release a number. Each team can choose when to update, so one team can have a change that another does not have yet

</details>

<details>

<summary>To find what is connected: what do the parts share, and where can it hide? (5)</summary>

* [Component](../component.md): a part you reuse, such as a button. The pages that use it are connected to it, so they can get a mistake as well as a fix
* [Design system](../design-system.md): is spread over design files, code and what people know, so a relationship can be missing from the file you have open
* [Design token](../design-token.md): a design decision with a name. Components that use the same token are connected through it, so one new value can change a button and a menu together
* [Font size](../typography/font-size.md): how large text is. An icon beside a label can take its size from it, so both change together
* [Token name](../design-tokens/token-name.md): what design tools and code use to ask for a token. A name that says which component the token is for shows you one place that a change will reach

</details>

<details>

<summary>When a component is not what you expect: which other component is it connected to? (5)</summary>

* [Child component](../design-systems/child-component.md): made only to go inside one kind of parent. Change the original menu row, and the rows in every menu can change
* [Instance](../design-systems/instance.md): a linked copy of a component. It can follow the original, until somebody breaks the link
* [Main component](../design-systems/main-component.md): the original in a design file. Its copies can receive a change. After a layer is renamed, a copy can lose its edits when somebody swaps it
* [Parent component](../design-systems/parent-component.md): holds other parts and sets rules for them, such as the space between a label and an icon. If a child looks wrong, look at the parent too
* [Sibling component](../design-systems/sibling-component.md): a separate component of the same family. In a design file, a fix to the neutral button does not reach the danger button. A change to a token they share can reach both

</details>

<details>

<summary>Backlinks: 7 pages that link to Relationship</summary>

**Systems thinking (4):** [System](system.md) · [System boundary](system-boundary.md) · [Systems map](systems-map.md) · [Systems thinking](systems-thinking.md)

**Typography (1):** [Font size](../typography/font-size.md)

**Design systems (2):** [Breaking change](../breaking-change.md) · [Design system](../design-system.md)

</details>

### Further learning

* Design tools: [Apply overrides to instances (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)

## Cited sources

1. "The layer names of the current instance and the variant or instance you’re selecting must match." - Apply overrides to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
