---
term: Joining
slug: joining
aliases:
  - cursive joining
  - joining forms
  - contextual forms
keywords:
  - cursive joining
  - joining forms
  - contextual forms
level: intermediate
depth: deep
summary: >-
  Joining is a script rule that defines the behaviour where the symbols of a
  script may connect and change shape based on their position in a word.
related:
  - arabic-script
  - text-shaping
  - complex-text-layout
  - ligature
  - script-rules
child_of: script-rules
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: ArabicShaping.txt (Unicode Character Database)
    url: https://www.unicode.org/Public/UCD/latest/ucd/ArabicShaping.txt
    type: code
  - title: Internationalization (W3C)
    url: https://www.w3.org/International/
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Joining

## Definition

Joining is a script rule that defines the behaviour where the symbols of a script may connect and change shape based on their position in a word.

For example, the Arabic letters kāf ك, tāʾ ت and bāʾ ب each have their own standalone shape, but in the word كتب they connect, flowing together instead of standing apart.

Like all script rules, joining applies to any [language](../linguistics/language.md) using the [script](script.md) in its [writing system](writing-system.md).

While this glossary doesn't cover every script, here are some to be aware of that have a joining script rule. You can select a linked term to navigate to its glossary page.

| Script                                         | Languages                            | How joining works here                                                              | Example |
| ---------------------------------------------- | ------------------------------------ | ----------------------------------------------------------------------------------- | ------- |
| [Arabic](arabic-script.md)                     | Arabic, Persian, Urdu                | Letters connect cursively, each taking an initial, medial, final, or isolated form. | كتب     |
| [Mongolian (traditional)](mongolian-script.md) | Mongolian                            | Cursive and joining like Arabic, but written vertically, [top to bottom](../../terms/vertical-text.md).             |         |
| Syriac                                         | Syriac (a form of Aramaic)           | Cursive joining with the same four positional forms.                                |         |
| N'Ko                                           | Manding languages (Bambara, Maninka) | Cursive joining with positional forms; a 20th-century script for these languages.   |         |
| Adlam                                          | Fula (Fulani)                        | Cursive joining with positional forms; a modern script created for Fula.            |         |

### Why it matters in design systems

In a script with a joining script rule, each [symbol](symbol.md) is not one fixed shape.

The shape of a symbol changes depending on **where it sits in the word** and **which neighbouring symbols it connects to**. Depending on the symbol, it can take up to four shapes:

* **isolated** - When the symbol stands **alone**, not joined to anything.
* **initial** - When the symbol is at the **start** of a word, connecting to the symbol after it.
* **medial** - When the symbol is in the **middle** of a word, connecting to a symbol on both sides.
* **final** - When the symbol is at the **end** of a word or joined group, connecting to the symbol before it.

Not every symbol takes all four. Some join only to the symbol before them, so they appear just in the isolated and final shapes.

As you can imagine, supporting a language whose writing system has a joining script rule influences multiple parts of the [design system](../../design-terms/design-system.md) across [typography](../../terms/typography.md), design, and development.

In typography, the [typeface](../../programming-terms/fonts/typeface.md) must include [glyphs](../../programming-terms/fonts/glyph.md) for all positional forms of the script's symbols. In design, [tracking](../../design-terms/typography/tracking.md) and [letter-spacing](../../design-terms/typography/letter-spacing.md) must stay at zero for these scripts, because adding space between symbols breaks the joins.<sup>1</sup>

Design tooling needs to support shaping; otherwise the tool will display the [characters](../../programming-terms/text-in-software/character.md) but not join them, leaving the script's symbols as separate shapes a reader cannot follow.

In development, the text-rendering layer (the browser, OS, or app's text engine) needs to support shaping, so the right form of each symbol appears when text is displayed in a language written in a joining script.

* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) is the step that turns stored characters into properly positioned glyphs.
* [OpenType](../../programming-terms/fonts/opentype.md) is a widely supported standard for formatting [font](../../programming-terms/fonts/font.md) data for digital typography, with features for supporting script rules like joining automatically. The shaping engine selects the positional forms of glyphs with OpenType's `isol`, `init`, `medi`, and `fina` features.<sup>2</sup>

A quick thing to keep in mind: joining is just one of a script's rules. A script usually has several, and they all apply to every language that uses the script. So check the other [script rules](script-rules.md) too, not only this page. After that, look at the [orthography](orthography.md) for each language you support. Orthography is the language-specific layer: how that one language uses the script, like its spelling and punctuation.

### Common mistake

Treating joining as an optional styling choice. A [ligature](../../programming-terms/fonts/ligature.md), like the fi pair you see in English text, is a typographic refinement you can switch on or off.<sup>3</sup> Joining is not like that: it is required shaping. Skip it, with a tool or font that cannot shape, and the text does not just look plainer, it becomes unreadable. So when joined text renders broken, what it needs is shaping, not a font's ligature setting.

### In practice

