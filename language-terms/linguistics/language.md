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

For example, Punjabi, Yoruba and American Sign Language are all languages. No single definition says where one language ends and the next begins.<sup>3</sup>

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

Supporting several languages is not as simple as choosing a new [typeface](../../programming-terms/fonts/typeface.md). The relationships between a language and a [design system](../../design-terms/design-system.md) are strongest when you add another one, because each new language can change the layout, the length of the text, the formats and the words. Another language in the same script often needs little work on the fonts, but its longer words and different formats can still break a layout. A language with a different direction or script is a much bigger job.

| What can change | For example | Learn more |
| --- | --- | --- |
| Layout and direction | English to Arabic: people read from right to left, so the page is mirrored and arrows that show direction flip. One line can mix both directions. Developers also have to set the direction, because the language code does not do it. | [Text direction](../writing-systems-and-scripts/text-direction.md), [Right-to-left](../writing-systems-and-scripts/right-to-left.md), [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md), [Arabic script](../writing-systems-and-scripts/arabic-script.md) |
| Components | One [component](../../design-terms/component.md) can often work in both directions. When the Arabic layout has to be truly different, that component needs a separate variant. | [Variant](../../design-terms/design-systems/variant.md) |
| Text length | English to French: the label "views" becomes "consultations", more than twice as long.<sup>6</sup> A button or tab with a fixed width no longer fits its text. | [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md), [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) |
| Text height | English to Arabic or Tibetan: both need more height than the [Latin script](../writing-systems-and-scripts/latin-script.md),<sup>7</sup> so a row with a fixed height can cut off the text. | [Line height](../../design-terms/typography/line-height.md) |
| Fonts | Arabic to Urdu: the Arabic script was extended for Urdu,<sup>8</sup> so a font made for Arabic may not have every letter. | [Font](../../programming-terms/fonts/font.md), [Font coverage](../../programming-terms/fonts/font-coverage.md), [Fallback font](../../programming-terms/fonts/fallback-font.md), [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) |
| Tokens and themes | The typeface and the line height can differ for each language or script. Keep them in tokens, so that a theme can change them. | [Theme](../../design-terms/theme.md), [Design token](../../design-terms/design-token.md) |
| Words and formats | French in Canada and in France: the same language, with different words and dates. | [Locale](../../programming-terms/internationalization-and-localization/locale.md), [Localization](../../programming-terms/internationalization-and-localization/localization.md) |
| Sorting and typing | Languages can sort the same list in different orders,<sup>9</sup> and people may type with a different keyboard. | [Collation](../../programming-terms/internationalization-and-localization/collation.md), [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) |
| The language picker | Serbian can appear twice, once for Cyrillic and once for Latin.<sup>10</sup> | [Autonym](autonym.md), [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) |
| Sound and video | A [sign language](sign-language.md), or a language that is not usually written, may need video or audio in place of text. | [Accessibility](../../design-terms/design-systems/accessibility.md) |

