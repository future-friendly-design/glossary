---
term: Brahmic scripts
slug: brahmic-scripts
aliases:
  - Indic scripts
  - Brahmic family
keywords:
  - Indic scripts
  - Brahmic family
level: intermediate
depth: core
summary: >-
  Brahmic scripts are a family of related scripts used across South and
  Southeast Asia, all descended from the ancient Brahmi script.
related:
  - abugida
  - conjunct
  - matra
  - virama
  - complex-text-layout
status: voice-passed
version_added: 0.1
updated: 2026-07-07T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'The Unicode Standard, Chapter 12: South and Central Asia-I'
    url: https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/
    type: authority
  - title: Noto (Google Fonts)
    url: https://fonts.google.com/noto
    type: design-tool
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Brahmic scripts

## Definition

Brahmic scripts are a family of related scripts used across South and Southeast Asia, all descended from the ancient Brahmi script.<sup>1</sup> They are almost all [abugidas](abugida.md): most [symbols](symbol.md) stand for a consonant plus an inherent vowel, generally the short /a/, which dependent vowels ([matras](matra.md)) can change.<sup>2</sup>

Brahmic is a family, not a single [script](script.md): the members share a structure but differ enough that you design for each one, not for "Brahmic" as a whole. [Unicode](../../programming-terms/text-in-software/unicode.md) itself warns that implementations should not assume the South Indian scripts work just as Devanagari does.<sup>3</sup>

{% hint style="info" %}
This glossary doesn't cover every Brahmic script or every shared feature; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### What unites the members

These are the traits the family holds in common. Individual members vary, so treat this as the shared starting point, not a specification for any one script.

| Shared feature                      | Across the Brahmic family                                                                                                                                                           | Design systems                                                                                                                                                                                                                   |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Origin                              | All descend from the ancient Brahmi script                                                                                                                                          | Because the members share one ancestor and structure, supporting one Brahmic script builds much of the infrastructure the others need                                                                                            |
| Script type                         | Almost all are [abugidas](abugida.md): each consonant carries an inherent vowel, generally /a/                                                                                      | Plan for consonant-plus-vowel units, not one [glyph](../../programming-terms/fonts/glyph.md) per sound                                                                                                                                                                     |
| Vowel [marks](mark.md)                         | Dependent vowels ([matras](matra.md)) attach to a consonant to change its inherent vowel                                                                                            | Matras can attach above, below, or to either side, and some reorder ahead of their consonant, so the font's mark positioning and [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) have to be in place |
| [Virama](virama.md)                 | A virama (halant) suppresses the inherent vowel<sup>4</sup>                                                                                                                         | The [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) has to act on the virama to form the right cluster, so test it rather than assuming a bare glyph                                                                                                              |
| [Conjuncts](conjunct.md)            | Consonant clusters can combine into conjunct forms<sup>5</sup>                                                                                                                      | The font must ship the conjunct glyphs; confirm real clusters render, not just isolated consonants                                                                                                                               |
| [Text direction](text-direction.md) | With minor historical exceptions, left to right<sup>6</sup>                                                                                                                         | Left-aligned text as the default                                                                                                                                                                                                 |
| Rendering                           | [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): real shaping, mark positioning, and sometimes reordering, not simple glyph placement | You need real [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) and [OpenType](../../programming-terms/fonts/opentype.md) rules; simple glyph placement renders the text wrong, not just unstyled  |

### Members

The Brahmic family is large and this glossary doesn't cover every member; here are some to be aware of, spanning the South Asian and Southeast Asian branches, with a page linked where one exists. The Example column shows each linked script's own name, and the last column notes how each member departs from the shared pattern (verified per script, not assumed from the family). Select a linked term to navigate to its glossary page.

