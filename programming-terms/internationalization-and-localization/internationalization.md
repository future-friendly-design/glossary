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
status: voice-passed
updated: 2026-12-28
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

It is often written "i18n", because there are 18 letters between the i and the n.<sup>2</sup>

The work usually covers five things:

* **Holding and showing any [language](../../language-terms/linguistics/language.md)'s text.** The product stores text with [Unicode](../text-in-software/unicode.md), the shared list of the world's [characters](../text-in-software/character.md).<sup>3</sup> To show that text, it also needs [fonts](../fonts/font.md) that have a shape for each character in it ([font coverage](../fonts/font-coverage.md)).<sup>4</sup>
* **Supporting every script's rules.** Each [script](../../language-terms/writing-systems-and-scripts/script.md) has its own rules, and the product has to follow them. One of these rules is [text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): a script can be read [left to right](../../language-terms/writing-systems-and-scripts/left-to-right.md), [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md), or top to bottom ([vertical text](../../terms/vertical-text.md)). A single line can also mix left-to-right and right-to-left text ([bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md)). The team also marks the language of the text with a [language tag](language-tag.md), so software knows which language it is dealing with.<sup>5</sup>
* **Following each reader's conventions.** Dates, numbers, calendars and the order of sorted lists ([collation](collation.md)) follow the reader's [locale](locale.md).<sup>6</sup> The way a word changes between small letters and capitals ([case mapping](case-mapping.md)) also differs from one language to another.<sup>7</sup> Software usually looks these conventions up in shared data ([CLDR](cldr.md)), using ready-made code such as [ICU](icu.md).<sup>8</sup>
* **Keeping the words separate from the design.** Text lives outside the screens and [components](../../design-terms/component.md), so a translated version can be swapped in.<sup>9</sup> The design also leaves room for a translation that takes more space than the original ([text expansion](text-expansion.md)), so that the text does not have to be cut short ([truncation](truncation.md)).<sup>10</sup>
* **Letting people type in their language.** The product works with the [keyboard layout](keyboard-layout.md) a person has chosen,<sup>11</sup> the setting that decides which character each key produces.<sup>12</sup> It also works with the [input method editor (IME)](input-method-editor.md) that some languages need, software that turns key presses into the characters a person means.<sup>13</sup>

A test called [pseudolocalization](pseudolocalization.md) checks part of this work, before any translator is involved.<sup>14</sup>

Internationalization is one half of a pair. The other half is [localization](localization.md), which is adapting the product to one particular language and place. Internationalization comes first: designers and developers internationalize a product so that translators and localizers can then localize it.<sup>15</sup>

### Why it matters in design systems

Look at a button that says "Search". Somebody typed that word straight into the design file, and a developer typed it straight into the code. The button is exactly as wide as those six letters. The date beside it puts the month first, and the arrow for "next" points to the right.

None of that looks like a decision, yet each part quietly assumes one language and one place. Internationalization is the work of finding those assumptions and taking them out, so the product can hold a language it was not first written in. It is not translation. Not one word has to be translated for a product to be internationalized, and the work can be useful even if the product never is.<sup>16</sup>

These are assumptions that often get built in without anyone choosing them:

| What was assumed | What goes wrong in another language | What internationalization does instead |
| ---------------- | ----------------------------------- | -------------------------------------- |
| Text can be typed directly into the screens and the code | A translator cannot reach that text, so it stays in the first language | Every piece of text is kept in a list of its own, apart from the code, so a translated list can be loaded in its place<sup>17</sup> |
| A label will always be about this long | A longer translation is cut off or pushed out of its box (see text expansion) | Components let text wrap onto another line and let the box grow<sup>18</sup> |
| A sentence can be glued together from pieces, such as "You have" + "3" + "new messages" | Other languages order the words differently, or change one word to match another, so the glued sentence comes out wrong<sup>19</sup> | Each message is written as one whole sentence, with a named gap for the part that changes<sup>20</sup> |
| Dates, numbers, and money are written one way everywhere | The date 03/04/02 is read month first in the United States, day first in most of Europe, and year first in Japan<sup>21</sup> | The product keeps the value and lets software write it out the way the reader expects.<sup>22</sup> It knows what the reader expects from their locale, a short code for a language, and often a place<sup>23</sup> |
| Text runs from left to right | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) and [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) are written right to left, so a line starts on the right<sup>24</sup> | [Spacing](../../design-terms/design-tokens/spacing.md) and alignment are described by the start and end of the text, not by the left and right of the screen.<sup>25</sup> An arrow that means next or back also has to be flipped,<sup>26</sup> because the browser does not flip the drawing<sup>27</sup> |
| Any way of storing text will do | A name written in another script may not be saved or shown correctly | Text is stored using Unicode, a standard that aims to cover the world's [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md)<sup>28</sup> |
| A picture means the same thing to everyone | An image or icon can be misread, or give offence, in another culture<sup>29</sup> | Icons and images are treated as content that can be swapped for each place, the same as text<sup>30</sup> |

