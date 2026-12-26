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
    type: authority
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

The English words `pat` and `bat` differ only in their first sound.<sup>2</sup> Change that one sound and you have a different word, so the two sounds are two phonemes of English. Some linguists also use the idea for [sign languages](sign-language.md), where the units are not sounds but parts of a sign, such as the handshape, the movement and the location, though linguists differ on which parts count as phonemes.<sup>3</sup>

In writing, the matching idea is the [grapheme](../../programming-terms/text-in-software/grapheme.md), the smallest unit of a [writing system](../writing-systems-and-scripts/writing-system.md). The two do not always line up. English `read` sounds like "reed" in "I will read the book" and like "red" in "I have read the book".<sup>4</sup>

### Why it matters in design systems

When we zoom in and look at how a phoneme is connected to other parts of a [design system](../../design-terms/design-system.md), the relationships are strongest when a product, website or tool supports text that is read out loud, or speech-to-text features, which need to consider how words are pronounced. For example:

* **Text that is read out loud.** A screen reader, software that reads a page aloud, works out the sounds of each word and can get a word or a name wrong. When people need the pronunciation, show it on the page. In East Asian writing, this is often small text above or beside a word, called `ruby` in HTML.<sup>5</sup> It takes up space between the lines, so set a larger [line height](../../design-terms/typography/line-height.md) for text that uses it. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 asks for a way to find the pronunciation when the meaning depends on it. That is a requirement at Level AAA, the strictest of its three levels.<sup>6</sup>
* **Labels for screen readers.** A hidden label is text in the code that a screen reader reads and the page does not show. Keep the normal spelling in it. The same label goes to a braille display, a device that shows text as raised dots, where people read the spelling itself.<sup>7</sup>
* **Speech-to-text.** Software that turns speech into text matches sounds to words it knows. Surnames and business names may need their pronunciation added.<sup>8</sup> Keep a list of the names your product uses and how they are said, for developers to add where the speech software allows it, and let people correct the text.
* **Forms that ask for a name.** If your product supports Japanese, plan a second field in the name [component](../../design-terms/component.md) where people type how their name is said. Japanese names are often written in [Han characters](../writing-systems-and-scripts/han-characters.md), called kanji in Japanese, which can usually be said in more than one way.<sup>9</sup>

### Example

The Japanese family name 東海林 can be said Tōkairin or Shōji.<sup>10</sup> The characters are the same, and the sounds are not.

A sign-up form with one name field saves only 東海林. Lists of Japanese names are usually sorted by how the names are said,<sup>11</sup> so the contact list has to guess where this person belongs, and the support team has to guess what to call them. With a second field for the pronunciation, the person answers both questions once, and the team can sort the list by that field. The rules a [language](language.md) uses for sorting are called its [collation](../../programming-terms/internationalization-and-localization/collation.md).

***

### Related terms and mentions

[Accessibility](../../design-terms/design-systems/accessibility.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Language](language.md) · [Line height](../../design-terms/typography/line-height.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Script](../writing-systems-and-scripts/script.md) · [Sign language](sign-language.md) · [Symbol](../writing-systems-and-scripts/symbol.md) · [Writing system](../writing-systems-and-scripts/writing-system.md) · [Language & linguistics](./)

### Further reading

* Foundations: [Personal names around the world (W3C)](https://www.w3.org/International/questions/qa-personal-names)
* Foundations: [International Phonetic Association](https://www.internationalphoneticassociation.org/)

### Sources

1. "A phoneme is the smallest contrastive unit in the sound system of a language" - Phoneme, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/phoneme](https://glossary.sil.org/term/phoneme)
2. "A minimal pair is two words that differ in only one sound" - Minimal Pair, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/minimal-pair](https://glossary.sil.org/term/minimal-pair)
3. "Stokoe’s suggestion was that the major units of signs are comparable to phonemes" and "the handshape, the movement of the hand, and the location in front of or on the body" - Sign language phonology: theoretical perspectives, Harry van der Hulst and Els van der Kooij [https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf](https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf)
4. "in English, "read" may be spoken as "reed" (I will read the book) or "red" (I have read the book)" - Speech Synthesis Markup Language (SSML) Version 1.1, W3C Recommendation [https://www.w3.org/TR/speech-synthesis11/](https://www.w3.org/TR/speech-synthesis11/)
5. "small annotations that are rendered above, below, or next to base text, usually used for showing the pronunciation of East Asian characters" - ruby element, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)
6. "A mechanism is available for identifying specific pronunciation of words where meaning of the words, in context, is ambiguous without knowing the pronunciation" - Success Criterion 3.1.6 Pronunciation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#pronunciation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#pronunciation)
7. "a hinted pronunciation intended only for a text to speech synthesizer to also appears on the braille display" - Pronunciation Gap Analysis and Use Cases, W3C [https://www.w3.org/TR/pronunciation-gap-analysis-and-use-cases/](https://www.w3.org/TR/pronunciation-gap-analysis-and-use-cases/)
8. "application-specific pronunciations may be required. For example, these may be needed for proper nouns such as surnames or business names" - Pronunciation Lexicon Specification (PLS) Version 1.0, W3C Recommendation [https://www.w3.org/TR/pronunciation-lexicon/](https://www.w3.org/TR/pronunciation-lexicon/)
9. "Ideographic characters in Japanese names can typically be pronounced in more than one way" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
10. "the family name of 東海林賢蔵 (ie. the first three ideographic characters on the left) may be transcribed or pronounced as either Tōkairin or Shōji" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
11. "automatic sorting and retrieval of names, which is typically done on the basis of how the name is pronounced" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