The work that prepares a product for all of this is called [internationalization](../../programming-terms/internationalization-and-localization/internationalization.md), and that page explains how to do it. To see what one language needs, follow the steps in [Trace a language's requirements](#trace-a-languages-requirements).

#### One language, several regions

The same language can change from one place to another. A code such as `fr-CA` names the language first and the region second.

| Code | Short date for December 26, 2026 | A word that changes |
| --- | --- | --- |
| `fr-CA`, French in Canada | 2026-12-26<sup>11</sup> | "fin de semaine", though "week-end" is used too<sup>12</sup> |
| `fr-FR`, French in France | 26/12/2026<sup>13</sup> | "week-end"<sup>14</sup> |
| `en-CA`, English in Canada | 2026-12-26<sup>15</sup> | "colour"<sup>16</sup> |
| `en-GB`, English in the United Kingdom | 26/12/2026<sup>17</sup> | "colour"<sup>18</sup> |
| `en-US`, English in the United States | 12/26/26<sup>19</sup> | "color" |

These dates are what software shows by default, and people in one place do not all write the same way. A region changes the words inside components, and the dates, numbers and prices they show. When both regions use the same script, the fonts and the layout can usually stay. That is not always so: Punjabi is written in the Gurmukhi script in India, from left to right, and in a form of the [Arabic script](../writing-systems-and-scripts/arabic-script.md) in Pakistan, from right to left.<sup>20</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Let a component grow, and let its text wrap onto another line. | Set a fixed width or height that only fits the first language. |
| Name spacing and sides by the start and end of the text, so one component can work in both directions. | Name them left and right. |
| Test each component with real text in every language you support. | Change the font and call the language supported. |
| Store the language, the script and the region separately, because each can change without the others. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), such as `sr-Cyrl` for Serbian in Cyrillic, can hold all three. Use codes from [ISO 639-3](iso-639-3.md) when a language has no two-letter code. | Use a language's name as its ID. The same name is sometimes used for different languages.<sup>21</sup> |
| Let people choose their language and their region in two separate settings. | Choose a language for them from the country they are in, or use a flag for it. A flag represents a country.<sup>22</sup> |
| Say in the code which language each page is in. The accessibility standard WCAG 2.2 requires this at Level A.<sup>23</sup> It also requires it for a passage in another language, at Level AA.<sup>24</sup> | Leave a screen reader, software that reads a page aloud, to guess the language. |

The WCAG row is a requirement. The other rows are advice.

### Common mistake

Building the list of languages from a list of countries. Many countries share a language, and many have more than one official language.<sup>25</sup> In Canada, the territory of Nunavut alone has three: Inuktut, English and French.<sup>26</sup> A list made this way repeats some languages and leaves others out.

Start from the languages your readers use. Then add a region where the words or the formats are different, such as `fr-CA` for Canada and `fr-FR` for France.

### Trace a language's requirements

Start with one language and follow it through the glossary. Each step adds requirements to your list, or a question to ask. This example follows Thai.

| Step | Where to look | What you find for Thai |
| --- | --- | --- |
| 1. Find the script. | The table of languages below | [Thai](../writing-systems-and-scripts/thai-script.md), written left to right |
| 2. Read what the script needs. | On the script page, the table of rules and digital use considerations. Its last column says what each rule means for a design system. | Marks above and below the consonants need a larger line height. Words have no spaces between them, so software needs a dictionary to break a line. |
| 3. Ask what the language needs. | [Orthography](../writing-systems-and-scripts/orthography.md) lists what to ask about: spelling, capital letters, punctuation and numbers. The glossary does not hold these rules for every language. | Several languages use the Thai script. Ask people who read Thai, and look the language up in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data. |
| 4. Ask what the region needs. | [Locale](../../programming-terms/internationalization-and-localization/locale.md) explains the code for a language and a place, and what it changes: dates, numbers and prices. CLDR has these details for many of them, so check that yours is there. | The code is `th-TH`, for Thai in Thailand. |
| 5. Take the list to your design system. | The table under "Why it matters in design systems" above | A line height for Thai in your tokens, a font with every mark, design tools that place those marks correctly, and components that can grow taller. |

Two languages can share a script and still need different things. Urdu uses the Arabic script, with extra letters and with digits that differ from the Arabic ones, so look for your language by name on the script page. When a language has more than one script, ask which one your readers use, and do step 2 for each script you support. Finish by testing real text in real components with people who read the language.

#### Languages to start from

The languages that the glossary's [script](../writing-systems-and-scripts/script.md) pages name are listed below; the list grows as new scripts are added. Many more languages use these scripts, and some languages here can also be written in other scripts. Select a linked term to navigate to its glossary page.

