---
term: Macrolanguage
slug: macrolanguage
aliases: []
level: intermediate
depth: deep
summary: A macrolanguage is a group of closely related languages that also counts as one language for some uses, so the group is given a language code of its own.
related:
  - language
  - iso-639-3
  - language-family
  - dialect
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'ISO 639-3: Scope of denotation'
    url: https://iso639-3.sil.org/about/scope
    type: authority
  - title: Choosing a Language Tag (W3C)
    url: https://www.w3.org/International/questions/qa-choosing-language-tags
    type: authority
child_of: language
contrasts_with:
  - language-family
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Macrolanguage

## Definition

A macrolanguage is a group of closely related languages that also counts as one language for some uses, so the group is given a language code of its own.<sup>1</sup>

For example, Arabic is a macrolanguage with the code `ara`. Egyptian Arabic (`arz`), Moroccan Arabic (`ary`) and Standard Arabic (`arb`) are three of the languages in it, and each one has its own code too.<sup>2</sup> The term and these codes come from [ISO 639-3](iso-639-3.md), a standard list of codes for the world's [languages](language.md).

A macrolanguage sits between a single language and a [language family](language-family.md). A family is based only on shared history. In a macrolanguage, the languages must also be very close, and there must be some situation where they are treated as one.<sup>3</sup> A [dialect](dialect.md) is different again, because it is a variety of one language.

### Why it matters in design systems

A code or a menu option can look like one language and stand for several. A macrolanguage, a group of close languages that also counts as one for some uses, matters most to a [design system](../../design-terms/design-system.md) when a broad name such as "Arabic" or "Chinese" appears in a menu, in a language code or on a recording, and somebody needs to know which language it means.

A broad name can be right for the text and wrong for the sound. Several Chinese languages share a written form,<sup>4</sup> so for text, the first choice in a language picker is often between Simplified and Traditional characters (`zh-Hans` and `zh-Hant`). But "Chinese" on a video does not say whether people will hear Mandarin or Cantonese, so the picker [component](../../design-terms/component.md) may need other names for video than for text. Arabic is similar. Standard Arabic is used in business and media across communities that speak several different Arabic languages.<sup>5</sup> So one written version may serve many readers, while a voice assistant has to understand the Arabic that each person speaks.

The code behind the name can be broad too. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), the code that labels a text with its language, can use a broad code to mean one language. By habit, `zh`, for Chinese, usually means Mandarin.<sup>6</sup> A [locale](../../programming-terms/internationalization-and-localization/locale.md), the code that software uses to look up how dates and numbers are written, starts with the same codes, so its data may describe only one language of the group.

The [script](../writing-systems-and-scripts/script.md) and the font can depend on which language the name stands for. In Nunavut, a territory in northern Canada, Inuktut is an official language that includes Inuktitut and Inuinnaqtun.<sup>7</sup> Inuinnaqtun uses the [Latin script](../writing-systems-and-scripts/latin-script.md),<sup>8</sup> and Inuktitut can also be written in [Canadian Aboriginal Syllabics](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md).<sup>9</sup> So a [font](../../programming-terms/fonts/font.md) that works for one may not have the symbols of the other, and the [font coverage](../../programming-terms/fonts/font-coverage.md) has to be checked for each. One website can need a shared name and separate names: Nunavut's Languages Commissioner uses Inuktut to explain people's rights, and lists the two languages separately in the menu.<sup>10</sup>

### Do and don't

This table is advice, not a requirement.

| Do | Don't |
| --- | --- |
| Look up the code in the ISO 639-3 list. The column called "Scope" says whether the code is for one language ("Individual") or for a group ("Macrolanguage"). | Expect every code to stand for exactly one language. |
| Name the language people will hear on audio and video, such as "Cantonese". | Label a recording only with the name of the macrolanguage, such as "Chinese". |
| Ask people who use the languages whether one shared name is right for them. | Join two languages in one option only because they share a code. |

### Common mistake

Choosing a code by how exact it looks. A broad code stands for the whole group, such as `ara`, which language tags write as `ar`. A narrow code stands for one language in it, such as `arz`. Usually the narrow code is the better one,<sup>11</sup> such as `yue` for Cantonese.<sup>12</sup> A few languages, such as Standard Arabic, are exceptions, because software already expects the broad code. For Mandarin text, use `zh`, because the narrow code `cmn` can cause serious problems.<sup>13</sup> For Eastern Canadian Inuktitut, [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data that software looks things up in, replaces the narrow code `ike` with `iu`, the two-letter code of the group.<sup>14</sup>

Written and spoken content can also need different codes. A team may choose `arz`, Egyptian Arabic, for a website in Egypt. But the text there is usually Standard Arabic, and the right code for that text is `ar`.<sup>15</sup>

First ask which language the content is in, and whether it is written or spoken. Then use the code that your software expects for it.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To tell it apart from similar terms: is it one language, a dialect or a family? (2)</summary>

* [Dialect](dialect.md): a form of a language that one group of people uses. Cantonese is often called a dialect of Chinese, but it has a language code of its own
* [Language family](language-family.md): a group of languages that developed from the same earlier one. Its languages can be very different, and a macrolanguage holds only very close ones

</details>

<details>

<summary>To name it in a product: will people know which language they get? (3)</summary>

* [Autonym](autonym.md): the name people use for their own language. When you know which language an option stands for, show the name its own speakers use, and not only a broad name such as "Chinese"
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. Make the name fit the content: the spoken language, such as "Cantonese" or "Mandarin", for a recording, and Simplified or Traditional for Chinese text
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there when a broad name such as "Arabic" is enough, and when the exact language has to be named

</details>

<details>

<summary>To label it in code: the code of the group or the code of one language? (4)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It replaces some codes for one language with the code of the group. For Eastern Canadian Inuktitut, `ike` becomes `iu`, so check what your software does
* [ISO 639-3](iso-639-3.md): a standard set of three-letter codes for languages. Its "Scope" column says whether a code stands for one language or for a macrolanguage
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): the code for the language of a text. The code for one language is often better, but keep the code of the group for some, such as `zh` for Mandarin text and `ar` for Standard Arabic text
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place. It can start with a broad code, so check which language its data describes

