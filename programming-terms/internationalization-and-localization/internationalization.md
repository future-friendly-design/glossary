---
term: Internationalization (i18n)
slug: internationalization
aliases:
  - i18n
keywords:
  - i18n
level: foundational
depth: deep
summary: Internationalization is the design and development work that makes a product able to be adapted to other languages and places.
related:
  - localization
  - locale
  - text-expansion
  - pseudolocalization
contrasts_with:
  - localization
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Internationalization (MDN)
    url: https://developer.mozilla.org/en-US/docs/Glossary/Internationalization
    type: code
  - title: Localization vs. Internationalization (W3C)
    url: https://www.w3.org/International/questions/qa-i18n
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Internationalization (i18n)

## Definition

Internationalization is the design and development work that makes a product able to be adapted to other languages and places.<sup>1</sup>

It is often written "i18n", because there are 18 letters between the "i" and the "n".<sup>2</sup>

For example, here is one card in three languages:

<figure><img src="../../.gitbook/assets/internationalization-three-cards.png" alt="One card in English, German and Arabic, with a picture of a cup, a title, a price and a button with an arrow. In German, the title needs two lines, and the button is wider and stands lower. In Arabic, the picture is on the right, the text starts on the right, and the arrow stands left of the label and points left. The price is €12.50 in English and 12,50 € in German, and has the digits ١٢٫٥٠ in Arabic. The handle of the cup is on the right in all three."><figcaption><p>The words, the price and the sides change. The picture of the cup does not. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

This is one [component](../../design-terms/component.md), and some of its parts can change. A product that was made in one [language](../../language-terms/linguistics/language.md) often has parts that cannot. Internationalization finds and changes them:

| What can change | What goes wrong when it cannot | What the team does |
| --- | --- | --- |
| The words | A translator cannot reach words that were typed into the code | Keeps every text in a list apart from the code, and loads a translated list in its place.<sup>3</sup> The list also has names that nobody sees and a screen reader says aloud, such as "More" for a button with three dots<sup>4</sup> |
| How long a text is ([text expansion](text-expansion.md)) | A longer label is cut off ([truncation](truncation.md)), or leaves its box | Lets the text wrap onto the next line, and lets the box grow<sup>5</sup> |
| The order of a sentence | The pieces "You have", "3" and "new messages" come out in the wrong order<sup>6</sup> | Writes a whole sentence with a gap for the number,<sup>7</sup> in a version for each form, such as "You have {count} new message" for 1 and "You have {count} new messages" for 3. Code such as [ICU](icu.md) picks the version and fills the gap |
| Dates, numbers, prices, and times such as "2 hours ago" | 03/04 is March 4 in the United States, and 3 April in most of Europe<sup>8</sup> | Saves the date, the number, or the amount with its currency. Software writes the text for the reader's [locale](locale.md), a code for a language and often a place, with shared data ([CLDR](cldr.md))<sup>9</sup> |
| The order of a list ([collation](collation.md)), and capitals ([case mapping](case-mapping.md)) | People do not find a name, or a word in capitals is spelled wrongly | Names the language in the code that sorts the list or changes the letters<sup>10</sup> <sup>11</sup> |
| The side where a line starts ([text direction](../../language-terms/writing-systems-and-scripts/text-direction.md)) | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) and [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) start on the right,<sup>12</sup> and icons and space stay on the wrong side | Describes sides as start and end, and not as left and right.<sup>13</sup> Flips the arrows that mean next or back<sup>14</sup> |
| The [characters](../text-in-software/character.md) | A name in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages, is not saved, or shows as empty boxes | Stores text with [Unicode](../text-in-software/unicode.md),<sup>15</sup> chooses [fonts](../fonts/font.md) that have a shape for each character ([font coverage](../fonts/font-coverage.md)),<sup>16</sup> and marks the language of a text with a [language tag](language-tag.md)<sup>17</sup> |
| How people type | A chat sends half a message ([input method editor](input-method-editor.md)), or a shortcut is on another key ([keyboard layout](keyboard-layout.md)) | Tests text fields with an input method editor, and shortcuts with other keyboards<sup>18</sup> |

