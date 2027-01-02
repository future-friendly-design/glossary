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
depth: deep
summary: >-
  Pseudolocalization is a testing technique that swaps a product's text for a
  fake translation, to show whether the product is ready for a real one.
related:
  - internationalization
  - localization
  - text-expansion
child_of: internationalization
status: voice-passed
updated: 2027-01-02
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

For example, here is one card in English, and with fake text:

<figure><img src="../../.gitbook/assets/pseudolocalization-card.png" alt="Two versions of one card. In English it says Settings, You have 3 new messages, and Save on a button. With fake text, the title has accents and extra words, and ends in three dots with no closing bracket. The message is in two separate pairs of brackets with the number 3 between them. The button still says Save."><figcaption><p>The fake text shows three problems that the English card hides. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Software makes the fake text, and not a translator. "Settings" became "\[Šéţţîñĝš one two three four]". People who read English can still read it, so they can use the product while they test it.<sup>2</sup> Each change is there for a reason:

| Change | What it shows |
| --- | --- |
| [Accents](../../language-terms/writing-systems-and-scripts/diacritic.md) on the letters | Text that still has no accents did not come from the list of texts to translate<sup>3</sup> |
| Extra words | Where a longer translation would not fit<sup>4</sup> |
| A bracket at each end | Where the text was cut, because a bracket is missing<sup>5</sup> |

This gives a checklist:

| What you see | What it means | Who repairs it |
| --- | --- | --- |
| Plain text, like "Save" in the picture | Often, somebody typed the text into the code, and no translator will get it<sup>6</sup> | The developer |
| No closing bracket, like the title | The text was cut, which is called [truncation](truncation.md) | The designer decides what the component does, and the developer builds it |
| One sentence in two pairs of brackets, like the message | The sentence was put together from pieces. A translator cannot change their order, and another [language](../../language-terms/linguistics/language.md) may need another one<sup>7</sup> | The developer and the writer make it one message |
| Text that covers its neighbour or leaves its box | There is no room for [text expansion](text-expansion.md), the growth of translated text<sup>8</sup> | The designer and the developer |

Not every sign is a mistake. Brand names and names that people typed stay plain. Dates and prices, which software writes, can too. Two separate labels beside each other have a pair each.

The test does not replace a test of the real translation.<sup>9</sup> It cannot show these things:

* **Another [script](../../language-terms/writing-systems-and-scripts/script.md),** a set of symbols used to write one or more languages. The accented letters are still [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md). They do not show whether [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters join, whether your [font](../fonts/font.md) has Thai, or whether taller text [fits its lines](../../design-terms/typography/line-height.md).
* **The layout from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md).** Some tools have a second fake language for this. That language runs the page from right to left and shows the English text backwards,<sup>10</sup> but it is not real Arabic or [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md).
* **Text that gets shorter.** The test leaves this out.<sup>11</sup>
* **Whether the words are right.** Only people who read the language can say that. The page on [localization](localization.md) explains their test.

Pseudolocalization is one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other languages and places. "Pseudo" means fake.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), pseudolocalization is part of how your team tests [components](../../design-terms/component.md), and is related to text expansion and truncation. It matters because the team can see a label that breaks before anybody has translated a word, while it is still one component and not forty screens. So your team has to decide which of the problems in fake text stop a release, and who looks for them. Then people who read another language get a product with room for their words.

Say your team has built the card from the picture, and German comes next year. In English, the card looks finished. With the fake text, the designer sees three problems, and nobody had to wait for a translator.

The team takes these steps:

1. **Decide what stops a release, and write it down.** For example, stop it for a cut in a text that may never be cut, for text that was typed into the code, and for a sentence in pieces. There, people lose words, or a translator cannot change them. A label that people can read, and that only looks less good, does not stop the release. The designer still repairs it afterwards. The page on truncation helps with the list of text that may never be cut.
2. **Try it in the design file first.** This needs no developer. The designer copies the component and pastes these texts into it, one after the other. Both have more than 30 characters, enough for a label of up to 15:
   * `[Šéţţîñĝš one two three four five]` has spaces, so it can wrap, which means that it continues on the next line.
   * `[Šéţţîñĝšéţţîñĝšéţţîñĝšéţţîñĝš]` is one long word, like those in German or Finnish.

   For a longer label, the first step on the page about text expansion gives the length.