| Script                                  | Languages                        | Example          | Distinctive in the family                                                                                                                        |
| --------------------------------------- | -------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Devanagari](devanagari.md)             | Hindi, Marathi, Sanskrit, Nepali | देवनागरी         | Hangs its symbols from a continuous headline stroke ([shirorekha](shirorekha.md))                                                                |
| [Bengali-Assamese](bengali-assamese.md) | Bengali, Assamese                | বাংলা লিপি       | Also written along a headline ([hanging baseline](hanging-baseline.md)); its own [conjunct](conjunct.md) forms                                   |
| [Tamil](tamil-script.md)                | Tamil, Badaga                    | தமிழ் அரிச்சுவடி | Sits on a [baseline](../../design-terms/typography/baseline.md); very few [conjuncts](conjunct.md)                                               |
| Telugu                                  | Telugu                           |                  | Rounded southern forms; vowel marks mostly above the consonant                                                                                   |
| Kannada                                 | Kannada                          |                  | Rounded southern forms, closely related to Telugu                                                                                                |
| Malayalam                               | Malayalam                        |                  | Rounded southern forms; historically rich in conjuncts                                                                                           |
| Gujarati                                | Gujarati                         |                  | Like Devanagari, but without the headline stroke                                                                                                 |
| Gurmukhi                                | Punjabi                          |                  | Written along a headline                                                                                                                         |
| Odia                                    | Odia                             |                  | Rounded, curved tops                                                                                                                             |
| Sinhala                                 | Sinhala                          |                  | Rounded forms                                                                                                                                    |
| [Syloti Nagri](syloti-nagri.md)         | Sylheti                          | ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ      | Small consonant set; a hasanta (like a [virama](virama.md)) forms [conjuncts](conjunct.md)                                                       |
| [Thai](thai-script.md)                  | Thai                             | อักษรไทย         | No spaces between words, needing [word segmentation](../../programming-terms/text-in-software/segmentation.md); some vowel marks sit to the left |
| Lao, Khmer, Myanmar                     | Lao, Khmer, Burmese              |                  | Southeast Asian branch; Khmer [stacks](stacking-script.md) subscript consonants                                                                  |
| [Tibetan](tibetan-script.md)            | Tibetan, Dzongkha                | བོད་ཡིག          | [Stacks](stacking-script.md) consonants vertically; a [tsheg](tsheg.md) marks syllables                                                          |

### In practice

* **Cover the specific member, not "Brahmic" in general:** confirm the [font](../../programming-terms/fonts/font.md) ships the glyphs AND the shaping rules for the exact script you need, not just a related one. The [Noto](../../programming-terms/fonts/noto-fonts.md) project covers the family with free, open-licensed families per script, and reaches scripts where commercial fonts are scarce. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Reuse the infrastructure, but re-test each member:** if you already support one Brahmic script, you likely have the [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) pieces in place, but test the new member with a real word, because conjuncts, reordering, and mark placement differ from script to script.
* **Verify per script, not by family:** the shared structure is a starting point, not a guarantee; confirm each member's rules against its own page and a fluent reader rather than generalizing from Devanagari.
* **If a rule is not documented, you may be the source:** for an under-resourced member the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new [locales](../../programming-terms/internationalization-and-localization/locale.md).

***

## References

**Also called:**

* Indic scripts: a name in the [Unicode Standard](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/). It can mean a smaller group, because the same page names the Tibetan and Southeast Asian scripts separately

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (8)</summary>

* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel. Almost all Brahmic scripts are abugidas
* [Bengali-Assamese script](bengali-assamese.md): a Brahmic script used for Bengali and Assamese. Its symbols hang from a top line, and it has conjunct forms of its own
* [Devanagari script](devanagari.md): a Brahmic script used for Hindi, Marathi, Sanskrit and Nepali. Its symbols hang from a line along the top
* [Script](script.md): a set of symbols, marks and rules for writing. Brahmic is a family of scripts, not a single script
* [Syloti Nagri script](syloti-nagri.md): a Brahmic script used for Sylheti. It has a small set of consonants, and a mark called the hasanta can form conjuncts
* [Tamil script](tamil-script.md): a Brahmic script used for Tamil and Badaga. It sits on a bottom baseline and has very few conjuncts
* [Thai script](thai-script.md): a Brahmic script used for Thai and other languages. It has no spaces between words, and some vowels are written on the left
* [Tibetan script](tibetan-script.md): a Brahmic script used for Tibetan and Dzongkha. It stacks consonants from top to bottom, and separates syllables with a dot

</details>

<details>

<summary>To understand the script: what kind is it, and what is it made of? (8)</summary>

