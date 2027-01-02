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
updated: 2026-12-26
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

## References

### Related terms and mentions

<details>

<summary>To see what a design system is made of: which parts have to work together? (8)</summary>

* [Component](component.md): a reusable piece of an interface. Two teams that need a button can use the same one, and a fix to it can reach both
* [Component library](design-systems/component-library.md): the collection of components a team publishes. People often confuse it with the design system, and it is only one part of that
* [Design token](design-token.md): a design decision written down with a name. It is how a colour chosen in a design tool can reach the website and the app
* [Documentation](design-systems/documentation.md): shows people how to use the design system. Without documentation, people have to find the person who knows the answer
* [Figma variable](figma-variable.md): a value saved under a name in Figma. It is one way to use a design token there, and it is not the token
* [Naming convention](design-tokens/naming-convention.md): a team's rules for names. The names connect the design file, the tokens and the code, so one different name can break that connection
* [Theme](theme.md): the styling decisions for one context, such as a brand or dark mode. It switches many decisions together
* [Typography](../terms/typography.md): every choice about how text looks. A new typeface can change the height of a line, and with it the height of a button

</details>

<details>

<summary>To give everybody the same answer: who decides, and where is it written down? (4)</summary>

* [Architecture decision record](architecture-decision-record.md): keeps the reason for a decision. Without it, the next person can undo a good decision by accident
* [Governance](design-systems/governance.md): how a team decides who can change the design system. With an agreement, people know who to ask when they need a new part by Friday
* [Handoff](design-systems/handoff.md): when a design goes to the people who build it. Names written down in the design system can give both sides the same answer
* [Source of truth](source-of-truth.md): the place a team trusts for the current version of a decision. When the design file and the code disagree, it tells people which one to follow

</details>

<details>

<summary>To change a design system safely: who has to do something? (3)</summary>

* [Breaking change](breaking-change.md): an update that makes an engineer change the code by hand. One changed name can make work for every team that uses it
* [Deprecation](design-systems/deprecation.md): marks a part as no longer recommended while it still works. It gives people time to move to the new part
* [Versioning](design-systems/versioning.md): giving each release a number. Teams can update on different days, so the number tells you which version each team has

</details>

<details>

<summary>To support more brands, products and people: what can you use again? (5)</summary>

* [Accessibility](design-systems/accessibility.md): whether people with disabilities can use what you make. A fix to a shared button can reach every product, and so can a grey that is too light
* [Brand](design-tokens/brand.md): one kind of theme. A second brand can use the same components with its own colours
* [Platform](design-systems/platform.md): an environment that apps are built for, such as Android or iOS. Say which ones the design system serves, and what may be different on each
* [Scaling](systems-thinking/scaling.md): doing more without the same amount of extra work. With one set of components, a third brand can cost much less
* [White-label](design-tokens/white-label.md): a design system that could work for any brand. A client's name inside a shared part gets in the way of the next client

</details>

<details>

<summary>To support another language: what changes besides the words? (4)</summary>

* [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md): making a product ready for other languages. When a component can grow with its text, longer translations can fit on every page that uses it
* [Language](../language-terms/linguistics/language.md): can change the length of the text, the formats and the layout, so it reaches more than the translation
* [Script](../language-terms/writing-systems-and-scripts/script.md): the symbols, marks and rules used to write one or more languages. Text in a new script can need another typeface and taller lines
* [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md): text in some scripts, such as Arabic, runs from right to left, and then the layout and some icons have to change sides

</details>

<details>

<summary>To decide where the design system starts and stops: what is part of it, and what does it touch? (5)</summary>

