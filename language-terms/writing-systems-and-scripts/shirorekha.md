---
term: Shirorekha
slug: shirorekha
aliases:
  - headline
  - head stroke
  - matra line
keywords:
  - headline
  - head stroke
  - matra line
level: intermediate
depth: core
summary: >-
  The shirorekha is a horizontal stroke at the top of a series of symbols in
  Devanagari and related scripts that joins the letters of a word into one
  connected line.
related:
  - conjunct
  - matra
  - reph
  - script-rules
  - brahmic-scripts
child_of: brahmic-scripts
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Shirorekha

## Definition

The shirorekha is a horizontal stroke at the top of a series of symbols in Devanagari and related scripts that joins the letters of a word into one connected line. It's considered part of the shape of the letterform, not a separate mark.

For example, in Devanagari `नमस्ते`, the unbroken line across the top of the word is the shirorekha.

While this glossary doesn't cover every [script](script.md), here are some of the scripts that use a shirorekha. The linked ones have a page in the glossary.

| Script                                  | Languages                        | How the shirorekha works here                                                                            |
| --------------------------------------- | -------------------------------- | -------------------------------------------------------------------------------------------------------- |
| [Devanagari](devanagari.md)             | Hindi, Marathi, Nepali, Sanskrit | Most letters hang from a continuous shirorekha that runs across the word, with small gaps at a few letters.<sup>1</sup>           |
| [Bengali-Assamese](bengali-assamese.md) | Bengali, Assamese                | A top bar joins the letters along the top, and the script's hanging baseline is based on it.<sup>2</sup> |
| Gurmukhi                                | Punjabi                          | Letters are joined at the top bar; a few letters leave a gap but still join on either side.<sup>3</sup>  |

### Why it matters in design systems

In scripts such as [Devanagari](devanagari.md) and [Bengali](bengali-assamese.md), most letters hang from the shirorekha, the line along the top, and that line, as well as the bottom [baseline](../../design-terms/typography/baseline.md) that [Latin](latin-script.md) uses, is a key alignment point.<sup>4</sup><sup>5</sup> The shirorekha is part of the shapes of the letters themselves, not a separate [mark](mark.md) added on top; neighbouring letters are drawn so it runs from one to the next, and that join is what visually ties the letters of a word together.<sup>6</sup> Which scripts carry a shirorekha, and that it joins across a word, are [script rules](script-rules.md): they hold for every [language](../linguistics/language.md) written in the script.

A script with a shirorekha influences several [design system](../../design-terms/design-system.md) decisions including spacing, alignment, and [font coverage](../../programming-terms/fonts/font-coverage.md).

[Letter-spacing](../../design-terms/typography/letter-spacing.md), the [tracking](../../design-terms/typography/tracking.md) you might add to Latin headings or labels, should not be applied [character](../../programming-terms/text-in-software/character.md) by character to a script with a shirorekha.

* It inserts a gap between each unit, the gap lands on the seam where the shirorekha joins, and the top line breaks so the word looks split.<sup>7</sup>
* It is the same reason connected scripts like [Arabic](arabic-script.md) reject letter-spacing.<sup>8</sup>
* A tracking [token](../../design-terms/design-token.md) that is safe, even useful, on Latin cannot be applied once across the board; letter-spacing has to be scoped by script.

Letters hanging from the shirorekha at the top means the design system has to account for the text alignment as a [hanging baseline](hanging-baseline.md) which is different from the baseline Latin sits on.

* Script rules may also define marks that stack above and below the shirorekha.
* This means if you have a fixed value as your [line-height](../../design-terms/typography/line-height.md) that works for Latin script using languages, it may need to be adjusted to ensure scripts with shirorekha don't appear clipped or cut off.

In digital design and programming, ensuring you have chosen a [font](../../programming-terms/fonts/font.md) with coverage for the specific script with the shirorekha is important.

* The shirorekha has to join across a whole word, apart from the gaps a few letters leave, including where consonants form [conjuncts](conjunct.md) or half-forms, or the word looks broken.<sup>9</sup> (It is sometimes called the matra line, which is not the same as a [matra](matra.md) vowel mark.)
* A font that covers every letter can still render the join wrong if it doesn't have coverage for letters with shirorekha; the connection and the alignment both have to be right.

A quick thing to keep in mind: the shirorekha is just one of a script's rules. A script usually has several, and they all apply to every language that uses the script. So check the other [script rules](script-rules.md) too, not only this page. After that, look at the [orthography](orthography.md) for each language you support. Orthography is the language-specific layer: how that one language uses the script, like its spelling and punctuation.

***

## References

**Parent:** [Brahmic scripts](brahmic-scripts.md)

**Also called:**

