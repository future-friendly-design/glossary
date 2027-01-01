---
term: Script (programming)
slug: script-programming
aliases:
  - computer script
  - code script
  - build script
  - shell script
  - npm script
  - run a script
  - script failed
  - scripting
keywords:
  - computer script
  - code script
  - build script
  - shell script
  - npm script
  - run a script
  - script failed
  - scripting
tags: [design-system]
level: foundational
depth: core
summary: In programming, a script is a set of written instructions that a computer follows to do a task, such as turning a file of design tokens into CSS.
related: [script, script-typeface, css, design-token, style-dictionary, design-system]
contrasts_with: [script, script-typeface]
status: voice-passed
updated: 2027-01-01
contributors: [sam-gordashko]
further_reading:
  - title: "Command line crash course (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line
    type: code
  - title: "Automate Photoshop with scripts (Adobe)"
    url: https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/automate-photoshop-with-scripts.html
    type: design-tool
license: CC-BY-4.0
---

# Script (programming)

{% hint style="info" %}
This page is about "script" in programming: a set of instructions that a computer follows. For a set of symbols used to write one or more languages, see [Script](../language-terms/writing-systems-and-scripts/script.md). For a typeface drawn to look like handwriting, see [Script (typeface)](../design-terms/typography/script-typeface.md).
{% endhint %}

## Definition

In programming, a script is a set of written instructions that a computer follows to do a task, such as turning a file of design tokens into CSS.<sup>1</sup> [Design tokens](../design-terms/design-token.md) are design decisions saved under a name, and [CSS](css.md) is the code that styles web pages.

For example, this script renames layers in Figma, as part of a plugin. In every layer that you have selected, it looks for "btn" in the name, and writes "button" in its place:

```js
for (const layer of figma.currentPage.selection) {
  layer.name = layer.name.replace("btn", "button");
}
```

People say "run the script", "the script failed" or "a build script". A build script makes files for a website or an app. To run a script is to start it, so that the computer follows the instructions. "The script failed" usually means that it stopped with an error before it was finished.

You can meet a script in three places:

| Where | What starts it | For example |
| --- | --- | --- |
| On a web page | Usually the browser, when somebody opens the page | A menu that opens when you press it. The code is often JavaScript, a programming language, and a tag called `<script>` adds it to the page<sup>2</sup> |
| In the files of a project | A developer, who types a command in the terminal, a window for typed commands. Or a service that does it after each change<sup>3</sup> | `npm run build` runs the script that the team has named `build`<sup>4</sup> |
| In a design tool | You, from a menu | Photoshop has File > Scripts.<sup>5</sup> Figma has plugins, which it describes as "scripts or applications"<sup>6</sup> |

A script is a program too. People often say "script" when the code is short, or when it works inside software that is already there, such as a browser or a design tool.<sup>7</sup> There is no exact line between a script and other programs. JavaScript was first made for scripts, and is now used for programs of many kinds.<sup>8</sup>

One product can use the word in two ways. In Photoshop's help, "scripts let you automate" tasks on one page, and on another Photoshop "supports scripts from around the world", which are scripts for writing.<sup>9</sup> Code can do it too: in JavaScript, the `script` of the [locale](internationalization-and-localization/locale.md) `sr-Cyrl` is `Cyrl`, the code for the [Cyrillic](../language-terms/writing-systems-and-scripts/cyrillic.md) script, one that Serbian can be written in.<sup>10</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-terms/design-system.md), a script is part of the code, and is related to your design tokens and your CSS. It matters because one script can change many files or layers at once, and it repeats a mistake just as fast. So your team has to decide who may run each script, and who checks the result. Then a new colour can reach every button, and your team can find a mistake before other people see it.

Say your team is one designer and one developer, and the [brand](../design-terms/design-tokens/brand.md) gets a new blue. The developer enters it in the token file, where the team stores its tokens, and runs the build script. The script starts [Style Dictionary](../design-terms/design-tokens/style-dictionary.md), a tool that reads the token file and writes the CSS.<sup>11</sup> The designer opens a test copy of the site, and compares the buttons with the design. Then the developer publishes the site.

Two things can go wrong, and only the first one shows an error:

* **The script fails.** Say a comma is missing in the token file. In our test, the script stopped with an error, and the CSS stayed as it was.<sup>12</sup> So the buttons keep the old blue. If you see the error, send the developer the whole message.
* **The script finishes, and the result is wrong.** Say somebody makes a typing mistake in the name of the token. In our test, the script wrote the wrong name into the CSS and showed no error. The rule for the button asked for the right name and found no colour, so the button had no background.<sup>13</sup> That is why somebody looks at the buttons each time.

A plugin in Figma can change many layers, and get some of them wrong. Before you run it, add a version to the file's history, so that you can go back.<sup>14</sup>

**When you write "script", say which one you mean.** Say a ticket, a written task for the team, asks to "support three scripts". Somebody who thinks of code, a person or an AI agent, could look for three files to run. But if the ticket means writing, the team needs [fonts](fonts/font.md) that cover three sets of [symbols](../language-terms/writing-systems-and-scripts/symbol.md), a test with people who read each [language](../language-terms/linguistics/language.md), and maybe a layout that runs from [right to left](../language-terms/writing-systems-and-scripts/right-to-left.md). "Support text in English, Urdu and Thai" can't be read as code. For code, write what the script does, such as "the script that builds the CSS".

***

## References

### Related terms and mentions

<details>

<summary>To say which script you mean: code, writing or a typeface? (8)</summary>

