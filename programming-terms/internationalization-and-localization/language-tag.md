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
  - accessibility
  - text-direction
child_of: internationalization
contrasts_with:
  - locale
status: voice-passed
updated: 2027-01-02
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

For example, `fr` says that a text is in French. Software cannot be sure of that by itself: "chat" is a conversation in English and a cat in French. So on a web page, a developer writes the tag into the code, in the `lang` attribute: `<p lang="fr">`. The tag counts for all the text inside, until a part has a tag of its own.<sup>2</sup>

Software reads the tag, and changes what it does with the text:

| What changes | What the software does with the tag |
| --- | --- |
| The shapes of the [characters](../text-in-software/character.md) | [Chinese, Japanese and Korean](../../language-terms/writing-systems-and-scripts/cjk.md) share many characters, and readers of each language expect small differences in the shapes.<sup>3</sup> Some browsers choose a [font](../fonts/font.md) by the tag.<sup>4</sup> In some fonts, it also changes the shapes of letters, as [ISO 639](../../language-terms/linguistics/iso-639.md) shows for Bulgarian |
| Text read aloud | A screen reader, software that reads the screen aloud, can load the right rules of pronunciation<sup>5</sup> |
| Long words at the end of a line | The browser breaks a word with a hyphen only when it knows the language and has its rules<sup>6</sup> |
| Your own styles | A rule in [CSS](../css.md), the code that styles web pages, can be for one language only. `:lang(ur)` is for Urdu |

<figure><img src="../../.gitbook/assets/language-tag-name-and-direction.png" alt="Four boxes. The name 直美 with no tag of its own: the first character stands on a long line at the bottom. With the tag ja, the same character has a tall line at its left side that turns into the line at the bottom. An Arabic greeting followed by iPhone 2026, with the tag ar: it starts at the left side of the box, and the greeting stands left of iPhone. With the tag ar and the direction rtl: it starts at the right side, and the greeting stands right of iPhone."><figcaption><p>Above, the Japanese name 直美 (Naomi) on an English page. Without a tag, it has the shapes for Chinese. Below, an Arabic text. Chrome 159 on a Mac set to English, December 2026. Firefox 162 did the same.</p></figcaption></figure>

**The tag does not set the [text direction](../../language-terms/writing-systems-and-scripts/text-direction.md).**<sup>7</sup> A text in Arabic needs two things in the code: `lang="ar"` for the language, and `dir="rtl"`, so that it runs from right to left.

**A language tag is easy to mix up with a [locale](locale.md).** The code often looks the same, and it answers another question. The tag says which language a text is in. A locale says how the reader expects dates and numbers to be written.<sup>8</sup> Say a page in English, for readers in Canada, quotes a sentence in French. The quote has the language tag `fr`. The date below it follows the locale `en-CA`.

A tag is built from pieces with hyphens between them. The first piece names the [language](../../language-terms/linguistics/language.md).<sup>9</sup> A later piece can name the [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more languages, or the region:

| Tag | What it says |
| --- | --- |
| `fr-CA` | French as used in Canada<sup>10</sup> |
| `csw` | Swampy Cree, a language of Canada. The code has three letters, because this language has no code with two<sup>11</sup> |
| `az-Latn` | Azerbaijani in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). It is written in the [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) scripts too<sup>12</sup> |

The pieces are in one public list, the [Language Subtag Registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry).<sup>13</sup> It has more than 7,000 codes for languages,<sup>14</sup> so many smaller languages have a tag too.

Language tags are one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other languages and places.<sup>15</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a language tag is part of the code of your [components](../../design-terms/component.md), and is related to fonts and to [accessibility](../../design-terms/design-systems/accessibility.md). It matters because software goes by the tag when it chooses the shapes for a name, the pronunciation for a quote, or a style that your CSS has for one language. So your team has to decide which texts in a design get a language tag of their own, and who writes it down. Then people see their name in the shapes that they expect, and a screen reader can say a quote in its own language.

Say your page is in English. It shows a review by 直美 (Naomi), and a quote in Arabic. The form for reviews asked for the language of the name, and Naomi chose Japanese. The designer knows that the quote is in Arabic. But nobody told the developer, so both texts count as English. Naomi sees the name in Chinese shapes, and a screen reader can read the quote by English rules.

Your own rule can start from this table:

