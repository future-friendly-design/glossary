---
term: Abjad
slug: abjad
aliases:
  - consonantal alphabet
keywords:
  - consonantal alphabet
level: intermediate
depth: core
summary: >-
  An abjad is a type of script in which each letter represents a consonant and
  vowels are usually left unwritten.
related:
  - alphabet
  - abugida
  - script
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Glossary: Abjad'
    url: https://www.unicode.org/glossary/#abjad
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Abjad

## Definition

An abjad is a type of [script](script.md) in which each letter represents a consonant and vowels are usually left unwritten.<sup>1</sup> The [Arabic](arabic-script.md), [Hebrew](hebrew-script.md), and Syriac scripts are abjads.

For example, the Arabic greeting مرحبا ("hello") is written as consonant letters and one final long vowel, with the short vowels left for the reader to fill in.

The reader supplies the missing vowels from context, which is what sets an abjad apart from an [alphabet](alphabet.md), where consonants and vowels both get their own letters.<sup>2</sup>

The abjads the glossary has an entry for are listed below, alongside a few other notable abjads not yet covered. Select a linked term to navigate to its glossary page.

| Script                     | Languages                  | Example                  |
| -------------------------- | -------------------------- | ------------------------ |
| [Arabic](arabic-script.md) | Arabic, Persian, Urdu      | marhaba (مرحبا): "hello" |
| [Hebrew](hebrew-script.md) | Hebrew                     | shalom (שלום): "hello"   |
| Syriac                     | Classical Syriac (a form of Aramaic) | shlama (ܫܠܡܐ): "hello"   |

### Why it matters in design systems

If your [design system](../../design-terms/design-system.md) supports a [language](../linguistics/language.md) whose [writing system](writing-system.md) uses an abjad, that can require substantially different [typography](../../terms/typography.md), code, and design decisions than the alphabets most projects start from, such as the [Latin script](latin-script.md) used for English.

For example, [text direction](text-direction.md): Arabic and Hebrew run right to left,<sup>3</sup> so supporting them alongside English often means mirroring the entire layout of a [component](../../design-terms/component.md) or pattern and handling [complex text layouts](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) and [bidirectional text](bidirectional-text.md) in code. It's not as simple as choosing a new [typeface](../../programming-terms/fonts/typeface.md) and swapping a [font](../../programming-terms/fonts/font.md). In contrast, adding another same-direction alphabet is often much closer to that: choosing a font with the right coverage and moving on.

While it's tempting to think that all abjads share the same design system requirements, they don't; be sure to consider each script's specific [script rules](script-rules.md) and each language's [orthography](orthography.md). It's also worth noting that a script type, abjad in this case, is not a fixed property of a script: it describes how a script is used in the writing system of a given language.

For example, the Arabic script writes Arabic as an abjad, with short vowels omitted, but works as an [alphabet](alphabet.md) for languages such as Kashmiri or Uyghur, where every vowel is written.<sup>4</sup> So the abjad label for the script is a fact about a language's [writing system](writing-system.md), not a universal property of the script.

***

## References

**Parent:** [Script](script.md)

**Also called:**

* Consonant alphabet: a longer name that says what the letters stand for, sometimes written "consonantal alphabet". [Microsoft](https://learn.microsoft.com/en-us/globalization/fonts-layout/writing-systems) uses it beside "abjad"

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (6)</summary>

* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel, and marks can change it. In an abjad, short vowels are usually left out
* [Alphabet](alphabet.md): a type of script with separate letters for consonants and vowels. An abjad has letters for the consonants and usually leaves short vowels out
* [Arabic script](arabic-script.md): an abjad when it writes Arabic. In Kashmiri and Uyghur every vowel is written, so there it works as an alphabet: check the language, not only the script
* [Hebrew script](hebrew-script.md): an abjad whose letters do not join. Vowels can be shown with points added to the consonants, so check that your font can place them if your text uses them
* [Script](script.md): a set of symbols, marks and rules for writing. An abjad is one type of script, but the name does not tell you which way the text runs or if the letters join
* [Writing system](writing-system.md): how one language is written. "Abjad" describes a script inside one writing system, so the same script can be an alphabet in another

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (5)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Plan for an abjad as new work in typography, code and layout, not as one more font
* [Language](../linguistics/language.md): a font that works for one language can fail for another in the same abjad. For example, a font made for Arabic may not have every letter Urdu needs
* [Latin script](latin-script.md): an alphabet, and where most projects start. Adding another alphabet with the same direction is often close to a font change, but adding an abjad is often not
* [Orthography](orthography.md): the rules one language has for using a script. Whether the vowels are written can change with the language, so check these rules and not only the word "abjad"
* [Script rules](script-rules.md): say how the symbols of a script behave. Two abjads can differ: Arabic letters join and Hebrew letters do not

</details>

<details>

<summary>To show it on screen: what does it need to look right? (4)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Arabic needs it to join letters and Hebrew to place vowel points, so right-to-left support is not enough
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. It can have every letter of an abjad and still not have the instructions to join letters or place vowel marks
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One drawn only for Latin has nothing to offer Arabic, so choose a companion typeface with someone who reads the script
* [Typography](../../terms/typography.md): the work of deciding how written text looks. Decide again for an abjad: Arabic letters tend to reach further up and down than Latin ones, so test the line height with Arabic text

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (3)</summary>

* [Bidirectional text](bidirectional-text.md): text with both directions in one line, such as a Latin brand name inside Arabic. Isolate names that people type, so that they cannot change the order of the text around them
* [Component](../../design-terms/component.md): a reusable piece of a user interface. For Arabic and Hebrew its layout is often mirrored, so say "start" and "end" in your decisions, not "left" and "right"
* [Text direction](text-direction.md): the script rule that says which way text runs. It is right to left for Arabic and Hebrew, so their text aligns to the right by default

</details>

<details>

<summary>Backlinks: 13 pages that link to Abjad</summary>

**Writing systems & script terms (7):** [Abugida](abugida.md) · [Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Harakat](harakat.md) · [Hebrew script](hebrew-script.md) · [Script](script.md) · [Symbol](symbol.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Unicode Glossary: Abjad](https://www.unicode.org/glossary/#abjad)

## Cited sources

1. "An abjad is a writing system in which consonant sounds are written but short vowel sounds are typically omitted. The main letters are all consonants (or long vowels)" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
2. "A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
3. "However, there are several scripts (such as Arabic or Hebrew) where the natural ordering of horizontal text in display is from right to left." - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. "When this script is used to represent the Arabic language, short vowels diacritics are omitted. In that case, the Arabic script is referred to as an 'abjad'... when this script is used to write some other languages (such as Kashmiri, Uighur, and most African languages), all vowels are represented, including short vowels. The Arabic script is then an 'alphabet'." - W3C: An Introduction to Writing Systems & Unicode [https://www.w3.org/International/questions/qa-scripts](https://www.w3.org/International/questions/qa-scripts)