* [Relationship](systems-thinking/relationship.md): how a change to one part influences another. The parts can all be good, and still not work together
* [System](systems-thinking/system.md): a set of related parts that work together. A design system is made of several of these, such as naming, theming and components
* [System boundary](systems-thinking/system-boundary.md): the line between what is inside the design system and what is outside it. Decide on which side the slides and the emails are
* [Systems map](systems-thinking/systems-map.md): a picture of the parts and how they are related. It can answer "where does this blue come from?" for a new person on the team
* [Systems thinking](systems-thinking/systems-thinking.md): a way of looking at how parts are connected. It helps a team ask what a new typeface will change before anybody changes it

</details>

<details>

<summary>Backlinks: 211 pages that link to Design system</summary>

**Design systems (32):** [Accessibility](design-systems/accessibility.md) · [Architecture decision record](architecture-decision-record.md) · [Breaking change](breaking-change.md) · [Child component](design-systems/child-component.md) · [Component](component.md) · [Component anatomy](design-systems/component-anatomy.md) · [Component library](design-systems/component-library.md) · [Component property](design-systems/component-property.md) · [Composed component](design-systems/composed-component.md) · [Condition](design-systems/condition.md) · [Deprecation](design-systems/deprecation.md) · [Documentation](design-systems/documentation.md) · [Extended collection](design-systems/extended-collection.md) · [Figma variable](figma-variable.md) · [Governance](design-systems/governance.md) · [Handoff](design-systems/handoff.md) · [Interaction state](design-systems/interaction-state.md) · [Nested component](design-systems/nested-component.md) · [Platform](design-systems/platform.md) · [Selection state](design-systems/selection-state.md) · [Sibling component](design-systems/sibling-component.md) · [Slot](design-systems/slot.md) · [Source of truth](source-of-truth.md) · [Style](design-systems/style.md) · [Text style](design-systems/text-style.md) · [Theme](theme.md) · [Validation state](design-systems/validation-state.md) · [Variable collection](design-systems/variable-collection.md) · [Variant](design-systems/variant.md) · [Variation](design-systems/variation.md) · [Versioning](design-systems/versioning.md) · [Wrapper](design-systems/wrapper.md)

**Writing systems & script terms (43):** [Abjad](../language-terms/writing-systems-and-scripts/abjad.md) · [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Canadian Aboriginal Syllabics script](../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../language-terms/writing-systems-and-scripts/devanagari.md) · [Digit](../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md) · [Left-to-right](../language-terms/writing-systems-and-scripts/left-to-right.md) · [Mark](../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../language-terms/writing-systems-and-scripts/orthography.md) · [Reph](../language-terms/writing-systems-and-scripts/reph.md) · [Right-to-left](../language-terms/writing-systems-and-scripts/right-to-left.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../language-terms/writing-systems-and-scripts/shirorekha.md) · [Stacking script](../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syllabary](../language-terms/writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tsheg](../language-terms/writing-systems-and-scripts/tsheg.md) · [Vertical text](../terms/vertical-text.md) · [Wancho script](../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../language-terms/writing-systems-and-scripts/writing-system.md)