Notice where those decisions are made. How wide a button may get, what happens when a label is too long, whether a spacing value is named "left" or "start", whether a sentence is written whole: most of this is settled in the design file and the [component library](../../design-terms/design-systems/component-library.md), before a translator has seen anything. That is why internationalization is design work as much as it is code, and why a [design system](../../design-terms/design-system.md) is a good place to do it. A decision made once in a component is inherited by every screen that uses it.

### Common mistake

Leaving it until a second language is asked for. By then the text is fixed into the screens, the components are sized to the words of one language, and the sentences are glued from pieces, so adding a language means reworking screens and components as well as translating the text. Reworking a product that was built around one language and culture is much harder and slower than designing it for many from the start.<sup>31</sup> The second language is not the moment internationalization begins. It is the moment a team finds out whether it was done.

### In practice

A design system carries this work in three places:

* **In components, decide what happens when the text is longer.** Write it into each component's specification: the label wraps onto a second line, or the box grows, or the text is cut short with an ellipsis. Cutting text short, called truncation, hides words from the reader, so make it the last choice and never the unstated default. Leave the same freedom for a label that sits beside an icon.
* **Name component [children](../../design-terms/design-systems/child-component.md) based on logical property names.** CSS, the language that styles web pages, can describe spacing and position by the start and end of a line instead of its left and right: `padding-inline-start` instead of `padding-left`.<sup>32</sup> Use the same start and end words for a component's child layers, and for its properties and [tokens](../../design-terms/design-token.md) too: a [property](../../design-terms/design-systems/component-property.md) for an icon called `icon-start`, not `icon-left`. The start of a line is not always its left side,<sup>33</sup> and a name built on start and end still makes sense when the layout is mirrored for a language written right to left. Where the code uses these CSS properties, spacing and position follow the direction that is set for the text.<sup>34</sup>
* **In content guidelines, ask for whole sentences.** Write "You have {count} new messages" as one message with a named gap. A translator has to be able to move that gap anywhere in the sentence, because the number may belong at the beginning or the end in their language.<sup>35</sup>

Then check the work. Pseudolocalization swaps a product's text for a fake translation, and it can be used from the earliest stage of a project.<sup>36</sup> A problem that it shows in a component can then be fixed before any real translation exists. When the real translation is ready, test it with people who read the language, because a fake translation cannot show whether the words make sense. The page on [localization](localization.md) explains that test.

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

<summary>To design components that hold any language: what happens when the words change? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Let its text wrap and its box grow, because a button drawn to fit "Search" may cut off a translation
* [Component library](../../design-terms/design-systems/component-library.md): the components a team publishes for others to use. When you change what a component does with a long label, publish the library again, or products keep the version they have
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Settle there whether text wraps, grows its box or is cut, because the same question comes up again on every screen
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. The shortest labels tend to grow the most, so test buttons and tabs first
* [Truncation](truncation.md): cutting text short to fit. It hides words from the reader, so make it the last choice

</details>

<details>

<summary>To name spacing, layers and properties: does the name still fit when the layout is mirrored? (5)</summary>

* [Child component](../../design-terms/design-systems/child-component.md): a part made to go inside one component. Name an icon before the label `icon-start` and not `icon-left`, because an icon before the label sits on the right in Arabic
* [Component property](../../design-terms/design-systems/component-property.md): something you can change on a component. If it is about a side, choose "start" or "end" from the first version, because renaming it later can break other people's work
* [CSS](../css.md): the code that styles web pages. The property `padding-inline-start` puts space at the start of a line, on the side that the direction of the page sets. With `padding-left`, the space always stays on the left
* [Design token](../../design-terms/design-token.md): a design decision saved under a name. One that says "left" in its name is wrong in a mirrored layout, although its value may still be right
* [Spacing](../../design-terms/design-tokens/spacing.md): the empty space around and between things. Space saved as `left` is on the wrong side in a mirrored layout, so name the space on one side of a label `start` or `end`

