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
updated: 2027-01-02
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

A language is a system of words and grammar that a community uses to communicate by speaking or signing, and often by writing too.<sup>1</sup> <sup>2</sup>

For example, Punjabi, Yoruba and American Sign Language are all languages. No single definition says where one language ends and the next begins.<sup>3</sup>

A language does not need writing to be complete. American Sign Language has no standard written form.<sup>4</sup> When a language is written, the writing is a separate layer, called the [writing system](../writing-systems-and-scripts/writing-system.md). It has two parts. The [script](../writing-systems-and-scripts/script.md) is a set of [symbols](../writing-systems-and-scripts/symbol.md), marks and rules. The [orthography](../writing-systems-and-scripts/orthography.md) is the rules a community sets for using that script in their language. The writing can change while the language stays the same. Mongolian is written in two different scripts today.<sup>5</sup>

These terms sit close to language:

| What you want to name | Term | Example |
| --- | --- | --- |
| A variety of a language that one group of people uses | [Dialect](dialect.md) | British English |
| Several close languages that also count as one for some uses | [Macrolanguage](macrolanguage.md) | Arabic, which includes Egyptian Arabic |
| Languages that developed from the same earlier language | [Language family](language-family.md) | Indo-European, which includes Hindi and Spanish |
| A code for a language and a location, which tells software how to write dates and numbers | [Locale](../../programming-terms/internationalization-and-localization/locale.md) | `en-CA`, English in Canada |

"Design language" (a shared visual style) and "programming language" (a language for writing the code that instructs a computer) are other uses of the word.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a language is part of content, what people read, hear or watch in your product, and is related to the layout of your pages and, when the language is written, to its writing system. Supporting several languages is not as simple as choosing a new [typeface](../../programming-terms/fonts/typeface.md). A language affects a design system most when you add that language, because each new language can change the layout, the length of the text, the formats and the words. When the new language uses the same script, you can often keep the same typeface, if its [fonts](../../programming-terms/fonts/font.md) have the [glyphs](../../programming-terms/fonts/glyph.md), the shapes, for every symbol and mark the new language uses. Checking for the glyphs is only the first step. The software also has to pick the right glyphs and place any marks well. The orthography of the new language can also change what the text needs: the stacked marks of Vietnamese need more [line height](../../design-terms/typography/line-height.md), and French uses other quotation marks than English does. Longer words and different formats can also break a layout. Adding a language with a different direction or script is often a much bigger job.

| What can change | For example | Learn more |
| --- | --- | --- |
| Layout and direction | English to Arabic: people read from right to left, so most of the page is mirrored and your team has to flip arrows that mean next or back.<sup>6</sup> One line can mix both directions. Developers also have to set the direction, because the language code does not do it. | [Text direction](../writing-systems-and-scripts/text-direction.md), [Right-to-left](../writing-systems-and-scripts/right-to-left.md), [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md), [Arabic script](../writing-systems-and-scripts/arabic-script.md) |
| Components | One [component](../../design-terms/component.md) can often work in both directions. When the Arabic layout has to be truly different, that component needs a separate variant. | [Variant](../../design-terms/design-systems/variant.md) |
| Text length | English to French: the label "views" becomes "consultations", more than twice as long.<sup>7</sup> A button or tab with a fixed width no longer fits its text. | [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md), [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) |
| Text height | English to Arabic or Tibetan: text in both needs more height than text in the [Latin script](../writing-systems-and-scripts/latin-script.md),<sup>8</sup> so a row with a fixed height can cut off the text. | [Line height](../../design-terms/typography/line-height.md) |
| Fonts | Arabic to Urdu: the Arabic script was extended for Urdu,<sup>9</sup> so a font made for Arabic may not have every letter. | [Font](../../programming-terms/fonts/font.md), [Font coverage](../../programming-terms/fonts/font-coverage.md), [Fallback font](../../programming-terms/fonts/fallback-font.md), [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) |
| Tokens and themes | The typeface and the line height can differ for each language or script. Keep them in tokens, so that a theme can change them. | [Theme](../../design-terms/theme.md), [Design token](../../design-terms/design-token.md) |
| Words and formats | French in Canada and in France: the same language, with different words and dates. | [Locale](../../programming-terms/internationalization-and-localization/locale.md), [Localization](../../programming-terms/internationalization-and-localization/localization.md) |
| Sorting and typing | The same list can be sorted in a different order in another language,<sup>10</sup> and people may type with a different keyboard. | [Collation](../../programming-terms/internationalization-and-localization/collation.md), [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) |
| The language picker | Serbian can appear twice, once for Cyrillic and once for Latin.<sup>11</sup> | [Autonym](autonym.md), [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) |
| Sound and video | In place of text, a [sign language](sign-language.md) may need video, and a spoken language that is not usually written may need audio or video. | [Accessibility](../../design-terms/design-systems/accessibility.md) |

