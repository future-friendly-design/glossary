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
updated: 2027-01-02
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

An autonym is a name that people use for themselves, their language, their script or the place where they live.<sup>1</sup> <sup>2</sup>

For example, "Deutsch" is the autonym of the [language](language.md) that is called "German" in English,<sup>3</sup> and 日本語 is the autonym of Japanese.<sup>4</sup> A [script](../writing-systems-and-scripts/script.md) can have one too. The [Devanagari](../writing-systems-and-scripts/devanagari.md) script is called देवनागरी in Hindi.<sup>5</sup>

An autonym is also called an endonym. A United Nations glossary uses that word for the local name of a place, such as Aachen, a German city.<sup>6</sup> The opposite is an [exonym](exonym.md), the name that outsiders use, such as "Aix-la-Chapelle" for the same city.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), an autonym is part of content, what people read, hear or watch in your product, and is related to the languages you support and, when the name is written, to its script. An autonym, the name that people use for their own language, is a small part of a product that is offered in many languages. Zoom out, and it is connected to everything in a design system that has to show the name of a language to a user, sort it or read it aloud. This matters most when a product adds a language, and wherever the autonyms of several languages meet in one place, such as the language picker, the menu that changes the language of a website or an app.

Somebody on a team might say, "The language picker is already built, so adding Japanese is just one more word in the list!"

It's true that 日本語 is only one word in that list, and an autonym stays the same in every language version. A team can keep it once, in the [source of truth](../../design-terms/source-of-truth.md) it trusts, and find it in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data.<sup>7</sup> But the name also brings the writing of its language into the picker.

The autonym decides which [script](../writing-systems-and-scripts/script.md), and which symbols of that script, the picker has to show. Somebody then has to check whether the [font](../../programming-terms/fonts/font.md) has every shape, which is called [font coverage](../../programming-terms/fonts/font-coverage.md), or needs help from a second one, a [fallback font](../../programming-terms/fonts/fallback-font.md). If no font has the shapes, people see empty boxes, called [tofu](../../programming-terms/fonts/tofu.md).<sup>8</sup> The script also influences how tall each row has to be, and with it the layout of the [component](../../design-terms/component.md).

The language of the name is just as important as its script. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), a short code, tells software which language the name is in, so that it can be shown and read aloud correctly.<sup>9</sup> The rules for sorting the list are called [collation](../../programming-terms/internationalization-and-localization/collation.md), and there is no simple answer for a list in many languages.<sup>10</sup>

When the font, the layout and the language tag all fit the name, somebody who cannot read the rest of the page can still find their own language and choose it.

#### Examples

A website in Finnish adds Japanese. If the picker says "japani",<sup>11</sup> a Japanese reader has to know the Finnish word. With 日本語, they only have to know their own language. But a font chosen for Finnish may not have these symbols, and Japanese text needs more height than Latin text,<sup>12</sup> so the rows may have to grow.

