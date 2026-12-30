---
term: Language tag
slug: language-tag
aliases:
  - BCP 47 language tag
  - IETF language tag
keywords:
  - BCP 47 language tag
  - IETF language tag
level: foundational
depth: deep
summary: >-
  A language tag is a short code that labels a piece of text or other content
  with the language it is in.
related:
  - locale
  - iso-639
  - script
  - internationalization
child_of: internationalization
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: lang global attribute (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/lang
    type: code
  - title: Language tags in HTML and XML (W3C)
    url: https://www.w3.org/International/articles/language-tags/
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Language tag

## Definition

A language tag is a short code that labels a piece of text or other content with the language it is in.<sup>1</sup>

Language tags are one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other languages and places.<sup>2</sup>

The content does not have to be written. A language tag can also label speech or a [sign language](../../language-terms/linguistics/sign-language.md): `ase` is the tag for American Sign Language.<sup>3</sup>

The code is built from pieces separated by hyphens.<sup>4</sup> The first piece always names the [language](../../language-terms/linguistics/language.md).<sup>5</sup> Each piece after it narrows the meaning.<sup>6</sup> Two kinds of later piece matter most in design work. One names the [script](../../language-terms/writing-systems-and-scripts/script.md), the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) the text is written in, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) or [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md). The other names a region, for the version of the language used in one place.

### Why it matters in design systems

A person can usually tell what language a sentence is in by reading it. Software is in a weaker position, and with short text it has very little to go on: `chat` is a conversation in English and a cat in French. So a team adds a label to the text that says which language it is. On a web page the label is written into the page's code, in a setting called the `lang` attribute, and its value has to be a language tag, or be left empty to say that the language is not known.<sup>7</sup>

The label is not decoration. Software reads it and changes what it does with the text:

| What the reader notices       | What the software does with the tag                                                                                                                                                                                                                                                                                                                                                                                                  |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| The shapes of the characters  | [Chinese, Japanese and Korean](../../language-terms/writing-systems-and-scripts/cjk.md) share many [characters](../text-in-software/character.md), and a shared character is stored the same way whichever language it is in. Yet readers of each language expect it to be drawn a little differently.<sup>8</sup> Some browsers use the tag to choose a [font](../fonts/font.md) with the shapes that language expects.<sup>9</sup> |
| Words broken across two lines | Breaking a long word with a hyphen follows rules that differ by language, so a browser should only do it by itself when it knows the language of the text and has the rules for that language.<sup>10</sup>                                                                                                                                                                                                                                                              |
| Text read aloud               | A screen reader is software that reads the screen aloud, used by many people who are blind, and by some who find reading difficult. The tag tells it which language's pronunciation rules to load.<sup>11</sup>                                                                                                                                                                                                                                                               |
| Spelling                      | A spelling checker can check the text against the right language, or leave alone text in a language it does not know.<sup>12</sup>                                                                                                                                                                                                                                                                                                   |

The tag can also change the letter shapes inside one font. In the font Commissioner, the [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) letters в, г, д and т look different when the text is marked as Bulgarian, `bg`, than when it is marked as Russian, `ru`. Only some fonts hold such shapes.

<figure><img src="../../.gitbook/assets/language-code-changes-letter-shapes.png" alt="The Cyrillic letters в, г, д and т in two rows, and all four change. Marked as Russian, they look like small capital letters. Marked as Bulgarian, в is a tall letter with two loops, г is like a backwards s, д is like the Latin g, and т is like the Latin m."><figcaption><p>The same four letters in the same font, Commissioner, with two language codes. Tested in Chrome 159 and Firefox 162 on a Mac, December 2026.</p></figcaption></figure>

Leave the tag off, or leave the wrong one on, and each of these can go wrong quietly. The page still appears. But it may be read aloud with another language's pronunciation, drawn in shapes meant for another language, not hyphenated, or hyphenated by another language's rules.

A language tag is often confused with a [locale](locale.md). A locale is a short code for a language, and often a place, that software uses to look up how to write things such as dates and numbers. A language tag can serve as that code.<sup>13</sup> So one code can do two jobs. As a language tag it describes the text: this paragraph is in French. As a locale it describes the reader: this person expects dates the way they are written in Canada. A design has to get both right, and they are not always the same code.

