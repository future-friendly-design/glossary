---
term: Case mapping
slug: case-mapping
aliases:
  - case conversion
  - uppercasing
  - lowercasing
keywords:
  - case conversion
  - uppercasing
  - lowercasing
  - text-transform
level: intermediate
depth: deep
summary: >-
  Case mapping is the process software uses to change text from one letter case
  to another, such as from lowercase to uppercase.
tool_names:
  css: text-transform
related:
  - locale
  - internationalization
  - orthography
child_of: internationalization
status: voice-passed
updated: 2026-12-30
contributors:
  - sam-gordashko
further_reading:
  - title: text-transform (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform
    type: code
  - title: >-
      The Unicode Standard 18.0, Chapter 5: Implementation Guidelines, section
      5.18 Case Mappings
    url: https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Case mapping

## Definition

Case mapping is the process software uses to change text from one letter case to another, such as from lowercase to uppercase.<sup>1</sup>

Case mapping is one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>2</sup> Internationalization is the design and development work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.

Letter case is the pairing of two forms of the same letter, a capital one and a small one, such as A and a.<sup>3</sup> Only some [scripts](../../language-terms/writing-systems-and-scripts/script.md) have it. Latin, [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), Cyrillic, and [Armenian](../../language-terms/writing-systems-and-scripts/armenian-script.md) do, and so do Cherokee<sup>4</sup> and Adlam.<sup>5</sup> Many scripts have no case at all, among them [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), Devanagari, Hangul, and [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md).<sup>6</sup>

### Why it matters in design systems

A button label in capital letters, a small heading above a card, a row of navigation tabs: [design systems](../../design-terms/design-system.md) often set text in all capitals. Usually nobody retypes the words. A text [style](../../design-terms/design-systems/style.md) carries an uppercase setting, and the software changes the letters at the moment it shows them. The style holds this setting together with the [font](../fonts/font.md) size and the [weight](../fonts/font-weight.md), so it reads as one more visual choice.

It is a different kind of choice. Size and weight change how the same [characters](../text-in-software/character.md) are drawn, while uppercase shows other characters in their place, and which characters those are can depend on the language the text is written in. An uppercase style that was checked only with English words has been tested only with English rules.

Here is what happens to six words when their case is changed:

| Text                                  | Change                      | Result     | What happened                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------- | --------------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Turkish `istanbul`                    | To uppercase                | `İSTANBUL` | Turkish has two separate letters, i with a dot and ı without, and each keeps its dot or its lack of one as a capital.<sup>7</sup> English rules give `ISTANBUL`, which starts with the capital of the other letter, ı. Azerbaijani follows the same rule as Turkish.<sup>8</sup>                                                                                                                                                                                                                                            |
| German `straße`                       | To uppercase                | `STRASSE`  | The letter ß becomes two letters, so the word is one character longer.<sup>9</sup> German also has a capital ẞ, used on some signs and in some titles, but the usual rules do not give it.<sup>10</sup>                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Greek `άσπρος` ("white")              | To uppercase                | `ΑΣΠΡΟΣ`   | With Greek rules, a vowel usually loses its accent when the whole word is in capitals, so the [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) on ά is dropped.<sup>11</sup> Rules that do not know this give `ΆΣΠΡΟΣ`. The word also holds two shapes of one small letter, σ inside a word and ς at the end of one, and both become the same capital, Σ.<sup>12</sup> Going back to small letters is harder: nothing in the capitals says where the accent was.<sup>13</sup>                                                                                     |
| Dutch `ijsland`                       | Capital on the first letter | `IJsland`  | In Dutch the pair ij works as one unit at the start of a word, so both letters become capitals.<sup>14</sup> Rules that do not know this give `Ijsland`.                                                                                                                                                                                                                                                                                                                                                        |
| Georgian აკაკი                        | To uppercase                | ᲐᲙᲐᲙᲘ      | [Unicode](../text-in-software/unicode.md), the shared list of characters that software uses, pairs each everyday [Georgian](../../language-terms/writing-systems-and-scripts/georgian-script.md) letter with a capital from a separate set of characters, called Mtavruli, which Georgian writing uses for headlines and emphasis.<sup>15</sup> Not all software makes this change. Web browsers have differed on it, and some have left Georgian text as it was.<sup>16</sup> Georgian does not put a capital at the start of a word or a sentence, so a "capitalize each word" setting has nothing to change.<sup>17</sup> |
| Hindi `नमस्ते`, written in Devanagari | To uppercase                | `नमस्ते`   | Devanagari has no case, so nothing changes.<sup>18</sup>                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

Three things in that table reach into layout and [design tokens](../../design-terms/design-token.md). Text can get longer, and a single character can become as many as three.<sup>19</sup> The same letters need different capitals in different languages. And in a script without case the setting does nothing, so a style that people recognize only because it is in capitals stops being recognizable.

On the web, the uppercase setting is the CSS property `text-transform`. It changes what is shown and leaves the stored text as it was typed.<sup>20</sup> It applies the rules of a particular language only when the page says which language the text is in.<sup>21</sup>

That is where case mapping meets [locale](locale.md), and where the two differ. A locale is the code that tells software which language and regional conventions a person wants. Case mapping is one of the behaviours that needs to know a language, but the language it needs is the language of the text, which may not be the language of the screen around it. A Turkish name on an English page still needs Turkish capitals.

Two neighbours are easy to mistake for case mapping. A "capitalize each word" setting is not title case, because which words take a capital in a title depends on the language.<sup>22</sup> And matching text while ignoring capitals, as a search box does, is a separate operation called case folding. It is made for comparing text, where case mapping is made for showing it.<sup>23</sup>

### Common mistake

Changing the case of the text that is stored, on the assumption that it can be changed back. It cannot.<sup>24</sup> A German street name saved as `STRASSE` comes back as `strasse`: the ß is gone, and nothing in the data says it was ever there. A database of customer names saved in capitals may have lost the same kind of information for many of the names in it. Keep text the way its author wrote it, and change the case only when showing it.

### In practice

* **Mark the language of the text, not only of the page.** Names, addresses, and anything people type can be in a different language from the interface. A [component](../../design-terms/component.md) that shows such text in capitals needs to pass the language along with the words, or the capitals will follow the wrong rules.
* **Give every all-capitals style a second plan.** In a script without case, decide what carries the [emphasis](../../design-terms/design-tokens/emphasis.md) instead: weight, size, or colour. Do not add space between the letters of the Arabic script, because most of them connect and the space can break the word. Write that decision into the [description](../../design-terms/design-tokens/token-description.md) of the [text style](../../design-terms/design-systems/text-style.md) or token, so that the style still does its job in Arabic, Hindi, Chinese, and Korean.
* **Test with the words that break.** Try `istanbul` marked as Turkish, `straße`, `ijsland` marked as Dutch, a Greek word with an accent, a Georgian word, and a word in a script without case. Check the letters first, in each browser and app the product supports, because they do not all apply the same rules. Then check the width of the component, because the text may have grown.
* **Compare the Georgian word with its capitals.** Show აკაკი twice in the same font, side by side, with the uppercase setting on one of them. Georgian capitals all have the same height and stand on the line,<sup>25</sup> while some small letters, such as კ, reach below it. If the two words look the same, either the software did not change the letters, or the font draws the capitals as the small letters. To find out which, try a font that has its own shapes for the capitals, such as Noto Sans Georgian. If the capitals appear, check in a browser's developer tools which font they come from,<sup>26</sup> because software can borrow them from [another font](../fonts/fallback-font.md) on your device. If they come from the font you are trying, use it, or another one that has them, for Georgian text. Do not trust a list of the characters in the font. In our test on a Mac, the font Menlo had the Georgian capitals, but they had the same shapes as the small letters (December 2026).

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* `text-transform`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform) that applies case mapping. It changes how the text is shown, and not the text that is stored