| Language | Script | Text direction |
| --- | --- | --- |
| Ainu | [Katakana](../writing-systems-and-scripts/katakana.md) | Left to right, or top to bottom |
| Amharic, Ge'ez, Tigre, Tigrinya | [Ethiopic](../writing-systems-and-scripts/ethiopic-script.md) | Left to right |
| Arabic, Kashmiri, Pashto, Persian, Sindhi, Urdu, Uyghur | [Arabic](../writing-systems-and-scripts/arabic-script.md) | Right to left |
| Armenian | [Armenian](../writing-systems-and-scripts/armenian-script.md) | Left to right |
| Assamese, Bengali (Bangla) | [Bengali-Assamese](../writing-systems-and-scripts/bengali-assamese.md) | Left to right |
| Badaga, Tamil | [Tamil](../writing-systems-and-scripts/tamil-script.md) | Left to right |
| Bulgarian, Russian, Serbian, Ukrainian | [Cyrillic](../writing-systems-and-scripts/cyrillic.md) | Left to right |
| Chinese | [Han characters](../writing-systems-and-scripts/han-characters.md) | Left to right, or top to bottom |
| Cree, Inuktitut, Ojibwe | [Canadian Aboriginal Syllabics](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) | Left to right |
| Dzongkha, Tibetan | [Tibetan](../writing-systems-and-scripts/tibetan-script.md) | Left to right |
| English, French, Spanish, Turkish, Vietnamese, Yoruba | [Latin](../writing-systems-and-scripts/latin-script.md) | Left to right |
| Georgian, Mingrelian, Svan | [Georgian](../writing-systems-and-scripts/georgian-script.md) | Left to right |
| Greek | [Greek](../writing-systems-and-scripts/greek-script.md) | Left to right |
| Hebrew, Ladino (Judezmo), Yiddish | [Hebrew](../writing-systems-and-scripts/hebrew-script.md) | Right to left |
| Hindi, Marathi, Nepali, Sanskrit | [Devanagari](../writing-systems-and-scripts/devanagari.md) | Left to right |
| Ho | [Warang Citi](../writing-systems-and-scripts/warang-citi.md) | Left to right |
| Japanese | [Han characters](../writing-systems-and-scripts/han-characters.md), [Hiragana](../writing-systems-and-scripts/hiragana.md), [Katakana](../writing-systems-and-scripts/katakana.md) | Left to right, or top to bottom |
| Korean | [Hangul](../writing-systems-and-scripts/hangul.md), [Han characters](../writing-systems-and-scripts/han-characters.md) | Left to right, or top to bottom |
| Kuy, Lanna Tai, Pali, Thai | [Thai](../writing-systems-and-scripts/thai-script.md) | Left to right |
| Mongolian | [Cyrillic](../writing-systems-and-scripts/cyrillic.md), [Mongolian (traditional)](../writing-systems-and-scripts/mongolian-script.md) | Left to right in Cyrillic, top to bottom in the traditional script |
| Santali | [Ol Chiki](../writing-systems-and-scripts/ol-chiki.md) | Left to right |
| Sylheti | [Syloti Nagri](../writing-systems-and-scripts/syloti-nagri.md) | Left to right |
| Wancho | [Wancho](../writing-systems-and-scripts/wancho-script.md) | Left to right |

Some languages are the example on another page:

* **American Sign Language and British Sign Language:** [Sign language](sign-language.md)
* **Finnish and Turkish:** [Agglutinative language](agglutinative-language.md)
* **Haíɫzaqvḷa:** [Endangered language](endangered-language.md)
* **Haitian Creole and Michif:** [Creole](creole.md)
* **Nigerian Pidgin and Tok Pisin:** [Pidgin](pidgin.md)
* **Tłı̨chǫ:** [Exonym](exonym.md)

***

### Related terms and mentions

This page links to these terms, grouped by how they connect to language:

