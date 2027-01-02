# Internationalization & localization terms

## Internationalization and localization for multi-language support

When your [design system](../../design-terms/design-system.md) has to support multiple [languages](../../language-terms/linguistics/language.md), the internationalization and localization work makes that possible. Internationalization (i18n) is the design and development work that prepares a product to be adapted to other languages and places. Localization (l10n) is the work of adapting a product to one particular language and place, with consideration for regional differences in reading and writing.

For example, the order a date appears in its numeric form is different between the US and the UK, even though both use English: the US puts the month first and the UK puts the day first.

### Why it matters

Translation is only one part of this. Before a translator gets the first word, your team decides what a button does when its label gets three times as long, how a list of names is sorted, what a search does while somebody is still choosing a Japanese [character](../text-in-software/character.md), and who reads the finished screens.

#### Find the page you need

| What you see, or what you want to do | Page to open |
| --- | --- |
| Half of the screen is still in English | [Localization](localization.md) |
| A label is cut off, or sticks out of its box | [Text expansion](text-expansion.md). If it ends in three dots, [Truncation](truncation.md). If it is cut off above or below, [Line height](../../design-terms/typography/line-height.md) |
| A date that can be read in two ways, a time such as "2 hours ago" in the wrong language, or a price with the wrong currency | [Locale](locale.md) |
| A wrong word beside a number, such as "1 items" | [ICU](icu.md) |
| A code, such as `crk`, in place of the name of a language | [CLDR](cldr.md). How to write the name is on [Autonym](../../language-terms/linguistics/autonym.md) |
| A list in the wrong order, or a name that people cannot find in it | [Collation](collation.md) |
| A word in capitals that is spelled wrongly | [Case mapping](case-mapping.md) |
| In Japanese, a chat sends half a message, or a list closes too early | [Input method editor](input-method-editor.md) |
| A shortcut that does nothing, or something else, on another keyboard | [Keyboard layout](keyboard-layout.md) |
| A Japanese name in Chinese shapes, or a quote read aloud with the wrong sounds | [Language tag](language-tag.md) |
| An arrow, an icon or a space on the wrong side in Arabic | [Internationalization](internationalization.md), then [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) |
| Empty boxes, or some characters in another style | [Font terms](../fonts/README.md#find-the-page-you-need) |
| You want to test before there is a translation | [Pseudolocalization](pseudolocalization.md) |
| You want to know whether the translated words are right | [Localization](localization.md) |

#### When your product stays in one language

People with names in Arabic, Hindi or Chinese can use a product that is only in English. Then you need no translator and no list of texts until you add a language. You need the parts that save, show and sort a name:

* **Ask for it:** W3C, the group that writes web standards, says to think about one field for the whole name, and not to require a family name ([Personal names around the world](https://www.w3.org/International/questions/qa-personal-names)).
* **Save it:** [UTF-8](../text-in-software/utf-8.md), and [Grapheme cluster](../text-in-software/grapheme-cluster.md) for a limit on its length.
* **Show it:** [Font coverage](../fonts/font-coverage.md), [Truncation](truncation.md) and [Language tag](language-tag.md).
* **Sort it:** [Collation](collation.md).

For dates and hours, see [Locale](locale.md).

#### When you add a language

These steps are for a product that has one language now. If you add several languages, do steps 1 and 2 for all of them first. Steps 3 to 6 are for the product: you do most of that work once, and look at it again for each new language. Step 7 starts again with each language. So ask for time and money for the product, and for each language. If you are the only designer, you still need a developer, and people who read each language.

1. **Find two people who read the language:** one who translates, and one who reads the finished screens. The designer does this first, because it can take time. Ask which [scripts](../../language-terms/writing-systems-and-scripts/script.md) people read. A script is a set of symbols used to write one or more languages, and Japanese mixes four. The page on [localization](localization.md) says where to look.
2. **List what the language needs.** The designer follows [Trace a language's requirements](../../language-terms/linguistics/language.md#trace-a-languages-requirements). French brings other punctuation ([Orthography](../../language-terms/writing-systems-and-scripts/orthography.md)). German can bring longer words. Arabic also brings another direction and another script. Japanese brings other [fonts](../fonts/font.md), and another way to type. When the script is new for your product, start [the steps for fonts](../fonts/README.md#when-you-add-a-language) now.
3. **Prepare the components.** The designer decides what can change in each one, and the developer builds it ([Internationalization](internationalization.md), [Text expansion](text-expansion.md)). For Arabic, read [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) first.
4. **Test them with fake text.** The developer switches it on, and the designer looks ([Pseudolocalization](pseudolocalization.md)). First decide together which problems stop a release, and repair those before you send text to a translator.
5. **Decide whose habits the product follows.** The designer and the developer do this for dates and prices ([Locale](locale.md)), and for texts in a second language ([Language tag](language-tag.md)).
6. **Go through the parts that your product has.** The designer and the developer follow these pages: messages with a number ([ICU](icu.md); test it with the translation), sorted lists ([Collation](collation.md)), words in capitals ([Case mapping](case-mapping.md)), text fields ([Input method editor](input-method-editor.md)) and shortcuts ([Keyboard layout](keyboard-layout.md)).
7. **Translate, and test with the reader.** The writer adds notes to the texts, and the developer sends them to the translator. Then the reader uses the finished screens, and the team repairs what the reader finds ([Localization](localization.md)). Each new text goes through this step again.

***

### Terms by topic

{% hint style="info" %}
This glossary does not cover every part of building multilingual software. If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}



#### The two halves of the multi-language job

Internationalization prepares a product for other languages. Localization then adapts it to one of them. Pseudolocalization tests the first half before the second one starts. Internationalization is the main term of this section, and every other page here, apart from localization, is about one part of it.

[**Internationalization (i18n)**](internationalization.md)

Internationalization is the design and development work that makes a product able to be adapted to other languages and places.

[**Localization (l10n)**](localization.md)

Localization is the work of adapting a product to one particular language and place.

[**Pseudolocalization**](pseudolocalization.md)

Pseudolocalization is a testing technique that swaps a product's text for a fake translation, to show whether the product is ready for a real one.



#### Describing a language and a place

A language tag and a locale often look the same, and they answer two questions. A language tag says which language a text is in. A locale says how the reader expects dates, numbers and prices to be written. CLDR is the data about these habits, and ICU is code that reads it.

[**CLDR**](cldr.md)

CLDR is a shared public collection of data that records how different languages and places write things such as dates, numbers and sorted lists, so that software can look those conventions up instead of every product working them out.

[**ICU**](icu.md)

ICU is a widely used collection of ready-made code that products reuse to handle text and local conventions in many languages, such as formatting a date or sorting a list.

[**Language tag**](language-tag.md)

A language tag is a short code that labels a piece of text or other content with the language it is in.

[**Locale**](locale.md)

A locale is a short code that names a language, and often a specific location, so that software can look up the conventions used there for writing things such as dates, numbers and sorted lists.

#### What changes when the language changes

The order of a list, the capital of a letter and the length of a label can all change with the language. These pages say what to plan for.

[**Case mapping**](case-mapping.md)

Case mapping is the process software uses to change text from one letter case to another, such as from lowercase to uppercase.

[**Collation**](collation.md)

Collation is the set of rules that software follows to put text in order, for example when it sorts a list of names.

[**Text expansion**](text-expansion.md)

Text expansion is the growth in the space a piece of text needs when it is translated into another language.

[**Truncation**](truncation.md)

Truncation is cutting text short so it fits the space it is given, usually with an ellipsis (…) to show that some of it is hidden.



#### Typing in another language

People type with other keyboards, and some choose what they mean from a list. A team that tests only with its own keyboard does not notice what goes wrong.

[**Input method editor (IME)**](input-method-editor.md)

An input method editor (IME) is software that turns what a person types into the characters they mean, usually by offering a list of choices to pick from.

[**Keyboard layout**](keyboard-layout.md)

A keyboard layout is the set of rules that decides which character appears when a person presses a key on a keyboard or taps one on a screen.

***

### Where to go next

* How the text itself is stored, counted, and compared is covered in [Text encoding & character terms](../text-in-software/).
* Whether your fonts have a shape for each character of the languages you are adding is covered in [Font terms](../fonts/).
* What the languages and [scripts](../../language-terms/writing-systems-and-scripts/script.md) themselves require is covered in [Writing systems & scripts](../../language-terms/writing-systems-and-scripts/) and [Language & linguistics](../../language-terms/linguistics/).
