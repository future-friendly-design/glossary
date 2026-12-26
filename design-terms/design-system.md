---
term: Design system
slug: design-system
aliases:
  - design systems
  - DS
keywords:
  - design systems
  - DS
tags:
  - design-system
level: foundational
depth: deep
summary: "A design system is a set of related systems that support an organization's growth by creating, managing, and evolving design decisions shared across teams, tools and technologies."
related:
  - design-token
  - component
  - theme
  - source-of-truth
  - architecture-decision-record
  - breaking-change
  - component-library
contrasts_with:
  - component-library
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Systems 101 (Nielsen Norman Group)"
    url: https://www.nngroup.com/articles/design-systems-101/
    type: authority
license: CC-BY-4.0
---

# Design system

## Definition

A design system is a set of related systems that support an organization's growth by creating, managing, and evolving design decisions shared across teams, tools and technologies.

A [system](systems-thinking/system.md) is a set of related parts that work together within a specific context to achieve a goal. That makes a design system a system of systems. [Design tokens](design-token.md), [themes](theme.md), [components](component.md), code, [documentation](design-systems/documentation.md) and the way you name things each have parts of their own, and they all have to work together. A design decision is a choice about how something looks or behaves, such as which grey is used for text. A design token writes one of those decisions down, a theme is a set of styling decisions for a specific context, such as a [brand](design-tokens/brand.md), and a component is a reusable piece of the interface, such as a button.

In a design system, a tool is software used to perform a particular task. Figma and Penpot, for example, are tools used for product design. People in marketing or on a product team may also use tools such as Adobe Illustrator, Canva or PowerPoint to show what a design could look like.

The organization can be a company, and a design system can also be made by one person or by a community.<sup>1</sup>

Three more terms describe how a design system is looked after. A [source of truth](source-of-truth.md) is the place a team trusts for the current version of a decision, an [architecture decision record](architecture-decision-record.md) keeps the reasons behind a decision, and a [breaking change](breaking-change.md) is an update that requires an engineer to manually update the code.

### Why it matters in design systems

A design system is a shared set of design decisions, reusable parts and guidance that the people who make a product can all use. It answers questions such as which blue, which button and which words, so that each team doesn't have to answer them again.

Without a design system, every team makes its own. One team builds a button, and another team builds a button that is almost the same. The people using the product notice that things look and work a little differently from page to page. When something has to change, such as a colour that is too hard to read, it has to be found and fixed in every one of those buttons.

With a design system, the button is designed and built once, and every team uses it. A fix reaches all of them. New people can start with what is already there. As there are more products, more screens and more people, the work doesn't have to grow at the same speed, because the decisions that were already made are used again.

### How teams do it

These published design systems hold different things, and different people make them or use them.

