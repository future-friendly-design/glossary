---
term: Hanging baseline
slug: hanging-baseline
aliases: []
level: intermediate
depth: core
summary: >-
  The hanging baseline is a top line that a script's symbols hang from, instead
  of the bottom baseline that Latin and similar scripts sit on.
related:
  - baseline
  - shirorekha
  - script-rules
  - devanagari
  - bengali-assamese
  - tibetan-script
  - line-height
child_of: baseline
status: voice-passed
version_added: 0.1
updated: 2026-06-30T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'CSS Inline Layout Module Level 3: baseline values (W3C)'
    url: https://www.w3.org/TR/css-inline-3/
    type: code
  - title: Indic Layout Requirements (W3C)
    url: https://www.w3.org/TR/ilreq/
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - typography
  - shaping-layout
---

# Hanging baseline

## Definition

The hanging baseline is a top line that a script's symbols hang from, instead of the bottom baseline that Latin and similar scripts sit on.

The visible headstroke that runs along it in [Devanagari](devanagari.md) is the [shirorekha](shirorekha.md); the hanging baseline is the invisible alignment line, not the stroke itself. In नमस्ते (namaste), for instance, every letter hangs from the unbroken line across the top of the word, and that top line is the hanging baseline.

While this glossary doesn't cover every [script](script.md), here are some scripts you may want to explore that use a hanging baseline. Select a linked term to open its glossary page:

| Script                                  | Example languages      | How the hanging baseline works                                                     | Example          |
| --------------------------------------- | ---------------------- | ---------------------------------------------------------------------------------- | ---------------- |
| [Devanagari](devanagari.md)             | Hindi, Marathi, Nepali | Most symbols hang from one continuous top line.<sup>1</sup>                        | नमस्ते (namaste) |
| [Bengali-Assamese](bengali-assamese.md) | Bengali, Assamese      | Letters join along a top bar, and the hanging baseline is based on it.<sup>2</sup> | বাংলা (bangla)   |
| [Tibetan](tibetan-script.md)            | Tibetan, Dzongkha      | [Glyphs](../../programming-terms/fonts/glyph.md) hang from a strong, though not absolute, top edge.<sup>3</sup>              | བོད་ཡིག (böyig)  |

Whether a script hangs is decided per script, not by family: Gurmukhi, used for Punjabi, hangs as well, but other [Brahmic scripts](brahmic-scripts.md) such as [Tamil](tamil-script.md), Telugu, and Malayalam sit on a bottom [baseline](../../design-terms/typography/baseline.md) like [Latin](latin-script.md).<sup>4</sup>

### Why it matters in design systems

Which baseline a script uses is a [script rule](script-rules.md): it holds for every [language](../linguistics/language.md) written in that script, and it is set before any [font](../../programming-terms/fonts/font.md) or styling choice. A hanging-baseline script takes its top line as a key alignment point, so it does not drop into a Latin vertical rhythm unchanged.

Set a hanging-baseline script and Latin on the same line and software by default still aligns both on the alphabetic baseline while their top lines differ, so a text box and any vertical centring cannot assume Latin proportions. The script also carries [marks](mark.md) that stack above and below the base [symbol](symbol.md), reaching past where Latin [ascender](../../design-terms/typography/ascender.md)s and [descender](../../design-terms/typography/descender.md)s stop, so [line-height](../../design-terms/typography/line-height.md) [tokens](../../design-terms/design-token.md) tuned to Latin can clip them, and these scripts usually need a taller line box than a Latin default gives.<sup>5</sup> Covering the script is not only about glyphs, either: the font has to render any continuous top line and the hanging behaviour correctly, or a word looks broken even when every symbol is present.

On the web, CSS exposes this directly: the `hanging` value of `dominant-baseline` aligns content to the hanging baseline instead of the alphabetic one.<sup>6</sup> Still, the baseline is only one script rule. To support a language written in a hanging-baseline script, walk the other script rules too (direction, [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md), breaking), then its [orthography](orthography.md); the baseline tells you how to align and space the script vertically, not whether you can render it at all.

***

## References