* **Test the tool with a real word, not a glyph table:** type a connected word and confirm the symbols join and pick up their positional forms, not just that the characters appear. Tool support varies, so test early, not at [handoff](../../design-terms/design-systems/handoff.md).
* **Confirm positional-form coverage before you commit a typeface:** the font has to ship the joining forms and the features that select them, not just the base symbols. See [font coverage](../../programming-terms/fonts/font-coverage.md).

***

## References

**Parent:** [Script rules](script-rules.md)

**Also called:**

* Cursive joining: a longer name, used by [Unicode](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/) for how Arabic letters connect

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (4)</summary>

* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In English it is a style you can switch off, but joining is needed for the word to be readable
* [Script](script.md): a set of symbols, marks and rules for writing. Arabic is not the only one that joins: Syriac, N'Ko and Adlam do as well
* [Script rules](script-rules.md): say how the symbols of a script behave. A script usually has several, so a script that joins can have a direction to plan for too
* [Symbol](symbol.md): one visual element of a script. Not every symbol joins on both sides, so a gap inside a word is not always a mistake

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (6)</summary>

* [Arabic script](arabic-script.md): most of its letters join, as in كتب. If you see the same three letters standing apart, the text has not been shaped correctly
* [Language](../linguistics/language.md): the rule comes from the script, so Persian and Urdu need joining as much as Arabic does. Test a real word in each
* [Mongolian script (traditional)](mongolian-script.md): the letters of the traditional script join like Arabic ones. Its font needs the joined forms, so check a whole word before you choose it
* [Orthography](orthography.md): the rules one language has for using a script. Letters that join correctly do not prove that the spelling and punctuation are right for the language
* [Vertical text](../../terms/vertical-text.md): text that runs from top to bottom in columns. Traditional Mongolian joins its letters this way, so a tool needs to support both joining and columns
* [Writing system](writing-system.md): a script together with the orthography of one language. If its script joins, that affects your fonts, your design tools and your code

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The stored letters stay the same when they join, so broken joining is not fixed by typing the word again
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): the name some tools use for this kind of shaping. In an office tool such as LibreOffice, look for a setting with this name
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. When letters stand apart, first check whether the tool does this step

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (6)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. It needs the instructions for joining as well as the letters, and with a font that lacks them, the letters can stand apart
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A list of characters looks complete even when joining is missing, so test with a word, not a table of letters
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. One letter can need up to four: alone, start, middle and end
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The name says how the file is arranged, and does not promise that the joined forms are inside
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. In a font for Arabic, the ones called `init`, `medi` and `fina` give a letter its connected shapes
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Check for joined forms before you commit to one, because a typeface drawn for Latin has none for Arabic

</details>

<details>

<summary>To space the text well: will one value work for every language? (3)</summary>

* [Letter spacing](../../design-terms/typography/letter-spacing.md): the setting that adds space between characters. Keep it at zero for a joining script, even in headings and labels where Latin has some
* [Tracking](../../design-terms/typography/tracking.md): the typographer's word for spacing out a whole piece of text. Arabic is stretched by making the connections longer, which is a different thing
* [Typography](../../terms/typography.md): the work of deciding how text looks. A text style made for Latin capitals often has added space, so do not reuse it for a joining script

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (2)</summary>

* [Design system](../../design-terms/design-system.md): letter spacing cannot be one value for every language. Set it for each script, so that a joining script stays at zero
* [Handoff](../../design-terms/design-systems/handoff.md): when a design goes to the people who will build it. Test joined words before this point, because a design tool and a browser can show different results

</details>

<details>

<summary>Backlinks: 30 pages that link to Joining</summary>

**Writing systems & script terms (11):** [Arabic script](arabic-script.md) · [Han characters script](han-characters.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Mongolian script (traditional)](mongolian-script.md) · [Reph](reph.md) · [Script rules](script-rules.md) · [Stacking script](stacking-script.md) · [Text direction](text-direction.md) · [Vertical text](../../terms/vertical-text.md)

**Typography (3):** [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Tracking](../../design-terms/typography/tracking.md)

**Design systems (2):** [Design system](../../design-terms/design-system.md) · [Handoff](../../design-terms/design-systems/handoff.md)

**Font terms (9):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [ArabicShaping.txt (Unicode Character Database)](https://www.unicode.org/Public/UCD/latest/ucd/ArabicShaping.txt)
* Foundations: [Internationalization (W3C)](https://www.w3.org/International/)

## Cited sources

1. "Some written languages should not have any letter spacing applied. For instance, languages that use the Arabic script expect connected letters to remain visually connected" ... "Applying letter spacing may lead to the text looking broken." - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
2. "The contextual analysis engine determines the correct contextual form the character should take, based on the character before and after it. The contextual shape maps to an OTL feature for that form (isol, init, medi, fina)." - Developing OpenType Fonts for Arabic Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
3. "These values control the most common ligatures, like for fi, ffi, th, or similar. They correspond to the OpenType values liga and clig." ... "deactivating these ligatures." - font-variant-ligatures (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures)