* Head stroke: the [Unicode Standard](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/) writes it as one word, "headstroke"
* Headline: a name used by type designers, as in this [guide to Devanagari typography](https://www.alphabettes.org/devanagari-typography-101-a-guide-for-typesetting-with-latin/). The same word is used for the title of an article

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (7)</summary>

* [Bengali-Assamese script](bengali-assamese.md): a script with a shirorekha. It joins the letters along the top, and the hanging baseline is based on it
* [Conjunct](conjunct.md): a joined form of two or more consonants. The shirorekha has to continue across a conjunct, or the word looks broken
* [Devanagari script](devanagari.md): a script with a shirorekha. In `नमस्ते`, it is the line across the top of the word
* [Mark](mark.md): a symbol that changes or goes with another symbol. A shirorekha is not a mark, because it is part of the shape of each letter
* [Matra](matra.md): a vowel mark added to a consonant. A matra writes a vowel, while the shirorekha is part of the shape of the letters
* [Script](script.md): a set of symbols, marks and rules for writing. Some scripts have a shirorekha, such as Devanagari, Bengali-Assamese and Gurmukhi
* [Script rules](script-rules.md): say how the symbols of a script behave. Whether a script has a shirorekha, and how it joins the letters, is one of these rules

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. A font can have every letter and still not join the shirorekha correctly
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for each script with a shirorekha, then look at the line in real words

</details>

<details>

<summary>To space the text well: will one value work for every language? (8)</summary>

* [Arabic script](arabic-script.md): a script where most letters connect. Extra letter spacing breaks those connections, just as it breaks a shirorekha
* [Baseline](../../design-terms/typography/baseline.md): the line that symbols are placed on. Latin letters sit on a bottom line, and most letters with a shirorekha hang from the top
* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. When Devanagari text is spaced out on purpose, the space goes after each syllable, not after each character
* [Hanging baseline](hanging-baseline.md): an invisible line at the top that symbols hang from. The shirorekha is the visible stroke that runs along it
* [Latin script](latin-script.md): a script that sits on a bottom baseline. When Latin and Devanagari share a line, their top lines differ, so check how they look together
* [Letter spacing](../../design-terms/typography/letter-spacing.md): adds or removes space between characters. Adding more can break the shirorekha, so the word looks split
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. Marks can stack above and below the shirorekha, so a value for Latin may cut them off
* [Tracking](../../design-terms/typography/tracking.md): the typographer's word for changing the space between all the characters in a text. A value that suits Latin can break a shirorekha

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (2)</summary>

* [Language](../linguistics/language.md): a system of words and grammar that a community uses. If a script has a shirorekha, every language written in that script uses it
* [Orthography](orthography.md): the rules one language has for using a script. The shirorekha comes from the script, so check the spelling and punctuation of each language separately

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (2)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. A shirorekha affects its choices for spacing, alignment and fonts
* [Design token](../../design-terms/design-token.md): saves one design decision. Keep one letter spacing token, and let it hold another value for a language whose script has a shirorekha

</details>

<details>

<summary>Backlinks: 14 pages that link to Shirorekha</summary>

**Writing systems & script terms (6):** [Brahmic scripts](brahmic-scripts.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [Hanging baseline](hanging-baseline.md) · [Script rules](script-rules.md) · [Tamil script](tamil-script.md)

**Typography (3):** [Baseline](../../design-terms/typography/baseline.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Tracking](../../design-terms/typography/tracking.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

</details>

### Further learning

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

## Cited sources

1. "Within a Hindi word, spacing glyphs are typically joined together at the top bar (shirorekha)." ... "some letters create a gap in the line (while still joining at either side)" - Devanagari Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
2. "The hanging baseline is based on the top bar that joins the letters." - Bengali/Bangla Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/beng/bn.html](https://r12a.github.io/scripts/beng/bn.html)
3. "Within a Gurmukhi word, spacing glyphs are joined together at the top bar (shirorekha)", though "some letters create a gap in the line (while still joining at either side)" - Gurmukhi/Punjabi Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/guru/pa.html](https://r12a.github.io/scripts/guru/pa.html)
4. "Indian languages which use hanging baseline such as Hindi, Bengali, Gujarati, Marathi, Punjabi etc." ... "In Indic scripts that have a hanging baseline, the top alignment point is the hanging baseline" - Indic Layout Requirements (W3C) [https://www.w3.org/TR/ilreq/](https://www.w3.org/TR/ilreq/)
5. In Devanagari "the bottom edge of basic letters sits on the alphabetic baseline used by the Latin letters" - Devanagari Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
6. "Within a Hindi word, spacing glyphs are typically joined together at the top bar (shirorekha)." ... "The top bar extends across or through most spacing letters, including both consonants and vowels, but some letters create a gap in the line" - Devanagari Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
7. Letter spacing inserted between the orthographic syllables of an Indic word breaks the top line; ILREQ shows a museum name plate where "the top bar is broken in letter spacing and the space letter is added between orthographic syllable", and notes that for Indic languages the space "needs to be introduced after each syllable" rather than between every character - Indic Layout Requirements (W3C), section 6 [https://www.w3.org/TR/ilreq/](https://www.w3.org/TR/ilreq/)
8. Some written languages should have no letter spacing applied; languages that use the Arabic script "expect connected letters to remain visually connected", and applying letter spacing "may lead to the text looking broken" - letter-spacing (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/letter-spacing)
9. "Within a Hindi word, spacing glyphs are typically joined together at the top bar (shirorekha). eg. दिल्ली" - Devanagari Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
