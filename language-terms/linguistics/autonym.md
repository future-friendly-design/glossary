---
term: Autonym
slug: autonym
aliases:
  - endonym
keywords:
  - endonym
level: intermediate
depth: core
summary: >-
  An autonym is a name that people use for themselves, their language, their script or the place where they live.
related:
  - exonym
  - language
  - language-tag
  - cldr
  - component
  - localization
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Using select to link to localized content (W3C)
    url: https://www.w3.org/International/questions/qa-navigation-select
    type: authority
  - title: Glossary of Terms for the Standardization of Geographical Names (United Nations)
    url: https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf
    type: authority
child_of: language
contrasts_with:
  - exonym
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Autonym

## Definition

An autonym is a name that people use for themselves, their language, their script or the place where they live.<sup>1</sup><sup>2</sup>

For example, `Deutsch` is the autonym of the [language](language.md) that is called "German" in English,<sup>3</sup> and `日本語` is the autonym of Japanese.<sup>4</sup> A [script](../writing-systems-and-scripts/script.md) can have one too. The [Devanagari](../writing-systems-and-scripts/devanagari.md) script is called `देवनागरी` in Hindi.<sup>5</sup>

An autonym is also called an endonym. A United Nations glossary uses that word for the local name of a place, such as `Aachen`, a German city.<sup>6</sup> The opposite is an [exonym](exonym.md), the name that outsiders use, such as "Aix-la-Chapelle" for the same city.

### Why it matters in design systems

An autonym has the most effect on a [design system](../../design-terms/design-system.md) when people have to find their own language in a list. The clearest case is the language picker, the menu that changes the language of a website or an app. The person who opens it may not be able to read the rest of the page. If a Finnish page lists Japanese as `japani`,<sup>7</sup> a reader has to know the Finnish word to find it. If it says `日本語`, they only have to know their own language. Here is what the autonym affects:

* **The language picker.** The names stay the same in every language version of the [component](../../design-terms/component.md), so they are not translated with the rest of its text. You can add a hint beside the name in the language of the page, as in `日本語 (Japanese)`, and translate only the hint. The World Wide Web Consortium (W3C), which writes standards for the web, says that a hint is not always needed.<sup>8</sup> If an option names a script as well, write the script's own name too.
* **Fonts.** A picker can show many scripts in one small menu, so it may need wider [font coverage](../../programming-terms/fonts/font-coverage.md) than the page around it. Where no font has the right shapes, people see empty boxes, called [tofu](../../programming-terms/fonts/tofu.md).<sup>9</sup> Choose a [fallback font](../../programming-terms/fonts/fallback-font.md), the font that is used when the first one has no shape for a symbol, for each script in the list.
* **Text read aloud.** Most of the names are in a different language from the page. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), a short code that says which language a text is in, lets a screen reader change its pronunciation. A screen reader is software that reads the page aloud. Support varies, and some lists of links are read without the change,<sup>10</sup> so test your picker with one. Names in Arabic or Hebrew need their direction set as well.<sup>11</sup>
* **The order of the list.** `Deutsch` and `日本語` are written in different scripts, so A to Z cannot sort the whole list. The W3C says that there is no simple answer.<sup>12</sup> The rules for sorting are called [collation](../../programming-terms/internationalization-and-localization/collation.md).
* **Where the names are kept.** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) is a shared collection of language data, and the W3C points to it for finding these names.<sup>13</sup> Use it as the [source of truth](../../design-terms/source-of-truth.md) and store the names as data.

### Do and don't

| Do | Don't |
| --- | --- |
| In a language picker, write each language in its own name and its own script, such as `français`.<sup>14</sup> | In a language picker, translate every name into the language of the page. |
| Give each name its own language tag in the code. | Let the whole menu take the language tag of the page. |
| Put a picture beside the picker, such as a globe. | Expect everyone to understand the words "Select language".<sup>15</sup> |
| Use names to stand for languages. | Use flags. A flag stands for a country, and many countries share a language or have more than one.<sup>16</sup> |
| Ask speakers of the language when CLDR has no name for it. | Guess the name, or leave the language out. |