**Language & linguistic terms (21):** [Agglutinative language](../language-terms/linguistics/agglutinative-language.md) · [Autonym](../language-terms/linguistics/autonym.md) · [Creole](../language-terms/linguistics/creole.md) · [Dialect](../language-terms/linguistics/dialect.md) · [Endangered language](../language-terms/linguistics/endangered-language.md) · [Ethnologue](../language-terms/linguistics/ethnologue.md) · [Exonym](../language-terms/linguistics/exonym.md) · [Glottolog](../language-terms/linguistics/glottolog.md) · [ISO 639](../language-terms/linguistics/iso-639.md) · [L1 speakers (first language)](../language-terms/linguistics/l1-speakers.md) · [L2 speakers (second language)](../language-terms/linguistics/l2-speakers.md) · [Language](../language-terms/linguistics/language.md) · [Language family](../language-terms/linguistics/language-family.md) · [Lexifier](../language-terms/linguistics/lexifier.md) · [Macrolanguage](../language-terms/linguistics/macrolanguage.md) · [Phoneme](../language-terms/linguistics/phoneme.md) · [Pidgin](../language-terms/linguistics/pidgin.md) · [Sign language](../language-terms/linguistics/sign-language.md) · [SILICON](../language-terms/linguistics/silicon.md) · [UNESCO Atlas of the World's Languages in Danger](../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](../language-terms/linguistics/unesco-endangerment-scale.md)

**Typography (19):** [Ascender](typography/ascender.md) · [Baseline](typography/baseline.md) · [Cap height](typography/cap-height.md) · [Descender](typography/descender.md) · [Figure styles](typography/figure-styles.md) · [Font size](typography/font-size.md) · [Kerning](typography/kerning.md) · [Leading](typography/leading.md) · [Legibility](typography/legibility.md) · [Letter spacing](typography/letter-spacing.md) · [Line height](typography/line-height.md) · [Line length](typography/line-length.md) · [Measure](typography/measure.md) · [Readability](typography/readability.md) · [Script (typeface)](typography/script-typeface.md) · [Small caps](typography/small-caps.md) · [Tracking](typography/tracking.md) · [Vertical trim](typography/vertical-trim.md) · [x-height](typography/x-height.md)

**Design tokens (32):** [Alias token](design-tokens/alias-token.md) · [Brand](design-tokens/brand.md) · [Breakpoint](design-tokens/breakpoint.md) · [Casing](design-tokens/casing.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composite token](design-tokens/composite-token.md) · [Controlled vocabulary](design-tokens/controlled-vocabulary.md) · [Decision token](design-tokens/decision-token.md) · [Density](design-tokens/density.md) · [Design token](design-token.md) · [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) · [Elevation](design-tokens/elevation.md) · [Emphasis](design-tokens/emphasis.md) · [Hierarchy](design-tokens/hierarchy.md) · [Naming convention](design-tokens/naming-convention.md) · [Naming pattern](design-tokens/naming-pattern.md) · [Option token](design-tokens/option-token.md) · [Scale](design-tokens/scale.md) · [Separator](design-tokens/separator.md) · [Spacing](design-tokens/spacing.md) · [Style Dictionary](design-tokens/style-dictionary.md) · [Syntax](design-tokens/syntax.md) · [Theme dimension](design-tokens/theme-dimension.md) · [Token description](design-tokens/token-description.md) · [Token flattening](design-tokens/token-flattening.md) · [Token group](design-tokens/token-group.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [Token type](design-tokens/token-type.md) · [Token value](design-tokens/token-value.md) · [White-label](design-tokens/white-label.md)

**Systems thinking (6):** [Relationship](systems-thinking/relationship.md) · [Scaling](systems-thinking/scaling.md) · [System](systems-thinking/system.md) · [System boundary](systems-thinking/system-boundary.md) · [Systems map](systems-thinking/systems-map.md) · [Systems thinking](systems-thinking/systems-thinking.md)

**Programming Terms (2):** [CSS](../programming-terms/css.md) · [Script (programming)](../programming-terms/script-programming.md)

**Font terms (19):** [Ascent and descent](../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../programming-terms/fonts/fallback-font.md) · [Faux bold](../programming-terms/fonts/faux-bold.md) · [Faux italic](../programming-terms/fonts/faux-italic.md) · [Font](../programming-terms/fonts/font.md) · [Font coverage](../programming-terms/fonts/font-coverage.md) · [Font subsetting](../programming-terms/fonts/font-subsetting.md) · [Font weight](../programming-terms/fonts/font-weight.md) · [Glyph](../programming-terms/fonts/glyph.md) · [GPOS](../programming-terms/fonts/gpos.md) · [GSUB](../programming-terms/fonts/gsub.md) · [Ligature](../programming-terms/fonts/ligature.md) · [Noto fonts](../programming-terms/fonts/noto-fonts.md) · [OpenType](../programming-terms/fonts/opentype.md) · [OpenType features](../programming-terms/fonts/opentype-features.md) · [SIL fonts](../programming-terms/fonts/sil.md) · [Tofu](../programming-terms/fonts/tofu.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Variable font](../programming-terms/fonts/variable-font.md)

**Internationalization & localization terms (13):** [Case mapping](../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../programming-terms/internationalization-and-localization/collation.md) · [ICU](../programming-terms/internationalization-and-localization/icu.md) · [Input method editor (IME)](../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Keyboard layout](../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language tag](../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../programming-terms/internationalization-and-localization/localization.md) · [Pseudolocalization](../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (19):** [Character](../programming-terms/text-in-software/character.md) · [Character encoding](../programming-terms/text-in-software/character-encoding.md) · [Code point](../programming-terms/text-in-software/code-point.md) · [Code unit](../programming-terms/text-in-software/code-unit.md) · [Combining mark](../programming-terms/text-in-software/combining-mark.md) · [Enclosing mark](../programming-terms/text-in-software/enclosing-mark.md) · [Full-width](../programming-terms/text-in-software/full-width.md) · [Grapheme](../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../programming-terms/text-in-software/grapheme-cluster.md) · [Normalization](../programming-terms/text-in-software/normalization.md) · [Plane / Basic Multilingual Plane](../programming-terms/text-in-software/plane-bmp.md) · [Precomposed character](../programming-terms/text-in-software/precomposed-character.md) · [Segmentation](../programming-terms/text-in-software/segmentation.md) · [Spacing combining mark](../programming-terms/text-in-software/spacing-combining-mark.md) · [Surrogate pair](../programming-terms/text-in-software/surrogate-pair.md) · [Unicode](../programming-terms/text-in-software/unicode.md) · [Unicode Standard](../programming-terms/text-in-software/unicode-standard.md) · [UTF-16](../programming-terms/text-in-software/utf-16.md) · [UTF-8](../programming-terms/text-in-software/utf-8.md)

**Browse by topic (1):** [Typography](../terms/typography.md)

</details>

### Further learning

* Foundations: [Design Systems 101 (Nielsen Norman Group)](https://www.nngroup.com/articles/design-systems-101/)

## Cited sources

1. "A design system is made by an individual, team, and/or community." - Nathan Curtis, Defining Design Systems [https://nathanacurtis.substack.com/p/defining-design-systems-6dd4b03e0ff6](https://nathanacurtis.substack.com/p/defining-design-systems-6dd4b03e0ff6)
2. "it includes working code, design tools and resources, human interface guidelines, and a vibrant community of contributors." - About Carbon, Carbon Design System (IBM) [https://carbondesignsystem.com/getting-started/about-carbon](https://carbondesignsystem.com/getting-started/about-carbon)
3. "Carbon is funded and developed by IBM to meet the company’s business needs, but it is made open source for anyone to use and contribute to." - About Carbon, Carbon Design System (IBM) [https://carbondesignsystem.com/getting-started/about-carbon](https://carbondesignsystem.com/getting-started/about-carbon)
4. "Design your service using GOV.UK styles, components and patterns" - GOV.UK Design System [https://design-system.service.gov.uk/](https://design-system.service.gov.uk/)
5. "Learn from the research and experience of other service teams and avoid repeating work that’s already been done." - GOV.UK Design System [https://design-system.service.gov.uk/](https://design-system.service.gov.uk/)
6. "USWDS components and tokens are available in their application-specific project file formats." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
7. "USWDS 3 design assets are maintained in Figma and Sketch formats." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
8. "USWDS is an active open source community of government engineers, content specialists, and designers." - Getting started for designers, U.S. Web Design System [https://designsystem.digital.gov/documentation/getting-started-for-designers/](https://designsystem.digital.gov/documentation/getting-started-for-designers/)
9. "Design systems are often confused with component libraries, but they are much more than a kit of parts." - Design Systems 101, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-101/](https://www.nngroup.com/articles/design-systems-101/)