The work that prepares a product for all of this is called [internationalization](../../programming-terms/internationalization-and-localization/internationalization.md), and that page explains how to do it. When the words are translated, test them with people who read the language, because every word can be correct and the message can still be wrong, as the page on [localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) shows. To see what one language needs, follow the steps in [Trace a language's requirements](#trace-a-languages-requirements).

#### One language, several regions

In the same language, the words can change from one place to another, and so can the way people write dates, numbers and prices. A code such as `fr-CA` names the language first and the region second. Sometimes the script changes too. Punjabi is written in the Gurmukhi script in India, from left to right, and in a form of the [Arabic script](../writing-systems-and-scripts/arabic-script.md) in Pakistan, from right to left.<sup>12</sup>

The dates in this table are what software shows by default, and people in one place do not all write dates the same way.

| Code | Short date for December 26, 2026 | A word that changes |
| --- | --- | --- |
| `fr-CA`, French in Canada | 2026-12-26<sup>13</sup> | "fin de semaine", though "week-end" is used too<sup>14</sup> |
| `fr-FR`, French in France | 26/12/2026<sup>15</sup> | "week-end"<sup>16</sup> |
| `en-CA`, English in Canada | 2026-12-26<sup>17</sup> | "colour"<sup>18</sup> |
| `en-GB`, English in the United Kingdom | 26/12/2026<sup>19</sup> | "colour"<sup>20</sup> |
| `en-US`, English in the United States | 12/26/26<sup>21</sup> | "color" |

### Do and don't

| Do | Don't |
| --- | --- |
| Let a component grow, and let its text wrap onto another line. | Set a fixed width or height that only fits the first language. |
| Set spacing and position by the start and end of the text, so one component can work in both directions. | Set them by left and right. |
| Test each component with real text in every language you support. | Change the font and call the language supported. |
| Store the language, the script and the region separately, because each can change without the others. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), such as `zh-Hant-HK` for Chinese in Traditional characters as used in Hong Kong, can hold all three. Use codes from [ISO 639-3](iso-639.md) when a language has no two-letter code. | Use a language's name as its ID. The same name is sometimes used for different languages.<sup>22</sup> |
| Let people choose their language and their region in two separate settings. | Choose a language for them from the country they are in, or use a flag for a language. A flag represents a country.<sup>23</sup> |
| Say in the code which language each page is in. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires this at Level A.<sup>24</sup> It also requires it for a passage in another language, at Level AA.<sup>25</sup> | Leave a screen reader, software that reads a page aloud, to guess the language. |

### Common mistake

Building the list of languages from a list of countries. Many countries share a language, and many have more than one official language.<sup>26</sup> In Canada, the territory of Nunavut alone has three: Inuktut, English and French.<sup>27</sup> A list made this way repeats some languages and leaves others out.

Start from the languages your readers use. Then add a region where the words or the formats are different, such as `fr-CA` for Canada and `fr-FR` for France.

### Trace a language's requirements

Start with one language and follow it through the glossary. Each step adds requirements to your list, or a question to ask. This example follows Thai.