| The text | Who knows the language | Who writes the tag, and where |
| --- | --- | --- |
| The whole page | Your team | The developer, at the top of the page: `<html lang="en">` |
| A quote, a title or a name in the design | The person who put it there | The designer writes it beside the text in the [handoff](../../design-terms/design-systems/handoff.md): "Arabic, `ar`, right to left". The developer puts it in the code |
| A translated page | The translator | The developer takes it from the list of translations, such as `fr-CA`. A text that is still in English there needs `en`, and on an Arabic page also `dir="ltr"` |
| An article | Its writer | The writer, in a field for the language. Your team adds this field to the form where articles are written |
| What people type, such as names and comments | The person who typed it | The person, in a field beside the text: "Which language is your name in?" The field lists the languages of your customers, and can stay empty. The developer puts the answer in the code. Without an answer, do not guess from the country or the characters: the developer writes an empty tag, `lang=""`.<sup>16</sup> 直美 can then still get Chinese shapes. With `dir="auto"`, the browser finds the direction from the first character that has one, such as a letter. For an Arabic comment that starts with "iPhone", that is wrong, so when you know that the text is Arabic, use `dir="rtl"` ([bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md)). The page on [truncation](truncation.md) says how the names in a list stay on one side |

Then test the page:

1. **List the tags and directions.** The developer opens the page and the browser's console, a place to run code, and pastes this line:

   ```js
   document.querySelectorAll("[lang]").forEach(e => console.log(e.lang, getComputedStyle(e).direction, e.textContent.trim().slice(0, 40)));
   ```

2. **Compare the list with the handoff.** The designer looks for each text in another language, with its tag, and with `rtl` beside Arabic and `ltr` beside English.<sup>17</sup> A tag has to be in the registry: `jp` is not the tag for Japanese, and in our test `jp` changed nothing.<sup>18</sup>
3. **Look at the texts.** 直美 has the tall line on the left, as in the picture. If the tag is right and the shape is not, look at the list of fonts in the CSS, as the page on [fallback fonts](../fonts/fallback-font.md) explains. The Arabic starts on the right.
4. **Listen.** Ask somebody who uses a screen reader in Arabic to play the quote. The screen reader also needs a voice for Arabic.

The test does not find a text that nobody wrote down. So for each component, the designer writes in the specification, the page that says how it looks and behaves, whether it can show a second language.

### Common mistake

**Leaving a name without a tag, because the accessibility standard allows it.** WCAG 2.2 requires a tag for the page at Level A,<sup>19</sup> and for each part in another language at Level AA, "except for proper names" and a few other cases.<sup>20</sup> So the page can pass, and the name Naomi still has the wrong shapes. When you know the language, as here from the form, add the tag `ja`. For the pronunciation, W3C encourages tags on such names too.<sup>21</sup>

### In practice

