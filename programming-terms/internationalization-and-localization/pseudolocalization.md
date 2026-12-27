---
term: Pseudolocalization
slug: pseudolocalization
aliases:
  - pseudo-localization
  - pseudo-loc
keywords:
  - pseudo-localization
  - pseudo-loc
level: intermediate
depth: core
summary: >-
  Pseudolocalization is a testing technique that swaps a product's text for a
  fake translation, to show whether the product is ready for a real one.
related:
  - internationalization
  - localization
  - text-expansion
child_of: internationalization
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Test your app with pseudolocales (Android Developers)
    url: https://developer.android.com/guide/topics/resources/pseudolocales
    type: code
  - title: Pseudolocalization (Microsoft Learn)
    url: >-
      https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Pseudolocalization

## Definition

Pseudolocalization is a testing technique that swaps a product's text for a fake translation, to show whether the product is ready for a real one.<sup>1</sup>

Pseudolocalization is one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.<sup>2</sup>

The fake translation is made by software, not by a translator. It changes the letters and makes the text longer, but the result can still be read, so a team can keep using the product while they test it.<sup>3</sup> For example, the English label "Settings" might be shown as "\[Šéţţîñĝš one two]": [accents](../../language-terms/writing-systems-and-scripts/diacritic.md) on the letters, extra words to add length, and a bracket at each end.<sup>4</sup>

The name borrows from [localization](localization.md), which is adapting a product to one particular language and place, with "pseudo" meaning fake. What it actually tests is the internationalization that came before.

### Why it matters in design systems

A product built in one language looks finished in that language. Every label fits its button and every sentence reads well, and nothing on the screen shows what will happen when the words change. Waiting for a real translation to find out means finding out late. Pseudolocalization needs no translator, so it can start with the first screens of a project and carry on all the way through it.<sup>5</sup>

The fake text is built up in steps, and each step is there to expose a different problem:

| Step                           | Before           | After               | What it is for                                                                        |
| ------------------------------ | ---------------- | ------------------- | ------------------------------------------------------------------------------------- |
| Swap letters for accented ones | Settings         | Šéţţîñĝš            | Text that was never passed through the swap stays plain, so it stands out<sup>6</sup> |
| Make the text longer           | Šéţţîñĝš         | Šéţţîñĝš one two    | Shows where a longer translation would not fit<sup>7</sup>                            |
| Put a marker at each end       | Šéţţîñĝš one two | \[Šéţţîñĝš one two] | If a marker is missing, the text was cut off<sup>8</sup>                              |

With that in place, a pseudolocalized screen can be read like a checklist:

| What you see                                             | What it tells you                                                                                                                                                                                            |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A label still in plain, unaccented text                  | The text was typed directly into the code, which is called hard-coding. A translator will never be sent it<sup>9</sup>                                                                                       |
| An opening bracket with no closing bracket               | The text was cut off, which is called [truncation](truncation.md). The [component](../../design-terms/component.md) did not have room for it                                                                                                    |
| One sentence shown as two or more bracketed pieces       | The sentence was glued together from separate pieces, which is called concatenation.<sup>10</sup> A translator cannot change the order of the pieces, and many languages need a different order<sup>11</sup> |
| Text overlapping its neighbours or pushed out of its box | The layout has no room for [text expansion](text-expansion.md), the growth in space that translated text often needs<sup>12</sup>                                                                            |

How much longer should the fake text be? One published rule of thumb, when the original text is English, is to add 40 percent. That figure is a guide for testing, not a measurement of any language, and in extreme cases a real translation can turn out 200 or even 400 percent longer. Text of one or two words, such as a button label, often grows by a larger share than a longer text does.<sup>13</sup>

Pseudolocalization finds many of the problems that would get in the way of a translation. It does not replace testing the real translated product,<sup>14</sup> and it leaves these things unchecked:

* **Real scripts.** Accented Latin letters are still letters of the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). Some tools also mix in [characters](../text-in-software/character.md) from other [scripts](../../language-terms/writing-systems-and-scripts/script.md) to help reveal [font](../fonts/font.md) problems,<sup>15</sup> but scattered characters are not words. Only real text shows whether a script is displayed correctly.
* **Right-to-left layout**, unless a mirrored version is used. Some platforms offer a second fake translation that turns the text [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md), so a team can check a mirrored layout without reading a right-to-left language.<sup>16</sup> It works by reversing the original characters, so it is still not [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md).<sup>17</sup>
* **Shorter and taller text.** A translation can be shorter than the original, which is hard to imitate and so is left out.<sup>18</sup> Accented Latin letters also do not show how much taller the text of another script can be.<sup>19</sup>
* **Translation quality.** No real language is involved, so there is no translation to judge. Whether the words are right, natural, and respectful can only be checked by someone who knows the language.

