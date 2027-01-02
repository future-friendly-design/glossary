---
term: Phoneme
slug: phoneme
aliases: []
level: intermediate
depth: deep
summary: A phoneme is the smallest unit of sound in a language that can distinguish one word from another.
related:
  - grapheme
  - language
  - script
  - orthography
  - collation
status: voice-passed
updated: 2026-12-30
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

For example, the English words "pat" and "bat" differ only in their first sound.<sup>2</sup> Change that one sound and you have a different word, so the two sounds are two phonemes of English. Some linguists also use the idea for [sign languages](sign-language.md), where the units are not sounds but parts of a sign, such as the handshape, the movement and the location, though linguists differ on which parts count as phonemes.<sup>3</sup>

In writing, the matching idea is the [grapheme](../../programming-terms/text-in-software/grapheme.md), the smallest unit of a [writing system](../writing-systems-and-scripts/writing-system.md). The two do not always line up. English "read" sounds like "reed" in "I will read the book" and like "red" in "I have read the book".<sup>4</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a phoneme is part of spoken language, the words that people hear from your product or say to it, and is related, when that language is written, to its writing system and to search. When we zoom in and look at how a phoneme is connected to other parts of a design system, the relationships are strongest when a product, website or tool supports text that is read out loud, or speech-to-text features, which need to consider how words are pronounced.

Phonemes are the sounds that tell words apart, and writing does not always show them. So a screen reader, software that reads a page aloud, has to work out the sounds, and it can get a word or a name wrong. A voice assistant, or any app people talk to, goes the other way: it matches the sounds it hears to words it knows. Developers may need to add the pronunciation of surnames and business names,<sup>5</sup> so the names in your product are part of the design work.

People's names can also change which fields a form needs. Japanese names are often written in [Han characters](../writing-systems-and-scripts/han-characters.md), called kanji in Japanese, which can usually be said in more than one way.<sup>6</sup> The family name 東海林, for example, can be said Tōkairin or Shōji.<sup>7</sup> The characters do not show which one is right, so a name [component](../../design-terms/component.md) for Japanese names should have a second field, where people type how their name is said. That field can then decide the order of a list, because Japanese names are usually sorted by how they are said.<sup>8</sup> The rules a [language](language.md) uses for sorting are called its [collation](../../programming-terms/internationalization-and-localization/collation.md).

Showing the sounds can change the layout. Where a page shows how a word is said, East Asian writing often uses small text above or beside the word, called `ruby` in HTML,<sup>9</sup> which usually needs a larger [line height](../../design-terms/typography/line-height.md).<sup>10</sup>

Search has the same gap between sound and writing. One phoneme can be spelled in more than one way, as at the start of "fan" and "phone", so people may type a word the way it sounds, such as "fone". Search can also match words that sound alike,<sup>11</sup> but a method may not work for every language. One common method, Soundex, is not very useful for names that are not English.<sup>12</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| List the names your product uses, with the sounds (phonemes) of each one. Give the list to the developers. | Expect speech software to know every surname and business name. |
| Let people correct the text when the app hears a word wrong. | Make people say the same word again as their only way to fix it. |
| Show the pronunciation on the page when the meaning depends on it. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires a way to find it at Level AAA, the strictest of its three levels.<sup>13</sup> | Leave readers to guess between two words that are written the same way. |
| Add a second field where people type how their name is said, if your product supports Japanese. Sort Japanese names by that field. | Guess how a name is said from its characters. |
| Ask the developers which languages their method for sound-alike search works for. | Use a method made for English names with every language. |

### Common mistake

Respelling a word in a hidden label so that a screen reader says it correctly. A hidden label is text in the code that the page does not show. The same label also goes to a braille display, a device that shows text as raised dots, so people read the wrong spelling.<sup>14</sup> On a button or a field, the label also has to contain the words people see, which is a requirement at Level A in WCAG 2.2.<sup>15</sup> Keep the normal spelling, even when a screen reader says it wrong.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To connect speech with writing and signing: do their parts line up? (4)</summary>

* [Grapheme](../../programming-terms/text-in-software/grapheme.md): the smallest unit of writing that a writing system treats as different. It is the written match for a phoneme, but the two do not always line up: English "read" can be said in two ways
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. "fan" and "phone" start with the same sound, so let search find a word when somebody types it the way it sounds, such as "fone" for "phone"
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. Some linguists use the idea of a phoneme for the parts of a sign, such as the shape of the hand
* [Writing system](../writing-systems-and-scripts/writing-system.md): a script together with the orthography of one language. Spelling and sound do not always line up, so do not guess how a name is said from the way it is written

</details>

<details>

<summary>To build features that speak or listen: will the words be said and heard correctly? (2)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. Do not respell a hidden label to fix how a screen reader says it, because people who read braille get the wrong spelling
* [Dialect](dialect.md): a form of a language that one group of people uses. The sounds can differ between dialects, so test voice features with people who speak different ones

