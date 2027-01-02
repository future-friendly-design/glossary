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
  - language-tag
  - locale
  - internationalization
  - orthography
child_of: internationalization
status: voice-passed
updated: 2027-01-02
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

For example, a button has the word "save", and people see SAVE. Nobody typed the capitals. The software shows another [character](../text-in-software/character.md) in the place of each letter: "S" is not a different look of "s", but a character of its own.

Letter case is the pairing of two forms of the same letter, a capital one and a small one, such as "A" and "a".<sup>2</sup> Only some [scripts](../../language-terms/writing-systems-and-scripts/script.md), sets of symbols used to write one or more languages, have it. [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Armenian](../../language-terms/writing-systems-and-scripts/armenian-script.md) do, and so do Cherokee<sup>3</sup> and Adlam.<sup>4</sup> Many have no case at all, among them [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), [Hangul](../../language-terms/writing-systems-and-scripts/hangul.md) and [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md).<sup>5</sup>

Which capital is right can depend on the [language](../../language-terms/linguistics/language.md). Here is what Chrome 159 and Firefox 162 did with a setting for capitals:<sup>6</sup>

| Text | In capitals | What changed |
| --- | --- | --- |
| Turkish "istanbul" | İSTANBUL | Turkish has an "i" with a dot and an ı without one, and each keeps its own capital.<sup>7</sup> Azerbaijani does the same.<sup>8</sup> By English rules it is ISTANBUL, with the capital of the other letter |
| German "straße" | STRASSE | One letter became two, so the word is longer. The official German rules allow STRASSE and also STRAẞE, with a capital ẞ.<sup>9</sup> The browsers write SS |
| Greek άσπρος ("white") | ΑΣΠΡΟΣ | A vowel usually loses its accent.<sup>10</sup> By English rules it is ΆΣΠΡΟΣ, with the accent |
| Georgian ადამიანი ("person") | ᲐᲓᲐᲛᲘᲐᲜᲘ | [Georgian](../../language-terms/writing-systems-and-scripts/georgian-script.md) has a second set of letters, Mtavruli, for headlines and emphasis.<sup>11</sup> [Unicode](../text-in-software/unicode.md), the shared list of characters, treats them as capitals |
| Hindi नमस्ते ("hello") | नमस्ते | Nothing. Devanagari has no case |

For Turkish and Greek, the browser needs to know the language of the text. It learns that from the [language tag](language-tag.md), a short code such as `tr` that a developer writes beside the text.<sup>12</sup> So capitals follow the text. A sorted list is different: it follows the person who reads it, by their [locale](locale.md). The Turkish city "istanbul" on an English page still needs Turkish capitals. In our test, German and Georgian came out the same without a tag.

Dutch has a rule for a capital on the first letter only: "ijsland" ("Iceland") becomes "IJsland", with two capitals, and needs its tag too.<sup>13</sup>

On the web, the setting is `text-transform`, in [CSS](../css.md), the code that styles web pages. In Figma, a design tool, it is called Letter case.<sup>14</sup> Both change what people see, and the text stays as it was typed.<sup>15</sup>

Case mapping is one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>16</sup> That is the design and development work that makes a product able to be adapted to other languages and places.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), case mapping is part of your [text styles](../../design-terms/design-systems/text-style.md), and is related to the languages you support and to their language tags. It matters because a style with capitals changes the letters in every language that has them, and can spell a word wrongly. One setting does not suit every language, so capitals may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../../design-terms/design-token.md) (named design decisions) that changes with the active language. So your team has to decide in which languages a text style may change words to capitals. Then people read their words as they would write them.

Say your buttons are in capitals, and the product adds Turkish, Greek, German, Georgian and Hindi. Do you need the capitals? Without them, you have none of the problems below. If you keep them, start from this table. Show somebody who reads each language, such as your translator, a label in capitals, and ask: would you write it like this?

| Language | Capitals in the style? | What the team does |
| --- | --- | --- |
| Azerbaijani, Greek, Turkish | Yes, with the language tag | The developer checks that each text has its tag, such as `lang="tr"` |
| French | Yes | The accents stay, as in É.<sup>17</sup> Leave room above the letters |
| German | Yes, for words that your team writes | The designer leaves room for the longer word ([text expansion](text-expansion.md)). If your translator prefers ẞ, the writer types the whole word, STRAẞE |
| Georgian | Not on a button. For a heading, ask your translator | The developer turns the setting off for buttons. Mtavruli is used only sometimes, for titles and emphasis.<sup>18</sup> |
| Arabic, Chinese, Hindi, Japanese, Korean | No. They change only letters that have a capital form, as in iPhone | A label that stood out by its capitals does not stand out here. The designer chooses something else, and that is a signal that your tokens may need a language theme. The page on [small caps](../../design-terms/typography/small-caps.md) says what can take the place of capitals. If you choose bold, the page on [faux bold](../fonts/faux-bold.md) has a test for it |