### Related terms and mentions

<details>

<summary>To set text in capitals: what can go wrong with the words? (5)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. A capital is a different character and not another look of the same one, and German `ß` becomes two, so a label can get longer
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Greek vowels usually lose it in capitals, and software cannot put it back later, so keep the original text
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. The capital of `i` is `İ` in Turkish and `I` in English, so one rule for capitals cannot serve both
* [Locale](locale.md): a code for a language, and often a place. A reader's locale can be English while a name on the page is Turkish, so choose the capitals by the language of the name
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It also lists the capital of each character that has one, but some languages need rules of their own

</details>

<details>

<summary>To plan for scripts without capitals: what makes the text stand out instead? (5)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, with no capitals. Do not space the letters out instead, because that can break the joins between them
* [Emphasis](../../design-terms/design-tokens/emphasis.md): a combination of design decisions that draws attention to one part. If capitals are the only one, a label loses its emphasis in Hindi or Chinese, so choose a second
* [Font weight](../fonts/font-weight.md): how thick the strokes of a font are. A heavier weight can replace capitals, if the font has that weight for the script
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. It has no capitals, so a heading that relies on them looks like the text around it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Only some have capitals, so check this for each one you support

</details>

<details>

<summary>To support a script with capitals: which rules does the script or the language add? (6)</summary>

