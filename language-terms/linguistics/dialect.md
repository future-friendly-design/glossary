---
term: Dialect
slug: dialect
aliases:
  - language variety
keywords:
  - language variety
level: foundational
depth: deep
summary: A dialect is a variety, or form, of a language that one group of people uses, such as people from the same region, age group or social class.
related:
  - language
  - macrolanguage
  - language-family
  - autonym
  - orthography
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Language varies (Essentials of Linguistics)
    url: https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/
    type: authority
  - title: 'ISO 639-3: Scope of denotation'
    url: https://iso639-3.sil.org/about/scope
    type: authority
child_of: language
contrasts_with:
  - language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Dialect

## Definition

A dialect is a variety, or form, of a language that one group of people uses, such as people from the same region, age group or social class.<sup>1</sup>

For example, British English, Canadian English and American English are three dialects of English, and each has smaller dialects within it. People often confuse Canadian English with the other two, because it shares some spellings with each of them:

| British English | Canadian English | American English |
| --- | --- | --- |
| colour | colour<sup>2</sup> | color<sup>3</sup> |
| paediatrician | pediatrician<sup>4</sup> | pediatrician<sup>5</sup> |

Words can be different too. The same machine is a "lift" in British English and an "elevator" in American English.<sup>6</sup>

Dialects can differ in their words, their grammar and their pronunciation. Everybody who uses a [language](language.md) uses some dialect of it.<sup>7</sup> Linguists often say "variety" instead, because many people hear "dialect" as a judgement.<sup>8</sup>

No single test separates a dialect from a language. Swedish and Norwegian speakers generally understand each other, yet people call them two separate languages. Speakers of different varieties of Chinese often cannot understand each other, yet people often call these varieties dialects.<sup>9</sup> The name people use usually depends on social and political reasons more than linguistic ones.<sup>10</sup>

### Why it matters in design systems

A dialect can change a word, a spelling or a sound while the language stays the same. That matters most to a [design system](../../design-terms/design-system.md) when people read, search or speak in their own words.

When a product offers a second dialect, the first thing to change is the text. Some dialects have their own spelling rules, which are part of their [orthography](../writing-systems-and-scripts/orthography.md), so one language can need two versions of a button or a label. A version for one place can have its own [locale](../../programming-terms/internationalization-and-localization/locale.md), a code for a language and a location, such as `en-CA`, `en-GB` or `en-US`. The language picker then changes too. If you offer only one kind of French, the option can say "French". If you offer two, it is clearer to name both, such as "French (Canada)" and "French (France)",<sup>11</sup> and the longer names need room in the [component](../../design-terms/component.md).

People also search in the words of their own dialect, so search has to know the words of each dialect the product serves.

Not every dialect has a code to label it with. [ISO 639-3](iso-639-3.md), a standard list of language codes, gives none to a dialect, because the code for a language covers its dialects.<sup>12</sup> Cantonese, which many people call a dialect, counts as a language in that list, so it has the code `yue`.<sup>13</sup> A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), the code that labels a text with its language, can add a region, as in `en-GB`. It can also name some dialects, as in `en-scouse` for the English of Liverpool.<sup>14</sup>

Speech changes with the dialect as well, so speech-to-text, software that turns speech into writing, can work well for one dialect and badly for another. A 2020 study tested five such systems on recorded interviews in the United States. They made about 35 errors in every 100 words for the 73 Black speakers, and about 19 for the 42 white speakers.<sup>15</sup> The Black speakers used African American Vernacular English to varying degrees, and the researchers suggest that the systems had trouble with its sounds more than its words or grammar.<sup>16</sup> Sounds that tell words apart are called [phonemes](phoneme.md).

### Do and don't

This table is advice, not a requirement.

| Do | Don't |
| --- | --- |
| Let search find the same thing under the words of different dialects, such as "lift" and "elevator". | Show "no results" because somebody used the word from their own dialect. |
| Test voice features with speakers of different dialects. | Test only with the voices on your team. |
| Ask the community whether they call it a language or a dialect. | Decide from a map, or from how similar it is to another variety. |

### Common mistake

**Letting the dialect decide how every word is written.** Code has its own spelling. The CSS property is `color`,<sup>17</sup> and it stays `color` on a site written in Canadian English, where the word in a sentence is "colour". If somebody "corrects" it in a technical guide, the example stops working. The same is true for the names of [design tokens](../../design-terms/design-token.md) and components: copy them exactly as they are. This glossary does the same, with Canadian spelling in its sentences and `color` in code.

**Treating one dialect as the correct language and the others as mistakes.** The "standard" form of a language is a dialect too. It has more social prestige, and it is not better as a language.<sup>18</sup> The linguist Max Weinreich made a saying about this well known: "a language is a dialect with an army and navy".<sup>19</sup> It means that power often decides what gets called a language.

In a product, this can look like a form that marks a local word as a spelling error, or a picker that puts a community's language under the heading "Dialects". Both can tell people that the way they speak is wrong. When you choose one form for your own text, call it a choice and not the correct form.

### Future friendly approach to dialects