For a [design system](../../design-terms/design-system.md), this makes pseudolocalization a cheap habit to add to component review. Look at every component with the fake text switched on, and check it against the table above before it is released. A component that passes has not been proven in every language. A component that fails has a problem worth fixing while it is still one component, and not yet forty screens in six languages.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To use the test: when do you run it, and what does the screen tell you? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. If one sentence in it has two pairs of brackets, it was built from pieces, and a translator cannot change their order
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Make this test part of how a component is reviewed there, because one component is quicker to repair than forty screens
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. The test adds them to every text it can reach, so a label without any was probably typed into the code
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. The test makes every label longer. A real translation of a very short label can grow more than the test does
* [Truncation](truncation.md): cutting text short to fit. When a label has an opening bracket and no closing one, its end was cut off

</details>

<details>

<summary>To test a mirrored layout: is a fake translation enough? (3)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. Its letters connect, and a fake translation in Latin letters cannot show whether they do
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): used to write Hebrew, Yiddish and Ladino, from right to left. The mirrored test shows whether a layout turns round, and only real Hebrew shows whether the text is right
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. The ordinary test keeps the text running from left to right, so look for a mirrored version of it

</details>

<details>

<summary>To know what is still untested: what do you check with real text? (6)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. Some tools mix in a few from other scripts. They can help to show a font problem, and they are not words that anybody can read
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The accented letters may all look right in a font that has nothing for Thai or Arabic
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. The test uses no real one, so only somebody who knows the language can say whether the words are right
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the letters most fake translations are made of. A design that passes with them can still cut off the marks of another script
* [Localization (l10n)](localization.md): adapting a product to one language and place. The test can start before that work, and it does not replace a test of the translated product
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. In some, symbols join, stack or change places, and only real text shows whether that works

</details>

<details>

<summary>Backlinks: 11 pages that link to Pseudolocalization</summary>

**Internationalization & localization terms (4):** [Internationalization (i18n)](internationalization.md) · [Localization (l10n)](localization.md) · [Text expansion](text-expansion.md) · [Truncation](truncation.md)

**Language & linguistic terms (2):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Language](../../language-terms/linguistics/language.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md)

**Text encoding & character terms (1):** [Character](../text-in-software/character.md)

</details>

### Further learning

* Code & specs: [Test your app with pseudolocales (Android Developers)](https://developer.android.com/guide/topics/resources/pseudolocales)
* Foundations: [Pseudolocalization (Microsoft Learn)](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)

## Cited sources

1. "With pseudolocalization, you can verify that your product is localizable without actually localizing into a real language" and "Pseudotranslation is an automated transformation of source text" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
2. "Many potential issues in localization can be discovered independently from actual translation" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
3. "Pseudotranslation is an automated transformation of source text. It simulates common effects of translation that commonly cause issues with a product. The transformation is readable enough that the product can still be used and tested without knowing a foreign language" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
4. "adds Latin accents to the base English UI text, expands the original text by adding non-accented text, and brackets each message unit to expose potential issues from expanded text" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
5. "The pseudolocalization strategy can be applied in the earliest phases of development before translation begins. The strategy is sustained throughout the development cycle for continual testing and validation" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
6. "Resources that haven't been exposed to localization are readily apparent because they won't be pseudo-translated" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
7. "Expand the string to simulate the longer strings that can result from translation. Expanded strings reveal layout and truncation issues" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
8. "Wrapping a string instantly reveals truncations in the product user interface because the delimiter is missing" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
9. "Hardcoded strings, which can't be sent to translation, display as unaccented text in the pseudolocale to make them noticeable" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
10. "String concatenation, which displays as one message split across two or more brackets" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
11. "String concatenation can also make correct translation impossible, because different languages might require a different order of parts or a completely different sentence structure" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
12. "UI layout issues caused by text expansion, showing where the UI can break due to text length" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
13. "When the source language is English, a good heuristic is to lengthen the text by 40%. In practice, there can be extreme cases where a string may be 200% or even 400% longer when translated into a real language. Strings that are one or two words commonly grow proportionally longer than strings with more words" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
14. "While pseudotranslation can help discover many potential issues with localization, it isn't a complete replacement for validating the translated application" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
15. "Pad text to the expansion length using characters from other scripts, such as Greek, Cyrillic, Asian, and Indic scripts. Adding text from other scripts helps reveal clipping and font-handling issues" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
16. "Pseudolocales can help you make an RTL version of your app, even if you don't write or speak any RTL languages" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
17. "sets the text direction of the original left-to-right messages to the right-to-left direction, which reverses the order of the characters in the original message" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
18. "Translations can also be shorter than the source text. Shrinkage generally causes fewer issues than growth and is challenging to simulate, so isn't used with pseudo" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
19. "It is very common for non-Latin text to have much taller characters than Latin text" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
