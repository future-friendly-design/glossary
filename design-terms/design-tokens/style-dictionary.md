---
term: Style Dictionary
slug: style-dictionary
aliases:
  - style-dictionary
  - translation tool
keywords:
  - style-dictionary
  - translation tool
tags:
  - design-token
level: intermediate
depth: deep
summary: "Style Dictionary is a tool engineers use to transform design tokens from their platform-agnostic format into whatever programming needs are required to use them in code."
related:
  - design-token
  - token-flattening
  - design-tokens-community-group
  - source-of-truth
  - alias-token
child_of: design-token
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Style Dictionary documentation"
    url: https://styledictionary.com/
    type: code
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Style Dictionary

## Definition

Style Dictionary is a tool engineers use to transform design tokens from their platform-agnostic format into whatever programming needs are required to use them in code.

Platform agnostic means not tied to any one tool or programming language. To transform is to turn one form into another. [Design tokens](../design-token.md) are design decisions written in a common language, and a website or a phone app can't usually read that language directly. Style Dictionary sits in the middle and does the translating.<sup>1</sup> It is free and open source, so anyone can use it and see how it works.<sup>2</sup>

### Why it matters in design systems

Say your [brand](brand.md)'s blue is used on a website, in an iPhone app and in an Android app. Each one is built in a different programming language, and each language writes a colour its own way. Copy the blue by hand three times and sooner or later one of them will be wrong.

Style Dictionary is a tool that does the copying and the translating for you. There is one set of [design tokens](../design-token.md), which are design decisions written down with names, and each [platform](../design-systems/platform.md) gets its own version made from it.<sup>3</sup> In Style Dictionary's settings, a platform is any set of files you ask it to make, so CSS can count as one, as well as a system such as Android or iOS. When the blue changes, you change it once and run the tool again. The website and both apps get the new blue. That helps a [design system](../design-system.md), the set of related systems that manage a team's design decisions, look the same everywhere it is used.

Having a tool in the middle also means that people can keep their own habits. Developers can change how names are written, or add a short word to the front of every name, as the tokens go into code. That does not have to be built into the design file.

A team still has to agree on its [source of truth](../source-of-truth.md), the place everyone trusts for the current answer. It can be the token files or the design file. When the token files live where the code lives, a developer can fix a token there, and the designer can bring the change back into the design file.

### How teams do it

These published design systems all mention Style Dictionary. They start from different places, and they ask it to do different things.

