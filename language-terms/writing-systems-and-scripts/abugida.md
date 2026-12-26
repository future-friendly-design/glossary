---
term: Abugida
slug: abugida
aliases:
  - alphasyllabary
keywords:
  - alphasyllabary
level: intermediate
depth: core
summary: >-
  An abugida is a type of script where each consonant carries a built-in vowel
  that added marks change to write a different one.
related:
  - alphabet
  - abjad
  - syllabary
  - brahmic-scripts
  - matra
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Glossary: Abugida'
    url: https://www.unicode.org/glossary/#abugida
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Abugida

## Definition

An abugida is a type of [script](script.md) where each consonant carries a built-in vowel that added marks change to write a different one.<sup>1</sup> Most [Brahmic scripts](brahmic-scripts.md), the family that includes [Devanagari](devanagari.md), are abugidas.

For example, in Devanagari the consonant `क` stands for "ka", the consonant with its built-in "a" already included. Adding the i-[matra](matra.md) writes `कि` ("ki"), swapping the built-in vowel for a new one. The matra is typed after `क` but displays to its left, so software has to reorder it for display.<sup>2</sup>

This built-in vowel is what places an abugida between two other script types: an [alphabet](alphabet.md), which gives every consonant and vowel its own separate letter,<sup>3</sup> and an [abjad](abjad.md), which usually leaves short vowels unwritten.<sup>4</sup>

The abugidas the glossary has an entry for are listed below; the list grows as new scripts are added. Select a linked term to navigate to its glossary page.

| Script                                  | Languages                | Example                                                              |
| --------------------------------------- | ------------------------ | -------------------------------------------------------------------- |
| [Bengali-Assamese](bengali-assamese.md) | Bengali, Assamese        | নমস্কার (nômôskar): "hello" (Bengali)                                |
| [Devanagari](devanagari.md)             | Hindi, Marathi, Sanskrit | नमस्ते (namaste): "hello"                                            |
| [Ethiopic (Geʽez)](ethiopic-script.md)  | Amharic, Tigrinya        | ሰላም (selam): "hello" (Amharic; literally "peace")                    |
| [Syloti Nagri](syloti-nagri.md)         | Sylheti                  | ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ (Siloti Nagri): the script's own name                    |
| [Tamil](tamil-script.md)                | Tamil                    | வணக்கம் (vaṇakkam): "hello"                                          |
| [Thai](thai-script.md)                  | Thai                     | สวัสดี (sawatdee): "hello"                                           |
| [Tibetan](tibetan-script.md)            | Tibetan, Dzongkha        | བཀྲ་ཤིས་བདེ་ལེགས (tashi delek): a greeting, literally "good fortune" |

### Why it matters in design systems

The built-in vowel is the reason most abugidas cannot be treated as a row of letters placed left to right. Their vowel [matra](matra.md)s can sit to the left, right, above, or below the consonant they belong to, and one typed after its consonant may need to display before it. That is [reordering](../../programming-terms/text-shaping-and-layout/reordering.md), and it is a hallmark of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): the order text is stored in is not always the order it is drawn in.

So most abugidas need real [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) support, not simple glyph-after-glyph placement, and a [font](../../programming-terms/fonts/font.md) passing a character-grid check can still lay these scripts out wrongly if its shaping rules are missing. When you scope support for a Brahmic [language](../linguistics/language.md), treat the [mark](mark.md) placement and reordering as the work, not an afterthought to picking a [typeface](../../programming-terms/fonts/typeface.md) with the right [glyphs](../../programming-terms/fonts/glyph.md).

***

### Related terms and mentions

[Abjad](abjad.md) · [Alphabet](alphabet.md) · [Alphasyllabary](alphasyllabary.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Featural script](featural-alphabet.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Language](../linguistics/language.md) · [Mark](mark.md) · [Matra](matra.md) · [Nukta](nukta.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Script](script.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Virama](virama.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Unicode Glossary: Abugida](https://www.unicode.org/glossary/#abugida)

### Sources

1. "A writing system in which consonants are indicated by letters that have an inherent vowel, and in which vowels other than the inherent one are indicated by vowel marks or additional distinguishing marks." - Unicode Glossary: Abugida [https://www.unicode.org/glossary/#abugida](https://www.unicode.org/glossary/#abugida)
2. "a CV syllable with a dependent vowel is always encoded as a consonant letter C followed by a vowel sign V in the memory representation" ... "When the dependent vowel Ivs is used to override the inherent vowel of a syllable, it is always written to the extreme left of the orthographic syllable." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. "A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
4. "An abjad is a writing system in which consonant sounds are written but short vowel sounds are typically omitted. The main letters are all consonants (or long vowels)" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