Is your language not here? Ask somebody who reads it, and add a row.

**Never put the names of people in capitals.** Weiß and Weiss are two German names, and both become WEISS. Often nobody knows the language of a name. So a name stays as typed, also in a label in capitals.

The team then takes these steps:

1. **Write the table in the specification** of each style with capitals. A specification is the page that says how something looks and behaves. The designer writes the table there, and adds that names are never in capitals.
2. **Turn the setting off where the table says no.**
   * In Figma, a theme cannot change the letter case,<sup>19</sup> so the designer makes a second text style without capitals.
   * In the code, a language theme can do it. Without one, if the button has the class name `label`, the developer writes `.label:lang(ka) { text-transform: none; }` after the rule that sets the capitals. `ka` is the tag for Georgian. Add the other languages with a no.
   * A name inside a label in capitals, as in "Message to Weiß", needs an element of its own, with `text-transform: none`.
3. **Test the style.** The developer puts these words into it, each with its tag: "istanbul" (`tr`), άσπρος (`el`), "straße" (`de`), ადამიანი (`ka`) and नमस्ते (`hi`), and the label "Message to Weiß", with an element of its own for the name. The designer looks at them in each browser that you support:
   * İSTANBUL has a dot on the first letter, and ΑΣΠΡΟΣ has no accent.
   * STRASSE fits into the button.
   * The Georgian word, the Hindi word and the name in "Message to Weiß" look as they were typed.

   The developer finds the cause of a difference, often a missing tag.

4. **If you use capitals in a Georgian heading, look at their shapes.** The designer puts აკაკი there twice, with and without the setting. The capitals are all equally high and stand on the line.<sup>20</sup> The small letter კ reaches below the line:

<figure><img src="../../.gitbook/assets/case-mapping-georgian.png" alt="The Georgian word აკაკი three times. As typed, two of its letters reach below the line. In capitals in Noto Sans Georgian, all letters are taller and stand on the line. In capitals in Menlo, two letters still reach below the line."><figcaption><p>In Menlo, the capitals have the same shapes as the small letters. Chrome 159 on a Mac, December 2026. Firefox 162 did the same.</p></figcaption></figure>

The two words have to look different. If not, the cause is often a [font](../fonts/font.md) like Menlo, or an old browser.<sup>21</sup> Try [Noto Sans Georgian](../fonts/noto-fonts.md), or test another font.

### Common mistake

**Saving the text in capitals.** Somebody turns a list of customers into capitals, and later wants to change it back. That cannot be done.<sup>22</sup> STRASSE comes back as "strasse", and nothing in the data says that there was a ß. A Greek name does not get its accent back.<sup>23</sup> Keep the text the way the person typed it, and let the style change only what people see.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* `text-transform`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform) that applies case mapping. It changes how the text is shown, and not the text that is stored

### Related terms and mentions

<details>

<summary>To set text in capitals: what can go wrong with the words? (8)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. A capital is a different character and not another look of the same one, and German ß becomes two, so a label can get longer
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Greek vowels usually lose it in capitals, and software cannot put it back later, so keep the original text
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. The capital of "i" is İ in Turkish and "I" in English, so one rule for capitals cannot serve both
* [Language tag](language-tag.md): a short code that says which language a text is in. Without `tr` on it, a Turkish word gets English capitals, so each text in another language needs its own tag, and not only the page
* [Locale](locale.md): a code for a language, and often a place. A reader's locale can be English while a city on the page has a Turkish name, so choose the capitals by the language of the text
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Only some have capitals, so check this for each one you support
* [Text expansion](text-expansion.md): the growth of translated text. Capitals can add to it, because German ß becomes SS, so test the longest label in capitals
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It also lists the capital of each character that has one, but some languages need rules of their own

</details>

<details>

<summary>To plan for scripts without capitals: what makes the text stand out instead? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, with no capitals. Do not space the letters out instead, because that can break the joins between them
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages, with no capitals. The setting changes nothing there, and no error tells you that the label lost its emphasis
* [Emphasis](../../design-terms/design-tokens/emphasis.md): a combination of design decisions that draws attention to one part. If capitals are the only one, a label loses its emphasis in Hindi or Chinese, so choose a second
* [Faux bold](../fonts/faux-bold.md): a bold that the browser makes itself. If bold takes the place of capitals in Arabic or Hindi, check that the font has a real one
* [Font weight](../fonts/font-weight.md): how thick the strokes of a font are. A heavier weight can replace capitals, if the font has that weight for the script
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. It has no capitals, so a heading that relies on them looks like the text around it
* [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md): used to write Korean, with no capitals. An English label in capitals and its Korean partner do not stand out in the same way, so look at both
* [Small caps](../../design-terms/typography/small-caps.md): capitals that are about as high as small letters. A script without capitals has none of these either, and the page says what else can show a heading