| Design system | Where the tokens start | What Style Dictionary does |
| --- | --- | --- |
| [Primer](https://github.com/primer/primitives/blob/main/README.md), by GitHub | Token files kept with its code | Builds the tokens. Primer added some features of its own on top<sup>4</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-authoring) | Token files | Makes files for CSS, SCSS, JavaScript and Tailwind, which are ways of styling and building web pages<sup>5</sup> |
| [Carbon](https://github.com/carbon-design-system/carbon/blob/main/packages/themes/tokens/README.md), by IBM | Token files, with a folder for each theme, such as a light one and a dark one | Runs once for each theme<sup>6</sup> |
| [Dialtone](https://github.com/dialpad/dialtone/blob/staging/packages/dialtone-tokens/README.md), by Dialpad | A file exported from Figma, a design tool | Its tokens are changed into Style Dictionary's own format, and then built for several platforms<sup>7</sup> |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/design-tokens/), by Amazon Web Services | A file it gives to the teams who use the system | Cloudscape recommends it to those teams, for turning the file into the format they need<sup>8</sup> |

### Common mistake

Thinking designers have to run it. Style Dictionary is a developer tool, and it is set up with configuration files, which tell it what to read and what to make.<sup>9</sup> If you look after a Figma library, you probably don't need it yourself. What you do need is a conversation with your developers about what happens to your tokens after they leave the design file.

### Future friendly approach to Style Dictionary

**Follow one token all the way from the design file to the code.** Think of the steps as a line from the designer to the developer.

1. A designer decides on a space of 8 pixels, and it is saved in a token file.
2. Style Dictionary finds the token files and joins them into one set.<sup>10</sup>
3. It changes names and values to suit each platform, and swaps each [reference](alias-token.md) to another token for the real value.
4. It writes a new file for each platform, ready for developers to use.

Here is one token from Future Friendly UI, Sam Gordashko's design system, and examples of the names Style Dictionary could give it. The parts are often joined with hyphens.

| Where | What the name looks like |
| --- | --- |
| Token file | `dimension.space.dynamic.sm` |
| CSS, the code that styles web pages | `--dimension-space-dynamic-sm` |
| CSS, with `ffui` added to the front | `--ffui-dimension-space-dynamic-sm` |

All three stand for the same decision, `0.5rem`, which is 8 pixels at the usual browser [text size](../typography/font-size.md).

To try this with your own tokens, start here.

* **Ask to see one token at both ends.** Pick a token, and ask a developer to show you what it is called in the code. If you can't recognize it, agree on what may change and write it down. [Token flattening](token-flattening.md), which removes the groups from a name, is one change to ask about.
* **Leave the references in when you can.** By default the finished CSS holds only the final values. A setting can keep the references from one token to another,<sup>11</sup> which makes it easier to trace a value back to where it came from.
* **Check which version of the format it reads.** It has supported the shared token format since version 4. On 25 December 2026, its own documentation said that support for the newest version of that format, 2025.10, was not complete yet.<sup>12</sup> Test a few of your real tokens, such as a shadow and a colour, before you rely on it.

***

## References

**Parent:** [Design token](../design-token.md)

### Related terms and mentions

<details>

<summary>To set it up with your developers: what goes in, and what comes out? (5)</summary>

* [Brand](brand.md): one kind of theme. When a team changes the brand's blue in the tokens, it can run the tool once, and nobody types the new blue into the website and each app
* [Design system](../design-system.md): its team can keep one set of tokens, and the tool writes files with their values for the website and for each app
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. The tool has supported the format since its version 4, and not yet all of the 2025.10 version in December 2026, so test a shadow and a colour
* [Platform](../design-systems/platform.md): in the tool's settings, any set of files you ask it to make. CSS can count as one, so "four platforms" may not mean four kinds of device
* [Source of truth](../source-of-truth.md): the place a team trusts for the current answer. Agree which one that is, the token files or the design file, because the tool cannot tell you which one is right

</details>

<details>

<summary>To compare the code with your token file: what is different, and why? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token. By default the finished CSS has only the final values, and a setting can keep the references
* [CSS](../../programming-terms/css.md): the code that styles web pages. The tool can write a CSS file. After a value changes, the tool has to run again and the site has to be published again before readers see it
* [Font size](../typography/font-size.md): the number that sets how large text is. A value in `rem` can come out as another number of pixels, because it follows the text size that a reader has set
* [Token flattening](token-flattening.md): joins the groups and the name into one long name for code. It is one of the changes to ask about, because a designer may not recognize the new name
* [Token name](token-name.md): how people and code ask for a token. The tool can change capitals and punctuation, so the design file does not have to follow the rules of the code
* [Token type](token-type.md): says what kind of value a token holds. A tool can use it to decide how to write the value, because a colour and a length of time are written differently

</details>

<details>

<summary>To avoid a mix-up: is it Style Dictionary or Storybook? (1)</summary>

* [Documentation](../design-systems/documentation.md): the part of a design system that shows people how to use it. It can be in Storybook, a tool with a similar name that shows coded components. Style Dictionary turns tokens into code

</details>

<details>

<summary>Backlinks: 9 pages that link to Style Dictionary</summary>

**Design tokens (5):** [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Token flattening](token-flattening.md) · [Token name](token-name.md) · [Token type](token-type.md)

**Design systems (2):** [Platform](../design-systems/platform.md) · [Source of truth](../source-of-truth.md)

**Programming Terms (2):** [CSS](../../programming-terms/css.md) · [Script (programming)](../../programming-terms/script-programming.md)

</details>

### Further learning

* Code & specs: [Style Dictionary documentation](https://styledictionary.com/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "they use a tool like Style Dictionary to transform design tokens from their platform-agnostic format into whatever programming needs are required to use design tokens in code." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "Apache-2.0 license" - style-dictionary, GitHub [https://github.com/style-dictionary/style-dictionary](https://github.com/style-dictionary/style-dictionary)
3. "to parse and transform your design tokens to then export them to any platform:" - Getting started, Style Dictionary [https://styledictionary.com/getting-started/installation/](https://styledictionary.com/getting-started/installation/)
4. "we added some additional functionality on top of what style dictionary comes with" - Primer Primitives README, Primer (GitHub) [https://github.com/primer/primitives/blob/main/README.md](https://github.com/primer/primitives/blob/main/README.md)
5. "Design tokens use Style Dictionary to automate compiling design token JSON definitions into consumable formats and assets for CSS, SCSS, JavaScript, and Tailwind utilities." - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
6. "Each theme has its own folder" and "The build runs Style Dictionary once per theme" - Theme Tokens README, Carbon Design System (IBM) [https://github.com/carbon-design-system/carbon/blob/main/packages/themes/tokens/README.md](https://github.com/carbon-design-system/carbon/blob/main/packages/themes/tokens/README.md)
7. "Contains tokens exported from figma." and "Contains tokens in style dictionary format" and "Contains tokens in their final output form, in multiple different formats." - Design Tokens for Dialtone README, Dialpad [https://github.com/dialpad/dialtone/blob/staging/packages/dialtone-tokens/README.md](https://github.com/dialpad/dialtone/blob/staging/packages/dialtone-tokens/README.md)
8. "We recommend that you use the style-dictionary open source project to convert the JSON file to the desired output format." - Design tokens, Cloudscape Design System (Amazon Web Services) [https://cloudscape.design/foundation/visual-foundation/design-tokens/](https://cloudscape.design/foundation/visual-foundation/design-tokens/)
9. "Style Dictionary is a configuration based framework, you tell it what to do in a configuration file." - Architecture, Style Dictionary [https://styledictionary.com/info/architecture/#1-parse-the-config](https://styledictionary.com/info/architecture/#1-parse-the-config)
10. "Style Dictionary takes all the files it found and performs a deep merge." - Architecture, Style Dictionary [https://styledictionary.com/info/architecture/](https://styledictionary.com/info/architecture/)
11. "Whether or not to keep references (a -> b -> c) in the output. Defaults to false." - Built-in formats, css/variables, Style Dictionary [https://styledictionary.com/reference/hooks/formats/predefined/#cssvariables](https://styledictionary.com/reference/hooks/formats/predefined/#cssvariables)
12. "As of version 4, Style Dictionary has first-class support for the DTCG format." and "the latest format 2025.10 does not have full support yet in Style Dictionary" and "This is a work in progress in v5" - Design Tokens Community Group, Style Dictionary (read 25 December 2026) [https://styledictionary.com/info/dtcg/](https://styledictionary.com/info/dtcg/)