* **Look the pieces up.** On this [search page](https://r12a.github.io/app-subtags/), the developer types the English name of the language under "Find", and takes the result with exactly this name and the type "language". `ja` is the language Japanese,<sup>22</sup> and `JP` is the region Japan.<sup>23</sup>
* **Keep it short.** Japanese is `ja`. Add a piece only when it tells this text apart from another.<sup>24</sup> For Chinese, that is the form of the writing: `zh-Hans` for Simplified and `zh-Hant` for Traditional. `zh-CN` names a place, and not the form.<sup>25</sup> A CSS rule for `:lang(zh-Hans)` does not reach it.<sup>26</sup> The page on [fallback fonts](../fonts/fallback-font.md#in-practice) has two rules that reach both kinds of tag.
* **Write a rule for the language, and not for one region.** `:lang(fr)` also reaches text with the tag `fr-CA`, but `:lang(fr-CA)` does not reach text with `fr`.<sup>27</sup> A stronger or later rule can still win, as the page on [Noto fonts](../fonts/noto-fonts.md) explains. The page on [faux italic](../fonts/faux-italic.md) has such rules too.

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

<summary>To know what a tag does: what changes with it, and what does not? (8)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. Without a tag, a screen reader can read French aloud as if it were English. WCAG 2.2, the web accessibility standard, requires a tag for each page at Level A
* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. The tag alone does not set that direction, so a developer has to set it as well
* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text in two directions on one line, such as an Arabic name in an English comment. A tag does not keep the two apart, so a developer isolates the name
* [Character](../text-in-software/character.md): the basic unit of text that software stores. Chinese and Japanese share many. When a name has only shared ones, software cannot tell from them which of the two languages it is in, so give it a tag
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Readers of each expect some shared characters to be drawn differently, and the tag is how you ask for the right shapes
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Some browsers use the tag to choose one, so a wrong tag can bring shapes made for another language
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the way text runs, such as from right to left. A developer sets it with `dir`, and `lang` has no effect on it
* [Truncation](truncation.md): cutting text short to fit. The direction decides which end of a name is cut, and the tag does not, so give each name a direction too

</details>

<details>

<summary>To write a rule for one language: does it reach the text? (4)</summary>

* [CSS](../css.md): the code that styles web pages. A rule with `:lang(ja)` does nothing for Japanese text that has no tag, and no error tells you
* [Fallback font](../fonts/fallback-font.md): a font that software uses when your main font has no shape for a character. Japanese, Korean and the two forms of Chinese need a list of fonts each, and the tag decides which list a text gets
* [Faux italic](../fonts/faux-italic.md): a slant that the browser makes itself. A rule can switch it off for Hindi or Japanese titles, and works only where the title has its tag
* [Noto fonts](../fonts/noto-fonts.md): a free collection for many scripts. Arabic and Urdu share characters and can need different families, so Urdu text needs the tag `ur` to get its own

</details>

<details>

<summary>To put tags into a design: which text needs its own tag, and who adds it? (4)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. In a language picker each of these names needs its own tag, because each one is in a different language
* [Component](../../design-terms/component.md): a reusable piece of an interface. If it can show two languages at once, it needs a place for a tag on each part, not only one for the whole
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there who gives each kind of text its tag, so that each team does not have to decide it again
* [Handoff](../../design-terms/design-systems/handoff.md): when a design goes to the people who will build it. The designer writes the tag beside each text in another language, because a developer may not recognize the language

</details>

<details>

<summary>To tell it apart from other codes: which one do you need? (3)</summary>

* [CLDR](cldr.md): a shared collection of data about languages, such as how each one writes a date. A language can have a tag and still have no dates there, as Plains Cree does with `crk`
* [ISO 639](../../language-terms/linguistics/iso-639.md): the standard for language codes. A tag uses the two-letter code when there is one, so French is `fr` in a tag and not `fra`
* [Locale](locale.md): a code that says which habits a reader expects, such as how to write a date. It can look the same as a tag, and a page in French can still have a reader who uses Canadian dates

</details>

<details>

<summary>Backlinks: 36 pages that link to Language tag</summary>

**Internationalization & localization terms (6):** [Case mapping](case-mapping.md) · [CLDR](cldr.md) · [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Localization (l10n)](localization.md) · [Text expansion](text-expansion.md)

**Writing systems & script terms (3):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md)

**Language & linguistic terms (13):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Dialect](../../language-terms/linguistics/dialect.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [Sign language](../../language-terms/linguistics/sign-language.md)

**Typography (3):** [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Design systems (2):** [Accessibility](../../design-terms/design-systems/accessibility.md) · [Handoff](../../design-terms/design-systems/handoff.md)

**Font terms (8):** [Fallback font](../fonts/fallback-font.md) · [Faux bold](../fonts/faux-bold.md) · [Faux italic](../fonts/faux-italic.md) · [Glyph](../fonts/glyph.md) · [Ligature](../fonts/ligature.md) · [Noto fonts](../fonts/noto-fonts.md) · [OpenType features](../fonts/opentype-features.md) · [SIL fonts](../fonts/sil.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Code & specs: [lang global attribute (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/lang)
* Foundations: [Language tags in HTML and XML (W3C)](https://www.w3.org/International/articles/language-tags/)

## Cited sources

1. "Language tags are used to help identify languages, whether spoken, written, signed, or otherwise signaled, for the purpose of communication" - RFC 5646: Tags for Identifying Languages, section 2 [https://www.rfc-editor.org/rfc/rfc5646](https://www.rfc-editor.org/rfc/rfc5646)
2. "language information is inherited by elements inside the one where the declaration was made, unless one of those elements declares a different language" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
3. "text in Simplified Chinese, Traditional Chinese, Japanese, and Korean languages may share the same code point for an ideographic character, but speakers of these languages expect the glyphs used to vary in small details from language to language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
4. "some browsers automatically assign appropriate fonts according to the language of the content" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
5. "Screen readers can load the correct pronunciation rules" - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
6. "The UA must therefore only automatically hyphenate text for which the content language is known and for which it has an appropriate hyphenation resource" - CSS Text Module Level 3, W3C [https://www.w3.org/TR/css-text-3/#hyphens-property](https://www.w3.org/TR/css-text-3/#hyphens-property)
7. "Markup such as the dir attribute is needed to set the overall right-to-left context, and in some circumstances markup is needed to correctly render bidirectional text, but this cannot be done using language markup" - Declaring language in HTML, W3C Internationalization [https://www.w3.org/International/questions/qa-html-language-declarations](https://www.w3.org/International/questions/qa-html-language-declarations)
8. "An identifier (such as a language tag) for a set of international preferences" - Internationalization Glossary, W3C: Locale [https://www.w3.org/TR/i18n-glossary/#dfn-locale](https://www.w3.org/TR/i18n-glossary/#dfn-locale)
9. "All language tags must begin with a primary language subtag" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
10. "to create a tag fr-CA (French as used in Canada)" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
11. "Subtag: csw Description: Swampy Cree" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry). "If a two-letter ISO code is available, this will be the one in the registry. Otherwise the registry will contain one three-letter code" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
12. "az-Latn (Azerbaijani, written in Latin script - since Azerbaijani can also be written using the Arabic or Cyrillic script)" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
13. "now you can find all subtags in the IANA Language Subtag Registry" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
14. "When RFC 5646 was published, over 7,000 new ISO 639-3 three-letter codes were added to the Subtag Registry" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
15. "Providing support for features that may not be used until localization occurs. For example, adding markup in your DTD to support bidirectional text, or for identifying language" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
16. "you might use an empty value for the language attribute if database text is included in a document but the database doesn't provide language information and you can't be reasonably sure what the language is" - Tagging text with no language, W3C Internationalization [https://www.w3.org/International/questions/qa-no-language](https://www.w3.org/International/questions/qa-no-language). In our test, December 2026, 直美 with an empty tag had the shapes for Chinese in Chrome 159 and Firefox 162
17. Our test, December 2026, in Chrome 159 and Firefox 162, with this line. Arabic showed `rtl` with `dir="rtl"`, inside a box with `dir="rtl"`, and as a comment with `dir="auto"`. It showed `ltr` with no direction, and with `dir="auto"` when the text started with "iPhone". English on an Arabic page showed `ltr` with `dir="auto"`, and `rtl` without it
18. Our test, December 2026, in Chrome 159 and Firefox 162 on a Mac: 直美 with `jp` looked the same as with no tag. With `ja`, `JA` and `ja-JP`, and with `ja` on an element around it, it had the shapes for Japanese
19. "The default human language of each web page can be programmatically determined" - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
20. "The human language of each passage or phrase in the content can be programmatically determined except for proper names, technical terms, words of indeterminate language, and words or phrases that have become part of the vernacular of the immediately surrounding text" - Understanding Success Criterion 3.1.2: Language of Parts (Level AA), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
21. "authors are encouraged to programmatically indicate the source language of these words to encourage accurate pronunciation and improve understandability" - Understanding Success Criterion 3.1.2: Language of Parts (Level AA), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
22. "Type: language Subtag: ja Description: Japanese" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
23. "Type: region Subtag: JP Description: Japan" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
24. "The golden rule when creating language tags is to keep the tag as short as possible. Avoid region, script or other subtags except where they add useful distinguishing information" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
25. "People had to bend something like zh-CN (meaning Chinese as spoken in China) to mean Simplified Chinese, even in Singapore" - Language tags in HTML and XML, W3C Internationalization [https://www.w3.org/International/articles/language-tags/](https://www.w3.org/International/articles/language-tags/)
26. Our test, January 2027, in Chrome 159 and Firefox 162: a rule for `:lang(zh-Hans)` worked on text with `zh-Hans` and `zh-Hans-CN`, and not on text with `zh-CN`
27. Our test, December 2026, in Chrome 159 and Firefox 162: a rule for `:lang(fr)` worked on text with `fr` and with `fr-CA`. A rule for `:lang(fr-CA)` did not work on text with `fr`
