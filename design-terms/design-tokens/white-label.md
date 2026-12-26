---
term: White-label
slug: white-label
aliases:
  - white label
  - white labelling
  - white-label design system
keywords:
  - white label
  - white labelling
  - white-label design system
tags:
  - design-token
level: intermediate
depth: deep
summary: "A white-label design system is one that could work for any brand, with one set of components that you theme for every new client."
related:
  - brand
  - theme
  - component-specific-token
  - theme-dimension
  - design-system
child_of: design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Designing with tokens for a flexible multi-brand design system (Clearleft)"
    url: https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system
    type: resource
  - title: "The Many Faces of Themeable Design Systems (Brad Frost)"
    url: https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/
    type: authority
license: CC-BY-4.0
---

# White-label

## Definition

A white-label design system is one that could work for any brand, with one set of components that you theme for every new client.

A [design system](../design-system.md) is a set of related systems that manage the design decisions shared across teams, tools and technologies. A [component](../component.md) is a part you reuse, such as a button, and to [theme](../theme.md) it means to change its styling for a specific context. In a white-label design system, that context is the [brand](brand.md). The components stay the same, and each client's brand is a theme you turn on.

### Why it matters in design systems

You may have bought a store's own brand of cereal that was made by another company. The box has the store's name on it, and the maker is not mentioned. In business, white-label describes products made by one company and sold under another company's name.<sup>1</sup> Software is sold this way too. A company might make mortgage software for banks, and each bank wants it to look like the bank.<sup>2</sup>

Agencies and freelancers have the same need from the other side. A new client arrives, and you want the exact same set of components, the reusable parts such as buttons, with a different set of business requirements around it. Without a white-label [design system](../design-system.md), a set of related systems that manage design decisions, you may end up copying the last project and changing it by hand. When you find a problem in the button, you have to fix it again in every copy.

With a white-label design system, you fix the button once. Each client gets their own look through theming, which means changing the styling and keeping the parts. You do more with the same amount of resources, because a new client means a new set of decisions and not a new set of components.

### How teams do it

These published design systems all let a team put a different brand on the same components. What you start with is different. On these pages, only Halstack uses the word white-label.

| Design system | What you start with | How it gets another brand |
| --- | --- | --- |
| [Halstack](https://developer.assure.dxc.com/halstack/16/guidelines/themes/), by DXC Technology | The default look, which teams typically keep | You add a theme only when there is a clear need, such as in white-label work<sup>3</sup> |
| [Mística](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md), by Telefónica | Ready-made themes, called skins, for the company's own brands | If your brand is not one of them, you can make your own skin<sup>4</sup> |
| [Carbon](https://carbondesignsystem.com/elements/themes/overview/), by IBM | The default theme | You change one, some or all of its values, and that makes a new theme<sup>5</sup> |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/theming/), by Amazon Web Services | The default theme | You change some of its values. The change reaches every component, and you can't theme one copy of a component by itself<sup>6</sup> |

Not every white-label product starts out neutral. Design system author Brad Frost describes another way, where you start from a finished brand and override some of it, almost always the colour and [typography](../../terms/typography.md).<sup>7</sup>

### Common mistake

Building for every client you can imagine. If you never know what is coming, it is tempting to make everything changeable, and then the system becomes too complicated to maintain. Look back at your last four or five projects instead. What changed from one brand to the next, and what stayed the same? Build for that overlap. If the roundness of the corners was the same every time, it may not need a switch yet.

### Future friendly approach to white-label design systems

**Keep the components neutral, and put the client in the theme.** Here is one button in Future Friendly UI, Sam Gordashko's design system, which is built to be white-label. Read it from the button up to the colour. Each [design token](../design-token.md), a named design decision, references the next one, which means it takes its value from it. The values are for the Future Friendly brand in light mode, and the next client is made up.

| Step | Token name | Does it change for a new client? |
| --- | --- | --- |
| The button's background | `action.button.signature.strong.rest.root.background-color` | No |
| The colour for a solid container | `mode-color.signature.on-theme.solid-standard-styling.container` | No |
| The brand's choice | `brand-identity.colors.light.signature.9` | The name stays, and what it references changes |
| The colour itself | `colors.light.iris.9`, which is the colour code `#5b5bd6`, a purple | The next client might use `colors.light.grass.9`, which is `#46a758`, a green |

`signature` is the role of a brand's main colour, and `rest` means nobody is touching the button. The word purple is not in any of the first three names, and neither is the name of a client. That is what lets the same button work for the next one.

When you build your own, try this.

* **Keep client names out of the shared parts.** A component or a [decision token](decision-token.md), which is named for its intended use, works for the next client only if it isn't called after this one. Try putting the client's name on the theme and on the colours made only for that client, and nowhere else.
* **Look for values typed straight in.** A colour code typed into a component is a place the next brand cannot reach. Use a token there instead.
* **Ask your developers about component-specific tokens.** A [component-specific token](component-specific-token.md) tells the system where to use a decision, such as the background of a button. They add more code, so not every system needs them. They start to help when developers want one set of components that they can theme for every new client.
* **Keep clients apart.** You don't want one client to open a file and see another client's work. You can give each brand its own file, as long as every file is set up in exactly the same way.

***

### Also called

| Name | What to know |
| --- | --- |
| White label, white labelling | The same term without the hyphen, and the word for doing it. |
| Skinning | An informal word for giving the same components a new look. |
| Multi-brand | Close, but not always the same. A multi-brand system serves a set of brands you may already know, such as five brands owned by one company. A white-label system also has to be ready for a client you have not met yet. |

### Related terms and mentions

[Brand](brand.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Typography](../../terms/typography.md) · [Design tokens](./)

### Further reading

* Resource library: [Designing with tokens for a flexible multi-brand design system (Clearleft)](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system)
* Foundations: [The Many Faces of Themeable Design Systems (Brad Frost)](https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/)

### Sources

1. "relating to products and services made or developed by a company that are sold to the public under another company's name" - white-label, Cambridge Dictionary [https://dictionary.cambridge.org/dictionary/english/white-label](https://dictionary.cambridge.org/dictionary/english/white-label)
2. "Despite being third-party software, the banks understandably want the user experience to embody the bank's brand and design language standards" - The Many Faces of Themeable Design Systems, Brad Frost [https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/](https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/)
3. "Typically, teams build their applications using the default Halstack foundations. Themes are applied only when there is a clear need to adapt the experience to a specific brand, such as in white-label or multi-brand environments." - Themes, Halstack (DXC Technology) [https://developer.assure.dxc.com/halstack/16/guidelines/themes/](https://developer.assure.dxc.com/halstack/16/guidelines/themes/)
4. "If your app doesn't follow the branding of mistica builtin skins (Movistar, Vivo, O2, Telefonica, etc.), you can still use mistica with your custom skin." - Theme config, Mística (Telefónica) [https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md)
5. "Altering one, some, or all of the default token values will result in a new theme." - Themes, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/themes/overview/](https://carbondesignsystem.com/elements/themes/overview/)
6. "Cloudscape doesn't currently support theming individual instances of components. Theming is achieved by changing specific design tokens." - Theming, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/theming/](https://cloudscape.design/foundation/visual-foundation/theming/)
7. "white-label experiences take a core branded experience and append or override certain design properties (almost always focusing on color and typography) to achieve the desired result." - The Many Faces of Themeable Design Systems, Brad Frost [https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/](https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/)