* [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md): used to write Armenian. It has capital and small letters, so check that the font has both
* [Fallback font](../fonts/fallback-font.md): the font software uses when yours has no shape for a character. Capitals that appear can come from it, so check which font they come from before you choose one
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. When capitals look like another font or turn into boxes, the font may have no glyphs for them
* [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md): used to write Georgian, Mingrelian and Svan. Sentences do not start with a capital. Some browsers have left the letters as they were under an uppercase setting, so test it in each browser you support
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): used to write Greek. `Σ` becomes `ς` at the end of a word and `σ` in other places, so going back to small letters needs the whole word
* [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md): the rules one language has for using a script. It decides which words take a capital. German gives one to every noun, so do not let one style decide for every language

</details>

<details>

<summary>To save capitals in a design: where does the setting live, and who needs to know? (7)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. If it shows people's names in capitals, say in its specification that the code needs a language for each name, and not only for the page
* [CSS](../css.md): the code that styles web pages. Its uppercase setting follows the rules of a language only when the page says which language the text is in
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Before you release its styles for capitals, ask a developer to try `istanbul`, marked as Turkish in the code. The result should be `İSTANBUL`
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. If yours includes capitals, decide what it does in a script that has none
* [Style](../../design-terms/design-systems/style.md): a set of properties saved under one name in Figma. The setting for capitals is in the type settings, and not beside the size and the weight, so it is easy to miss. It changes which characters are shown
* [Text style](../../design-terms/design-systems/text-style.md): saves the settings for a kind of text together. When capitals are one of them, everybody who uses the style gets that setting in every language, even where it changes nothing
* [Token description](../../design-terms/design-tokens/token-description.md): a short note stored with a token. Use it to say what replaces the capitals in Arabic, Hindi, Chinese and Korean

</details>

<details>

<summary>Backlinks: 13 pages that link to Case mapping</summary>

**Internationalization & localization terms (2):** [Internationalization (i18n)](internationalization.md) · [Locale](locale.md)