The second row rests on a requirement. At Level AA, WCAG 2.2, the [accessibility](../../design-terms/design-systems/accessibility.md) standard, asks that software can tell the language of each phrase, with exceptions such as proper names.<sup>17</sup> The W3C page that explains this rule uses a list of language names as an example.<sup>18</sup> The other rows are advice.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Endonym: in a [United Nations glossary](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf), the local name of a place. [Towson University Libraries](https://towson.libguides.com/indigenous-peoples/terminology) use the word for the name a community calls itself

### Related terms and mentions

<details>

<summary>To build a language picker: which languages and names does it show, and in what order? (6)</summary>

* [Collation](../../programming-terms/internationalization-and-localization/collation.md): the rules for putting text in order. A to Z cannot sort `Deutsch` and `日本語` in one list, so decide on the order and write it down
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as the picker itself. Leave room for a hint beside each name, as in `日本語 (Japanese)`, because the length of the hint changes with the language of the page
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there how languages are named and sorted, so that every product has the same picker
* [Exonym](exonym.md): the name that outsiders use. In a form that asks which languages somebody speaks, show the names in the language of the form. Show autonyms when people choose the language they want to read
* [Language](language.md): what each option in the picker stands for. Start from the languages your readers use, because a list built from countries repeats some languages and leaves others out
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to one language and place. The autonyms in a language picker stay the same in every version, so tell translators to change only the hints beside them

</details>

<details>

<summary>To show every name on the screen: does a font have all the shapes? (5)</summary>

* [Devanagari script](../writing-systems-and-scripts/devanagari.md): the script used to write Hindi, called `देवनागरी` in Hindi. A font made only for Latin cannot show this name
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font used when the first one has no shape for a symbol. Choose one for each script in the picker, or the device chooses for you
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A picker can show many scripts in one small menu, so check every name in it and not only the text of the page
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. When a language is offered in two scripts, add the script's own name to each option, written in that script
* [Tofu](../../programming-terms/fonts/tofu.md): the empty box people see when no font has a shape for a symbol. In a language picker, it can take the place of the one name a reader is looking for

</details>

<details>

<summary>To store and label the names: where do they come from, and can software tell which language each one is in? (4)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, asks at Level AA that software can tell the language of each phrase. One example from the W3C is a list of language names
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data, with autonyms for many languages. Take the names from it, and ask speakers when one is missing
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Give each name its own tag, so that a screen reader can change how it says the name. Test this, because support varies
* [Source of truth](../../design-terms/source-of-truth.md): the place a team trusts for the current version of something. Keep the names there as data, so that nobody types them into a design by hand

</details>

<details>

<summary>Backlinks: 44 pages that link to Autonym</summary>

**Language & linguistic terms (9):** [Creole](creole.md) · [Endangered language](endangered-language.md) · [Exonym](exonym.md) · [ISO 639-3](iso-639-3.md) · [L1 speakers](l1-speakers.md) · [Language](language.md) · [Macrolanguage](macrolanguage.md) · [Pidgin](pidgin.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

**Writing systems & script terms (24):** [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Script](../writing-systems-and-scripts/script.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md)

**Design systems (4):** [Accessibility](../../design-terms/design-systems/accessibility.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Source of truth](../../design-terms/source-of-truth.md)

**Font terms (3):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Tofu](../../programming-terms/fonts/tofu.md)

**Internationalization & localization terms (4):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

</details>

### Further learning

* Foundations: [Using select to link to localized content (W3C)](https://www.w3.org/International/questions/qa-navigation-select)
* Foundations: [Glossary of Terms for the Standardization of Geographical Names (United Nations)](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)

## Cited sources

1. "Autonym (self-name) for this language" - Request for New Language Code Element in ISO 639-3, a form of the ISO 639-3 Registration Authority, SIL [https://iso639-3.sil.org/sites/iso639-3/files/change_requests/2006/2006-004_wku.pdf](https://iso639-3.sil.org/sites/iso639-3/files/change_requests/2006/2006-004_wku.pdf)
2. "ENDONYMS are terms by which a community refers to themselves" - Indigenous Peoples: Terminology, Towson University Libraries [https://towson.libguides.com/indigenous-peoples/terminology](https://towson.libguides.com/indigenous-peoples/terminology)
3. `"de": "Deutsch"` - CLDR 49.1, language names in German, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/de/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/de/languages.json)
4. `"ja": "日本語"` - CLDR 49.1, language names in Japanese, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/ja/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/ja/languages.json)
5. `"Deva": "देवनागरी"` - CLDR 49.1, script names in Hindi, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/hi/scripts.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/hi/scripts.json)
6. "Name of a geographical feature in one of the languages occurring in that area where the feature is situated" and "Aachen (not Aix-la-Chapelle)" - Glossary of Terms for the Standardization of Geographical Names, United Nations Group of Experts on Geographical Names [https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
7. `"ja": "japani"` - CLDR 49.1, language names in Finnish, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fi/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fi/languages.json)
8. "Decide whether to add a description alongside each option, using the language of the current page" and "This approach is not always necessary or desirable" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
9. "may see empty boxes (so-called 'tofu') in place of the Japanese text" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
10. "this currently happens in most commonly available screen readers when accessing the isolated list of links in the current page" and "assistive technologies won't switch pronunciation rules or voice/language packs for the specified language(s)" - Understanding Success Criterion 3.1.2: Language of Parts, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
11. "Don't forget to also use the dir attribute when dealing with bidirectional text, such as Arabic, Hebrew, etc" - Declaring language in HTML, W3C Internationalization [https://www.w3.org/International/questions/qa-html-language-declarations](https://www.w3.org/International/questions/qa-html-language-declarations)
12. "Ordering multilingual lists is not an issue that is specific to selection lists, and there is no simple answer to this" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
13. "Common Locale Data Repository (CLDR) Project (for finding native versions of language and country names)" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
14. "Instead of including a link on the pull-down menu to a translation that reads, for example, "French" the link should read "français"" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
15. "You cannot expect Web users who are not fluent in English to understand "Select language"" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
16. "Numerous countries use the same language as another country, and numerous countries have more than one official language" - Indicating the language of a link destination, W3C Internationalization [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
17. "The human language of each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
18. "The text of each link is the name of the language, in that language. The language of each link is indicated via a lang attribute" - Understanding Success Criterion 3.1.2: Language of Parts, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
