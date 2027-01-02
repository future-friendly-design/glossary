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
updated: 2027-01-02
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

For example, this script renames layers in Figma. It is part of a plugin, a tool that somebody adds to Figma. In every layer that you have selected, it looks for `btn` in the name, and writes `button` in its place:

```js
for (const layer of figma.currentPage.selection) {
  layer.name = layer.name.replaceAll("btn", "button");
}
```

People say "run the script", "the script failed" or "a build script". A build script makes files for a website or an app. To run a script is to start it, so that the computer follows the instructions. "The script failed" usually means that it stopped with an error before it was finished.

Scripts run in many places. You can meet them in these three:

| Where | What starts it | For example |
| --- | --- | --- |
| On a web page | Usually the browser, when somebody opens the page | A menu that opens when you press it. The code is often JavaScript, a programming language, and `<script>` adds it to the HTML, the language that web pages are written in<sup>2</sup> |
| In the files of a project | A developer, who types a command in the terminal, a window for typed commands. Or a service that does it after each change<sup>3</sup> | `npm run build` runs the script that the team has named `build`<sup>4</sup> |
| In a design tool | Usually you, from a menu | Photoshop has File > Scripts.<sup>5</sup> Figma has plugins, which it describes as "scripts or applications"<sup>6</sup> |

A script is a kind of program. People often say "script" when the code is short, or when it works inside software that is already there, such as a browser or a design tool.<sup>7</sup> There is no exact line between a script and other programs. JavaScript was first made for scripts, and is now used for programs of many kinds.<sup>8</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-terms/design-system.md), a script is part of the code, and is related to your design tokens, which it can read, and your CSS, which it can write. It matters because one script can change many files or layers at once, and it repeats a mistake just as fast. So your team has to decide who may run each script, and who checks the result. Then a new colour can reach every button, and your team can find a mistake before other people see it.

Say your team is one designer and one developer, and the [brand](../design-terms/design-tokens/brand.md) gets a new blue. The developer enters it in the token file, where the team stores its tokens, and runs the build script. The script starts [Style Dictionary](../design-terms/design-tokens/style-dictionary.md), a tool that reads the token file and writes the CSS.<sup>9</sup> The designer opens a test copy of the site, and compares the buttons with the design. Then the developer publishes the site.

A script can go wrong in two ways, and only the first one shows an error:

* **The script fails.** Say a comma is missing in the token file. In our test, the script stopped with an error, and the CSS stayed as it was.<sup>10</sup> So the buttons keep the old blue. Another script can stop half way, when it has changed some files and not others. The developer reads the error, corrects the token file and runs the script again. The designer compares the buttons after that. If you ran the script yourself, send the developer the whole message.
* **The script finishes, and the result is wrong.** Say somebody makes a typing mistake in the name of the token. In our test, the script wrote the wrong name into the CSS and showed no error. The rule for the button asked for the right name and found no colour, so the button had no background.<sup>11</sup> That is why somebody looks at the buttons each time.

A script in a Figma plugin can change many layers, and get some of them wrong. Before you run the plugin, select Save to Version History in Figma's menu, so that you can go back.<sup>12</sup>

**When you write "script", say which one you mean.** A ticket, a written task for the team, that says "add a script" can ask for code, for the [symbols](../language-terms/writing-systems-and-scripts/symbol.md) that another [language](../language-terms/linguistics/language.md) is written with, or for a [typeface](fonts/typeface.md). "Support three scripts" is probably about symbols, and a developer or an AI agent could look for code. So write "the build script", "the [Arabic](../language-terms/writing-systems-and-scripts/arabic-script.md) script" or "a script typeface".

***

## References

### Related terms and mentions

<details>

<summary>To say which script you mean: code, writing or a typeface? (6)</summary>

* [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md): a script for writing. With its name in front, nobody takes it for code
* [Language](../language-terms/linguistics/language.md): one language can be written in more than one script, and "add a script" can then mean this, and no code
* [Script](../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules used to write languages. This is what the word means almost everywhere else in the glossary
* [Script (typeface)](../design-terms/typography/script-typeface.md): a typeface that looks like handwriting. In a design file, "use a script" can mean this one
* [Symbol](../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script for writing. A script in programming is made of instructions
* [Typeface](fonts/typeface.md): the design that a font carries. One kind of typeface is called a script too, so "add a script" can be a request for a font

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
9. "In your package.json file you can add an NPM script that runs Style Dictionary" - Using the CLI, Style Dictionary [https://styledictionary.com/getting-started/using_the_cli/](https://styledictionary.com/getting-started/using_the_cli/)
10. Our own test, January 2027, with a script of four lines in Node.js 26, started with `npm run build`, and not with Style Dictionary. It reads the whole token file before it writes the CSS.
11. Our own test, January 2027, with the same script, and a button in Chrome 159 whose rule was `background-color: var(--brand-signature)`. With the wrong name in the CSS, its background was `rgba(0, 0, 0, 0)`, which is transparent. With the right name, it was the new blue
12. "Open the menu and select Save to Version History" and "Restore a previous version" - View a file's version history, Figma Learn [https://help.figma.com/hc/en-us/articles/360038006754](https://help.figma.com/hc/en-us/articles/360038006754). We have not tried it ourselves