</details>

<details>

<summary>To collect and show names: how is each one said, and how is the list sorted? (5)</summary>

* [Collation](../../programming-terms/internationalization-and-localization/collation.md): the rules for putting text in order. Japanese names are usually sorted by how they are said, so store how each name is said as well as how it is written
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a name field. For Japanese names, add a second field where people type how their name is said
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Keep a list there of the names your products use and how each one is said, and give it to the developers who build speech features
* [Han characters script](../writing-systems-and-scripts/han-characters.md): used to write Japanese names, which can often be said in more than one way. Ask the person, because the characters do not tell you
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. Small text above a word, which shows how it is said, usually needs a larger value

</details>

<details>

<summary>Backlinks: 6 pages that link to Phoneme</summary>

**Language & linguistic terms (2):** [Dialect](dialect.md) · [Sign language](sign-language.md)

**Writing systems & script terms (1):** [Orthography](../writing-systems-and-scripts/orthography.md)

**Typography (1):** [Line height](../../design-terms/typography/line-height.md)

**Internationalization & localization terms (1):** [Collation](../../programming-terms/internationalization-and-localization/collation.md)

**Text encoding & character terms (1):** [Grapheme](../../programming-terms/text-in-software/grapheme.md)

</details>

### Further learning

* Foundations: [Personal names around the world (W3C)](https://www.w3.org/International/questions/qa-personal-names)
* Foundations: [International Phonetic Association](https://www.internationalphoneticassociation.org/)

## Cited sources

1. "A phoneme is the smallest contrastive unit in the sound system of a language" - Phoneme, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/phoneme](https://glossary.sil.org/term/phoneme)
2. "A minimal pair is two words that differ in only one sound" - Minimal Pair, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/minimal-pair](https://glossary.sil.org/term/minimal-pair)
3. "Stokoe’s suggestion was that the major units of signs are comparable to phonemes" and "the handshape, the movement of the hand, and the location in front of or on the body" and "van der Hulst (1993) points out that the major units compare more closely to what in spoken phonology are called class nodes" - Sign language phonology: theoretical perspectives, Harry van der Hulst and Els van der Kooij [https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf](https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf)
4. "in English, "read" may be spoken as "reed" (I will read the book) or "red" (I have read the book)" - Speech Synthesis Markup Language (SSML) Version 1.1, W3C Recommendation [https://www.w3.org/TR/speech-synthesis11/](https://www.w3.org/TR/speech-synthesis11/)
5. "application-specific pronunciations may be required. For example, these may be needed for proper nouns such as surnames or business names" - Pronunciation Lexicon Specification (PLS) Version 1.0, W3C Recommendation [https://www.w3.org/TR/pronunciation-lexicon/](https://www.w3.org/TR/pronunciation-lexicon/)
6. "Ideographic characters in Japanese names can typically be pronounced in more than one way" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
7. "the family name of 東海林賢蔵 (ie. the first three ideographic characters on the left) may be transcribed or pronounced as either Tōkairin or Shōji" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
8. "automatic sorting and retrieval of names, which is typically done on the basis of how the name is pronounced" - Personal names around the world, W3C [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
9. "small annotations that are rendered above, below, or next to base text, usually used for showing the pronunciation of East Asian characters" - ruby element, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)
10. "documents with ruby typically ensure that the line-height is large enough to accommodate ruby between lines of text" - CSS Ruby Annotation Layout Module Level 1, W3C [https://www.w3.org/TR/css-ruby-1/](https://www.w3.org/TR/css-ruby-1/)
11. "The Soundex system is a method of matching similar-sounding names by converting them to the same code" - fuzzystrmatch, PostgreSQL Documentation [https://www.postgresql.org/docs/current/fuzzystrmatch.html](https://www.postgresql.org/docs/current/fuzzystrmatch.html)
12. "Note that Soundex is not very useful for non-English names" - fuzzystrmatch, PostgreSQL Documentation [https://www.postgresql.org/docs/current/fuzzystrmatch.html](https://www.postgresql.org/docs/current/fuzzystrmatch.html)
13. "A mechanism is available for identifying specific pronunciation of words where meaning of the words, in context, is ambiguous without knowing the pronunciation" - Success Criterion 3.1.6 Pronunciation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#pronunciation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#pronunciation)
14. "a hinted pronunciation intended only for a text to speech synthesizer to also appears on the braille display" - Pronunciation Gap Analysis and Use Cases, W3C [https://www.w3.org/TR/pronunciation-gap-analysis-and-use-cases/](https://www.w3.org/TR/pronunciation-gap-analysis-and-use-cases/)
15. "For user interface components with labels that include text or images of text, the name contains the text that is presented visually" - Success Criterion 2.5.3 Label in Name (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#label-in-name](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#label-in-name)
