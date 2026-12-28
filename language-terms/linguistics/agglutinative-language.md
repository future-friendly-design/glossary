---
term: Agglutinative language
slug: agglutinative-language
aliases: []
level: intermediate
depth: deep
summary: >-
  An agglutinative language is a language that builds words by adding small
  parts one after another, and each part usually has one meaning, such as
  "more than one" or "my".
related:
  - language
  - orthography
  - language-family
  - text-expansion
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: 'Fusion of Selected Inflectional Formatives (World Atlas of Language Structures)'
    url: https://wals.info/chapter/20
    type: authority
  - title: Text size in translation (W3C)
    url: https://www.w3.org/International/articles/article-text-size
    type: authority
child_of: language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Agglutinative language

## Definition

An agglutinative language is a language that builds words by adding small parts one after another, and each part usually has one meaning, such as "more than one" or "my".<sup>1</sup>

Turkish is a standard example.<sup>2</sup> In Turkish, `ev` means "house". Add `ler`, which means more than one, and `im`, which means "my", and the result is one word, `evlerim`, "my houses".<sup>3</sup> Linguists call these parts morphemes. Finnish is also grouped with the agglutinative [languages](language.md).<sup>4</sup>

Other languages build words in other ways. In a fusional language, one ending can hold several meanings at once. The `ó` in Spanish `habló` says that he or she spoke, and that it was in the past.<sup>5</sup> In an isolating language, such as Vietnamese, words do not change to show grammar. Separate words do that.<sup>6</sup> These types are a rough guide, because one language can show features of several.<sup>7</sup>

### Why it matters in design systems

In Turkish, the difference between "house" and "my houses" is at the end of one word: `ev` and `evlerim`. An agglutinative language puts grammar inside the word, where English often uses separate words. It belongs to the language part of a [design system](../../design-terms/design-system.md), and its long, changing words reach three other parts: the content, the code that searches and breaks lines, and the components that hold the text. It matters when text sits in a small space, is searched, or has a gap that software fills in.

Follow `evlerim` into a tab that is too narrow for it. If the [component](../../design-terms/component.md) cannot grow and the word cannot break, the product may cut the word off, which is called [truncation](../../programming-terms/internationalization-and-localization/truncation.md). Turkish adds its parts at the end of the word, so when `evlerim` is cut after `ev`, "my houses" becomes "house".

Search meets the same endings. A search for whole words finds `ev` and misses `evlerim`. Software can reduce each word to its base before it compares them, which is called stemming. In a study that searched Turkish news articles, stemming improved the results with all three search methods it tried.<sup>8</sup>

A message with a gap for a name meets them too. In languages such as Finnish, the name may need an ending that depends on the sentence around it, as the common mistake below shows.

Then there is length. Text often needs more room after it is translated, which is called [text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md). In the Latin script, which Turkish and Finnish use, a line normally breaks at spaces, so one long word may not wrap by itself.<sup>9</sup> A browser can break it with a hyphen, if the code turns that on (`hyphens: auto` in CSS, the code that styles web pages), the [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) says which language the text is in, and the browser has hyphenation rules for that language.<sup>10</sup> In a test in December 2026, Firefox broke the Turkish word `kitaplarımızdan` in a narrow box, and in Chrome the same word ran out of the box. Where the word does not break, the component has to grow.