3. **Switch it on in the product.** The developer does this in a test version, and never in the one that customers get. "[In practice](#in-practice)" shows how.
4. **Look at every component that shows text, before each release.** The designer opens each one with the fake text, at the width of a small phone (320 pixels), and compares it with the checklist. Start with buttons, tabs and table headings, because short labels grow the most.<sup>12</sup> The people in the last column of the checklist repair what stops the release, and the designer looks again.

   If a tool swaps your list of texts, then check the names that only a screen reader says too, such as "More" for a button with three dots. You cannot see them on the screen. The developer opens the accessibility tree, the list that the browser gives to a screen reader. In Chrome's developer tools, it is under Elements, Accessibility, and in Firefox's under Accessibility.<sup>13</sup> Open each menu first, because the names in a closed one can be missing. A name without accents was often typed into the code. The short piece of code under "In practice" leaves many of these names as they are, so do not use this check after it.
5. **Test the real translation too,** when it is ready, with people who read the language. Look then at everything that the fake text cannot show, such as Arabic letters that join.

A long fake word may break onto the next line without a hyphen. That is right too.

### Common mistake

**Testing short labels with 40% more text.** Microsoft suggests this number for English text. The same page says that a real translation can be "200% or even 400% longer", which is 3 or 5 times as long.<sup>14</sup> So "Save" can pass this test, and its translation can still be cut. Use the rule from text expansion: never less than 25 characters.

### In practice

* **On any web page, in a minute.** The developer opens a test page and the browser's console, a place to run code, and pastes this:

  ```js
  const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (texts.nextNode()) {
    const node = texts.currentNode, t = node.data.trim();
    if (t && !node.parentElement.closest("script, style")) node.data = `[${t} ${t.repeat(Math.ceil(21 / t.length))}]`;
  }
  ```

  "Save" becomes "\[Save SaveSaveSaveSaveSaveSave]", 31 characters with one long word. Load the page again, and it is gone. This worked in Chrome 159 and Firefox 162.<sup>15</sup> It shows only where there is no room. It changes text that was typed into the code too, so it cannot show you which text that is. And a sentence with one bold word gets several pairs of brackets, which is not a mistake here.
* **For the whole test, use a tool that swaps the list of texts.** The developer looks for "pseudo" in the documentation of the tool that your product uses for translations. FormatJS, a set of code for web pages, has it.<sup>16</sup> Android and Apple's Xcode have fake languages for apps, also one that runs from right to left.<sup>17</sup> <sup>18</sup> We did not try these three. If the tool makes short labels shorter than 25 characters, test those with the two texts from step 2.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To use the test: when do you run it, and what does the screen tell you? (6)</summary>

* [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md): a language that builds words from many small parts, such as Finnish. Its words can be very long, so put one long word with no spaces in the test
* [Component](../../design-terms/component.md): a reusable piece of an interface. If one sentence in it has two pairs of brackets, it was built from pieces, and a translator cannot change their order
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Make this test part of how a component is reviewed there, because one component is quicker to repair than forty screens
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. The test adds them to every text it can reach, so a label without any was probably typed into the code
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. The test makes every label longer. A very short label can grow more than many tools add, so test it with at least 25 characters
* [Truncation](truncation.md): cutting text short to fit. When a label has an opening bracket and no closing one, its end was cut off

</details>

<details>

<summary>To test a mirrored layout: is a fake translation enough? (3)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. Its letters connect, and a fake translation in Latin letters cannot show whether they do
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): used to write Hebrew, Yiddish and Ladino, from right to left. The mirrored test shows whether a layout turns round, and only real Hebrew shows whether the text is right
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. The ordinary test keeps the text running from left to right, so look for a mirrored version of it

</details>

<details>

<summary>To know what is still untested: what do you check with real text? (7)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. Some tools mix in a few from other scripts. They can help to show a font problem, and they are not words that anybody can read
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The accented letters may all look right in a font that has nothing for Thai or Arabic
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. The test uses no real one, so only somebody who knows the language can say whether the words are right
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the script most fake translations are written in. A design that passes with them can still cut off the marks of another script
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. Thai and Arabic can reach further up and down than the accented letters of the fake text, so test them with real words
* [Localization (l10n)](localization.md): adapting a product to one language and place. The test can start before that work, and it does not replace a test of the translated product
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. In some, symbols join, stack or change places, and only real text shows whether that works

