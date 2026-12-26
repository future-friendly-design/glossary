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
version_added: 0.1
updated: 2026-12-25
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
| The size of the text | `brand-calculated.font-sizes.label-sm` | `0.75rem`, which is 12 pixels in most browsers |
| The size of the icon beside it | `brand-calculated.icon.label-sm.size-standard` | A reference to the text size above |
| The name that components use | `dimension.size.icon.label-sm.size-standard` | A reference to the icon size above |
| One place it is used | `action.button.sm.icon.width` | A reference to the name above |

Make the text bigger, and the icon in the small button gets bigger too. So do the icons in the menu, the select and several other components, because they use the same token. Somebody who came to change "only the text" needs to know that.

To find the relationships in your own system, try these.

* **Ask what passes between two parts.** Parts that belong to the same system usually share something, such as a value, a name or a file. If nothing passes between them, they may not be related.
* **Follow a colour home.** Pick one colour on a screen and ask where it comes from. Which file does it live in? Who owns that file? Who has permission to change it? Each answer is a relationship.
* **Write down a connection that surprises you.** Say you made the text of a label bigger, and the icons in a menu grew too. Add a note beside the text's token, such as "changing this also changes the icon sizes". The next person can read it before they change anything.

***

### Also called

People also say connection or dependency. A dependency has a direction: one part needs the other. In a [token name](../design-tokens/token-name.md) or a component you may hear family words, such as [parent](../design-systems/parent-component.md), [child](../design-systems/child-component.md) and [sibling](../design-systems/sibling-component.md). Brad Frost uses them for whole systems. He describes content and interface as siblings, and brand and interface as more like a parent and a child.<sup>2</sup>

### Related terms and mentions

[Breaking change](../breaking-change.md) · [Child component](../design-systems/child-component.md) · [Component](../component.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Parent component](../design-systems/parent-component.md) · [Sibling component](../design-systems/sibling-component.md) · [System](system.md) · [System boundary](system-boundary.md) · [Systems map](systems-map.md) · [Systems thinking](systems-thinking.md) · [Token name](../design-tokens/token-name.md) · [Systems thinking terms](./)

### Further reading

* Design tools: [Apply overrides to instances (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)

### Sources

1. "The layer names of the current instance and the variant or instance you’re selecting must match." - Apply overrides to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
2. "some of those systems operate as siblings (like content and UI), while other systems operate more as a parent-child relationship (like brand and UI)." - Brad Frost, Design Systems are for user interfaces [https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/)