* [Conjunct](conjunct.md): two or more consonants combined into one shape. Tamil has very few, so do not expect the same amount in every Brahmic script
* [Mark](mark.md): a symbol that is added to another symbol. Brahmic scripts use marks to change or remove the built-in vowel of a consonant
* [Matra](matra.md): a mark that changes the vowel of a consonant. In Brahmic scripts, it can go above, below or on either side
* [Shirorekha](shirorekha.md): a line along the top that joins the symbols of a word. Devanagari has it and Tamil does not, so check each Brahmic script
* [Stacking script](stacking-script.md): a script that arranges a group of consonants from top to bottom. Tibetan does this, and Khmer puts a second consonant below
* [Symbol](symbol.md): one visual element of a script. In Brahmic scripts, most symbols stand for a consonant with a built-in vowel
* [Text direction](text-direction.md): the script rule that says which way text runs. Brahmic scripts run left to right, with minor exceptions in the past
* [Virama](virama.md): a mark that removes the built-in vowel of a consonant. In some Brahmic scripts, it asks software to join two consonants into a conjunct

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (6)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one for each Brahmic script you support, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Choose one for the exact Brahmic script you need, not for a related script
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check each language too, because languages that share a Brahmic script can use different symbols
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. For a Brahmic script with conjuncts, the font needs glyphs for them too
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. It has separate fonts for different Brahmic scripts, even some where paid fonts are hard to find
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The format does not tell you which Brahmic scripts a font has shapes and instructions for

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (5)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Once it works for one Brahmic script, test the next separately
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Devanagari and Tamil need it for some vowel marks, and Thai does not
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. In Brahmic scripts that use a virama to join consonants, it has to read that mark to form the right group
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Brahmic scripts look wrong even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It warns software makers not to assume that South Indian scripts work just as Devanagari does

</details>

<details>

<summary>To space the text well: will one value work for every language? (2)</summary>

* [Baseline](../../design-terms/typography/baseline.md): the invisible line that symbols are lined up on. Brahmic scripts do not all use the same one, so check the alignment for each script
* [Hanging baseline](hanging-baseline.md): an invisible line at the top that symbols hang from. Devanagari, Bengali-Assamese and Tibetan use it, and Tamil does not

</details>

<details>

<summary>To wrap, search and shorten text: where can it be split? (2)</summary>

* [Segmentation](../../programming-terms/text-in-software/segmentation.md): dividing text into units such as words. Thai has no spaces between words, so finding them takes more than looking for spaces
* [Tsheg](tsheg.md): a dot that separates syllables in Tibetan. Software uses it to decide where a line can break, but it does not show where words end

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (3)</summary>

* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. When you add a Brahmic script, save the values you choose in tokens, and write down the reasons beside them
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. If a language has no data yet, its community can offer some through the CLDR Survey Tool
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for each language can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 42 pages that link to Brahmic scripts</summary>

**Writing systems & script terms (23):** [Abugida](abugida.md) · [Bengali-Assamese script](bengali-assamese.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [Hanging baseline](hanging-baseline.md) · [Mark](mark.md) · [Matra](matra.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Reph](reph.md) · [Script](script.md) · [Shirorekha](shirorekha.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Tsheg](tsheg.md) · [Virama](virama.md) · [Writing system](writing-system.md)

**Typography (2):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (5):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md)

**Internationalization & localization terms (2):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (4):** [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Design tools: [Noto (Google Fonts)](https://fonts.google.com/noto)
* Foundations: [The Unicode Standard, Chapter 12: South and Central Asia-I](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)

## Cited sources

1. Most of the scripts of South Asia, from north of the Himalayas to Sri Lanka in the south, from Pakistan in the west to the easternmost islands of Indonesia, are derived from the ancient Brahmi script - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
2. They are all abugidas in which most symbols stand for a consonant plus an inherent vowel (usually the sound /a/). Word-initial vowels in many of these scripts have distinct symbols, and word-internal vowels are usually written by juxtaposing a vowel sign in the vicinity of the affected consonant - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. this does not imply that the rendering behavior of South Indian scripts in particular is the same as that of Devanagari or other North Indian scripts. Implementations should ensure that adequate attention is given to the actual behavior of those scripts; they should not assume that they work just as Devanagari does - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
4. An abugida treats the basic consonants as containing an inherent vowel, which can be canceled by the use of a visible mark, called a virama in Sanskrit - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
5. A consonant cluster is depicted with a conjunct glyph if such a glyph is available in the current font - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
6. The scripts of South Asia share so many common features that a side-by-side comparison of a few will often reveal structural similarities even in the modern letterforms. With minor historical exceptions, they are written from left to right - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