</details>

<details>

<summary>To support a script with capitals: which rules does the script or the language add? (6)</summary>

* [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md): used to write Armenian. It has capital and small letters, so check that the font has both
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): used to write Russian, Ukrainian and other languages. It has capitals, so the setting works there, and the font needs both forms of each letter
* [Fallback font](../fonts/fallback-font.md): the font software uses when yours has no shape for a character. Capitals that appear can come from it, so check which font they come from before you choose one
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): used to write Greek. Σ becomes ς at the end of a word and σ in other places, so going back to small letters needs the whole word
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write languages all over the world. The same letter "i" has another capital in Turkish than in English, so the script alone does not give the rule
* [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md): the rules one language has for using a script. It decides which words take a capital. German gives one to every noun, so do not let one style decide for every language

</details>

<details>

<summary>To find out why capitals look small: is it the font? (3)</summary>

* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. When capitals look like another font or turn into boxes, the font may have no glyphs for them
* [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md): used to write Georgian, Mingrelian and Svan. Sentences do not start with a capital. Chrome 159 and Firefox 162 put Mtavruli letters under an uppercase setting, and older browsers may not, so decide whether you want that on a button
* [Noto fonts](../fonts/noto-fonts.md): a free collection of fonts for many scripts. Try its Georgian font when capitals look like small letters, to see whether your font is the cause

</details>

<details>

<summary>To save capitals in a design: where does the setting live, and who needs to know? (9)</summary>