</details>

<details>

<summary>To support another direction: which way does the text run, and what moves? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages, from right to left. A line starts on the right, so the arrow for "next" has to point left
* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): left-to-right and right-to-left text in one line, such as a brand name in Latin letters in an Arabic sentence. Test components with both, because names and web addresses bring the two together
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): used to write Hebrew, Yiddish and Ladino, from right to left. Numbers inside the text still run from left to right, so test a line that has both
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): the direction of the Latin script and of most others. A web page uses it when nobody sets a direction, so a team can design for this direction without noticing
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. A developer has to set it for the page, because naming the language in the code does not do it
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Look it up for each script you plan to support, before you decide where labels and icons go
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom, as in the traditional Mongolian script. A button that grows wider for a longer label has to grow taller when the label is vertical

</details>

<details>

<summary>To follow the rules of each language and place: what should software look up, so that nobody types it in? (5)</summary>

* [Case mapping](case-mapping.md): changing small letters to capitals, or back. The capital of `i` is `İ` in Turkish, so software needs to know the language of the text, and not the language of the reader
* [CLDR](cldr.md): a shared collection of data about languages. It holds how dates, numbers and plurals are written in many of them, so check that yours is there before you collect it yourself
* [Collation](collation.md): the rules for putting text in order. Swedish puts `ä` after `z` and German can put it with `a`, so software needs to know whose rules to use
* [ICU](icu.md): ready-made code that many products use to write dates and sort lists. It can also choose the right version of a message for the number in it, when somebody has written all the versions that the language needs
* [Locale](locale.md): a code for a language, and often a place, such as `en-GB`. Software uses it to decide whether the day or the month comes first, so treat a date in a component as a value that changes

</details>

<details>

<summary>To store, show and find every name: what can go wrong with the text itself? (6)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. What a reader counts as one can be two characters for the software, so a limit of 20 may stop a name too early
* [Character encoding](../text-in-software/character-encoding.md): the agreed way to store characters as bytes. When two tools use different ones, `é` can turn into `Ã©`
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. A new language can need another font, so choose one for each script you plan to support
* [Font coverage](../fonts/font-coverage.md): the characters a font has shapes for. A name can be stored correctly and still appear as empty boxes, so check the font for every language you add
* [Segmentation](../text-in-software/segmentation.md): dividing text into characters, words or sentences. Thai has no spaces between words, so a search that splits text at the spaces can treat a whole phrase as one word
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Storing text with it makes room for many scripts, and you still need fonts to show them

</details>

<details>

<summary>To let people type in their language: do your text fields work with it? (2)</summary>