Other languages have long words as well. German joins whole nouns into one.<sup>11</sup> And in other writing systems, a line can break in other places: inside a word in Japanese,<sup>12</sup> and between any two syllables or mainly at spaces in Korean.<sup>13</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Test buttons, tabs and table headers with real text in an agglutinative language that you support, such as Turkish or Finnish. | Test only with the language the product was written in. |
| Put one long word with no spaces in your [pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md), a test with fake translated text. | Add only extra short words, which can still wrap. |
| Make the page reflow, so that people who enlarge it can read down without also scrolling sideways. WCAG 2.2, the [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires this at Level AA, except for content that needs two dimensions, such as a data table.<sup>14</sup> Letting text wrap and long words break is one way to do it. | Set a fixed width that fits the words of one language, or cut off the end of a word, where the grammar may be. |

### Common mistake

Writing a sentence with a gap in it, and dropping the same word into the gap in every language. In English, "Your trip to [CITY] is starting" works with any city. In Finnish, `Helsinki` becomes `Helsinkiin` when the sentence says that somebody travels there,<sup>15</sup> so a message that inserts `Helsinki` is wrong.

Give translators the whole sentence, say what goes in the gap, and let them choose the wording. In Finnish they might write a sentence that means "Your trip to the destination Helsinki is starting", where the name stays as it is.<sup>16</sup> That can sound less natural, so let the translator decide. This is part of [localization](../../programming-terms/internationalization-and-localization/localization.md), adapting a product to a language and a place.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To make room for long words: what happens when a label becomes one long word? (6)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, requires at Level AA that people who enlarge a page can read it without scrolling sideways, except for content such as data tables. A long word that cannot break may stop that
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a tab. Let it grow, or let the word break, because one long word may not wrap onto a second line by itself
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Test its buttons, tabs, menus and table headers first, because short text in a small space is where long words cause trouble
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Without it, a browser cannot choose the right rules for breaking a long word with a hyphen. With it, the browser may still have no rules for that language, so test it
* [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md): the growth in space that translated text needs. "My houses" is two words in English and one in Turkish, `evlerim`, so an extra line does not always solve it
* [Truncation](../../programming-terms/internationalization-and-localization/truncation.md): cutting text short to fit. In Turkish the grammar is at the end of the word, so `evlerim`, "my houses", can be cut to `ev`, "house"

</details>

<details>

<summary>To test and translate the text: what goes wrong when the words change their form? (2)</summary>

* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. Give translators the whole sentence, say what goes in any gap, and let them reword it. In Finnish the name of a city changes with its job in the sentence, such as when the sentence says that somebody travels there
* [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md): a test that swaps your text for a fake translation. Add one very long word with no spaces, because several short words can still wrap

</details>

<details>

<summary>To tell it apart from similar terms: is this about history, or about how words are built? (2)</summary>

* [Language](language.md): a system of words and grammar that a community uses. One language can build words in more than one way, so the name "agglutinative" is only a rough guide. Test with real text
* [Language family](language-family.md): a group of languages that developed from the same earlier one. A family sorts languages by history, so it does not tell you whether a language builds long words

</details>

<details>

<summary>Backlinks: 3 pages that link to Agglutinative language</summary>

**Language & linguistic terms (2):** [Language](language.md) · [Language family](language-family.md)

**Internationalization & localization terms (1):** [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md)

</details>

### Further learning

* Foundations: [Fusion of Selected Inflectional Formatives (World Atlas of Language Structures)](https://wals.info/chapter/20)
* Foundations: [Text size in translation (W3C)](https://www.w3.org/International/articles/article-text-size)

## Cited sources

1. "An agglutinative language is a language in which words are made up of a linear sequence of distinct morphemes and each component of meaning is represented by its own morpheme." - Agglutinative Language, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/agglutinative-language](https://glossary.sil.org/term/agglutinative-language)
2. "canonically exemplified by Chinese (isolating), Turkish (agglutinative), Latin (fusional)" - Fusion of Selected Inflectional Formatives, Balthasar Bickel and Johanna Nichols, World Atlas of Language Structures Online [https://wals.info/chapter/20](https://wals.info/chapter/20)
3. "evlerim [ev-ler-im] my houses" - Turkish Motion Toward (dative) Suffix, course notes, Ankara University [https://acikders.ankara.edu.tr/mod/resource/view.php?id=97374](https://acikders.ankara.edu.tr/mod/resource/view.php?id=97374)
4. "Agglutinative Languages : Turkish, Finnish" - Morphology, Eşref Adalı, Istanbul Technical University [https://web.itu.edu.tr/adali/wp-content/uploads/2021/10/C-IV-Morphology.pdf](https://web.itu.edu.tr/adali/wp-content/uploads/2021/10/C-IV-Morphology.pdf)
5. "simultaneously codes indicative mode, third person, singular, past tense, and perfective aspect" - Fusional Language, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/fusional-language](https://glossary.sil.org/term/fusional-language)
6. "An isolating language is a language in which almost every word consists of a single morpheme." and "Examples (Vietnamese) khi tôi dên nhà ban tôi, chúng tôi bát dâu làm bài. when I come house friend I Plural I begin do lesson" - Isolating Language, SIL Glossary of Linguistic Terms [https://glossary.sil.org/term/isolating-language](https://glossary.sil.org/term/isolating-language)
7. "One language could exhibit morphological characteristics that cut across" - A Morphological Classification of Kiswahili, Susan C. Choge, Kiswahili, University of Dar es Salaam [https://journals.udsm.ac.tz/index.php/kiswahili/article/view/1377/1278](https://journals.udsm.ac.tz/index.php/kiswahili/article/view/1377/1278)
8. "All experiments are conducted" and "Experiments on this paper are based on three retrieval methods." and "Stemming applied experiments in all models give up to %20 performance improvements." - Turkish Text Retrieval Experiments Using Lemur Toolkit, Kutlu Emre Yılmaz, Ahmet Arslan and Ozgur Yilmazel, Anadolu University [https://arxiv.org/pdf/1405.1740](https://arxiv.org/pdf/1405.1740)
9. "the German may not wrap automatically, and may pose a challenge for your layout" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
10. "only automatically hyphenate text for which the content language is known and for which it has an appropriate hyphenation resource" and "Words may be broken at hyphenation opportunities determined automatically by a language-appropriate hyphenation resource" and "In CSS hyphenation opportunities are controlled with the hyphens property" - CSS Text Module Level 3, W3C [https://www.w3.org/TR/css-text-3/](https://www.w3.org/TR/css-text-3/)
11. "A number of languages, such as Finnish, German and Dutch, create single large 'words' to replace what is a sequence of smaller words in other languages." - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
12. "Japanese and Vai typically wrap individual characters to the next line, regardless of word or syllable boundaries" - Approaches to line breaking, W3C Internationalization [https://www.w3.org/International/articles/typography/linebreak.en](https://www.w3.org/International/articles/typography/linebreak.en)
13. "Korean has two styles of line-breaking: between any two Korean syllables" and "mainly at spaces" - CSS Text Module Level 3, W3C [https://www.w3.org/TR/css-text-3/](https://www.w3.org/TR/css-text-3/)
14. "without requiring scrolling in two dimensions" and "Except for parts of the content which require two-dimensional layout for usage or meaning" - Success Criterion 1.4.10 Reflow (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#reflow](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#reflow)
15. "where Helsinki has been inflected to Helsinkiin, the illative case, to indicate movement towards the city" - Automatic Grammatical Case Prediction for Template Filling in Case-Marking Languages, Johannes Laurmaa, Association for Computational Linguistics, 2026 [https://aclanthology.org/2026.sigtyp-main.1.pdf](https://aclanthology.org/2026.sigtyp-main.1.pdf)
16. "in practice templates are often rewritten to keep the placeholder nominative" and "at the cost of fluency" and "would be translated as Your trip to the destination Helsinki is starting" - Automatic Grammatical Case Prediction for Template Filling in Case-Marking Languages, Johannes Laurmaa, Association for Computational Linguistics, 2026 [https://aclanthology.org/2026.sigtyp-main.1.pdf](https://aclanthology.org/2026.sigtyp-main.1.pdf)