| Design system | What it says it holds | Who makes it or uses it |
| --- | --- | --- |
| [Carbon](https://carbondesignsystem.com/getting-started/about-carbon), by IBM | Working code, design tools and resources, guidelines and a community of contributors<sup>2</sup> | IBM made it for its own needs, and anyone can use it<sup>3</sup> |
| [GOV.UK Design System](https://design-system.service.gov.uk/), by the UK government | Styles, components and patterns<sup>4</sup> | Teams that make government services, so they don't repeat work that is already done<sup>5</sup> |
| [USWDS](https://designsystem.digital.gov/documentation/getting-started-for-designers/), the U.S. government's design system | Among other things, components, design tokens<sup>6</sup> and design files for two design tools<sup>7</sup> | An open community of government engineers, content specialists and designers<sup>8</sup> |

### Common mistake

Thinking that one part is the whole system. A design system is not just the design files, or the code, or the documentation. It is all of those things coming together and working together. A library of components with no agreement on names, no record of the decisions and no link to the code is one part, still waiting for the others. Design systems are often confused with component libraries.<sup>9</sup>

### Future friendly approach to design systems

**See it as a system of systems, and use it to scale.** Organizations grow, and a design system is there to support them. There are more people, more products and more screens, and every one of them needs design decisions. Growth like that is linear. To get more out, you put more time, people or money in.

[Scaling](systems-thinking/scaling.md) is different. It means doing more to support that growth with the same resources you have now, or even fewer. Design systems are here to enable you to scale. In our approach, theming is what unlocks that, especially with components and the code under the hood that supports them. Design tokens are what help you scale the theming.

It also matters who you are designing for. The users of a design system are not only the people who use the finished product. They include anyone who touches the system, what goes into it or what comes out of it.

Future Friendly UI is Sam Gordashko's design system. These are some of the systems inside it.

| System | What it does | In Future Friendly UI |
| --- | --- | --- |
| Design tokens | Write down the decisions | `colors.light.gray.12` holds the value `#202020`, a very dark grey |
| Themes | Switch a set of decisions together | A light colour theme and a dark one |
| Components | Put the decisions to use in an interface | A button, a select menu, a tooltip |
| Naming | Connects the other systems | The start of a token name, `action.button.neutral.strong`, gives the group (`action`), the component (`button`), the colour family (`neutral`) and how much it stands out (`strong`) |

Each row is a system of its own. Theming, for example, is its own system, with code and other things around it. A change in one row can reach the others, so it helps to see them together.

To try this with your own team, start here.

* **Start with what it is not.** In [systems thinking](systems-thinking/systems-thinking.md), a way of looking at how parts affect each other, saying what something is not is very important to understanding what it is. Ask your team "What is a design system? Wrong answers only." and talk about what comes back.
* **Decide [where it stops](systems-thinking/system-boundary.md).** Your design system may not cover presentation slides, for example. That is okay, as long as it is something you have decided together.
* **Capture decisions along the way.** Tokens hold what you decided. Write down why in an architecture decision record while the reasons are still fresh.

***

### Also called

People often use the name of one part for the whole. Nielsen Norman Group describes the design system as the parent, with style guides, pattern libraries and [component libraries](design-systems/component-library.md) as its children.<sup>10</sup> In that group's terms, a component library specifies individual elements of an interface, and a pattern library shows how those elements combine.<sup>11</sup> Even the names of one part vary. Brad Frost writes that pattern libraries are also known as front-end style guides, UI libraries or component libraries.<sup>12</sup> Teams use these words differently, so ask what is included before you compare two of them.

### Related terms and mentions

[Abjad](../language-terms/writing-systems-and-scripts/abjad.md) · [Accessibility](design-systems/accessibility.md) · [Agglutinative language](../language-terms/linguistics/agglutinative-language.md) · [Alias token](design-tokens/alias-token.md) · [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md) · [Architecture decision record](architecture-decision-record.md) · [Armenian script](../language-terms/writing-systems-and-scripts/armenian-script.md) · [Ascender](typography/ascender.md) · [Autonym](../language-terms/linguistics/autonym.md) · [Baseline](typography/baseline.md) · [Bengali-Assamese script](../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Brand](design-tokens/brand.md) · [Breaking change](breaking-change.md) · [Breakpoint](design-tokens/breakpoint.md) · [Canadian Aboriginal Syllabics script](../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Case mapping](../programming-terms/internationalization-and-localization/case-mapping.md) · [Casing](design-tokens/casing.md) · [Character](../programming-terms/text-in-software/character.md) · [Character encoding](../programming-terms/text-in-software/character-encoding.md) · [Child component](design-systems/child-component.md) · [CJK](../language-terms/writing-systems-and-scripts/cjk.md) · [Code unit](../programming-terms/text-in-software/code-unit.md) · [Collation](../programming-terms/internationalization-and-localization/collation.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Complex text layout](../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](component.md) · [Component anatomy](design-systems/component-anatomy.md) · [Component library](design-systems/component-library.md) · [Component property](design-systems/component-property.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composed component](design-systems/composed-component.md) · [Composite token](design-tokens/composite-token.md) · [Condition](design-systems/condition.md) · [Conjunct](../language-terms/writing-systems-and-scripts/conjunct.md) · [Controlled vocabulary](design-tokens/controlled-vocabulary.md) · [Creole](../language-terms/linguistics/creole.md) · [Cyrillic script](../language-terms/writing-systems-and-scripts/cyrillic.md) · [Decision token](design-tokens/decision-token.md) · [Density](design-tokens/density.md) · [Deprecation](design-systems/deprecation.md) · [Descender](typography/descender.md) · [Design token](design-token.md) · [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) · [Devanagari script](../language-terms/writing-systems-and-scripts/devanagari.md) · [Dialect](../language-terms/linguistics/dialect.md) · [Documentation](design-systems/documentation.md) · [Elevation](design-tokens/elevation.md) · [Emphasis](design-tokens/emphasis.md) · [Endangered language](../language-terms/linguistics/endangered-language.md) · [Ethiopic script](../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Extended collection](design-systems/extended-collection.md) · [Fallback font](../programming-terms/fonts/fallback-font.md) · [Faux bold](../programming-terms/fonts/faux-bold.md) · [Faux italic](../programming-terms/fonts/faux-italic.md) · [Figure styles](typography/figure-styles.md) · [Font](../programming-terms/fonts/font.md) · [Font weight](../programming-terms/fonts/font-weight.md) · [Georgian script (Mkhedruli)](../language-terms/writing-systems-and-scripts/georgian-script.md) · [Glyph](../programming-terms/fonts/glyph.md) · [Governance](design-systems/governance.md) · [Grapheme](../programming-terms/text-in-software/grapheme.md) · [Greek script](../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../language-terms/writing-systems-and-scripts/han-characters.md) · [Handoff](design-systems/handoff.md) · [Hangul script](../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hierarchy](design-tokens/hierarchy.md) · [Hiragana script](../language-terms/writing-systems-and-scripts/hiragana.md) · [Interaction state](design-systems/interaction-state.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Joining](../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../language-terms/writing-systems-and-scripts/katakana.md) · [Kerning](typography/kerning.md) · [Keyboard layout](../programming-terms/internationalization-and-localization/keyboard-layout.md) · [L1 speakers](../language-terms/linguistics/l1-speakers.md) · [L2 speakers](../language-terms/linguistics/l2-speakers.md) · [Language](../language-terms/linguistics/language.md) · [Language family](../language-terms/linguistics/language-family.md) · [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](typography/leading.md) · [Left-to-right](../language-terms/writing-systems-and-scripts/left-to-right.md) · [Legibility](typography/legibility.md) · [Lexifier](../language-terms/linguistics/lexifier.md) · [Line height](typography/line-height.md) · [Locale](../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../programming-terms/internationalization-and-localization/localization.md) · [Macrolanguage](../language-terms/linguistics/macrolanguage.md) · [Mark](../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Naming convention](design-tokens/naming-convention.md) · [Naming pattern](design-tokens/naming-pattern.md) · [Nested component](design-systems/nested-component.md) · [Ol Chiki script](../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Option token](design-tokens/option-token.md) · [Orthography](../language-terms/writing-systems-and-scripts/orthography.md) · [Phoneme](../language-terms/linguistics/phoneme.md) · [Pidgin](../language-terms/linguistics/pidgin.md) · [Platform](design-systems/platform.md) · [Pseudolocalization](../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Readability](typography/readability.md) · [Relationship](systems-thinking/relationship.md) · [Reph](../language-terms/writing-systems-and-scripts/reph.md) · [Right-to-left](../language-terms/writing-systems-and-scripts/right-to-left.md) · [Scale](design-tokens/scale.md) · [Scaling](systems-thinking/scaling.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Segmentation](../programming-terms/text-in-software/segmentation.md) · [Selection state](design-systems/selection-state.md) · [Separator](design-tokens/separator.md) · [Shirorekha](../language-terms/writing-systems-and-scripts/shirorekha.md) · [Sibling component](design-systems/sibling-component.md) · [Sign language](../language-terms/linguistics/sign-language.md) · [SILICON](../language-terms/linguistics/silicon.md) · [Slot](design-systems/slot.md) · [Source of truth](source-of-truth.md) · [Spacing](design-tokens/spacing.md) · [Stacking script](../language-terms/writing-systems-and-scripts/stacking-script.md) · [Style](design-systems/style.md) · [Style Dictionary](design-tokens/style-dictionary.md) · [Surrogate pair](../programming-terms/text-in-software/surrogate-pair.md) · [Syllabary](../language-terms/writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Syntax](design-tokens/syntax.md) · [System](systems-thinking/system.md) · [System boundary](systems-thinking/system-boundary.md) · [Systems map](systems-thinking/systems-map.md) · [Systems thinking](systems-thinking/systems-thinking.md) · [Tamil script](../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Text shaping](../programming-terms/text-shaping-and-layout/text-shaping.md) · [Text style](design-systems/text-style.md) · [Thai script](../language-terms/writing-systems-and-scripts/thai-script.md) · [Theme](theme.md) · [Theme dimension](design-tokens/theme-dimension.md) · [Tibetan script](../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Token description](design-tokens/token-description.md) · [Token flattening](design-tokens/token-flattening.md) · [Token group](design-tokens/token-group.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [Token type](design-tokens/token-type.md) · [Token value](design-tokens/token-value.md) · [Tracking](typography/tracking.md) · [Truncation](../programming-terms/internationalization-and-localization/truncation.md) · [Tsheg](../language-terms/writing-systems-and-scripts/tsheg.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Typography](../terms/typography.md) · [UNESCO Atlas of the World's Languages in Danger](../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](../language-terms/linguistics/unesco-endangerment-scale.md) · [Unicode](../programming-terms/text-in-software/unicode.md) · [UTF-16](../programming-terms/text-in-software/utf-16.md) · [Validation state](design-systems/validation-state.md) · [Variable collection](design-systems/variable-collection.md) · [Variant](design-systems/variant.md) · [Variation](design-systems/variation.md) · [Versioning](design-systems/versioning.md) · [Vertical text](../terms/vertical-text.md) · [Wancho script](../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../language-terms/writing-systems-and-scripts/warang-citi.md) · [White-label](design-tokens/white-label.md) · [Wrapper](design-systems/wrapper.md) · [Writing system](../language-terms/writing-systems-and-scripts/writing-system.md) · [Design systems](design-systems/)

### Further reading

* Foundations: [Design Systems 101 (Nielsen Norman Group)](https://www.nngroup.com/articles/design-systems-101/)

### Sources

1. "A design system is made by an individual, team, and/or community." - Nathan Curtis, Defining Design Systems [https://nathanacurtis.substack.com/p/defining-design-systems-6dd4b03e0ff6](https://nathanacurtis.substack.com/p/defining-design-systems-6dd4b03e0ff6)
2. "it includes working code, design tools and resources, human interface guidelines, and a vibrant community of contributors." - About Carbon, Carbon Design System (IBM) [https://carbondesignsystem.com/getting-started/about-carbon](https://carbondesignsystem.com/getting-started/about-carbon)
3. "Carbon is funded and developed by IBM to meet the company’s business needs, but it is made open source for anyone to use and contribute to." - About Carbon, Carbon Design System (IBM) [https://carbondesignsystem.com/getting-started/about-carbon](https://carbondesignsystem.com/getting-started/about-carbon)
4. "Design your service using GOV.UK styles, components and patterns" - GOV.UK Design System [https://design-system.service.gov.uk/](https://design-system.service.gov.uk/)
5. "Learn from the research and experience of other service teams and avoid repeating work that’s already been done." - GOV.UK Design System [https://design-system.service.gov.uk/](https://design-system.service.gov.uk/)
6. "USWDS components and tokens are available in their application-specific project file formats." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
7. "USWDS 3 design assets are maintained in Figma and Sketch formats." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
8. "USWDS is an active open source community of government engineers, content specialists, and designers." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
9. "Design systems are often confused with component libraries, but they are much more than a kit of parts." - Design Systems 101, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-101/](https://www.nngroup.com/articles/design-systems-101/)
10. "Style guides, pattern libraries, and component libraries are the "children" that collectively make up a larger design system." - Design Systems vs. Style Guides, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-vs-style-guides/](https://www.nngroup.com/articles/design-systems-vs-style-guides/)
11. "Component libraries specify individual UI elements, while pattern libraries show how those elements combine into larger groupings and layouts." - Design Systems 101, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-101/](https://www.nngroup.com/articles/design-systems-101/)
12. "Pattern libraries, also known as front-end style guides, UI libraries, or component libraries, are quickly becoming a cornerstone of modern interface design." - Brad Frost, Atomic Design, chapter 1 [https://atomicdesign.bradfrost.com/chapter-1/](https://atomicdesign.bradfrost.com/chapter-1/)
