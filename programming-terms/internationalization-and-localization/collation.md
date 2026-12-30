---
term: Collation
slug: collation
aliases: [sort order, Unicode Collation Algorithm, UCA]
keywords:
  - sort order
  - Unicode Collation Algorithm
  - UCA
tags: [i18n-engineering]
level: intermediate
depth: core
summary: Collation is the set of rules that software follows to put text in order, for example when it sorts a list of names.
related: [locale, icu, cldr, localization, internationalization]
child_of: internationalization
status: voice-passed
updated: 2026-12-29
contributors: [sam-gordashko]
further_reading:
  - title: "Intl.Collator (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator
    type: code
  - title: "UTS #10: Unicode Collation Algorithm"
    url: https://www.unicode.org/reports/tr10/
    type: authority
license: CC-BY-4.0
---

# Collation

## Definition

Collation is the set of rules that software follows to put text in order, for example when it sorts a list of names.<sup>1</sup>

Collation is one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>2</sup> Internationalization is the design and development work that makes a product able to be adapted to other languages and places.

Alphabetical order is one kind of collation. It is the kind used by languages written with an [alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md), and even those languages do not agree with each other about it.

### Why it matters in design systems

Open a contacts screen, a country picker, or a table with a column you can sort, and the entries arrive in order. In English that order is called alphabetical, and it feels like a fact about the letters instead of a decision somebody made. It is a decision, and [languages](../../language-terms/linguistics/language.md) can make it differently: languages that share the same letters do not all agree on where those letters go.<sup>3</sup>

Here are the same five entries, sorted three ways:

| Sorted by | Result |
| --------- | ------ |
| Swedish rules | anna, Olle, Zorn, Äpple, Östen |
| German rules | anna, Äpple, Olle, Östen, Zorn |
| The numbers the characters are stored as, with no language rules | Olle, Zorn, anna, Äpple, Östen |

In Swedish, ä is a letter of its own and comes after z,<sup>4</sup> and so does ö.<sup>5</sup> German has two ways to sort ä: with the other forms of a, as in this table, or like ae.<sup>6</sup> Neither list is wrong. Each one is right for the people who read that language, and wrong for the others.

The third row is the one to watch for. A computer stores every [character](../text-in-software/character.md) as a number, and sorting by those numbers is the least work for the code, so it is often what happens when nobody asks for anything better. It gives an order that no language uses.<sup>7</sup> In the stored numbers `Z` is 90 and `a` is 97, which is why `Zorn` lands ahead of `anna`.

The cost of a wrong order falls on the person looking for something. Someone who reads Danish expects Søren after Sylt, because Danish puts ø after z.<sup>8</sup> Someone who expects ø to sit with o looks between Sorem and Soret, does not see the name, and decides it is missing.<sup>9</sup> Nothing was lost. The list was in an order they could not use.

Language is not the only thing that changes the order. Inside a single language, a dictionary and a phone book can sort the same words differently.<sup>10</sup>

Not every [script](../../language-terms/writing-systems-and-scripts/script.md) has one fixed order to fall back on. [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) can be sorted by how they are pronounced or by how they are drawn.<sup>11</sup> Sorting them by sound usually needs the pronunciation to be kept with the text,<sup>12</sup> which in a product can mean one more field in the form and one more column in the data.

Search follows sorting. If the rules of a language sort two symbols as the same one, a search in that language should treat them as the same one too.<sup>13</sup> A search can also ignore accents, so that `Zoe` finds `Zoë`, and the rules for that differ by language too. With English rules, `Ostlund` finds `Östlund`. With Swedish rules it does not.<sup>14</sup>

The shared rulebook for all of this is the Unicode Collation Algorithm. It gives one starting order for every character, built so that it can be adjusted for each language.<sup>15</sup> It is published as Unicode Technical Standard #10, which is a specification of its own and not a part of the [Unicode Standard](../text-in-software/unicode-standard.md).<sup>16</sup> The adjustments for many languages are published in [CLDR](cldr.md), a public collection of language conventions. Software chooses a set of rules from a [locale](locale.md), the code that says which language and regional conventions the reader expects. The order follows the reader and not the names: in a list of cities, a German reader expects a Swedish city in its German place too.<sup>17</sup>

Those published rules are worth reading before you trust what you remember about a language. The standard rules for Spanish move one letter: ñ goes after n.<sup>18</sup> A second, optional set of Spanish rules, called traditional, also sorts ch after c and ll after l.<sup>19</sup> Which of the two a Spanish reader expects is a question to ask, and the answer may differ between a phone book and a product catalogue.

For a [design system](../../design-terms/design-system.md), this turns "sort A to Z" into three questions for every sorted list: which language's order, for what purpose, and what happens to an entry in a script that has no A and no Z. Write the answers into the specification of the [component](../../design-terms/component.md). And look at the label on the control, because a sort button that says "A to Z" has already assumed the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* Sort order: the name on [MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator), a reference site for web developers

### Related terms and mentions

<details>

<summary>To choose the order of a list: whose rules does it follow? (5)</summary>

