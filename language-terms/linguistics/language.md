---
term: Language
slug: language
aliases: []
level: foundational
depth: deep
summary: A language is a system of words and grammar that a community uses to communicate by speaking or signing, and often by writing too.
related:
  - language-family
  - dialect
  - macrolanguage
  - orthography
  - writing-system
  - script
  - locale
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: What even is language? (Essentials of Linguistics)
    url: https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/
    type: authority
  - title: 'ISO 639-3: Scope of denotation'
    url: https://iso639-3.sil.org/about/scope
    type: authority
contrasts_with:
  - dialect
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Language

## Definition

A language is a system of words and grammar that a community uses to communicate by speaking or signing, and often by writing too.<sup>1</sup><sup>2</sup>

Punjabi, Yoruba and American Sign Language are all languages. No single definition says where one language ends and the next begins.<sup>3</sup>

A language does not need writing to be complete. American Sign Language has no standard written form.<sup>4</sup> When a language is written, the writing is a separate layer, called the [writing system](../writing-systems-and-scripts/writing-system.md). It has two parts. The [script](../writing-systems-and-scripts/script.md) is a set of [symbols](../writing-systems-and-scripts/symbol.md), marks and rules. The [orthography](../writing-systems-and-scripts/orthography.md) is the rules a community sets for using that script in their language. The writing can change while the language stays the same. Mongolian is written in two different scripts today.<sup>5</sup>

These terms sit close to language:

| What you want to name | Term | Example |
| --- | --- | --- |
| A variety of a language that one group of people uses | [Dialect](dialect.md) | British English |
| Several close languages that also count as one for some uses | [Macrolanguage](macrolanguage.md) | Arabic, which includes Egyptian Arabic |
| Languages that developed from the same earlier language | [Language family](language-family.md) | Indo-European, which includes Hindi and Spanish |
| A code for a language and a location, which tells software how to write dates and numbers | [Locale](../../programming-terms/internationalization-and-localization/locale.md) | `en-CA`, English in Canada |

"Design language" (a shared visual style) and "programming language" (code that instructs a computer) are other uses of the word.

### Why it matters in design systems

Zoom out from the words on a screen to their language, and you can see how many parts of a [design system](../../design-terms/design-system.md) it reaches. The relationships are strongest when a product supports several languages, or uses sound or video. For example:

* **The language picker component.** An option in this [component](../../design-terms/component.md) may need to name the script as well as the language. Serbian can appear twice, once for Cyrillic and once for Latin.<sup>6</sup> People find their language faster when the picker shows its [autonym](autonym.md), the name its own speakers use. Take these names from a maintained collection, such as [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), instead of translating them by hand.
* **Fonts and text shaping.** The script narrows down which [fonts](../../programming-terms/fonts/font.md) you can use and what [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) has to do. The language tells you which symbols the font must have. The Arabic script was extended for Urdu,<sup>7</sup> so a font made for Arabic may not have every letter. Check the [font coverage](../../programming-terms/fonts/font-coverage.md) for each language, or part of a word may appear in a [fallback font](../../programming-terms/fonts/fallback-font.md).
* **The data behind the interface.** Store the language, the script and the region separately, because each can change without the others. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), a short code such as `sr-Cyrl` for Serbian in Cyrillic, can hold all three. Use codes and not names, because the same name is sometimes used for different languages.<sup>8</sup> Languages without a two-letter code use a three-letter one, usually from [ISO 639-3](iso-639-3.md), a standard list of language codes.
* **Audio and video.** A [sign language](sign-language.md), or a spoken language that is not usually written, may have no text for [typography](../../terms/typography.md) to style. Support for it depends on the video or audio player, on captions in a written language, and on whether the picker lists it. The written and audio lists can differ. Serbian needs two written options and one audio option.

### Do and don't

| Do | Don't |
| --- | --- |
| Let people choose their language and their country in two separate settings. | Choose a language for them from the country they are in. |
| Write the name of each language. | Use a flag for a language. A flag represents a country.<sup>9</sup> |
| Say in the code which language each page is in. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires this at Level A.<sup>10</sup> It also requires it for a passage in another language, at Level AA.<sup>11</sup> | Leave a screen reader, software that reads a page aloud, to guess the language. |

The WCAG row is a requirement. The other rows are advice.

### Common mistake

Building the list of languages from a list of countries. Many countries share a language, and many have more than one official language.<sup>12</sup> In Canada, the territory of Nunavut alone has three: Inuktut, English and French.<sup>13</sup> A list made this way repeats some languages and leaves others out.

Start from the languages your readers use. Add a region only where the content is different, such as `fr-CA` for Canada and `fr-FR` for France.

***

### Related terms and mentions