**Writing systems & script terms (7):** [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (1):** [Small caps](../../design-terms/typography/small-caps.md)

**Design tokens (2):** [Casing](../../design-terms/design-tokens/casing.md) · [Token description](../../design-terms/design-tokens/token-description.md)

**Text encoding & character terms (1):** [Grapheme cluster](../text-in-software/grapheme-cluster.md)

</details>

### Further learning

* Code & specs: [text-transform (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform)
* Foundations: [The Unicode Standard 18.0, Chapter 5: Implementation Guidelines, section 5.18 Case Mappings](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)

## Cited sources

1. Case mapping: "The process of transforming characters to a specific case, such as UPPER, lower, or Titlecase" - Internationalization Glossary, W3C Group Note [https://www.w3.org/TR/i18n-glossary/#def\_case\_mapping](https://www.w3.org/TR/i18n-glossary/#def_case_mapping)
2. "Case mapping, at first, appears simple. However there are variations that need to be considered when treating the full range of Unicode in diverse languages" - Internationalization Glossary, W3C Group Note [https://www.w3.org/TR/i18n-glossary/#def\_case\_mapping](https://www.w3.org/TR/i18n-glossary/#def_case_mapping)
3. "Case is a normative property of characters in specific alphabets such as Latin, Greek, Cyrillic, Armenian, and archaic Georgian, whereby characters are considered to be variants of a single letter. These variants, which may differ markedly in shape and size, are called the uppercase letter (also known as capital or majuscule) and the lowercase letter (also known as small or minuscule)" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18 Case Mappings [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
4. "Starting with Version 8.0, the Unicode Standard includes a set of lowercase Cherokee syllables to accommodate the need to represent casing distinctions in Cherokee text" - The Unicode Standard, Version 18.0, Chapter 20, section 20.1 Cherokee [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
5. "Adlam is a casing script with right-to-left directionality" - The Unicode Standard, Version 18.0, Chapter 19, section 19.9 Adlam [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
6. No character assigned to the Arabic, Devanagari, Hangul, or Han script has an uppercase, lowercase, or titlecase mapping in the Unicode Character Database, checked by script against the 18.0 data files - UnicodeData.txt, Unicode Character Database 18.0 [https://www.unicode.org/Public/18.0.0/ucd/UnicodeData.txt](https://www.unicode.org/Public/18.0.0/ucd/UnicodeData.txt)
7. "The principal example of a case mapping that depends on the locale is Turkish, where U+0131 “ı” LATIN SMALL LETTER DOTLESS I maps to U+0049 “I” LATIN CAPITAL LETTER I and U+0069 “i” LATIN SMALL LETTER I maps to U+0130 “İ” LATIN CAPITAL LETTER I WITH DOT ABOVE" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.2 Complications for Case Mapping [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
8. "I and i-dotless; I-dot and i are case pairs in Turkish and Azeri" - SpecialCasing.txt, Unicode Character Database 18.0 [https://www.unicode.org/Public/18.0.0/ucd/SpecialCasing.txt](https://www.unicode.org/Public/18.0.0/ucd/SpecialCasing.txt)
9. "the German character U+00DF ß LATIN SMALL LETTER SHARP S expands when uppercased to the sequence of two characters “SS”" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.2 Complications for Case Mapping [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
10. "the alternate, single character uppercase form, U+1E9E LATIN CAPITAL LETTER SHARP S, is intended for typographical representations of signage and uppercase titles" - The Unicode Standard 18.0, Chapter 5: Implementation Guidelines, section 5.18 Case Mappings [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
11. "In Greek (el), vowels lose their accent when the whole word is in uppercase (ά/Α), except for the disjunctive eta (ή/Ή)" - MDN Web Docs, text-transform [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform)
12. "U+03A3 “Σ” GREEK CAPITAL LETTER SIGMA typically lowercases to U+03C3 “σ” GREEK SMALL LETTER SIGMA if it is followed by another letter, but typically lowercases to U+03C2 “ς” GREEK SMALL LETTER FINAL SIGMA if it is not" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.2 Complications for Case Mapping [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
13. "Automatically converting from ALL-CAPS Greek to lowercase is very difficult, since there are no indications about where the tonos accent needs to appear" - Summarized test results: case conversion, W3C Internationalization [https://www.w3.org/International/i18n-tests/results/case-conversion](https://www.w3.org/International/i18n-tests/results/case-conversion)
14. "In Dutch (nl), the ij digraph becomes IJ, even with text-transform: capitalize, which only puts the first letter of a word in uppercase" - MDN Web Docs, text-transform [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform)
15. "For most of modern Mkhedruli writing, Mtavruli has been used as an emphatic or headline style. In Version 11.0 of the Unicode Standard, that usage was broadened to define formal case pair mappings between these forms, with Mkhedruli serving as lowercase and Mtavruli serving as uppercase" - The Unicode Standard, Version 18.0, Chapter 7, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
16. "These tests check whether mkedruli characters are converted to mtavruli characters (new in Unicode v11) when text-transform:uppercase is applied to the former", with recorded results of fail for Chrome and pass for Safari in 2019, and for Firefox fail in 2019 and pass in 2025 - Summarized test results: case conversion, W3C Internationalization [https://www.w3.org/International/i18n-tests/results/case-conversion](https://www.w3.org/International/i18n-tests/results/case-conversion)
17. "Georgian casing established in Version 11.0 does not extend to title casing, as the Georgian script does not have title casing for individual words or sentences" - The Unicode Standard, Version 18.0, Chapter 7, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
18. "a caseless letter always case maps to itself" - The Unicode Standard, Version 18.0, Chapter 4, section 4.2 Case [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-4/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-4/)
19. "The maximum string expansion as a result of case mapping in the Unicode Standard is three" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.2 Complications for Case Mapping [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
20. "This property transforms text for styling purposes. It has no effect on the underlying content" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, section 2.1 [https://www.w3.org/TR/css-text-3/#text-transform-property](https://www.w3.org/TR/css-text-3/#text-transform-property)
21. "If (and only if) the content language of the element is, according to the rules of the document language, known, then any appropriate language-specific rules must be applied as well" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, section 2.1.1 Mapping Rules [https://www.w3.org/TR/css-text-3/#text-transform-property](https://www.w3.org/TR/css-text-3/#text-transform-property)
22. "The choice of which words to titlecase in headings and titles is dependent on language and local conventions" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.1 Titlecasing [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
23. Case folding "is meant for the purpose of string matching. This is distinct from case mapping, which is primarily meant for display purposes" - Internationalization Glossary, W3C Group Note [https://www.w3.org/TR/i18n-glossary/](https://www.w3.org/TR/i18n-glossary/)
24. "No casing operations are reversible" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.3 Reversibility [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
25. "Mtavruli forms developed as a particular style of Mkhedruli in which the distinction between letters with ascenders and descenders was not maintained. All letters written in the Mtavruli style appear with an equal height standing on the baseline" - The Unicode Standard, Version 18.0, Chapter 7, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
26. "The top section of the Font Editor shows the fonts used by the currently inspected element" - Edit fonts, Firefox DevTools documentation [https://firefox-source-docs.mozilla.org/devtools-user/page\_inspector/how\_to/edit\_fonts/index.html](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_fonts/index.html)