* **Kinds and groups of language:** [Dialect](dialect.md) · [Macrolanguage](macrolanguage.md) · [Language family](language-family.md) · [Sign language](sign-language.md) · [Agglutinative language](agglutinative-language.md) · [Creole](creole.md) · [Pidgin](pidgin.md) · [Endangered language](endangered-language.md)
* **How a language is written:** [Writing system](../writing-systems-and-scripts/writing-system.md) · [Script](../writing-systems-and-scripts/script.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Symbol](../writing-systems-and-scripts/symbol.md)
* **Scripts, each with the languages it writes:** [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md)
* **What another language changes in a layout:** [Text direction](../writing-systems-and-scripts/text-direction.md) · [Right-to-left](../writing-systems-and-scripts/right-to-left.md) · [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md) · [Component](../../design-terms/component.md) · [Variant](../../design-terms/design-systems/variant.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Line height](../../design-terms/typography/line-height.md)
* **What it changes in fonts and tokens:** [Typeface](../../programming-terms/fonts/typeface.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Theme](../../design-terms/theme.md) · [Design token](../../design-terms/design-token.md)
* **Names, regions and formats:** [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Autonym](autonym.md) · [Exonym](exonym.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [ISO 639-3](iso-639-3.md)
* **What it connects to across the system:** [Design system](../../design-terms/design-system.md) · [Accessibility](../../design-terms/design-systems/accessibility.md)

This page is part of [Language & linguistics](./).

<details>

<summary>Backlinks: 139 pages that link to Language</summary>

**Language and linguistic terms (20):** [Agglutinative language](agglutinative-language.md) · [Autonym](autonym.md) · [Creole](creole.md) · [Dialect](dialect.md) · [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [Exonym](exonym.md) · [Glottolog](glottolog.md) · [ISO 639-3](iso-639-3.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language family](language-family.md) · [Lexifier](lexifier.md) · [Macrolanguage](macrolanguage.md) · [Phoneme](phoneme.md) · [Pidgin](pidgin.md) · [Sign language](sign-language.md) · [SILICON](silicon.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Writing systems and script terms (51):** [Abjad](../writing-systems-and-scripts/abjad.md) · [Abugida](../writing-systems-and-scripts/abugida.md) · [Alphabet](../writing-systems-and-scripts/alphabet.md) · [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../writing-systems-and-scripts/cjk.md) · [Conjunct](../writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Featural script](../writing-systems-and-scripts/featural-alphabet.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [Ideographic](../writing-systems-and-scripts/ideographic.md) · [Joining](../writing-systems-and-scripts/joining.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Logographic](../writing-systems-and-scripts/logographic.md) · [Mark](../writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Nukta](../writing-systems-and-scripts/nukta.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Pictographic](../writing-systems-and-scripts/pictographic.md) · [Punctuation mark](../writing-systems-and-scripts/punctuation-mark.md) · [Reph](../writing-systems-and-scripts/reph.md) · [Right-to-left](../writing-systems-and-scripts/right-to-left.md) · [Script](../writing-systems-and-scripts/script.md) · [Script rules](../writing-systems-and-scripts/script-rules.md) · [Shirorekha](../writing-systems-and-scripts/shirorekha.md) · [Stacking script](../writing-systems-and-scripts/stacking-script.md) · [Syllabary](../writing-systems-and-scripts/syllabary.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../writing-systems-and-scripts/symbol.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Text direction](../writing-systems-and-scripts/text-direction.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Tone mark](../writing-systems-and-scripts/tone-mark.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md) · [Writing system](../writing-systems-and-scripts/writing-system.md)

**Internationalization and localization (13):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [ICU](../../programming-terms/internationalization-and-localization/icu.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Fonts (15):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Variable font](../../programming-terms/fonts/variable-font.md)

**Text in software and text shaping (14):** [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Code unit](../../programming-terms/text-in-software/code-unit.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Plane / Basic Multilingual Plane](../../programming-terms/text-in-software/plane-bmp.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-16](../../programming-terms/text-in-software/utf-16.md)

**Typography (11):** [Baseline](../../design-terms/typography/baseline.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

**Design systems and tokens (12):** [Accessibility](../../design-terms/design-systems/accessibility.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Figma variable](../../design-terms/figma-variable.md) · [Mode](../../design-terms/design-systems/mode.md) · [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Theme](../../design-terms/theme.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md) · [Variable collection](../../design-terms/design-systems/variable-collection.md) · [Variant](../../design-terms/design-systems/variant.md)

**Topic pages (3):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Reference sources](../../terms/reference-sources.md) · [Typography](../../terms/typography.md)

</details>

### Further reading

* Foundations: [What even is language? (Essentials of Linguistics)](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
* Foundations: [ISO 639-3: Scope of denotation](https://iso639-3.sil.org/about/scope)

### Sources

1. "some shared system that allows us to understand each other’s ideas through language. This shared system is what many linguists call the mental grammar" - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
2. "language that is spoken, written or signed (through visual or tactile means) to communicate with humans" - Definition of human language, Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-human-language-s](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-human-language-s)
3. "There is no one definition of “language” that is agreed upon by all and appropriate for all purposes. As a result, there can be disagreement, even among speakers or linguistic experts, as to whether two varieties represent dialects of a single language or two distinct languages." - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
4. "Signed languages like ASL and LSQ, for example, don’t have written forms." - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
5. "Mongolian, for example, presently uses two different writing systems: the Cyrillic alphabet and traditional Mongolian script" - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
6. Table row "French consultations 2.6", beside "English views 1" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
7. "There are numerous scripts which require much more height than Latin text, including Arabic (especially in Nastaliq fonts), Chinese, Devanagari (used for Hindi), Japanese, Korean, Tibetan, etc." - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
8. "The Arabic script is used for writing the Arabic language and has been extended to represent a number of other languages, such as Persian, Urdu, Pashto, Sindhi, and Uyghur" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
9. "Collation varies according to language and culture: Germans, French and Swedes sort the same characters differently" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
10. "Script names may thus be used to disambiguate the written forms of languages, such as when listing in a menu." - Script Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/script-names](https://cldr.unicode.org/translation/displaynames/script-names)
11. "y-MM-dd" - Short date pattern, Canadian French (`fr_CA.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/fr_CA.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/fr_CA.xml)
12. "Terme privilégié : fin de semaine n. f. Québec/Canada" - fin de semaine, Office québécois de la langue française [https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine](https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine)
13. "dd/MM/y" - Short date pattern, French (`fr.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml)
14. "En français européen, l'emprunt intégral à l'anglais week-end est accepté, et son usage est généralisé depuis le début des années 1920" - fin de semaine, Office québécois de la langue française [https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine](https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine)
15. "y-MM-dd" - Short date pattern, Canadian English (`en_CA.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/en_CA.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/en_CA.xml)
16. "Canadian style is -our not -or" - Spelling, Editorial Style Guide, Saint Mary's University, Halifax [https://www.smu.ca/styleguide/spelling/](https://www.smu.ca/styleguide/spelling/)
17. "dd/MM/y" - Short date pattern, world English, which `en_GB.xml` follows (`en_001.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/en_001.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/en_001.xml)
18. "UK (US color)" - Cambridge Dictionary: colour [https://dictionary.cambridge.org/dictionary/english/colour](https://dictionary.cambridge.org/dictionary/english/colour)
19. "M/d/yy" - Short date pattern, American English (`en.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/en.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/en.xml)
20. "The Gurmukhi script ( ਗੁਰਮੁਖੀ ) is used in the Punjab in India, where it is the official script of the Punjabi language." ... "Muslim speakers of Punjabi in Pakistan use a Persian version of the Arabic script (called shahmukhi)." ... "Gurmukhi script runs left to right in horizontal lines." - Gurmukhi/Punjabi Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/guru/pa.html](https://r12a.github.io/scripts/guru/pa.html)
21. "There are many other cases where the same name is used for different languages" - Picking the Right Language Identifier, Unicode CLDR [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
22. "Flags represent countries, not languages." - Indicating the language of a link destination, W3C [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
23. "The default human language of each web page can be programmatically determined." - Success Criterion 3.1.1 Language of Page (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page)
24. "The human language of each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
25. "Numerous countries use the same language as another country, and numerous countries have more than one official language." - Indicating the language of a link destination, W3C [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
26. "The Official Languages Act of Nunavut recognizes three official languages: Inuktut (Inuktitut and Inuinnaqtun), English, and French." - Office of the Languages Commissioner of Nunavut [https://langcom.nu.ca/](https://langcom.nu.ca/)