[Abjad](../writing-systems-and-scripts/abjad.md) · [Abugida](../writing-systems-and-scripts/abugida.md) · [Accessibility](../../design-terms/design-systems/accessibility.md) · [Agglutinative language](agglutinative-language.md) · [Alphabet](../writing-systems-and-scripts/alphabet.md) · [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Autonym](autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Character](../../programming-terms/text-in-software/character.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](../writing-systems-and-scripts/cjk.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code unit](../../programming-terms/text-in-software/code-unit.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](../../design-terms/component.md) · [Conjunct](../writing-systems-and-scripts/conjunct.md) · [Creole](creole.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Dialect](dialect.md) · [Endangered language](endangered-language.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Ethnologue](ethnologue.md) · [Exonym](exonym.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Featural script](../writing-systems-and-scripts/featural-alphabet.md) · [Figma variable](../../design-terms/figma-variable.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font](../../programming-terms/fonts/font.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Glottolog](glottolog.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [ICU](../../programming-terms/internationalization-and-localization/icu.md) · [Ideographic](../writing-systems-and-scripts/ideographic.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [ISO 639-3](iso-639-3.md) · [Joining](../writing-systems-and-scripts/joining.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Kerning](../../design-terms/typography/kerning.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language family](language-family.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Leading](../../design-terms/typography/leading.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Lexifier](lexifier.md) · [Line height](../../design-terms/typography/line-height.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Logographic](../writing-systems-and-scripts/logographic.md) · [Macrolanguage](macrolanguage.md) · [Mark](../writing-systems-and-scripts/mark.md) · [Measure](../../design-terms/typography/measure.md) · [Mode](../../design-terms/design-systems/mode.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Nukta](../writing-systems-and-scripts/nukta.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Phoneme](phoneme.md) · [Pictographic](../writing-systems-and-scripts/pictographic.md) · [Pidgin](pidgin.md) · [Plane / Basic Multilingual Plane](../../programming-terms/text-in-software/plane-bmp.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Punctuation mark](../writing-systems-and-scripts/punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reference sources](../../terms/reference-sources.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Reph](../writing-systems-and-scripts/reph.md) · [Right-to-left](../writing-systems-and-scripts/right-to-left.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](../writing-systems-and-scripts/script-rules.md) · [Script](../writing-systems-and-scripts/script.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](../writing-systems-and-scripts/shirorekha.md) · [Sign language](sign-language.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [SILICON](silicon.md) · [Stacking script](../writing-systems-and-scripts/stacking-script.md) · [Style](../../design-terms/design-systems/style.md) · [Syllabary](../writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../writing-systems-and-scripts/symbol.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Text direction](../writing-systems-and-scripts/text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md) · [Theme](../../design-terms/theme.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Tone mark](../writing-systems-and-scripts/tone-mark.md) · [Tracking](../../design-terms/typography/tracking.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-16](../../programming-terms/text-in-software/utf-16.md) · [Variable collection](../../design-terms/design-systems/variable-collection.md) · [Variable font](../../programming-terms/fonts/variable-font.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md) · [Writing system](../writing-systems-and-scripts/writing-system.md) · [Language & linguistics](./)

### Further reading

* Foundations: [What even is language? (Essentials of Linguistics)](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
* Foundations: [ISO 639-3: Scope of denotation](https://iso639-3.sil.org/about/scope)

### Sources

1. "some shared system that allows us to understand each other’s ideas through language. This shared system is what many linguists call the mental grammar" - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
2. "language that is spoken, written or signed (through visual or tactile means) to communicate with humans" - Definition of human language, Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-human-language-s](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-human-language-s)
3. "There is no one definition of “language” that is agreed upon by all and appropriate for all purposes. As a result, there can be disagreement, even among speakers or linguistic experts, as to whether two varieties represent dialects of a single language or two distinct languages." - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
4. "Signed languages like ASL and LSQ, for example, don’t have written forms." - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
5. "Mongolian, for example, presently uses two different writing systems: the Cyrillic alphabet and traditional Mongolian script" - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
6. "Script names may thus be used to disambiguate the written forms of languages, such as when listing in a menu." - Script Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/script-names](https://cldr.unicode.org/translation/displaynames/script-names)
7. "The Arabic script is used for writing the Arabic language and has been extended to represent a number of other languages, such as Persian, Urdu, Pashto, Sindhi, and Uyghur" - The Unicode Standard, Version 18.0, Chapter 9: Middle East-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
8. "There are many other cases where the same name is used for different languages" - Picking the Right Language Identifier, Unicode CLDR [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
9. "Flags represent countries, not languages." - Indicating the language of a link destination, W3C [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
10. "The default human language of each web page can be programmatically determined." - Success Criterion 3.1.1 Language of Page (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page)
11. "The human language of each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
12. "Numerous countries use the same language as another country, and numerous countries have more than one official language." - Indicating the language of a link destination, W3C [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
13. "The Official Languages Act of Nunavut recognizes three official languages: Inuktut (Inuktitut and Inuinnaqtun), English, and French." - Office of the Languages Commissioner of Nunavut [https://langcom.nu.ca/](https://langcom.nu.ca/)