* [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md): a type of script with separate letters for consonants and vowels. Alphabetical order is only one way to sort, and two languages with the same alphabet can order it differently
* [CLDR](cldr.md): a shared collection of data about languages. It has the sorting rules for many of them. Read those before you trust what you remember: the standard rules for Spanish do not give `ch` a place of its own
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Swedish puts `ä` after `z` and German can put it with `a`, so the same names can come in another order
* [Locale](locale.md): a code for a language, and often a place. The software uses it to choose the rules, so check that it gets the reader's locale and not the developer's
* [Unicode Standard](../text-in-software/unicode-standard.md): the published specification of Unicode. The shared rules for sorting are not in it. A developer finds them in a separate one, Unicode Technical Standard #10

</details>

<details>

<summary>To sort names in several scripts: where does each one go? (4)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. A language picker puts these names in many scripts into one list, and there is no simple rule for their order
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. To sort names by sound, software needs to know how each one is said, and a form can need a second field for that
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a script used to write languages all over the world. A button that says "A to Z" does not tell people where names in other scripts are
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Many have no A to Z, so decide where the names written in them go

</details>

<details>

<summary>To build the list: what happens when nobody chooses the rules? (3)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores, as a number. Code that sorts by those numbers puts `Zorn` before `anna`, which is not the order of any language
* [Component](../../design-terms/component.md): a reusable piece of an interface. In the specification of each one that sorts, such as a table, say which language's order it uses, and if it sorts like a dictionary or like a phone book
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write the rule for sorted lists there, because somebody who does not see a name in its usual place may think that it is missing

</details>

<details>

<summary>Backlinks: 12 pages that link to Collation</summary>

**Internationalization & localization terms (5):** [CLDR](cldr.md) · [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Localization (l10n)](localization.md)

**Language & linguistic terms (3):** [Autonym](../../language-terms/linguistics/autonym.md) · [Language](../../language-terms/linguistics/language.md) · [Phoneme](../../language-terms/linguistics/phoneme.md)

**Text encoding & character terms (4):** [Grapheme](../text-in-software/grapheme.md) · [Normalization](../text-in-software/normalization.md) · [Unicode](../text-in-software/unicode.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

</details>

### Further learning

* Code & specs: [Intl.Collator (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator)
* Foundations: [UTS #10: Unicode Collation Algorithm](https://www.unicode.org/reports/tr10/)

## Cited sources

1. "Collation is the general term for the process and function of determining the sorting order of strings of characters" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
2. "Examples include date and time formats, local calendars, number formats and numeral systems, sorting and presentation of lists" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
3. "Collation varies according to language and culture: Germans, French and Swedes sort the same characters differently" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
4. "Swedish treats ä as an individual letter, sorting it after z in the alphabet" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
5. Table 1, Example Differences: "Swedish: z < ö German: ö < z" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
6. "German, however, sorts it either like ae or like other accented forms of a" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
7. "it is not even possible to arrange the encoding for characters so that simple binary string comparison produces the desired collation order for any particular language" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1.1.1 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
8. "a few languages, such as Norwegian and Danish, sort ø as a unique element after z" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
9. "A user will look for "Søren" between "Sorem" and "Soret", not see it in the selection, and assume the string is missing" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
10. "even within the same language, dictionaries may sort differently than phonebooks or book indices" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
11. "For non-alphabetic scripts such as East Asian ideographs, collation can be either phonetic or based on the appearance of the character" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
12. "Phonetic sorting of Han characters requires use of either a lookup dictionary of words or, more typically, special construction of programs or databases to maintain an associated phonetic spelling for the words in the text" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1.4 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
13. "if two letters are treated as identical base letters for sorting, then those letters should also be treated as identical for searching" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1.5 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
14. "an unaccented query character matches that character or any accented version of that character" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 11.2 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html). Our own test, December 2026, in Chrome 159 and Firefox 162, with `Intl.Collator`, the setting `usage: "search"` and `sensitivity: "base"`, for `en` and `sv`
15. "This standard includes the Default Unicode Collation Element Table (DUCET), which is data specifying the default collation order for all Unicode characters, and the CLDR root collation element table that is based on the DUCET. This table is designed so that it can be tailored to meet the requirements of different languages and customizations" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1.9 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
16. "A Unicode Technical Standard (UTS) is an independent specification. Conformance to the Unicode Standard does not imply conformance to any UTS" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, Status [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
17. "Collation is not a property of strings. In a list of cities, with each city correctly tagged with its language, a German user will expect to see all of the cities sorted according to German order" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
18. The `standard` collation for Spanish holds one rule, `&N<ñ<<<Ñ` - CLDR 48, common/collation/es.xml [https://github.com/unicode-org/cldr/blob/release-48/common/collation/es.xml](https://github.com/unicode-org/cldr/blob/release-48/common/collation/es.xml)
19. The `traditional` collation for Spanish adds two rules, `&C<ch<<<Ch<<<CH` and `&l<ll<<<Ll<<<LL` - CLDR 48, common/collation/es.xml [https://github.com/unicode-org/cldr/blob/release-48/common/collation/es.xml](https://github.com/unicode-org/cldr/blob/release-48/common/collation/es.xml)