* [Casing](../../design-terms/design-tokens/casing.md): how names in files and code use capitals, as in `backgroundColor`. That is a rule for your team, and not for the words that people read
* [Component](../../design-terms/component.md): a reusable piece of an interface. If it shows the names of people, say in its specification that they are never in capitals, also when the text around them is
* [CSS](../css.md): the code that styles web pages. Its uppercase setting follows the rules of a language only when the page says which language the text is in
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Before you release its styles for capitals, ask a developer to try "istanbul", marked as Turkish in the code. The result should be İSTANBUL
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. If yours includes capitals, decide what it does in a script that has none
* [Style](../../design-terms/design-systems/style.md): a set of properties saved under one name in Figma. The setting for capitals is in the type settings, and not beside the size and the weight, so it is easy to miss. It changes which characters are shown
* [Text style](../../design-terms/design-systems/text-style.md): saves the settings for a kind of text together. When capitals are one of them, everybody who uses the style gets that setting in every language, even where it changes nothing
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. A theme for Hindi can hold a heavier weight, where English shows the same thing with capitals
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
2. "Case is a normative property of characters in specific alphabets such as Latin, Greek, Cyrillic, Armenian, and archaic Georgian, whereby characters are considered to be variants of a single letter. These variants, which may differ markedly in shape and size, are called the uppercase letter (also known as capital or majuscule) and the lowercase letter (also known as small or minuscule)" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18 Case Mappings [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
3. "Starting with Version 8.0, the Unicode Standard includes a set of lowercase Cherokee syllables to accommodate the need to represent casing distinctions in Cherokee text" - The Unicode Standard, Version 18.0, Chapter 20, section 20.1 Cherokee [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
4. "Adlam is a casing script with right-to-left directionality" - The Unicode Standard, Version 18.0, Chapter 19, section 19.9 Adlam [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
5. No character assigned to the Arabic, Devanagari, Hangul, or Han script has an uppercase, lowercase, or titlecase mapping in the Unicode Character Database, checked by script against the 18.0 data files - UnicodeData.txt, Unicode Character Database 18.0 [https://www.unicode.org/Public/18.0.0/ucd/UnicodeData.txt](https://www.unicode.org/Public/18.0.0/ucd/UnicodeData.txt)
6. Our test, December 2026, in Chrome 159 and Firefox 162 on a Mac: each word with `text-transform: uppercase`, with its language tag and on an English page without one. Both browsers gave the same results. The label "Message to Weiß" became "MESSAGE TO WEISS", and "MESSAGE TO Weiß" with an element of its own for the name
7. "The principal example of a case mapping that depends on the locale is Turkish, where U+0131 “ı” LATIN SMALL LETTER DOTLESS I maps to U+0049 “I” LATIN CAPITAL LETTER I and U+0069 “i” LATIN SMALL LETTER I maps to U+0130 “İ” LATIN CAPITAL LETTER I WITH DOT ABOVE" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.2 Complications for Case Mapping [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
8. "I and i-dotless; I-dot and i are case pairs in Turkish and Azeri" - SpecialCasing.txt, Unicode Character Database 18.0 [https://www.unicode.org/Public/18.0.0/ucd/SpecialCasing.txt](https://www.unicode.org/Public/18.0.0/ucd/SpecialCasing.txt)
9. In German: beside the capital ẞ, "auch die Schreibung SS möglich: Straße – STRAẞE – STRASSE" - Amtliches Regelwerk der deutschen Rechtschreibung, 2024, § 25 E3, Rat für deutsche Rechtschreibung [https://www.rechtschreibrat.com/media/dummy_files/rfdr_amtliches-regelwerk_2024.pdf](https://www.rechtschreibrat.com/media/dummy_files/rfdr_amtliches-regelwerk_2024.pdf)
10. "In Greek (el), vowels lose their accent when the whole word is in uppercase (ά/Α), except for the disjunctive eta (ή/Ή)" - MDN Web Docs, text-transform [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform)
11. "For most of modern Mkhedruli writing, Mtavruli has been used as an emphatic or headline style. In Version 11.0 of the Unicode Standard, that usage was broadened to define formal case pair mappings between these forms, with Mkhedruli serving as lowercase and Mtavruli serving as uppercase" - The Unicode Standard, Version 18.0, Chapter 7, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
12. "If (and only if) the content language of the element is, according to the rules of the document language, known, then any appropriate language-specific rules must be applied as well" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, section 2.1.1 Mapping Rules [https://www.w3.org/TR/css-text-3/#text-transform-property](https://www.w3.org/TR/css-text-3/#text-transform-property)
13. "In Dutch (nl), the ij digraph becomes IJ, even with text-transform: capitalize, which only puts the first letter of a word in uppercase" - MDN Web Docs, text-transform [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-transform). In our test, December 2026, Chrome 159 and Firefox 162 gave "Ijsland" without the tag
14. "Letter case allows you to change the case of selected text", and "this is a non-destructive action" - Explore text properties, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties). The page does not say which language's rules Figma follows, and we did not test it
15. "It has no effect on the underlying content" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, section 2.1 [https://www.w3.org/TR/css-text-3/#text-transform-property](https://www.w3.org/TR/css-text-3/#text-transform-property)
16. "Case mapping, at first, appears simple. However there are variations that need to be considered when treating the full range of Unicode in diverse languages" - Internationalization Glossary, W3C Group Note [https://www.w3.org/TR/i18n-glossary/#def\_case\_mapping](https://www.w3.org/TR/i18n-glossary/#def_case_mapping)
17. "On veille donc, en bonne typographie, à utiliser systématiquement les capitales accentuées" - Questions de langue, Académie française [https://www.academie-francaise.fr/questions-de-langue](https://www.academie-francaise.fr/questions-de-langue). In our test, January 2027, Chrome 159 and Firefox 162 kept the accents in ÉTÉ and NOËL
18. "Modern Georgian uses only the mkhedruli style of lettering, though occasionally its mtavruli variants are used for emphasis or titles" - Georgian (Mkhedruli & Mtavruli) Orthography Notes, Richard Ishida [https://r12a.github.io/scripts/geor/ka.html](https://r12a.github.io/scripts/geor/ka.html)
19. "Number variables can be applied to" the font size, the font weight, the line height and more, and the letter case is in none of the lists - Overview of variables, collections, and modes, Figma Learn, read 1 January 2027 [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
20. "All letters written in the Mtavruli style appear with an equal height standing on the baseline" - The Unicode Standard, Version 18.0, Chapter 7, section 7.7 Georgian [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
21. "This situation lead Chrome and Firefox in 2018 to add workarounds to their browsers that prevented the conversion of Mkhedruli characters to Mtavruli when using CSS text-transform:uppercase" - Georgian Gap Analysis, W3C [https://www.w3.org/TR/geor-gap/](https://www.w3.org/TR/geor-gap/). In our test, December 2026, Chrome 159 and Firefox 162 both changed the letters
22. "No casing operations are reversible" - The Unicode Standard, Version 18.0, Chapter 5, section 5.18.3 Reversibility [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-5/)
23. "Automatically converting from ALL-CAPS Greek to lowercase is very difficult, since there are no indications about where the tonos accent needs to appear" - Summarized test results: case conversion, W3C Internationalization [https://www.w3.org/International/i18n-tests/results/case-conversion](https://www.w3.org/International/i18n-tests/results/case-conversion)