</details>

<details>

<summary>To show each language on the screen: do they share a script? (5)</summary>

* [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md): a script used to write Inuktitut. Inuinnaqtun, in the same macrolanguage, uses the Latin script, so one font may not be enough
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Check that your fonts cover every script the macrolanguage uses
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for each language in the group, and not for the group as a whole
* [Latin script](../writing-systems-and-scripts/latin-script.md): used to write Inuinnaqtun. Inuktitut can be written in Canadian Aboriginal Syllabics, so ask which script each group of readers needs
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Languages that share a code can use different ones, so the code does not tell you which script to show

</details>

<details>

<summary>Backlinks: 14 pages that link to Macrolanguage</summary>

**Language & linguistic terms (5):** [Dialect](dialect.md) · [ISO 639-3](iso-639-3.md) · [L1 speakers](l1-speakers.md) · [Language](language.md) · [Language family](language-family.md)

**Writing systems & script terms (2):** [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Latin script](../writing-systems-and-scripts/latin-script.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

</details>

### Further learning

* Foundations: [ISO 639-3: Scope of denotation](https://iso639-3.sil.org/about/scope)
* Foundations: [Choosing a Language Tag (W3C)](https://www.w3.org/International/questions/qa-choosing-language-tags)

## Cited sources

1. "there are clusters of closely-related language varieties that, based on the criteria discussed above, can be considered distinct individual languages, yet in certain usage contexts a single language identity for all is needed" - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
2. "Arabic is a macrolanguage." The page lists Standard Arabic (`arb`), Egyptian Arabic (`arz`) and Moroccan Arabic (`ary`) as individual languages - 639 Identifier Documentation: ara, SIL [https://iso639-3.sil.org/code/ara](https://iso639-3.sil.org/code/ara)
3. "the individual languages that correspond to a macrolanguage must be very closely related, and there must be some domain in which only a single language identity is recognized" - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
4. "multiple Chinese languages share a common written form" - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
5. "there are several distinct spoken Arabic languages, but Standard Arabic is generally used in business and media across all of these communities" - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
6. "in practice convention overwhelmingly associates the macrolanguage subtag with the predominant language among the encompassed subtags - in this case, cmn (Mandarin Chinese)" - Choosing a Language Tag, W3C [https://www.w3.org/International/questions/qa-choosing-language-tags](https://www.w3.org/International/questions/qa-choosing-language-tags)
7. "The language officially referred to as Inuktut includes both Inuktitut and Inuinnaqtun." - Explanation of Linguistic Rights, Office of the Languages Commissioner of Nunavut [https://langcom.nu.ca/rights/linguistic-rights](https://langcom.nu.ca/rights/linguistic-rights)
8. "Unlike Inuktitut, Inuinnaqtun uses the Latin alphabet" - Explanation of Linguistic Rights, Office of the Languages Commissioner of Nunavut [https://langcom.nu.ca/rights/linguistic-rights](https://langcom.nu.ca/rights/linguistic-rights)
9. "The primary user community for this script consists of several aboriginal groups throughout Canada, including Algonquian, Inuktitut, and Athapascan language families" - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
10. "English" "Français" "Inuinnaqtun" "Inuktitut" - The language menu at the top of the page, read on 26 December 2026, Office of the Languages Commissioner of Nunavut [https://langcom.nu.ca/rights/linguistic-rights](https://langcom.nu.ca/rights/linguistic-rights)
11. "in most cases you should try to use the more specific subtags, but there are a small number of important exceptions. These are situations where you should continue using a macrolanguage subtag for reasons of backward compatibility." - Choosing a Language Tag, W3C [https://www.w3.org/International/questions/qa-choosing-language-tags](https://www.w3.org/International/questions/qa-choosing-language-tags)
12. "use ‘yue’ instead of ‘zh-yue’ for Cantonese" - Picking the Right Language Identifier, Unicode CLDR [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
13. "Using cmn or cmn-CN may cause serious compatibility problems if the software or users expect a tag such as zh." - Choosing a Language Tag, W3C [https://www.w3.org/International/questions/qa-choosing-language-tags](https://www.w3.org/International/questions/qa-choosing-language-tags)
14. The data replaces `ike`, Eastern Canadian Inuktitut, with `iu`, and gives the reason as "macrolanguage" - supplementalMetadata.xml, Unicode CLDR 48 [https://raw.githubusercontent.com/unicode-org/cldr/release-48/common/supplemental/supplementalMetadata.xml](https://raw.githubusercontent.com/unicode-org/cldr/release-48/common/supplemental/supplementalMetadata.xml)
15. "the right code is ‘ar’, Standard Arabic, which would be the one used for document and UI translation" - Picking the Right Language Identifier, Unicode CLDR [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