**Internationalization is easy to mix up with [localization](localization.md).** Localization adapts a product to one language and place, translation included, and starts again with each language. Designers and developers do the internationalization first, and make the translation possible.<sup>19</sup>

**Most of it is done once.** When GOV.UK Pay, a service for paying the UK government online, added Welsh, most of the work was making the product easy to translate.<sup>20</sup> Many languages could then use the same pages, but Arabic would need changes to them.<sup>21</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), internationalization (making a product able to be adapted to other languages and places) is part of your components and of content, the words in your product, and is related to text direction and to localization. It matters because a component is made once and used on many screens. A side or a width that cannot change is then wrong on all of them. One [line height](../../design-terms/typography/line-height.md) may not suit every language, so it may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../../design-terms/design-token.md) (named design decisions) that changes with the active language. So your team has to decide which words, sizes and sides in a component are fixed, and which can change with the language. Then people can read and use the whole component in their own language.

Say your product has this card, only in English. The team takes these steps before anybody translates it:

1. **Go through the component part by part.** The designer writes this table into its specification, the page that says how it looks and behaves:

   | Part | What is fixed | What can change |
   | --- | --- | --- |
   | Picture | Its size and the drawing: the handle of the cup stays on the right | Its side, and the file. It has no words in it, because a translator cannot reach them |
   | Title | All of it can be read | The number of lines and the line height, and with them the height of the card |
   | Price | The amount and the currency | The [digits](../../language-terms/writing-systems-and-scripts/digit.md), the comma, the side of the currency sign. Software writes them |
   | Button | Its smallest height | Its width and its number of lines |
   | Arrow | Its size, its place after the label, and the space between them | The side, and the way it points |

2. **Build it.** The developer takes each text from the list and the line height from a token, gives the button a minimum height and no fixed width, lets its label wrap, and uses start and end in the code. The arrow follows the direction in the code, and not the language.
3. **Test the room.** The developer puts fake text into the card ([pseudolocalization](pseudolocalization.md)). The designer looks: can you read all of the title and the label, do both stay inside the button and the card, and does the arrow keep its size? If a tool made the fake text from your list, also check the names that only a screen reader says, as that page shows, because you cannot see that one is still in English. After a repair, look at the English card again.
4. **Test the sides.** The developer switches the test version to right to left, as the product will for Arabic. On a web page, that is `dir="rtl"`. Switch the fake text off first, because a long fake word can stick out here although the button is right. The words can stay in English. The designer compares the card with the Arabic one:
   * The picture stands on the right, and the handle of the cup is still on its right side.
   * The arrow stands left of the label and points left, with the same space between them.

   Some parts can still stand as in English, because the code gives them a direction of their own, so look again when the words are in Arabic.

5. **Test the price.** The developer shows 1,234.50 Canadian dollars for `en-CA`, `fr-CA` and `fr-FR`. The designer compares them with the three prices on the page about locale.

The designer reports what is different, and the developer finds the cause. For the sides, it is often a left or right in the code, in place of start or end.

The component is ready when it passes these three tests, and all its texts are in the list. Whether taller text fits, and whether the words are right, is a test for localization.

### Common mistake

**Leaving it until somebody asks for a second language.** By then, the words are in the code, and the components fit only one language. Changing a finished product is much harder and slower than planning for it from the start.<sup>22</sup>

### In practice

* **Name component [children](../../design-terms/design-systems/child-component.md) based on logical property names.** Children are the parts inside, such as the icon in a button. Logical properties are names in [CSS](../css.md), the code that styles web pages, that say start and end, and not left and right: `padding-inline-start`, and not `padding-left`.<sup>23</sup> Use the same two words for the layers in your design file, and for [properties](../../design-terms/design-systems/component-property.md) and tokens that are about one side: `icon-start`, and not `icon-left`. The start is on the left in English and on the right in Arabic,<sup>24</sup> and the name is right in both. The designer and the developer agree on it before the component is published. A new name later can be a [breaking change](../../design-terms/breaking-change.md).
* **In the rules for the words in your product, ask for whole sentences.** "You have {count} new messages" is one message. It also holds the version for 1, "You have {count} new message", and another language can need more versions, as the page on ICU shows. A translator has to be able to move the gap to any place in it.<sup>25</sup>