* [Input method editor (IME)](input-method-editor.md): software that turns key presses into the characters a person means, as many people use for Chinese or Japanese. A search at each key press looks for characters the person has not chosen yet, so wait until they confirm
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
3. "enabling the use of Unicode, or ensuring the proper handling of legacy character encodings where appropriate" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
4. "If no appropriate font can be found, some form of "missing glyph" character will be rendered by the user agent" - CSS Fonts Module Level 3, section 2, W3C [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
5. "adding markup in your DTD to support bidirectional text, or for identifying language. Or adding to CSS support for vertical text or other non-Latin typographic features" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
6. "Examples include date and time formats, local calendars, number formats and numeral systems, sorting and presentation of lists" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
7. "Case mapping, at first, appears simple. However there are variations that need to be considered when treating the full range of Unicode in diverse languages" - Internationalization Glossary, W3C Group Note: Case mapping [https://www.w3.org/TR/i18n-glossary/#def_case_mapping](https://www.w3.org/TR/i18n-glossary/#def_case_mapping)
8. "an application uses an operating system service (eg, to format a date), which calls an ICU library (Unicode’s production code for C, C++, Java, and Rust), which then uses CLDR" - Unicode CLDR Project: Who uses CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
9. "Separating localizable elements from source code or content" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
10. "In general, the more flexibly you can design your layout, the better" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
11. "nor that keyboards are the same all over the world" - Internationalization Best Practices for Spec Developers, W3C Group Note, Text input [https://www.w3.org/TR/international-specs/#char_keystroke](https://www.w3.org/TR/international-specs/#char_keystroke)
12. Key map: "The basic mapping between hardware or on-screen positions and the output characters for each set of modifier combinations associated with a particular layout" - Unicode Technical Standard #35, version 48.2, Part 7: Keyboards, Definitions [https://www.unicode.org/reports/tr35/tr35-78/tr35-keyboards.html](https://www.unicode.org/reports/tr35/tr35-78/tr35-keyboards.html)
13. "Many writing systems have far too many characters to fit on a keyboard and must rely on more complex input methods, which transform keystroke sequences into character sequences" - Internationalization Best Practices for Spec Developers, W3C Group Note, Text input [https://www.w3.org/TR/international-specs/#char\_keystroke](https://www.w3.org/TR/international-specs/#char_keystroke)
14. "With pseudolocalization, you can verify that your product is localizable without actually localizing into a real language" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
15. "Designers and developers internationalize products, so that they can be easily localized by translators and localizers" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
16. "Notice that these items do not necessarily include the localization of the content, application, or product into another language; they are design and development practices which allow such a migration to take place easily in the future but which may have significant utility even if no localization ever takes place" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
17. "Separating localizable elements from source code or content, such that localized alternatives can be loaded or selected based on the user's international preferences as needed" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
18. "Allow text to reflow and avoid small fixed-width containers or tight squeezes where possible" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
19. "it can be either difficult or impossible to deal with such composite messages in other languages because of differing rules for sentence structure, agreement and so on" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
20. "A better approach would be to use a print function that allows you to specify the variables as a part of the string to print" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
21. "The format MM/DD/YY is unique to the United States (but sometimes used in Canada, too, which can obviously create some confusion there). Most of Europe uses DD/MM/YY. Japan uses YY/MM/DD" - Date formats, W3C Internationalization [https://www.w3.org/International/questions/qa-date-format](https://www.w3.org/International/questions/qa-date-format)
22. "Enabling code to support local, regional, language, or culturally related preferences" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
23. "An identifier (such as a language tag) for a set of international preferences" - Internationalization Glossary, W3C Group Note: Locale [https://www.w3.org/TR/i18n-glossary/#dfn-locale](https://www.w3.org/TR/i18n-glossary/#dfn-locale)
24. "Hebrew and Arabic are right-to-left languages with new lines again being added below the previous ones" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
25. "The logical properties defined in this module enable defining properties relative to the content's writing direction, rather than a physical direction" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
26. Under "What to mirror": "Icons or animations that imply directionality or motion like back/forward buttons or progress bars" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
27. "Absent this declaration, images default to no directionality at all, and thus don't care about the directionality of the surrounding element." - CSS Images Module Level 4 (W3C Working Draft, 30 September 2025), on images used in CSS [https://www.w3.org/TR/2025/WD-css-images-4-20250930/](https://www.w3.org/TR/2025/WD-css-images-4-20250930/)
28. "The work of the Unicode Consortium is a fundamental part of internationalization. Unicode supports not only variations among the world's writing systems but also cultural variations such as currencies and time/date formats" - Internationalization (i18n), MDN Glossary [https://developer.mozilla.org/en-US/docs/Glossary/Internationalization](https://developer.mozilla.org/en-US/docs/Glossary/Internationalization)
29. "Text and graphics containing references to objects, actions or ideas which, in a given culture, may be subject to misinterpretation or viewed as insensitive" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
30. "Content that can be adapted to meet the needs of a particular language, culture, or region. It includes both localizable text and non-text content such as icons" - Internationalization Glossary, W3C Group Note: Localizable content [https://www.w3.org/TR/i18n-glossary/#dfn-localizable-content](https://www.w3.org/TR/i18n-glossary/#dfn-localizable-content)
31. "Retrofitting a linguistically- and culturally-centered deliverable for a global market is obviously much more difficult and time-consuming than designing a deliverable with the intent of presenting it globally" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
32. "Properties that once only accepted physical values (top, bottom, left, right) now also accept flow-relative logical values (block-start, block-end, inline-start, inline-end)" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
33. "The start of a line is not always the left side of a line" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
34. "The logical properties defined in this module enable defining properties relative to the content's writing direction, rather than a physical direction" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
35. "It must be possible to reorder variables in sentence-like arrangements and reposition them in any way relative to the text" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
36. "The pseudolocalization strategy can be applied in the earliest phases of development before translation begins" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
