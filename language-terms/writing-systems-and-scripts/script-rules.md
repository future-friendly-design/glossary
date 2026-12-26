---
term: Script rules
slug: script-rules
aliases:
  - script behaviors
  - script-specific behavior
keywords:
  - script behaviors
  - script-specific behavior
level: foundational
depth: deep
summary: >-
  Script rules define the behaviour of individual visual elements of a script
  (its symbols, including marks), such as how they can be combined or which
  direction they run.
related:
  - script
  - complex-text-layout
  - text-direction
  - joining
  - reordering
  - stacking-script
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: CSS logical properties and values (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values
    type: code
  - title: Internationalization (W3C)
    url: https://www.w3.org/International/
    type: authority
  - title: Bidirectionality and RTL (Material Design 3)
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Script rules

## Definition

Script rules define the behaviour of individual visual elements of a [script](script.md) (its [symbols](symbol.md), including [marks](mark.md)), such as how they can be combined or which direction they run. They determine positioning of symbols, layout and reading direction for any [language](../linguistics/language.md) using the script in its [writing system](writing-system.md).

On top of the script rules, each language adds its own rules for using the script, called its [orthography](orthography.md). So every written language has two sets of rules to consider: the script rules and its orthography.

While this glossary doesn't cover every script rule (or every script), here's a list of script rule terms you may want to explore:

| Script rule | What it does                                                                                                              | Example                                                                                                | Learn more                                                                                                                                                                                            |
| ----------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Baseline    | whether symbols hang from a top headline or sit on a baseline                                                             | Devanagari and [Bengali](bengali-assamese.md) hang from a headline                                                            | [Shirorekha](shirorekha.md), [Hanging baseline](hanging-baseline.md), [Baseline](../../design-terms/typography/baseline.md)                                                                           |
| Breaking    | how the script marks word and line boundaries, which is not always a space                                                | [Thai](thai-script.md) has no word spaces: ภาษาไทย ("Thai language") is written solid                  | [Segmentation](../../programming-terms/text-in-software/segmentation.md), [Tsheg](tsheg.md)                                                                                                           |
| Combination | how [marks](../../programming-terms/text-in-software/combining-mark.md) attach to symbols and how symbols cluster or fuse | [Devanagari](devanagari.md) conjuncts                                                                  | [Conjunct](conjunct.md), [Mark](mark.md), [Combining mark](../../programming-terms/text-in-software/combining-mark.md)                                                                                |
| Direction   | which way the script runs: left to right, right to left, or top to bottom                                                 | [Arabic](arabic-script.md) runs right to left ←; Japanese [tategaki](tategaki.md) runs top to bottom ↓ | [Text direction](text-direction.md), [Left-to-right](left-to-right.md), [Right-to-left](right-to-left.md), [Bidirectional text](bidirectional-text.md), [Vertical text](../../terms/vertical-text.md) |
| Joining     | whether letters connect and change shape by their position in a word                                                      | Arabic letters join: ب ح ث → بحث                                                                       | [Joining](joining.md), [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)                                                                                                |
| Ordering    | when the order symbols are stored in differs from the order they are displayed in                                         | Indic [reph](reph.md)                                                                                  | [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md), [Reph](reph.md)                                                                                                          |
| Stacking    | how symbols pile into a vertical stack                                                                                    | [Tibetan](tibetan-script.md) stacks                                                                    | [Stacking script](stacking-script.md), [Conjunct](conjunct.md)                                                                                                                                        |

### Why it matters in design systems

Script rules define several behaviours that influence design decisions that extend past [typography](../../terms/typography.md) and [font](../../programming-terms/fonts/font.md) styling. When a [design system](../../design-terms/design-system.md) needs to support multiple languages, it is important to zoom out and look at the [design elements](../../design-terms/design-systems/design-element.md) and styling properties related to text in order to understand the full scope of system requirements.

A script rule can affect design system decisions at multiple levels:

1. Typography - Script rules determine which [typefaces](../../programming-terms/fonts/typeface.md) can be used, what [glyph coverage](../../programming-terms/fonts/font-coverage.md) is required, and what vertical space the script needs. These are system-level decisions made before any text is placed in a design.
2. Text layers - Script rules affect how text behaves once it is placed: alignment, line start position, [glyph](../../programming-terms/fonts/glyph.md) rendering, spacing, and how [characters](../../programming-terms/text-in-software/character.md) interact with their neighbours.
3. Design system [components](../../design-terms/component.md) - Script rules can change the internal layout of components that contain text, including navigation, forms, buttons, and icons.
4. Page level patterns - Script rules can determine reading flow and the placement of key interface elements across an entire layout.
5. Code and functional systems - Script rules determine what the implementation needs to support: writing direction set at the document level, [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) requirements for [complex scripts](../../programming-terms/text-shaping-and-layout/complex-text-layout.md), and whether CSS properties are built to adapt to direction or are hardcoded to a physical side of the screen.

### Example

A design system supports English, French, and German. All three languages use the [Latin script](latin-script.md), which runs left to right. From a script rules perspective, the system requirements are the same across all three: the same text direction, the same joining behaviour, the same glyph rendering model. Adding French or German is primarily an orthography and translation concern, not a script rules concern.

The system then needs to expand to support Arabic. Arabic uses a different script with different rules. The direction rule alone changes requirements at every level: text alignment and line start position at the text layer, internal component layout and icon orientation at the component layer, navigation placement and reading flow at the page level, and document-level direction and logical CSS properties at the code layer.

This is where component naming becomes a problem. A button component with a [prop](../../design-terms/design-systems/component-property.md) named `icon-right` assumes a physical position. In a right-to-left layout, that icon now sits on the leading edge of the button, which is the opposite of the intended position. A component built with physical naming (`left`, `right`) requires overrides or separate definitions for each direction. A component built with logical naming (`icon-start`, `icon-end`) and logical CSS properties adapts automatically when direction changes at the document level.<sup>1</sup>

Arabic also has a joining rule: letters connect to their neighbours and change shape depending on their position in a word. This affects the code and functional systems to ensure glyph rendering is accurate and requires a shaping engine to produce correct output. A font that covers Arabic characters but lacks the correct [OpenType](../../programming-terms/fonts/opentype.md) shaping tables will render the script incorrectly even if the direction is set right.<sup>2</sup>

Two script rules, direction and joining, and the scope of work to add a single language using a different script has expanded well beyond what adding both French and German required.

### Common mistake

Treating language support as a translation task. When a design system expands to a new language, the assumption is often that the work is limited to content: translate the strings, check the font, ship. This is true when the new language shares the same script and script rules as the existing ones. It is not true when the script is different.

A different script can change requirements at every level of the system. Icons that sit beside text or indicate direction are part of the text layout and need to be reconsidered. Component props and layer names that use physical positions (`icon-right`, `label-left`) assume a direction that may no longer apply. Page layouts built around a left-to-right reading flow may need to be mirrored. CSS properties hardcoded to physical sides of the screen cannot adapt without overrides or rewrites.

These are not translation problems. They are structural problems, and they are significantly more expensive to discover after the system is built than to plan for at the start.

### In practice

* **Audit component naming for physical assumptions before adding a new script. -** Props and layer names like `icon-left`, `button-right`, and `label-start` are design decisions, not just labels. Physical names (`left`, `right`) break when direction changes. Logical names (`start`, `end`), built on logical CSS properties, adapt automatically. Review component props, [token](../../design-terms/design-token.md) names, and Figma layer names for physical positioning language before committing to a new script, not after.
* **Treat icons as part of the text layout, not separate from it. -** An icon that sits beside a text label, points in a direction, or indicates sequence is affected by script rules. A forward arrow that means "next" in a left-to-right layout points the wrong way in a right-to-left one. Document which icons in your system are directional and which are not, and define how each behaves when direction changes.<sup>3</sup> See [text direction](text-direction.md) and [bidirectional text](bidirectional-text.md).
* **Test with real content in every script you support. -** A single English word in a component does not reveal script rule failures. Use real content in the actual scripts you are testing, at realistic lengths, including mixed-script content where a right-to-left paragraph contains a left-to-right product name or URL. Script rendering problems are often invisible until real content is in place.

***

## References

**Parent:** [Script](script.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (10)</summary>

* [Baseline](../../design-terms/typography/baseline.md): the line that symbols are lined up on. Not every script sits on a bottom one, so alignment made for Latin may need to be done again
* [Conjunct](conjunct.md): a shape made when consonants join with no vowel between them, as in Devanagari. A font needs this shape as well as the separate consonants
* [Hanging baseline](hanging-baseline.md): a line at the top that symbols hang from. Next to Latin, the tops of the two scripts do not line up by default
* [Joining](joining.md): makes letters connect and change shape by their place in a word. Added letter spacing pulls them apart, so keep it at zero
* [Mark](mark.md): a symbol that is added to another symbol. The rules say where marks go and how they stack, and that decides how tall your lines have to be
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Changing the font does not fix the order, because software does this work
* [Script](script.md): the set of symbols and marks that the rules belong to. A new language in a script you support already brings no new script rules
* [Stacking script](stacking-script.md): puts some consonants on top of each other. The line height can be too small for the tallest stacks, so test with real words
* [Symbol](symbol.md): one visual element of a script. The rules decide what happens when symbols meet, which a chart of single symbols will not show you
* [Text direction](text-direction.md): the script rule that says which way text runs. This one rule can change alignment, icons, component names, page layouts and code

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (10)</summary>

* [Arabic script](arabic-script.md): brings two big changes to a Latin-script product at once. The layout has to be mirrored, and the software has to join the letters
* [Bengali-Assamese script](bengali-assamese.md): letters join along a bar at the top. Letter spacing that is safe for Latin can break the bar
* [Devanagari script](devanagari.md): runs left to right, like Latin, so it can look like a small change. It still needs a font with the combined shapes, and software that reorders its symbols
* [Language](../linguistics/language.md): when two languages share a script, they share its rules. That makes adding German to an English product a much smaller job than adding Arabic
* [Latin script](latin-script.md): the rules many products are built on without noticing. Text that starts at the left and letters that stand apart are not true of every script
* [Orthography](orthography.md): the rules one language adds on top of the script rules, such as spelling and punctuation. A script can be supported and a language still not be
* [Shirorekha](shirorekha.md): the line along the top of a word in scripts such as Devanagari and Bengali. Line text up by it as well as by the bottom baseline that Latin uses
* [Thai script](thai-script.md): written without spaces between words, as in ภาษาไทย. Software that looks for spaces cannot tell where to wrap a line
* [Tibetan script](tibetan-script.md): stacks its consonants, hangs from a top line and separates syllables with a dot. One script can bring several rules to plan for
* [Writing system](writing-system.md): a script together with the orthography of one language. Check both parts, because a font that passes for the script can still fail for the language

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (5)</summary>

* [Bidirectional text](bidirectional-text.md): text with two directions in one line. Test with a product name or a web address inside right-to-left text, because text in one direction hides the problem
* [Left-to-right](left-to-right.md): the rule for Latin, and the default on the web. Names such as `icon-left` seem harmless until a script runs in a different direction
* [Right-to-left](right-to-left.md): the rule for Arabic. An arrow that means "next" now points the wrong way, so list which icons have to flip
* [Tategaki](tategaki.md): the traditional Japanese form of vertical text. Japanese is written in horizontal lines too, so the direction is a choice to make with your readers
* [Vertical text](../../terms/vertical-text.md): text that runs from top to bottom in columns. Scrolling, form controls and line breaks all change with it

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. What appears on screen can depend on the characters beside it, so test words and not single characters
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. The rules of the script say where it goes, and the font needs instructions for placing it there
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. A tool that shows English well may still fail here
* [Reph](reph.md): a small shape above a consonant in some Indic scripts. It stands for the consonant ra, which is stored before that consonant, so the stored order is not the order on screen
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It holds some rules for each script itself, so a problem with the text is not always in the font
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Skip it and the word can be wrong even though every character is there

</details>

<details>

<summary>To wrap, search and shorten text: where can it be split? (2)</summary>

* [Segmentation](../../programming-terms/text-in-software/segmentation.md): dividing text into units such as words. Not every script puts spaces between words, so wrapping and word counts that rely on spaces fail
* [Tsheg](tsheg.md): the dot that separates syllables in the Tibetan script. It is where lines mainly break, but it does not show where a word ends

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (6)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. It has to hold instructions for the script as well, such as how to join or stack its symbols
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. "Supports Latin" does not say which languages, so check each one you need
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. The number of characters does not tell you how many shapes a script needs, because one letter can have several
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The name does not tell you which scripts a font supports, so ask that separately
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Your brand typeface may not exist in a new script, so plan for a second one that sits well beside it
* [Typography](../../terms/typography.md): the work of deciding how text looks. Line height, letter spacing and alignment chosen for one script need a second look for the next

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. An icon inside may have to change sides when the direction changes, so look inside it as well as around it
* [Component property](../../design-terms/design-systems/component-property.md): something you are allowed to change on a component. Name it `icon-start` and not `icon-right`, so that the name stays true in every direction
* [Design element](../../design-terms/design-systems/design-element.md): a part that designers work with, such as text or an icon. Arrows are affected by script rules too, so do not check the text alone
* [Design system](../../design-terms/design-system.md): finding a script rule late is expensive, because it can change components and code. Check the rules before you agree to add a language
* [Design token](../../design-terms/design-token.md): saves one design decision under a name. Look for left and right in the names before you add a script that runs in a different direction

</details>

<details>

<summary>Backlinks: 56 pages that link to Script rules</summary>

**Writing systems & script terms (37):** [Abjad](abjad.md) · [Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Reph](reph.md) · [Script](script.md) · [Shirorekha](shirorekha.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

**Typography (1):** [Baseline](../../design-terms/typography/baseline.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (4):** [Component](../../design-terms/component.md) · [Component property](../../design-terms/design-systems/component-property.md) · [Design element](../../design-terms/design-systems/design-element.md) · [Design system](../../design-terms/design-system.md)

**Font terms (5):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Character](../../programming-terms/text-in-software/character.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [CSS logical properties and values (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
* Foundations: [Internationalization (W3C)](https://www.w3.org/International/)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. "Logical properties define direction-relative equivalents to their corresponding physical properties." ... "This means content translated into languages with different writing modes will be rendered as intended." - CSS logical properties and values (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical\_properties\_and\_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
2. "The contextual analysis engine determines the correct contextual form the character should take, based on the character before and after it. The contextual shape maps to an OTL feature for that form (isol, init, medi, fina)." - Developing OpenType Fonts for Arabic Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
3. "Icons that communicate direction, like arrows, are mirrored" ... "Icons/animations that are direction neutral" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