***

## References

**Also called:**

* i18n: the short form, also used by the [W3C](https://www.w3.org/International/questions/qa-i18n), which writes standards for the web

### Related terms and mentions

<details>

<summary>To plan the work: what has to be done first, and how do you test it? (2)</summary>

* [Localization (l10n)](localization.md): adapting a product to one language and place, translation included. It comes after internationalization: a translator cannot make a button wider, so a designer has to leave the room first
* [Pseudolocalization](pseudolocalization.md): a test that swaps your text for a fake translation. Run it before any translator starts, because it shows labels that may be cut off, and text that a translator would never receive

</details>

<details>

<summary>To add a language: what do you find out first? (5)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. Show it in the language picker, because somebody who cannot read the rest of the page still has to find it
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. A second country can bring a new language, or the same one with other habits. A new language can change the script, the fonts and the layout of your components
* [Language tag](language-tag.md): a short code that says which language a piece of text is in. Without it, a screen reader can read French aloud as if it were English
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. A language in a script you already support is usually a smaller job than one that brings a new script
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): a script together with the rules of one language. Check both, because two languages in one script can still have different spelling and punctuation

</details>

<details>

<summary>To design components that hold any language: what happens when the words change? (7)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Let its text wrap and its box grow, because a button drawn to fit "Search" may cut off a translation
* [Component library](../../design-terms/design-systems/component-library.md): the components a team publishes for others to use. When you change what a component does with a long label, publish the library again, or products keep the version they have
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Settle there whether text wraps, grows its box or is cut, because the same question comes up again on every screen
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. Some languages need more of it, so a box with a fixed height can cut off their marks
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. The shortest labels tend to grow the most, so test buttons and tabs first
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. A theme for a language can hold a higher line height, and the component stays the same
* [Truncation](truncation.md): cutting text short to fit. It hides words from the reader, so make it the last choice

</details>

<details>

<summary>To name spacing, layers and properties: does the name still fit when the layout is mirrored? (6)</summary>

* [Breaking change](../../design-terms/breaking-change.md): an update that other people have to repair in their code or designs. A new name for a layer can be one, so agree on `icon-start` before you publish the component
* [Child component](../../design-terms/design-systems/child-component.md): a part made to go inside one component. Name an icon before the label `icon-start` and not `icon-left`, because an icon before the label sits on the right in Arabic
* [Component property](../../design-terms/design-systems/component-property.md): something you can change on a component. If it is about a side, choose "start" or "end" from the first version, because renaming it later can break other people's work
* [CSS](../css.md): the code that styles web pages. The property `padding-inline-start` puts space at the start of a line, on the side that the direction of the page sets. With `padding-left`, the space always stays on the left
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. One that says "left" in its name is wrong in a mirrored layout, although its value may still be right
* [Spacing](../../design-terms/design-tokens/spacing.md): the empty space around and between things. Space saved as `left` is on the wrong side in a mirrored layout, so name the space on one side of a label `start` or `end`

</details>

<details>

<summary>To support another direction: which way does the text run, and what moves? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. A line starts on the right, so the arrow for "next" has to point left
* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): left-to-right and right-to-left text in one line, such as a brand name in Latin letters in an Arabic sentence. Test components with both, because an Arabic page can have an English name or a web address in it
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): used to write Hebrew, Yiddish and Ladino, from right to left. Numbers inside the text still run from left to right, so test a line that has both
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): the direction of the Latin script and of most others. A web page uses it when nobody sets a direction, so a team can design for this direction without noticing
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. A developer has to set it for the page, because naming the language in the code does not do it
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Look it up for each script you plan to support, before you decide where labels and icons go
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom, as in the traditional Mongolian script. A button that grows wider for a longer label has to grow taller when the label is vertical