* [Cyrillic script](../language-terms/writing-systems-and-scripts/cyrillic.md): a script for writing. Its code is `Cyrl`, so a developer can meet the word "script" beside it, and it is not something to run
* [Font](fonts/font.md): the file that holds the shapes of a text. In "this font supports three scripts", the word means scripts for writing
* [Language](../language-terms/linguistics/language.md): one language can be written in more than one script, and "add a script" can then mean this, and no code
* [Locale](internationalization-and-localization/locale.md): a short code for a language, and often a place. It can name a script too, as in `sr-Cyrl`, and that is a script for writing
* [Right-to-left](../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. A "right-to-left script" is a set of symbols, such as Arabic, and not code
* [Script](../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules used to write languages. This is what the word means almost everywhere else in the glossary
* [Script (typeface)](../design-terms/typography/script-typeface.md): a typeface that looks like handwriting. In a design file, "use a script" can mean this one
* [Symbol](../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script for writing. A script in programming is made of instructions

</details>

<details>

<summary>To run a script on design decisions: what does it read, and what does it change? (6)</summary>

* [Brand](../design-terms/design-tokens/brand.md): when it gets a new colour, a script can carry the new value into the code, and nobody has to copy it by hand
* [CSS](css.md): a file that a build script can write. Look at the finished page as well, because a wrong name in the CSS may show no error
* [Design system](../design-terms/design-system.md): many people use its parts, so a mistake in one of its scripts can reach all of them
* [Design token](../design-terms/design-token.md): a decision with a name. The script copies the name as it is, so a typing mistake goes into the code too
* [Figma variable](../design-terms/figma-variable.md): a value in Figma. It does not change the code by itself, so somebody, or a tool, has to carry the value over
* [Style Dictionary](../design-terms/design-tokens/style-dictionary.md): a tool that turns token files into code. A short script in the project can start it, so a developer types one command

</details>

<details>

<summary>Backlinks: 2 pages that link to Script (programming)</summary>

**Writing systems & script terms (1):** [Script](../language-terms/writing-systems-and-scripts/script.md)

**Typography (1):** [Script (typeface)](../design-terms/typography/script-typeface.md)

</details>

### Further learning

* Code & specs: [Command line crash course (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line)
* Design tools: [Automate Photoshop with scripts (Adobe)](https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/automate-photoshop-with-scripts.html)

## Cited sources

1. "sets of written instructions" and "to automate repetitive tasks" - Introduction to AppleScript Language Guide, Apple [https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)
2. "HTML element is used to embed executable code or data; this is typically used to embed or refer to JavaScript code" - The script element, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)
3. "The terminal is a text interface for executing text-based programs" - Command line crash course, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line) ; "has one or more steps that either run a script that you define or run an action" - Understanding GitHub Actions, GitHub Docs [https://docs.github.com/en/actions/get-started/understand-github-actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
4. "This runs an arbitrary command from a package's "scripts" object" - npm run, npm Docs [https://docs.npmjs.com/cli/v11/commands/npm-run](https://docs.npmjs.com/cli/v11/commands/npm-run)
5. "Select File > Scripts. Choose a script from the list" - Automate Photoshop with scripts, Adobe [https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/automate-photoshop-with-scripts.html](https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/automate-photoshop-with-scripts.html)
6. "Plugins are third-party scripts or applications that extend the functionality of Figma's products" - Use plugins in files, Figma Learn [https://help.figma.com/hc/en-us/articles/360042532714](https://help.figma.com/hc/en-us/articles/360042532714)
7. "A scripting language is a programming language that is used to manipulate, customize, and automate the facilities of an existing system" - ECMAScript 2025 Language Specification, Ecma International [https://262.ecma-international.org/16.0/](https://262.ecma-international.org/16.0/). For the length: "offering much more structure and support for large programs than shell scripts or batch files can offer" - Whetting Your Appetite, Python documentation [https://docs.python.org/3/tutorial/appetite.html](https://docs.python.org/3/tutorial/appetite.html)
8. "ECMAScript was originally designed to be used as a scripting language, but has become widely used as a general-purpose programming language". ECMAScript is the official name of JavaScript - ECMAScript 2025 Language Specification, Ecma International [https://262.ecma-international.org/16.0/](https://262.ecma-international.org/16.0/)
9. "Scripts let you automate Photoshop tasks with code rather than manual steps" - Automate Photoshop with scripts, Adobe [https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/automate-photoshop-with-scripts.html](https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/automate-photoshop-with-scripts.html) ; "Photoshop supports scripts from around the world" - Supported international scripts in Photoshop, Adobe [https://helpx.adobe.com/photoshop/desktop/text-typography/international-text-languages/supported-international-scripts.html](https://helpx.adobe.com/photoshop/desktop/text-typography/international-text-languages/supported-international-scripts.html)
10. "returns the script used for writing the particular language used in this locale" - Intl.Locale.prototype.script, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/script](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/script). Our own test in Chrome 159, January 2027: `new Intl.Locale("sr-Cyrl").script` gave `Cyrl`
11. "In your package.json file you can add an NPM script that runs Style Dictionary" - Using the CLI, Style Dictionary [https://styledictionary.com/getting-started/using_the_cli/](https://styledictionary.com/getting-started/using_the_cli/)
12. Our own test, January 2027, with a script of four lines in Node.js 26, started with `npm run build`, and not with Style Dictionary. It reads the whole token file before it writes the CSS. Another script may stop half way, with only some of its files written
13. Our own test, January 2027, with the same script, and a button in Chrome 159 whose rule was `background-color: var(--brand-signature)`. With the wrong name in the CSS, its background was `rgba(0, 0, 0, 0)`, which is transparent. With the right name, it was the new blue
14. "You need edit access to the file to create, name, delete, or restore versions" - View a file's version history, Figma Learn [https://help.figma.com/hc/en-us/articles/360038006754](https://help.figma.com/hc/en-us/articles/360038006754)