**Parent:** [Baseline](../../design-terms/typography/baseline.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (5)</summary>

* [Baseline](../../design-terms/typography/baseline.md): the invisible line that symbols are lined up on. Software lines up mixed text on the bottom one by default, even when one of the scripts hangs from the top
* [Script](script.md): a set of symbols, marks and rules for writing. Whether it hangs is decided script by script, so do not guess from a related one
* [Script rules](script-rules.md): say how the symbols of a script behave. The baseline is one of them, and getting it right does not mean the text is shaped or wrapped correctly
* [Shirorekha](shirorekha.md): the line you can see along the top of a word in scripts such as Devanagari. It is part of the letters, while the hanging baseline is invisible and is there to line text up
* [Symbol](symbol.md): one visual element of a script. When symbols hang from the top, do not centre text in a button by using the proportions of Latin

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (8)</summary>

* [Bengali-Assamese script](bengali-assamese.md): hangs from a bar at the top that joins the letters, as in বাংলা. Added letter spacing can break that bar
* [Brahmic scripts](brahmic-scripts.md): a family of related scripts that do not all share this. Devanagari hangs and Tamil does not, so check each member of the family
* [Devanagari script](devanagari.md): hangs from the line at the top, as in नमस्ते. Check the alignment at the top of the word as well as at the bottom
* [Language](../linguistics/language.md): the baseline belongs to the script. Alignment you have tested for Hindi can be used again for Marathi and Nepali, but their marks still need a check
* [Latin script](latin-script.md): sits on a bottom baseline. Beside a script that hangs, the tops of the two do not line up, so check labels that mix them
* [Orthography](orthography.md): the rules one language has for using a script. Check them after the script rules, because good alignment says nothing about spelling or punctuation
* [Tamil script](tamil-script.md): sits on a bottom baseline, like Latin, although it is related to Devanagari. Do not copy alignment settings from one to the other
* [Tibetan script](tibetan-script.md): hangs from a strong top edge, as in བོད་ཡིག. When sizes are mixed in a line, the tops of the letters should be at the same height

</details>

<details>

<summary>To space the text well: will one value work for every language? (5)</summary>

* [Ascender](../../design-terms/typography/ascender.md): the part of a letter that reaches up, such as the top of `b`. Marks in a script that hangs can go higher, so a Latin ascender is a poor guide to the space needed
* [Descender](../../design-terms/typography/descender.md): the part of a letter that drops below the bottom baseline, such as the tail of `g`. The marks below a script that hangs can drop further
* [Design token](../../design-terms/design-token.md): saves one design decision, such as a line height. A single value for all scripts may not fit, so let it change for each script
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. Scripts that hang usually need more than Latin, so test with words that have marks above and below
* [Mark](mark.md): a symbol that is added to another symbol. Marks can sit above the top line, so the hanging baseline is not the highest point of the text

</details>

<details>

<summary>To show it on screen: what does it need to look right? (3)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Devanagari, type a whole word and check that the top line runs across it, with no unexpected breaks
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. In Devanagari the top line is part of the letter shapes, so a font can have every letter and still have a line that does not connect
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Text can be lined up correctly and still be shaped wrongly, so check both

</details>

<details>

<summary>Backlinks: 15 pages that link to Hanging baseline</summary>

**Writing systems & script terms (6):** [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Devanagari script](devanagari.md) · [Script rules](script-rules.md) · [Shirorekha](shirorekha.md) · [Tibetan script](tibetan-script.md)

**Typography (4):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Descender](../../design-terms/typography/descender.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md)

**Text shaping & layout terms (1):** [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [CSS Inline Layout Module Level 3: baseline values (W3C)](https://www.w3.org/TR/css-inline-3/)
* Foundations: [Indic Layout Requirements (W3C)](https://www.w3.org/TR/ilreq/)

## Cited sources

1. "Glyphs 'hang' from a top bar (shiroreka) that runs across a word, and which can sometimes be treated as a baseline." - Devanagari Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
2. "The hanging baseline is based on the top bar that joins the letters." - Bengali/Bangla Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/beng/bn.html](https://r12a.github.io/scripts/beng/bn.html)
3. "hanging baseline from which characters in Tibetan and similar unicameral scripts with a strong but not absolute top edge seem to 'hang'" - CSS Inline Layout Module Level 3 (W3C) [https://www.w3.org/TR/css-inline-3/](https://www.w3.org/TR/css-inline-3/)
4. "Indian languages which use hanging baseline such as Hindi, Bengali" ... "Punjabi etc." ... "Scripts that don't have hanging baseline such as Kannada, Tamil, Telugu, Malayalam , Odia etc" - Indic Layout Requirements (W3C) [https://www.w3.org/TR/ilreq/](https://www.w3.org/TR/ilreq/)
5. In Devanagari "the bottom edge of basic letters sits on the alphabetic baseline used by the Latin letters", while "ascenders and vowel signs ... push slightly beyond the Latin ascenders and descenders", so its marks reach above and below where Latin's do - Devanagari Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
6. "The baseline-identifier for the dominant-baseline is set to be hanging, the derived baseline-table is constructed using the hanging baseline-table in the font" - dominant-baseline (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline)