</details>

<details>

<summary>To follow the rules of each language and place: what should software look up, so that nobody types it in? (6)</summary>

* [Case mapping](case-mapping.md): changing small letters to capitals, or back. The capital of "i" is İ in Turkish, so software needs to know the language of the text, and not the language of the reader
* [CLDR](cldr.md): a shared collection of data about languages. It holds how dates, numbers and plurals are written in many of them, so check that yours is there before you collect it yourself
* [Collation](collation.md): the rules for putting text in order. Swedish puts ä after "z" and German can put it with "a", so software needs to know whose rules to use
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Many scripts have digits of their own, so find out which ones your readers expect
* [ICU](icu.md): ready-made code that many products use to write dates and sort lists. It can also choose the right version of a message for the number in it, when somebody has written all the versions that the language needs
* [Locale](locale.md): a code for a language, and often a place, such as `en-GB`. Software uses it to decide whether the day or the month comes first, so treat a date in a component as a value that changes

</details>

<details>

<summary>To store, show and find every name: what can go wrong with the text itself? (6)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. What a reader counts as one can be two characters for the software, so a limit of 20 may stop a name too early
* [Character encoding](../text-in-software/character-encoding.md): the agreed way to store characters as bytes. When two tools use different ones, é can turn into Ã©
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. A new language can need another font, so choose one for each script you plan to support
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. A name can be stored correctly and still appear as empty boxes, so check the font for every language you add
* [Segmentation](../text-in-software/segmentation.md): dividing text into characters, words or sentences. Thai has no spaces between words, so a search that splits text at the spaces can treat a whole phrase as one word
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Storing text with it makes room for many scripts, and you still need fonts to show them

</details>

<details>

<summary>To let people type in their language: do your text fields work with it? (2)</summary>

* [Input method editor (IME)](input-method-editor.md): software that turns key presses into the characters a person means, as many people use for Chinese or Japanese. An Enter can mean "use this character", so do not send a message at that key press
* [Keyboard layout](keyboard-layout.md): the setting that decides which character each key gives. A shortcut that is one key on a United States layout can need Shift on a French one

</details>

<details>

<summary>Backlinks: 18 pages that link to Internationalization (i18n)</summary>

**Internationalization & localization terms (12):** [Case mapping](case-mapping.md) · [CLDR](cldr.md) · [Collation](collation.md) · [ICU](icu.md) · [Input method editor (IME)](input-method-editor.md) · [Keyboard layout](keyboard-layout.md) · [Language tag](language-tag.md) · [Locale](locale.md) · [Localization (l10n)](localization.md) · [Pseudolocalization](pseudolocalization.md) · [Text expansion](text-expansion.md) · [Truncation](truncation.md)

**Writing systems & script terms (1):** [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md)