</details>

<details>

<summary>Backlinks: 6 pages that link to Pseudolocalization</summary>

**Internationalization & localization terms (4):** [Internationalization (i18n)](internationalization.md) · [Localization (l10n)](localization.md) · [Text expansion](text-expansion.md) · [Truncation](truncation.md)

**Language & linguistic terms (2):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Language](../../language-terms/linguistics/language.md)

</details>

### Further learning

* Code & specs: [Test your app with pseudolocales (Android Developers)](https://developer.android.com/guide/topics/resources/pseudolocales)
* Foundations: [Pseudolocalization (Microsoft Learn)](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)

## Cited sources

1. "With pseudolocalization, you can verify that your product is localizable without actually localizing into a real language" and "Pseudotranslation is an automated transformation of source text" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
2. "The transformation is readable enough that the product can still be used and tested without knowing a foreign language" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
3. "Resources that haven't been exposed to localization are readily apparent because they won't be pseudo-translated" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
4. "Expand the string to simulate the longer strings that can result from translation. Expanded strings reveal layout and truncation issues" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
5. "Wrapping a string instantly reveals truncations in the product user interface because the delimiter is missing" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
6. "Hardcoded strings, which can't be sent to translation, display as unaccented text in the pseudolocale to make them noticeable" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
7. "String concatenation can also make correct translation impossible, because different languages might require a different order of parts or a completely different sentence structure" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
8. "UI layout issues caused by text expansion, showing where the UI can break due to text length" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
9. "While pseudotranslation can help discover many potential issues with localization, it isn't a complete replacement for validating the translated application" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
10. "sets the text direction of the original left-to-right messages to the right-to-left direction, which reverses the order of the characters in the original message" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
11. "Translations can also be shorter than the source text. Shrinkage generally causes fewer issues than growth and is challenging to simulate, so isn't used with pseudo" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
12. "Strings that are one or two words commonly grow proportionally longer than strings with more words" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
13. "toggle Show accessibility tree" - Accessibility features reference, Chrome DevTools [https://developer.chrome.com/docs/devtools/accessibility/reference](https://developer.chrome.com/docs/devtools/accessibility/reference), and "a tree diagram representing all the items in the accessibility tree for the current page" - Accessibility Inspector, Firefox Source Docs [https://firefox-source-docs.mozilla.org/devtools-user/accessibility_inspector/index.html](https://firefox-source-docs.mozilla.org/devtools-user/accessibility_inspector/index.html). Our test, January 2027, in Chrome 159: the tree had the title of the page, the name of a button with three dots, the description of a picture and the hint in a field. It did not have a button in a hidden menu
14. "When the source language is English, a good heuristic is to lengthen the text by 40%. In practice, there can be extreme cases where a string may be 200% or even 400% longer when translated into a real language" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
15. Our test, December 2026, on a page with a heading, a sentence and four buttons. The code found a button with a fixed width and one that cannot break a long word. It changes the text of a dropdown and of a field with several lines too, and not what is typed in a field with one line, or the description of an image
16. "Whether we should compile messages into pseudo locales instead", with `en-XA` as one of them, and "Requires --ast" - CLI, FormatJS, read 30 December 2026 [https://formatjs.github.io/docs/tooling/cli](https://formatjs.github.io/docs/tooling/cli)
17. "adds Latin accents to the base English UI text, expands the original text by adding non-accented text, and brackets each message unit to expose potential issues from expanded text" - Test your app with pseudolocales, Android Developers [https://developer.android.com/guide/topics/resources/pseudolocales](https://developer.android.com/guide/topics/resources/pseudolocales)
18. "Double-Length Pseudolanguage: Doubles the length of localizable strings", "Accented Pseudolanguage: Adds accents to the localizable strings" and "Right-to-Left Pseudolanguage: Runs the app as if the language has right-to-left writing direction" - Test localizations, Xcode Help, Apple, read 30 December 2026 [https://help.apple.com/xcode/mac/current/en.lproj/dev499a9529e.html](https://help.apple.com/xcode/mac/current/en.lproj/dev499a9529e.html)