**Record which dialect you write in, and list the exceptions.** Three people on one team can write "colour", "color" and `color` on the same page, and each of them has a reason. Choosing a dialect for your content is a decision about your design system, so give it an [architecture decision record](../../design-terms/architecture-decision-record.md), a note that keeps the reasons. The moment to write one is when the team is discussing "should this be X or Y?"<sup>20</sup> When somebody asks "why is this spelled differently?", the answer is already written down.

This is what a record could say for a team that writes its [documentation](../../design-terms/design-systems/documentation.md) in UK English. The team is made up.

| Heading | What it says |
| --- | --- |
| Decision name and date | We write our documentation in UK English. Last updated 2026-12-26 |
| What we learned | Our writers use British, Canadian and American English, and the same word was spelled in different ways on different pages |
| Why it matters | Most of our readers are in the United Kingdom. One spelling makes the documentation easier to search and to trust |
| Implementation notes | Use one named dictionary. Set the spelling checker and the [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) to `en-GB`. Exceptions: code (`color`, `center`), the names of tokens and components, product names, and quotations |
| Documented in | The style guide, with a list of the words we use most |

**If your audience is international,** and you have to choose between three kinds of English, try the first three in order. The last two help with any choice.

* **Check if the choice is already made.** A client, a government or your organization's style guide may ask for one.
* **Look at who reads it.** If most of your readers are in one place, use the dialect of that place.
* **If no single place has most of your readers, choose one and say which.** American English is common in technical writing for readers around the world. The [W3C](https://www.w3.org/guide/manual-of-style/), which writes web standards,<sup>21</sup> [MDN](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Writing_style_guide), a reference site for web developers,<sup>22</sup> and [Google's developer documentation](https://developers.google.com/style/translation)<sup>23</sup> all use it.
* **Use words that people everywhere know.** When a word is different from place to place, choose another one or explain it the first time.
* **Make a second version only when it helps.** Offer another [locale](../../programming-terms/internationalization-and-localization/locale.md), such as `en-CA`, when readers there would misunderstand a word, or expect their own spelling, dates and prices.

If another way suits your team, use it. What helps with any of them is that the choice and its exceptions are written in one place, where people and AI tools can find them.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Language variety, or only variety: in [ISO 639-3](https://iso639-3.sil.org/about/scope), the standard list of language codes, and in a [statement by the Linguistic Society of America](https://web.stanford.edu/~rickford/ebonics/LSAResolution.html)

### Related terms and mentions

<details>

<summary>To tell it apart from similar terms: is it a dialect, a language or a group of languages? (3)</summary>

* [Language](language.md): a system of words and grammar that a community uses. No single test separates a language from a dialect, so ask the community which word it uses
* [Language family](language-family.md): a group of languages that developed from the same earlier one. Dialects can grow so far apart that they become separate languages in a family
* [Macrolanguage](macrolanguage.md): a group of close languages with one code for the whole group. Chinese is one. Its varieties are often called dialects, but some of them, such as Cantonese, have a language code of their own

</details>

<details>

<summary>To label a dialect in code: is there a code for it? (4)</summary>

* [Glottolog](glottolog.md): a free catalogue that gives many dialects an ID of their own. Store that ID in a separate field, because it cannot be used as a language tag
* [ISO 639-3](iso-639-3.md): a standard set of three-letter codes for languages. It has none for a dialect, because the code of a language covers its dialects
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. It can add a region, as in `en-GB`, and it can name a few dialects, as in `en-scouse` for Liverpool
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place, such as `en-CA`. Add one when readers there expect their own spelling, dates and prices

</details>

<details>

<summary>To choose a spelling and keep to it: who decides, and where is it written down? (5)</summary>

* [Architecture decision record](../../design-terms/architecture-decision-record.md): a note that keeps the reasons for a decision. Write one when somebody asks "colour or color?", so that the question is not asked again
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Choosing one dialect for your text is one of them. Write it down with its exceptions, such as code and product names
* [Design token](../../design-terms/design-token.md): a design decision with a name that tools and code share. Never change the spelling of its name to match your dialect, or the code stops working
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Set its spelling checker to one dialect, and leave code, the names of tokens and components, product names and quotations as they are
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. Some dialects have spelling rules of their own, so "correct English" is not one answer

</details>

<details>

<summary>To build for more than one dialect: what changes in the language picker and in voice features? (2)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. When you offer two kinds of French, name both and leave room, because "French (Canada)" is longer than "French"
* [Phoneme](phoneme.md): the smallest sound that tells one word from another. A voice assistant can miss the sounds of one dialect, so test it with people who speak different ones

</details>

<details>

<summary>Backlinks: 16 pages that link to Dialect</summary>

**Language & linguistic terms (7):** [Glottolog](glottolog.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Language family](language-family.md) · [Lexifier](lexifier.md) · [Macrolanguage](macrolanguage.md) · [Phoneme](phoneme.md)

**Writing systems & script terms (2):** [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Orthography](../writing-systems-and-scripts/orthography.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (4):** [Architecture decision record](../../design-terms/architecture-decision-record.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Documentation](../../design-terms/design-systems/documentation.md)

**Internationalization & localization terms (2):** [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

</details>

### Further learning

* Foundations: [Language varies (Essentials of Linguistics)](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
* Foundations: [ISO 639-3: Scope of denotation](https://iso639-3.sil.org/about/scope)

## Cited sources

1. "it simply identifies any sub-variety of a language such as might be based on geographic region, age, gender, social class, time period, or the like" - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
2. "Canadian style is -our not -or" - Spelling, Editorial Style Guide, Saint Mary's University, Halifax [https://www.smu.ca/styleguide/spelling/](https://www.smu.ca/styleguide/spelling/)
3. "UK (US color)" - Cambridge Dictionary: colour [https://dictionary.cambridge.org/dictionary/english/colour](https://dictionary.cambridge.org/dictionary/english/colour)
4. "style is simple ‘e’ instead of diphthongs ‘ae’ and ‘oe.’" The examples include "pediatrician" - Spelling, Editorial Style Guide, Saint Mary's University, Halifax [https://www.smu.ca/styleguide/spelling/](https://www.smu.ca/styleguide/spelling/)
5. "UK (US pediatrician)" - Cambridge Dictionary: paediatrician [https://dictionary.cambridge.org/dictionary/english/paediatrician](https://dictionary.cambridge.org/dictionary/english/paediatrician)
6. "UK (US elevator)" - Cambridge Dictionary: lift [https://dictionary.cambridge.org/dictionary/english/lift](https://dictionary.cambridge.org/dictionary/english/lift)
7. "everyone has a dialect" - Language varies, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
8. "The term variety doesn’t have those same negative social connotations as dialect" - Language varies, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
9. "different varieties of Chinese are popularly regarded as "dialects," though their speakers cannot understand each other, but speakers of Swedish and Norwegian, which are regarded as separate "languages," generally understand each other" - Resolution on the Oakland "Ebonics" Issue, Linguistic Society of America, 1997 [https://web.stanford.edu/~rickford/ebonics/LSAResolution.html](https://web.stanford.edu/~rickford/ebonics/LSAResolution.html)
10. "The distinction between "languages" and "dialects" is usually made more on social and political grounds than on purely linguistic ones." - Resolution on the Oakland "Ebonics" Issue, Linguistic Society of America, 1997 [https://web.stanford.edu/~rickford/ebonics/LSAResolution.html](https://web.stanford.edu/~rickford/ebonics/LSAResolution.html)
11. "when there is only one variant of French shown in a menu, it is fine to just list the language" and "when there are multiple variants, it is clearer to show the variant information" - Language/Locale Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/languagelocale-names](https://cldr.unicode.org/translation/displaynames/languagelocale-names)
12. "The dialects of a language are included within the denotation represented by the identifier for that language." - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
13. "Chinese is a macrolanguage." The page lists Mandarin Chinese (`cmn`) and Yue Chinese (`yue`), the code used for Cantonese, as individual languages - 639 Identifier Documentation: zho, SIL [https://iso639-3.sil.org/code/zho](https://iso639-3.sil.org/code/zho)
14. "English Liverpudlian dialect known as ‘Scouse’" - The entry for the variant `scouse`, IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
15. "we examine the ability of five state-of-the-art ASR systems" "to transcribe structured interviews conducted with 42 white speakers and 73 black speakers" and "an average word error rate (WER) of 0.35 for black speakers compared with 0.19 for white speakers" - Racial disparities in automated speech recognition, Proceedings of the National Academy of Sciences, 2020 [https://doi.org/10.1073/pnas.1915768117](https://doi.org/10.1073/pnas.1915768117)
16. "dozens of black individuals who speak African American Vernacular English (AAVE)" "to varying degrees" and "the systems are confused by the phonological, phonetic, or prosodic characteristics of African American Vernacular English rather than the grammatical or lexical characteristics" - Racial disparities in automated speech recognition, Proceedings of the National Academy of Sciences, 2020 [https://doi.org/10.1073/pnas.1915768117](https://doi.org/10.1073/pnas.1915768117)
17. "The color CSS property sets the foreground color value of an element's text" - color, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
18. "a so-called ‘standard language’ is not better in any linguistic way; it’s just the dialect that has more social prestige associated with it" - Language varies, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
19. "The witticism was popularized by the sociolinguist and Yiddish scholar Max Weinreich" - A language is a dialect with an army and navy (Wikipedia) [https://en.wikipedia.org/wiki/A\_language\_is\_a\_dialect\_with\_an\_army\_and\_navy](https://en.wikipedia.org/wiki/A_language_is_a_dialect_with_an_army_and_navy)
20. "The moment you're discussing "should this be X or Y?" - that's when you document it." - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
21. "W3C uses U.S. English" - Manual of Style, W3C [https://www.w3.org/guide/manual-of-style/](https://www.w3.org/guide/manual-of-style/)
22. "Use American-English spelling" - Writing style guide, MDN Web Docs [https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Writing_style_guide](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Writing_style_guide)
23. "We write our developer documentation in US English" - Write for a global audience, Google developer documentation style guide [https://developers.google.com/style/translation](https://developers.google.com/style/translation)