**Language & linguistic terms (1):** [Language](../../language-terms/linguistics/language.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Text encoding & character terms (2):** [Character encoding](../text-in-software/character-encoding.md) · [Segmentation](../text-in-software/segmentation.md)

</details>

### Further learning

* Code & specs: [Internationalization (MDN)](https://developer.mozilla.org/en-US/docs/Glossary/Internationalization)
* Foundations: [Localization vs. Internationalization (W3C)](https://www.w3.org/International/questions/qa-i18n)

## Cited sources

1. "Internationalization is the design and development of a product, application or document content that enables easy localization for target audiences that vary in culture, region, or language" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
2. "Internationalization is sometimes abbreviated i18n because there are eighteen letters between the "I" and the "N" in the English word" - Internationalization Glossary, W3C Group Note: Internationalization [https://www.w3.org/TR/i18n-glossary/#dfn-i18n](https://www.w3.org/TR/i18n-glossary/#dfn-i18n)
3. "Separating localizable elements from source code or content, such that localized alternatives can be loaded or selected based on the user's international preferences as needed" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
4. "the values of the following states and properties are translatable attributes and should be translated when a page is localized", a list that starts with `aria-label`, the name of a part that has no visible words - Accessible Rich Internet Applications (WAI-ARIA) 1.2, section 6.4, W3C [https://www.w3.org/TR/wai-aria-1.2/](https://www.w3.org/TR/wai-aria-1.2/). WCAG 2.2 requires, at Level A, that software can find the name of each part that people use: "the name and role can be programmatically determined" - Understanding Success Criterion 4.1.2: Name, Role, Value, W3C [https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)
5. "Allow text to reflow and avoid small fixed-width containers or tight squeezes where possible" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
6. "it can be either difficult or impossible to deal with such composite messages in other languages because of differing rules for sentence structure, agreement and so on" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
7. "A better approach would be to use a print function that allows you to specify the variables as a part of the string to print" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
8. "Most of Europe uses DD/MM/YY" and "The format MM/DD/YY is unique to the United States (but sometimes used in Canada, too, which can obviously create some confusion there)" - Date formats, W3C Internationalization [https://www.w3.org/International/questions/qa-date-format](https://www.w3.org/International/questions/qa-date-format)
9. "an application uses an operating system service (eg, to format a date), which calls an ICU library (Unicode’s production code for C, C++, Java, and Rust), which then uses CLDR" - Unicode CLDR Project: Who uses CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/). For times: "language-sensitive relative time formatting" - Intl.RelativeTimeFormat, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat)
10. "Examples include date and time formats, local calendars, number formats and numeral systems, sorting and presentation of lists" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
11. "Case mapping, at first, appears simple. However there are variations that need to be considered when treating the full range of Unicode in diverse languages" - Internationalization Glossary, W3C Group Note: Case mapping [https://www.w3.org/TR/i18n-glossary/#def_case_mapping](https://www.w3.org/TR/i18n-glossary/#def_case_mapping)
12. "Hebrew and Arabic are right-to-left languages with new lines again being added below the previous ones" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
13. "The logical properties defined in this module enable defining properties relative to the content's writing direction, rather than a physical direction" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
14. Under "What to mirror": "Icons or animations that imply directionality or motion like back/forward buttons or progress bars" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
15. "enabling the use of Unicode, or ensuring the proper handling of legacy character encodings where appropriate" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
16. "If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, section 2, W3C [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
17. "Visual browsers can display characters and scripts in appropriate ways", when the language of the text is identified - Understanding Success Criterion 3.1.2: Language of Parts, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
18. "Users should be able to interact with the product using appropriate keyboards or input method editors (IME). You shouldn't assume that specific key combinations are available to users in other languages" - Software Internationalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/localizability/localizability](https://learn.microsoft.com/en-us/globalization/localizability/localizability)
19. "Designers and developers internationalize products, so that they can be easily localized by translators and localizers" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
20. "translating text into Welsh was only a small part of the work. Most of the effort went into making GOV.UK Pay easy to translate" - Making GOV.UK Pay available in Welsh, Technology in government (Government Digital Service, UK), 3 May 2019 [https://technology.blog.gov.uk/2019/05/03/making-gov-uk-pay-available-in-welsh/](https://technology.blog.gov.uk/2019/05/03/making-gov-uk-pay-available-in-welsh/)
21. "Importantly, we would not have to make any changes to" and "Arabic is written from right to left, which would require changes to our templates" - Making GOV.UK Pay available in Welsh, Technology in government (Government Digital Service, UK), 3 May 2019 [https://technology.blog.gov.uk/2019/05/03/making-gov-uk-pay-available-in-welsh/](https://technology.blog.gov.uk/2019/05/03/making-gov-uk-pay-available-in-welsh/)
22. "Retrofitting a linguistically- and culturally-centered deliverable for a global market is obviously much more difficult and time-consuming than designing a deliverable with the intent of presenting it globally" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
23. "Properties that once only accepted physical values (top, bottom, left, right) now also accept flow-relative logical values (block-start, block-end, inline-start, inline-end)" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
24. "The start of a line is not always the left side of a line" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
25. "It must be possible to reorder variables in sentence-like arrangements and reposition them in any way relative to the text" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
