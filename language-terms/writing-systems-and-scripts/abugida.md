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
  - script
child_of: script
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

## References

**Parent:** [Script](script.md)

**Also called:**

* Alphasyllabary: a name with almost the same meaning, listed by [Omniglot](https://www.omniglot.com/writing/syllabic.htm). Its definition is a little different, so it has [its own page](alphasyllabary.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (12)</summary>

* [Abjad](abjad.md): a type of script that usually leaves short vowels out. In an abugida, each consonant comes with a built-in vowel instead
* [Alphabet](alphabet.md): a type of script with separate letters for consonants and vowels. In an abugida, the vowel is built into the consonant, and marks can change it
* [Bengali-Assamese script](bengali-assamese.md): an abugida used to write Bengali and Assamese. Some of its vowel marks are written to the left of the consonant, so test words that use them
* [Brahmic scripts](brahmic-scripts.md): a family of related scripts, and almost all are abugidas. Test each one, because a rule you learn for one may not be true for its relatives
* [Devanagari script](devanagari.md): an abugida used to write Hindi and Marathi. Consonants can merge into one shape, so a font needs those shapes and not only the single letters
* [Ethiopic script](ethiopic-script.md): an abugida with no separate vowel marks. Each consonant and vowel together is one character, so a font needs hundreds of them
* [Script](script.md): a set of symbols, marks and rules for writing. An abugida is one type, but two abugidas can place their vowels in very different ways
* [Syllabary](syllabary.md): a type of script with one symbol for each syllable, and most of those symbols do not share parts. In an abugida, syllables with the same consonant look alike
* [Syloti Nagri script](syloti-nagri.md): an abugida used to write Sylheti, with a built-in "o". A font for Bengali or Latin does not show it at all
* [Tamil script](tamil-script.md): an abugida where a dot, the pulli, shows that a consonant has no vowel. Do not expect many merged consonants: Tamil forms only a few
* [Thai script](thai-script.md): an abugida where a tone mark can sit above a vowel mark. Thai needs more line height than Latin, or its marks can be cut off
* [Tibetan script](tibetan-script.md): an abugida that builds consonants into tall stacks, with vowel marks above and below. A row with a fixed height can cut them off

</details>

<details>

<summary>To show it on screen: what does it need to look right? (8)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Most abugidas are among them, but Ethiopic is not, so check each script
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For most abugidas it also needs instructions for merging and placing them, and a font can leave those out
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Seeing every glyph in a grid proves little for an abugida, so test real words
* [Mark](mark.md): a symbol that is added to another symbol. In most abugidas, marks show the vowel, and they can sit to the left, right, above or below the consonant
* [Matra](matra.md): the vowel mark in Brahmic scripts. It replaces the built-in vowel: in Devanagari, `क` is "ka" and `कि` is "ki"
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. The vowel mark in `कि` is typed second but appears first, so this is correct and not a bug
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. A tool that skips this step shows most abugidas wrongly, even with a good font, so test in the tools you use
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. For an abugida, choosing one is the small part of the job, so plan time to test the marks

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (1)</summary>

* [Language](../linguistics/language.md): Hindi and Marathi share one abugida, Devanagari. Check the font and the line height for each language, not once for the script

</details>

<details>

<summary>Backlinks: 25 pages that link to Abugida</summary>

**Writing systems & script terms (18):** [Abjad](abjad.md) · [Alphabet](alphabet.md) · [Alphasyllabary](alphasyllabary.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Featural script](featural-alphabet.md) · [Matra](matra.md) · [Nukta](nukta.md) · [Script](script.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Virama](virama.md)

**Typography (1):** [Baseline](../../design-terms/typography/baseline.md)

**Font terms (3):** [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Foundations: [Unicode Glossary: Abugida](https://www.unicode.org/glossary/#abugida)

## Cited sources

1. "A writing system in which consonants are indicated by letters that have an inherent vowel, and in which vowels other than the inherent one are indicated by vowel marks or additional distinguishing marks." - Unicode Glossary: Abugida [https://www.unicode.org/glossary/#abugida](https://www.unicode.org/glossary/#abugida)
2. "a CV syllable with a dependent vowel is always encoded as a consonant letter C followed by a vowel sign V in the memory representation" ... "When the dependent vowel Ivs is used to override the inherent vowel of a syllable, it is always written to the extreme left of the orthographic syllable." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. "A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
4. "An abjad is a writing system in which consonant sounds are written but short vowel sounds are typically omitted. The main letters are all consonants (or long vowels)" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
