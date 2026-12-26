---
term: Phoneme
slug: phoneme
aliases: []
level: intermediate
depth: core
summary: A phoneme is the smallest unit of sound in a language that can distinguish one word from another.
related:
  - grapheme
  - language
  - script
  - orthography
  - collation
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: International Phonetic Association
    url: https://www.internationalphoneticassociation.org/
    type: authority
  - title: Personal names around the world (W3C)
    url: https://www.w3.org/International/questions/qa-personal-names
    type: code
child_of: language
contrasts_with:
  - grapheme
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Phoneme

## Definition

A phoneme is the smallest unit of sound in a language that can distinguish one word from another.<sup>1</sup>

The English words `pat` and `bat` differ only in their first sound.<sup>2</sup> Change that one sound and you have a different word, so the two sounds are two phonemes of English.

The partner of a phoneme in writing is the [grapheme](../../programming-terms/text-in-software/grapheme.md), the smallest unit of a [writing system](../writing-systems-and-scripts/writing-system.md). The two do not always match. One written word can be said in more than one way. English `read` sounds like "reed" in "I will read the book" and like "red" in "I have read the book".<sup>3</sup>

### Why it matters in design systems

Most [design system](../../design-terms/design-system.md) work never needs this word. Typography, colour and spacing are about text people see. Phonemes matter when a product has to know how a word **sounds**, because the spelling does not always say.

Look for these three places:

* **A form that asks for a name.** The [Han characters](../writing-systems-and-scripts/han-characters.md) in a Japanese name can usually be said in more than one way.<sup>4</sup> Plan a name [component](../../design-terms/component.md) with an extra field where people can type how their name is said.
* **A list of names.** Japanese names are sorted by how they are said, which the written characters do not always show.<sup>5</sup> Sort the list by the extra field, not by the written name. The rules a [language](language.md) uses for sorting are called [collation](../../programming-terms/internationalization-and-localization/collation.md).
* **Text that is read aloud.** A screen reader, software that reads a page aloud, can say a word the wrong way. Do not fix that by respelling the word in its hidden label (`aria-label` in code). The respelling also appears on a braille display, where people read it with their fingers.<sup>6</sup> If a sentence cannot be understood without knowing how a word is said, show the pronunciation on the page. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 asks for a way to find it, at its strictest level, AAA.<sup>7</sup>

### Example

The Japanese family name 東海林 can be said Tōkairin or Shōji.<sup>8</sup> The characters are the same, and the sounds are not.

A sign-up form with one name field saves only 東海林. The contact list then has to guess where this person belongs, and the support team has to guess what to call them. With a second field for the pronunciation, the person answers both questions once.

***

### Related terms and mentions

[Accessibility](../../design-terms/design-systems/accessibility.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Language](language.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Script](../writing-systems-and-scripts/script.md) · [Symbol](../writing-systems-and-scripts/symbol.md) · [Writing system](../writing-systems-and-scripts/writing-system.md) · [Language & linguistics](./)

### Further reading

* Code & specs: [Personal names around the world (W3C)](https://www.w3.org/International/questions/qa-personal-names)
* Foundations: [International Phonetic Association](https://www.internationalphoneticassociation.org/)

### Sources

1. "A phoneme is the smallest contrastive unit in the sound system of a language" - Phoneme, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/phoneme](https://glossary.sil.org/term/phoneme)
2. "A minimal pair is two words that differ in only one sound" - Minimal Pair, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/minimal-pair](https://glossary.sil.org/term/minimal-pair)
3. "in English, "read" may be spoken as "reed" (I will read the book) or "red" (I have read the book)" - Speech Synthesis Markup Language (SSML) Version 1.1, W3C Recommendation [https://www.w3.org/TR/speech-synthesis11/](https://www.w3.org/TR/speech-synthesis11/)
4. "Ideographic characters in Japanese names can typically be pronounced in more than one way" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
5. "for sorting Japanese names you will need an additional field for them to type how their name is pronounced, since you can't always tell how to pronounce it from the ideographic characters" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
6. "a hinted pronunciation intended only for a text to speech synthesizer to also appears on the braille display" - Pronunciation Gap Analysis and Use Cases, W3C [https://www.w3.org/TR/pronunciation-gap-analysis-and-use-cases/](https://www.w3.org/TR/pronunciation-gap-analysis-and-use-cases/)
7. "A mechanism is available for identifying specific pronunciation of words where meaning of the words, in context, is ambiguous without knowing the pronunciation" - Success Criterion 3.1.6 Pronunciation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#pronunciation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#pronunciation)
8. "the family name of 東海林賢蔵 (ie. the first three ideographic characters on the left) may be transcribed or pronounced as either Tōkairin or Shōji" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