| Step | Where to look | What you find for Thai |
| --- | --- | --- |
| 1. Find the script. | The table of languages below. If your language is not there, ask people who use it which script they read. | [Thai](../writing-systems-and-scripts/thai-script.md), written left to right |
| 2. Read what the script needs. | On the script page, the table of rules and digital use considerations. Its last column says what each rule means for a design system. | Marks above and below the consonants need a larger [line height](../../design-terms/typography/line-height.md). Words have no spaces between them, so software needs a dictionary to break a line. |
| 3. Ask what the language needs. | [Orthography](../writing-systems-and-scripts/orthography.md) lists what to ask about: spelling, capital letters, punctuation and numbers. The glossary does not hold these rules for every language. | Several languages use the Thai script. Ask people who read Thai, and look the language up in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data. |
| 4. Ask what the region needs. | [Locale](../../programming-terms/internationalization-and-localization/locale.md) explains the code for a language and a place, and what it changes: how dates, numbers and prices are written. CLDR has these details for many locales, so check that yours is there. | The code is `th-TH`, for Thai in Thailand. |
| 5. Take the list to your design system. | The table under "[Why it matters in design systems](#why-it-matters-in-design-systems)" above | A line height for Thai in your tokens, a font with glyphs for every symbol and mark, design tools that place those marks correctly, and components that can grow taller. |

Two languages can share a script and still need different things. Urdu uses the Arabic script, with extra letters and with [digits](../writing-systems-and-scripts/digit.md) that differ from those used in Arabic, so look for your language by name on the script page. When a language has more than one script, ask which one your readers use, and do step 2 for each script you support. Finish by testing real text in real components with people who read the language.

#### Languages to start from

The languages that the glossary's [script](../writing-systems-and-scripts/script.md) pages name are listed below; the list grows as new script pages are added. Many more languages use these scripts, and some languages here can also be written in other scripts. Select a linked term to navigate to its glossary page.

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

## References

### Related terms and mentions

<details>

<summary>To name what you have: is it one language, a form of one, or a group? (3)</summary>

* [Dialect](dialect.md): a form of a language that one group of people uses. When you offer more than one dialect of a language, name each of them, as in "French (Canada)" and "French (France)"
* [Language family](language-family.md): a group of languages that developed from the same earlier one. One family can use many scripts, so check fonts and layout language by language
* [Macrolanguage](macrolanguage.md): a group of close languages with one code for the whole group, such as Chinese. "Chinese" on a video does not say whether people will hear Mandarin or Cantonese

</details>

<details>

<summary>To list languages in a language picker: what do you call each one, which code goes with it, and in what order? (7)</summary>

* [Autonym](autonym.md): the name people use for their own language. Show it in the picker, as in 日本語, because a reader may not be able to read the rest of the page
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of data about languages. It has the names of many languages, but ask speakers when a name is missing or looks wrong
* [Collation](../../programming-terms/internationalization-and-localization/collation.md): the rules for putting text in order. "A to Z" does not say where names in other scripts go, so decide on the order and write it down
* [Exonym](exonym.md): the name outsiders use for a language, such as "German" for "Deutsch". In a form that asks which languages somebody speaks, show the names in the language of the page
* [ISO 639](iso-639.md): the standard for language codes. In your data, use a code and not a name as the ID, because two languages can have the same name. A web page needs the language tag, such as `fr` and not `fra`
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Give each name in the picker its own tag, so that a screen reader can change its pronunciation
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place, such as `fr-CA`. Let people choose the two separately, because somebody can read one language and use the date format of another place

</details>

<details>

<summary>To learn about a language you are adding: who uses it, and where can you find out more? (6)</summary>

* [Endangered language](endangered-language.md): a language at risk of falling out of use. A small number of speakers is not a reason to leave it out, so ask the community what it wants to do in its language
* [Ethnologue](ethnologue.md): a catalogue of living languages, with the number of speakers. Check who a number counts, and compare it with a second source
* [Glottolog](glottolog.md): a free catalogue of languages, dialects and families. It lists grammars and dictionaries, which help when nobody on your team knows the language
* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first, as children. Ask them which language they want to read, because it may be another one
* [L2 speakers (second language)](l2-speakers.md): the people who learned a language after their first. Swahili has more of them than first-language speakers, so a count that leaves them out can mislead you
* [SILICON](silicon.md): an initiative at Stanford University for languages that devices do not fully support. Look at its projects when a language has no good font or keyboard