### Examples

The tags below are built from one, two or three pieces.

| Tag          | Pieces                   | What it says                                                                                                                                                                                                                 |
| ------------ | ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fr`         | language                 | French<sup>14</sup>                                                                                                                                                                                                          |
| `ast`        | language                 | Asturian. The code has three letters because this language has no two-letter code.<sup>15</sup>                                                                                                                              |
| `fr-CA`      | language, region         | French as used in Canada<sup>16</sup>                                                                                                                                                                                        |
| `az-Latn`    | language, script         | Azerbaijani written in the Latin script. Azerbaijani can also be written in the [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or Cyrillic script, so the script is worth stating.<sup>17</sup> |
| `zh-Hant-HK` | language, script, region | Chinese in the Traditional form of its characters, as used in Hong Kong<sup>18</sup>                                                                                                                                         |

The order is fixed: language first, then script, then region.<sup>19</sup> The capital letters are a habit that makes tags easier to read, with the language in lower case, the script starting with a capital and the region in capitals, and they do not change the meaning.<sup>20</sup>

A longer tag is not a better one. The rule is to keep the tag as short as possible and to add a piece only when it separates this text from something else.<sup>21</sup> Japanese is `ja`, not `ja-JP`, unless it matters that this is the Japanese of Japan.

The pieces are not made up by each product. They are all listed in one public file, the IANA Language Subtag Registry.<sup>22</sup> A language gets its two-letter code if it has one, and a three-letter code if it does not.<sup>23</sup> Thousands of those three-letter codes come from a standard list of language codes called [ISO 639-3](../../language-terms/linguistics/iso-639.md).<sup>24</sup> This matters to a language community: a language with no two-letter code can still have a tag, and [CLDR](cldr.md), a shared collection of data about languages, asks for the language's code before it adds the language.<sup>25</sup> A new code from ISO 639-3 does not go into the registry by itself. A person, called the Language Subtag Reviewer, decides what to change there each time.<sup>26</sup>

### Common mistake

Using a region to stand in for a script. Chinese is written in two forms of its characters, called Simplified and Traditional. For years, people labelled Simplified text `zh-CN`, which means Chinese as spoken in China, even when the text came from Singapore.<sup>27</sup> A region says where a language is used. A script says which symbols it is written in. When the difference you care about is the writing, say so with a script piece: `zh-Hans` for Simplified and `zh-Hant` for Traditional.<sup>28</sup>

### In practice

* **Label the page, then label the exceptions.** Give the whole page one tag for its main language. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires this at Level A.<sup>29</sup> Then give a separate tag to any part in another language: a quoted phrase, the title of a book, each language's own name in a language picker.<sup>30</sup> WCAG 2.2 requires that at Level AA, with exceptions such as proper names and technical terms.<sup>31</sup>
* **Look the pieces up; do not guess them.** A language code and a country code can look alike and mean different things. `ja` is the language Japanese,<sup>32</sup> and `JP` is the region Japan.<sup>33</sup> Search the registry for the language by its English name and check that the entry you found is the right type.
* **Write the tag into the design.** When a [component](../../design-terms/component.md) shows text in more than one language, note the tag for each part in the [handoff](../../design-terms/design-systems/handoff.md), next to the font and the colour. A tag is easy to add while the content is being made and hard to add afterwards.<sup>34</sup>

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* BCP 47 language tag: the name on [MDN](https://developer.mozilla.org/en-US/docs/Glossary/BCP_47_language_tag), a reference site for web developers. BCP 47 is the standard that says how to write one

### Related terms and mentions

<details>

<summary>To write a tag: which pieces do you need? (6)</summary>

* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): a script used to write Russian, Serbian and many other languages. Serbian is written in the Latin script too, so `sr-Cyrl` says that this text is in Cyrillic
* [Language](../../language-terms/linguistics/language.md): the first piece of every tag names it. A language with no two-letter code can still have a tag, such as `ast` for Asturian
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a script used to write languages all over the world. English needs no piece for it, and Azerbaijani does, as in `az-Latn`, because people also write it in other scripts
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Add a piece for it when a language can be written in one script or another, as Serbian can. Japanese is only `ja`, although it mixes several scripts
* [Sign language](../../language-terms/linguistics/sign-language.md): a language that uses the hands, arms, face and body. A film can have a tag too: `ase` says that it is in American Sign Language
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. To say which form of the Chinese characters a text uses, write `zh-Hans` or `zh-Hant`, because a region such as `CN` does not say it

</details>

<details>

<summary>To know what a tag does: what changes with it, and what does not? (5)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. Without a tag, a screen reader can read French aloud as if it were English. WCAG 2.2, the web accessibility standard, requires a tag for each page at Level A
* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. The tag alone does not set that direction, so a developer has to set it as well
* [Character](../text-in-software/character.md): the basic unit of text that software stores. Chinese and Japanese share many. When a name has only shared ones, software cannot tell from them which of the two languages it is in, so give it a tag
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Readers of each expect some shared characters to be drawn differently, and the tag is how you ask for the right shapes
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Some browsers use the tag to choose one, so a wrong tag can bring shapes made for another language

</details>

<details>

<summary>To put tags into a design: which text needs its own tag, and who adds it? (3)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. In a language picker each of these names needs its own tag, because each one is in a different language
* [Component](../../design-terms/component.md): a reusable piece of an interface. If it can show two languages at once, it needs a place for a tag on each part, not only one for the whole
* [Handoff](../../design-terms/design-systems/handoff.md): when a design goes to the people who will build it. Write the tag beside each text in another language, because a developer may not recognize the language

</details>

<details>

<summary>To tell it apart from other codes: which one do you need? (3)</summary>

* [CLDR](cldr.md): a shared collection of data about languages, such as how each one writes a date. Before a new language can be added to it, somebody has to supply the language's correct code
* [ISO 639](../../language-terms/linguistics/iso-639.md): the standard for language codes. A tag uses the two-letter code when there is one, so French is `fr` in a tag and not `fra`
* [Locale](locale.md): a code that says which habits a reader expects, such as how to write a date. It can look the same as a tag, and a page in French can still have a reader who uses Canadian dates

</details>

<details>

<summary>Backlinks: 27 pages that link to Language tag</summary>

**Internationalization & localization terms (3):** [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Text expansion](text-expansion.md)

**Writing systems & script terms (2):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md)

**Language & linguistic terms (13):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Dialect](../../language-terms/linguistics/dialect.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [Sign language](../../language-terms/linguistics/sign-language.md)

**Typography (1):** [Letter spacing](../../design-terms/typography/letter-spacing.md)

**Design systems (1):** [Accessibility](../../design-terms/design-systems/accessibility.md)

**Font terms (6):** [Fallback font](../fonts/fallback-font.md) · [Faux bold](../fonts/faux-bold.md) · [Faux italic](../fonts/faux-italic.md) · [Glyph](../fonts/glyph.md) · [Noto fonts](../fonts/noto-fonts.md) · [SIL fonts](../fonts/sil.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [lang global attribute (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/lang)
* Foundations: [Language tags in HTML and XML (W3C)](https://www.w3.org/International/articles/language-tags/)

## Cited sources

1. "Language tags are used to help identify languages, whether spoken, written, signed, or otherwise signaled, for the purpose of communication" - RFC 5646: Tags for Identifying Languages, section 2 [https://www.rfc-editor.org/rfc/rfc5646](https://www.rfc-editor.org/rfc/rfc5646)
2. "Providing support for features that may not be used until localization occurs. For example, adding markup in your DTD to support bidirectional text, or for identifying language" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
3. "Type: language Subtag: ase Description: American Sign Language" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
4. "distinguished and separated from other subtags in a tag by a hyphen" - RFC 5646: Tags for Identifying Languages, section 2.1 [https://www.rfc-editor.org/rfc/rfc5646](https://www.rfc-editor.org/rfc/rfc5646)
5. "All language tags must begin with a primary language subtag" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
6. "each of which refines or narrows the range of language identified by the overall tag" - RFC 5646: Tags for Identifying Languages, section 2.1 [https://www.rfc-editor.org/rfc/rfc5646](https://www.rfc-editor.org/rfc/rfc5646)
7. "Its value must be a valid BCP 47 language tag, or the empty string. Setting the attribute to the empty string indicates that the primary language is unknown" - HTML Standard, WHATWG: The lang and xml:lang attributes [https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes](https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes)
8. "text in Simplified Chinese, Traditional Chinese, Japanese, and Korean languages may share the same code point for an ideographic character, but speakers of these languages expect the glyphs used to vary in small details from language to language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
9. "some browsers automatically assign appropriate fonts according to the language of the content" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
10. "The UA must therefore only automatically hyphenate text for which the content language is known and for which it has an appropriate hyphenation resource" - CSS Text Module Level 3, W3C [https://www.w3.org/TR/css-text-3/#hyphens-property](https://www.w3.org/TR/css-text-3/#hyphens-property)
11. "Screen readers can load the correct pronunciation rules" - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
12. "Authoring tools can adapt spelling and grammar checking based on the language of the content, or ignore content that is not in the language of the spelling checker" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
13. "An identifier (such as a language tag) for a set of international preferences" - Internationalization Glossary, W3C: Locale [https://www.w3.org/TR/i18n-glossary/](https://www.w3.org/TR/i18n-glossary/)
14. "Type: language Subtag: fr Description: French" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
15. "ast (Asturian - no two-letter code exists for Asturian in the ISO lists)" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
16. "to create a tag fr-CA (French as used in Canada)" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
17. "az-Latn (Azerbaijani, written in Latin script - since Azerbaijani can also be written using the Arabic or Cyrillic script)" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
18. "zh-Hant-HK (Traditional Chinese as used in Hong Kong)" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
19. "Only one region subtag can appear in a language tag, and it must appear after the language subtag and any extlang and script subtags" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
20. "language tags are lower case, alphabetic region subtags are upper case, and script subtags begin with an initial capital. This is only a convention!" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
21. "The golden rule when creating language tags is to keep the tag as short as possible. Avoid region, script or other subtags except where they add useful distinguishing information" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
22. "now you can find all subtags in the IANA Language Subtag Registry" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
23. "If a two-letter ISO code is available, this will be the one in the registry. Otherwise the registry will contain one three-letter code" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
24. "When RFC 5646 was published, over 7,000 new ISO 639-3 three-letter codes were added to the Subtag Registry" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
25. "This is data that the CLDR committee needs from the proposer before a new locale is added." The first item in the list is "The correct language code" - Core Data for New Locales, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales](https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales)
26. "as codes are assigned or withdrawn by ISO 639, ISO 15924, ISO 3166, and UN M.49, the Language Subtag Reviewer MUST evaluate each change and determine the appropriate course of action" - RFC 5646: Tags for Identifying Languages, section 3.3 [https://www.rfc-editor.org/rfc/rfc5646](https://www.rfc-editor.org/rfc/rfc5646)
27. "People had to bend something like zh-CN (meaning Chinese as spoken in China) to mean Simplified Chinese, even in Singapore" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
28. "The availability of zh-Hans and zh-Hant for Chinese written in Simplified and Traditional scripts should improve consistency and accuracy" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
29. "The default human language of each web page can be programmatically determined" - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
30. "When the page contains content in another language, add a language attribute to an element surrounding that content" - Declaring language in HTML, W3C Internationalization [https://www.w3.org/International/questions/qa-html-language-declarations](https://www.w3.org/International/questions/qa-html-language-declarations)
31. "The human language of each passage or phrase in the content can be programmatically determined except for proper names, technical terms, words of indeterminate language, and words or phrases that have become part of the vernacular of the immediately surrounding text" - Understanding Success Criterion 3.1.2: Language of Parts (Level AA), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
32. "Type: language Subtag: ja Description: Japanese" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
33. "Type: region Subtag: JP Description: Japan" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
34. "It is simple to do when creating content, but more difficult to retrofit later" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