Then the website adds German and Czech. "Deutsch" uses letters the font already has, so little changes except its language tag and its place in the list. "čeština" is in Latin letters too, but some Latin fonts do not have its accented letters.<sup>13</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| In a language picker, show the autonym together with the name in the language of the page, which is its [exonym](exonym.md): 日本語 (Japanese). The W3C, which writes standards for the web, says that the exonym is not always necessary or desirable.<sup>14</sup> The option for the page's own language needs only its autonym. | Show only the exonym, such as "French" for "français".<sup>15</sup> Somebody who cannot read the page may not find their language. |
| Translate only the exonym: 日本語 (Japanese) on an English page becomes 日本語 (japani) on a Finnish one. | Translate the autonym, or leave every exonym in English.<sup>16</sup> |
| Give each autonym, but not the exonym beside it, its own language tag in the code, and set the direction of autonyms in a script that runs right to left, such as Arabic or Hebrew.<sup>17</sup> At Level AA, WCAG 2.2, the [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires that software can tell the language of each phrase, with exceptions such as proper names.<sup>18</sup> The W3C page that explains this rule uses a list of language names as an example.<sup>19</sup> Test the picker with a screen reader, software that reads the page aloud, because it may read the autonyms in a list of links as if they were in the language of the page.<sup>20</sup> | Let the autonyms take the language tag of the page. |
| Choose a fallback font for each autonym that has a symbol the main font has no shape for. | Check the autonyms only on your own device, which may have fonts that a reader's device does not. |
| Ask speakers of the language when CLDR, the shared language data, has no autonym for it. | Guess the autonym, or leave the language out. |
| Mark the picker with a picture, such as a globe, and each language in it with its autonym. | Use a flag for a language. A flag stands for a country, and many countries share a language or have more than one.<sup>21</sup> Or expect everyone to understand the words "Select language".<sup>22</sup> |

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Endonym: in a [United Nations glossary](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf), the local name of a place. [Towson University Libraries](https://towson.libguides.com/indigenous-peoples/terminology) use the word for the name a community calls itself

### Related terms and mentions

<details>

<summary>To build a language picker: which languages and names does it show, and in what order? (6)</summary>

* [Collation](../../programming-terms/internationalization-and-localization/collation.md): the rules for putting text in order. A to Z cannot sort "Deutsch" and 日本語 in one list, so decide on the order and write it down
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as the picker itself. Leave room for the exonym beside each autonym, as in 日本語 (Japanese), because the exonym's length changes with the language of the page
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there how languages are named and sorted, so that every product has the same picker
* [Exonym](exonym.md): the name that outsiders use. In a form that asks which languages somebody speaks, show the names in the language of the form. Show autonyms when people choose the language they want to read
* [Language](language.md): what each option in the picker stands for. Start from the languages your readers use, because a list built from countries repeats some languages and leaves others out
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to one language and place. The autonyms in a language picker stay the same in every version, so tell translators to change only the exonyms beside them

</details>

<details>

<summary>To show every name on the screen: does a font have all the shapes? (6)</summary>

* [Devanagari script](../writing-systems-and-scripts/devanagari.md): a script used to write Hindi and other languages, called देवनागरी in Hindi. A font made only for Latin cannot show this name
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font used when the first one has no shape for a symbol. Choose one for each name in the picker that has such a symbol, or the device chooses for you
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. One font rarely has every script in the list, so check each name in the font that will show it
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A picker can show many scripts in one small menu, so check every name in it and not only the text of the page
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. When a language is offered in two scripts, add the script's own name to each option, written in that script
* [Tofu](../../programming-terms/fonts/tofu.md): the empty box people see when no font has a shape for a symbol. In a language picker, it can take the place of the one name a reader is looking for

</details>

<details>

<summary>To store and label the names: where do they come from, and can software tell which language each one is in? (4)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, asks at Level AA that software can tell the language of each phrase. One example from the W3C is a list of language names
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data, with autonyms for many languages. Take the names from it, and ask speakers when one is missing
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Give each autonym its own tag, so that a screen reader can change how it says that name. Test this, because support varies
* [Source of truth](../../design-terms/source-of-truth.md): the place a team trusts for the current version of something. Keep the names there as data, so that nobody types them into a design by hand

</details>

<details>

<summary>Backlinks: 39 pages that link to Autonym</summary>

**Language & linguistic terms (9):** [Creole](creole.md) · [Endangered language](endangered-language.md) · [Exonym](exonym.md) · [ISO 639](iso-639.md) · [L1 speakers (first language)](l1-speakers.md) · [Language](language.md) · [Macrolanguage](macrolanguage.md) · [Pidgin](pidgin.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

**Writing systems & script terms (24):** [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Script](../writing-systems-and-scripts/script.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md)

**Font terms (1):** [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Internationalization & localization terms (5):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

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
7. "Common Locale Data Repository (CLDR) Project (for finding native versions of language and country names)" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
8. "may see empty boxes (so-called 'tofu') in place of the Japanese text" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
9. "Screen readers can use the pronunciation rules of the language of the text. Visual browsers can display characters and scripts in appropriate ways." - Understanding Success Criterion 3.1.2: Language of Parts, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
10. "Ordering multilingual lists is not an issue that is specific to selection lists, and there is no simple answer to this" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
11. `"ja": "japani"` - CLDR 49.1, language names in Finnish, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fi/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fi/languages.json)
12. "There are numerous scripts which require much more height than Latin text, including Arabic (especially in Nastaliq fonts), Chinese, Devanagari (used for Hindi), Japanese, Korean, Tibetan, etc." - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
13. "Certain accented Latin characters, such as those in 'čeština' may produce the same effect for some users who have Latin fonts that only cover Western European languages" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
14. "Decide whether to add a description alongside each option, using the language of the current page, so that users can tell what the native word means" and "This approach is not always necessary or desirable" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
15. "Instead of including a link on the pull-down menu to a translation that reads, for example, "French" the link should read "français"" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
16. "names in the language of the current page should really be translated for every page where they appear – if you leave them in English it may give the wrong message" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
17. "Don't forget to also use the dir attribute when dealing with bidirectional text, such as Arabic, Hebrew, etc" - Declaring language in HTML, W3C Internationalization [https://www.w3.org/International/questions/qa-html-language-declarations](https://www.w3.org/International/questions/qa-html-language-declarations)
18. "The human language of each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
19. "The text of each link is the name of the language, in that language. The language of each link is indicated via a lang attribute" - Understanding Success Criterion 3.1.2: Language of Parts, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
20. "this currently happens in most commonly available screen readers when accessing the isolated list of links in the current page" and "assistive technologies won't switch pronunciation rules or voice/language packs for the specified language(s)" - Understanding Success Criterion 3.1.2: Language of Parts, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
21. "Numerous countries use the same language as another country, and numerous countries have more than one official language" - Indicating the language of a link destination, W3C Internationalization [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
22. "You cannot expect Web users who are not fluent in English to understand "Select language"" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