</details>

<details>

<summary>To plan for a kind of language: what does it change in your product? (4)</summary>

* [Agglutinative language](agglutinative-language.md): a language that builds words by adding small parts, such as Turkish or Finnish. One long word may not wrap onto a second line, so test buttons and tabs with real text
* [Creole](creole.md): a language that formed when groups came into contact, and that became a community's native language. A product that supports Haitian Creole needs separate text for it, with the code `ht`, because French text does not replace that text
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. Nigerian Pidgin has its own code, `pcm`, so do not label its text as English
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. Captions do not replace it, because written text is often in a second language for people who sign

</details>

<details>

<summary>To see how a language is written: which parts are shared with other languages, and which belong to this one? (5)</summary>

* [Digit](../writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Two languages in one script can use different digits, so ask readers of each one
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. A font can have the glyphs for every symbol and mark while the spelling, the punctuation or, in some scripts, the capitals are still wrong
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Serbian is written in two, so the name of a language does not always say which script to show
* [Symbol](../writing-systems-and-scripts/symbol.md): one visual element of a script. Two languages can share a script and need different symbols, as Urdu needs letters that Arabic does not
* [Writing system](../writing-systems-and-scripts/writing-system.md): a script together with the orthography of one language. Check both, because supporting the script is not the same as supporting the language

</details>

<details>

<summary>To add a language written right to left or top to bottom: what changes? (6)</summary>

* [Arabic script](../writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. Urdu and Persian use letters that Arabic does not, so check them even when you support Arabic already
* [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md): right-to-left and left-to-right text in one line, such as a brand name in Latin letters in an Arabic sentence. Test components with both, because names, prices and web addresses bring the two together
* [Hebrew script](../writing-systems-and-scripts/hebrew-script.md): used to write Hebrew, Yiddish and Ladino, from right to left. Its letters do not connect, but software still has to place the marks, so test them in every tool you use
* [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md): used to write Mongolian in columns, from top to bottom. A layout made for horizontal lines cannot simply be reused
* [Right-to-left](../writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. Most of the layout is mirrored, and developers have to set the direction, because naming the language in the code does not do it
* [Text direction](../writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Adding a language is often a much bigger job when it has a new direction or a new script

</details>

<details>

<summary>To add a language written in an alphabet that runs left to right: which letters, capitals and marks does it need? (8)</summary>

* [Armenian script](../writing-systems-and-scripts/armenian-script.md): used to write Armenian. Its question mark sits above a vowel and can be cut off, so test the line height with real questions
* [Cyrillic script](../writing-systems-and-scripts/cyrillic.md): used to write Russian, Ukrainian, Serbian and many other languages. "Supports Cyrillic" does not say that a font has the shapes Serbian or Bulgarian readers expect
* [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md): used to write Georgian, Mingrelian and Svan. A Georgian sentence does not start with a capital, so do not add capitals the way English does
* [Greek script](../writing-systems-and-scripts/greek-script.md): used to write Greek. Most accents disappear when a word is set in all capitals, so keep the original text and do not store only the capitals
* [Latin script](../writing-systems-and-scripts/latin-script.md): used to write English, French, Vietnamese and many other languages. A font or a line height that works for English can fail for Vietnamese, which can put two marks on one letter
* [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md): used to write Santali. People may be able to read the script in your product and still not type it, so ask which keyboard they use
* [Wancho script](../writing-systems-and-scripts/wancho-script.md): used to write Wancho. Check that the font and the keyboard have the tone marks, not only the letters
* [Warang Citi script](../writing-systems-and-scripts/warang-citi.md): used to write Ho. It has capital and small letters, so check that the font and the keyboard have both

</details>

<details>

<summary>To add a language whose marks go around the consonants: will each mark be in the right place, and will it fit? (6)</summary>

* [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md): used to write Bengali and Assamese. The two need some different letters, so a font tested only with Bengali may not be ready for Assamese
* [Devanagari script](../writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi, Nepali and other languages. A font can have a shape for every character and still not join the consonants that should merge, so test real words
* [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md): used to write Sylheti, which can be written in other scripts too. Ask which one the community uses before you choose a font
* [Tamil script](../writing-systems-and-scripts/tamil-script.md): used to write Tamil and Badaga. Some vowel marks go on the left of the consonant or on both sides, so test with real words and not only single symbols
* [Thai script](../writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. It needs taller lines than Latin, and it has no spaces between words, so software needs a dictionary to break a line
* [Tibetan script](../writing-systems-and-scripts/tibetan-script.md): used to write Tibetan and Dzongkha. Consonants stack on top of each other, so a row with a fixed height can cut them off

</details>

<details>

<summary>To add a language whose symbols or blocks stand for syllables or words: does the font have every one? (6)</summary>

* [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md): used to write Cree, Inuktitut, Ojibwe and other languages. A font can have the common Cree set and miss symbols that another language needs
* [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md): used to write Amharic, Tigrinya and other languages. A font needs hundreds of shapes, so one with only part of the set leaves out real syllables
* [Han characters script](../writing-systems-and-scripts/han-characters.md): used to write Chinese and, in part, Japanese and Korean. Readers of each language expect some shapes to be drawn differently, so choose the font for the language, not only for the script
* [Hangul script](../writing-systems-and-scripts/hangul.md): used to write Korean. Its letters are grouped into square blocks, one for each syllable, so check that the font has whole blocks and not only single letters
* [Hiragana script](../writing-systems-and-scripts/hiragana.md): one of the scripts used to write Japanese. It shares a line with katakana and Han characters, so choose a font that has all three
* [Katakana script](../writing-systems-and-scripts/katakana.md): one of the scripts used to write Japanese, often for words from other languages. Ainu can be written with an extended set of katakana symbols, so check the font for those too

</details>

<details>

<summary>To choose a font: does it have everything the language needs? (6)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font used when the main one has no shape for a character. Choose one for each script you support, or the device chooses for you
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. One made for Arabic may not have every letter that Urdu needs
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for each language, because "supports Latin" does not mean that the Vietnamese letters are there
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When no available font has one, people see an empty box, so check that your font has a shape for every symbol and mark
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. When every symbol and mark appears and the text still looks wrong, look here
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has no shapes for Thai or Arabic, so choose another typeface for each of those scripts that looks good beside it

</details>

<details>

<summary>To make components fit: what happens when the text gets longer, taller or changes direction? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Let it grow with its text, and set its spacing by the start and end of the text, not by left and right
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A value chosen for English can cut off text in Arabic, Thai or Vietnamese
* [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md): the growth in space that translated text needs. The shortest labels tend to grow the most, so check buttons and tabs first
* [Truncation](../../programming-terms/internationalization-and-localization/truncation.md): cutting text short to fit. Make it the last choice, because it hides words from the reader
* [Variant](../../design-terms/design-systems/variant.md): one version of a component. Give a component a separate variant for Arabic only when its layout has to be truly different

</details>

<details>

<summary>To get your product ready for other languages: what should be in place, and what comes after? (5)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. Say in the code which language each page is in, because WCAG 2.2, the web accessibility standard, requires it at Level A
* [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md): the design and development work that lets a product hold other languages. Do it before the second language is asked for, because reworking a finished product is harder and slower
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when somebody presses a key. For most of the world's languages, keyboards are missing or do not meet people's needs. Ask the people who write the language how they type, and test every text field that way
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to one language and place, once it is ready for that. It is more than translation, because dates, sorting, pictures and money can change too, and people who read the language have to test the result
* [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md): a test that swaps your text for a fake translation. It helps you find labels that may be cut off, but it does not show whether text in a real script fits or looks right

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write down what each language needs there, so that no product team has to find it out again
* [Design token](../../design-terms/design-token.md): saves one design decision, such as a line height, under one name. Keep the same name for every language, and let a theme change the value
* [Theme](../../design-terms/theme.md): a set of styling decisions for one context, such as a language. A theme can give the same token another typeface or line height

</details>

<details>

<summary>Backlinks: 152 pages that link to Language</summary>

**Language & linguistic terms (20):** [Agglutinative language](agglutinative-language.md) · [Autonym](autonym.md) · [Creole](creole.md) · [Dialect](dialect.md) · [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [Exonym](exonym.md) · [Glottolog](glottolog.md) · [ISO 639](iso-639.md) · [L1 speakers (first language)](l1-speakers.md) · [L2 speakers (second language)](l2-speakers.md) · [Language family](language-family.md) · [Lexifier](lexifier.md) · [Macrolanguage](macrolanguage.md) · [Phoneme](phoneme.md) · [Pidgin](pidgin.md) · [Sign language](sign-language.md) · [SILICON](silicon.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Writing systems & script terms (49):** [Abjad](../writing-systems-and-scripts/abjad.md) · [Abugida](../writing-systems-and-scripts/abugida.md) · [Alphabet](../writing-systems-and-scripts/alphabet.md) · [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Armenian script](../writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../writing-systems-and-scripts/bidirectional-text.md) · [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../writing-systems-and-scripts/cjk.md) · [Conjunct](../writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Digit](../writing-systems-and-scripts/digit.md) · [Ethiopic script](../writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../writing-systems-and-scripts/georgian-script.md) · [Greek script](../writing-systems-and-scripts/greek-script.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../writing-systems-and-scripts/hangul.md) · [Hebrew script](../writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../writing-systems-and-scripts/hiragana.md) · [Ideographic](../writing-systems-and-scripts/ideographic.md) · [Joining](../writing-systems-and-scripts/joining.md) · [Katakana script](../writing-systems-and-scripts/katakana.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Logographic](../writing-systems-and-scripts/logographic.md) · [Mark](../writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../writing-systems-and-scripts/mongolian-script.md) · [Nukta](../writing-systems-and-scripts/nukta.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Pictographic](../writing-systems-and-scripts/pictographic.md) · [Punctuation mark](../writing-systems-and-scripts/punctuation-mark.md) · [Reph](../writing-systems-and-scripts/reph.md) · [Right-to-left](../writing-systems-and-scripts/right-to-left.md) · [Script](../writing-systems-and-scripts/script.md) · [Script rules](../writing-systems-and-scripts/script-rules.md) · [Shirorekha](../writing-systems-and-scripts/shirorekha.md) · [Stacking script](../writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../writing-systems-and-scripts/symbol.md) · [Tamil script](../writing-systems-and-scripts/tamil-script.md) · [Text direction](../writing-systems-and-scripts/text-direction.md) · [Thai script](../writing-systems-and-scripts/thai-script.md) · [Tibetan script](../writing-systems-and-scripts/tibetan-script.md) · [Tone mark](../writing-systems-and-scripts/tone-mark.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md) · [Writing system](../writing-systems-and-scripts/writing-system.md)

**Typography (19):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (2):** [Design token](../../design-terms/design-token.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md)

**Design systems (7):** [Design system](../../design-terms/design-system.md) · [Figma variable](../../design-terms/figma-variable.md) · [Mode](../../design-terms/design-systems/mode.md) · [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Theme](../../design-terms/theme.md) · [Variable collection](../../design-terms/design-systems/variable-collection.md)

**Programming Terms (1):** [Script (programming)](../../programming-terms/script-programming.md)

**Font terms (19):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Variable font](../../programming-terms/fonts/variable-font.md)

**Internationalization & localization terms (13):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [ICU](../../programming-terms/internationalization-and-localization/icu.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (15):** [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Code unit](../../programming-terms/text-in-software/code-unit.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Plane / Basic Multilingual Plane](../../programming-terms/text-in-software/plane-bmp.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md) · [UTF-16](../../programming-terms/text-in-software/utf-16.md)

**Browse by topic (3):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Reference sources](../../terms/reference-sources.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [What even is language? (Essentials of Linguistics)](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
* Foundations: [ISO 639-3: Scope of denotation](https://iso639-3.sil.org/about/scope)

## Cited sources

1. "some shared system that allows us to understand each other’s ideas through language. This shared system is what many linguists call the mental grammar" - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
2. "language that is spoken, written or signed (through visual or tactile means) to communicate with humans" - Definition of human language, Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-human-language-s](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-human-language-s)
3. "There is no one definition of “language” that is agreed upon by all and appropriate for all purposes. As a result, there can be disagreement, even among speakers or linguistic experts, as to whether two varieties represent dialects of a single language or two distinct languages." - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
4. "Signed languages like ASL and LSQ, for example, don’t have written forms." - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
5. "Mongolian, for example, presently uses two different writing systems: the Cyrillic alphabet and traditional Mongolian script" - What even is language?, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/1-1-what-even-is-language/)
6. "the user interface for these languages should be mirrored to ensure the content is easy to understand" ... "Icons that communicate direction, like arrows, are mirrored" ... "What NOT to mirror" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
7. Table row "French consultations 2.6", beside "English views 1" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
8. "There are numerous scripts which require much more height than Latin text, including Arabic (especially in Nastaliq fonts), Chinese, Devanagari (used for Hindi), Japanese, Korean, Tibetan, etc." - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
9. "The Arabic script is used for writing the Arabic language and has been extended to represent a number of other languages, such as Persian, Urdu, Pashto, Sindhi, and Uyghur" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
10. "Collation varies according to language and culture: Germans, French and Swedes sort the same characters differently" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
11. "Script names may thus be used to disambiguate the written forms of languages, such as when listing in a menu." - Script Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/script-names](https://cldr.unicode.org/translation/displaynames/script-names)
12. "The Gurmukhi script ( ਗੁਰਮੁਖੀ ) is used in the Punjab in India, where it is the official script of the Punjabi language." ... "Muslim speakers of Punjabi in Pakistan use a Persian version of the Arabic script (called shahmukhi)." ... "Gurmukhi script runs left to right in horizontal lines." - Gurmukhi/Punjabi Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/guru/pa.html](https://r12a.github.io/scripts/guru/pa.html)
13. "y-MM-dd" - Short date pattern, Canadian French (`fr_CA.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/fr_CA.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/fr_CA.xml)
14. "Terme privilégié : fin de semaine n. f. Québec/Canada" - fin de semaine, Office québécois de la langue française [https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine](https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine)
15. "dd/MM/y" - Short date pattern, French (`fr.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml)
16. "En français européen, l'emprunt intégral à l'anglais week-end est accepté, et son usage est généralisé depuis le début des années 1920" - fin de semaine, Office québécois de la langue française [https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine](https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8361442/fin-de-semaine)
17. "y-MM-dd" - Short date pattern, Canadian English (`en_CA.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/en_CA.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/en_CA.xml)
18. "Canadian style is -our not -or" - Spelling, Editorial Style Guide, Saint Mary's University, Halifax [https://www.smu.ca/styleguide/spelling/](https://www.smu.ca/styleguide/spelling/)
19. "dd/MM/y" - Short date pattern, world English, which `en_GB.xml` follows (`en_001.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/en_001.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/en_001.xml)
20. "UK (US color)" - Cambridge Dictionary: colour [https://dictionary.cambridge.org/dictionary/english/colour](https://dictionary.cambridge.org/dictionary/english/colour)
21. "M/d/yy" - Short date pattern, American English (`en.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/en.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/en.xml)
22. "There are many other cases where the same name is used for different languages" - Picking the Right Language Identifier, Unicode CLDR [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
23. "Flags represent countries, not languages." - Indicating the language of a link destination, W3C [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
24. "The default human language of each web page can be programmatically determined." - Success Criterion 3.1.1 Language of Page (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page)
25. "The human language of each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
26. "Numerous countries use the same language as another country, and numerous countries have more than one official language." - Indicating the language of a link destination, W3C [https://www.w3.org/International/questions/qa-link-lang](https://www.w3.org/International/questions/qa-link-lang)
27. "The Official Languages Act of Nunavut recognizes three official languages: Inuktut (Inuktitut and Inuinnaqtun), English, and French." - Office of the Languages Commissioner of Nunavut [https://langcom.nu.ca/](https://langcom.nu.ca/)
