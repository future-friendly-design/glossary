---
term: Script (typeface)
slug: script-typeface
aliases:
  - script typeface
  - script type
keywords:
  - script typeface
  - script type
level: foundational
depth: core
summary: In typography, a script typeface is a typeface drawn to look like handwriting.
related:
  - typeface
  - typography
  - font
  - script
  - script-programming
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'Generic font families: cursive (CSS Fonts Module Level 3, W3C)'
    url: https://www.w3.org/TR/css-fonts-3/#generic-font-families
    type: code
  - title: A guide to type styles (Monotype)
    url: https://www.monotype.com/resources/guide-type-styles
    type: authority
child_of: typeface
contrasts_with:
  - script
  - script-programming
license: CC-BY-4.0
tags:
  - typography
---

# Script (typeface)

{% hint style="info" %}
This page is about "script" in typography: a typeface drawn to look like handwriting. For a set of symbols used to write one or more languages, see [Script](../../language-terms/writing-systems-and-scripts/script.md). For a set of instructions that a computer follows, see [Script (programming)](../../programming-terms/script-programming.md).
{% endhint %}

## Definition

In [typography](../../terms/typography.md), a script typeface is a typeface drawn to look like handwriting.<sup>1</sup> A [typeface](../../programming-terms/fonts/typeface.md) is the design that a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) shares. In English, for example, the letters are often connected and slanted,<sup>2</sup> as on a wedding invitation. Script typefaces include Snell Roundhand, Zapfino and Mistral.<sup>3</sup> People also say "a script font", or only "a script". Some script typefaces look very formal, and others look casual.<sup>2</sup>

This look has a cost. Script typefaces are usually less [legible](legibility.md): it is harder to tell their [characters](../../programming-terms/text-in-software/character.md) apart.<sup>4</sup> So they mostly suit short, large text.<sup>5</sup> Where the letters connect, [tracking](tracking.md), an even change to the space between characters (called [letter spacing](letter-spacing.md) in Figma and [CSS](../../programming-terms/css.md)), does harm: added space can break the connections.<sup>6</sup>

Each script typeface covers only some [languages](../../language-terms/linguistics/language.md). Here are five typefaces that look like handwriting:

| Typeface | What it looks like | Languages that it [has the letters for](../../programming-terms/fonts/font-coverage.md), besides English<sup>7</sup> |
| --- | --- | --- |
| Pacifico | Writing with a brush<sup>8</sup> | French, Vietnamese, and Russian, which is written in [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) letters |
| Kalam | Quick, everyday writing with a pen<sup>9</sup> | French, and Hindi, which is written in the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) script |
| Aref Ruqaa | Ruqʻah,<sup>10</sup> a style that people still use for everyday writing in part of the Middle East<sup>11</sup> | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), and French. Its English and French letters look plainer |
| Ma Shan Zheng | The writing on the short poems and blessings beside the door of a home or a temple<sup>12</sup> | Chinese, in [Simplified Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) |
| Mali | The handwriting of a child in grade 6<sup>13</sup> | French, Vietnamese, and [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) |

A script typeface does not look special in every language. Connected letters can make an English heading look handwritten. In Arabic they do not, because the letters [connect](../../language-terms/writing-systems-and-scripts/joining.md) in plain typefaces too.<sup>14</sup> In Chinese, typefaces in a style called Kai have clear features of handwriting, and they are common in textbooks and official documents. In Taiwan, most official documents use one.<sup>15</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), a script typeface is part of typography, and is related to your [brand](../design-tokens/brand.md) and the languages your product supports. It matters because it can make a heading feel like a wedding invitation, and the same typeface may have no letters for Arabic or Hindi. One typeface may not work for all your languages: some can share one, and others may need a typeface of their own. So the typeface may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which text gets a script typeface, which languages need another typeface, and which typeface brings the same feeling in each of them. Then people can feel welcome in every language.

Say your team uses a script typeface, Pacifico, for headings, and "Welcome" looks as if somebody wrote it with a brush. Then the heading is translated into Arabic and Hindi. The Pacifico [font](../../programming-terms/fonts/font.md) has no shapes for مرحبا or नमस्ते, so the browser goes on to another font,<sup>16</sup> called a [fallback font](../../programming-terms/fonts/fallback-font.md). In our test, both words appeared in a plain font from the computer.<sup>17</sup> The feeling is gone.

So a designer [chooses a typeface](../../programming-terms/fonts/typeface.md#in-practice) with the same feeling for each language, or for a group of languages that can share one. Pacifico has the letters of English, French, Vietnamese and Russian,<sup>7</sup> so these four may share it. For Hindi, Kalam looks handwritten too. For Arabic, Aref Ruqaa is one to try, and for Thai, Mali. To find more on [Google Fonts](https://fonts.google.com/), a website with free fonts, select "Filters", choose the language, and then "Handwritten", "Formal" or "Informal" under "Calligraphy".<sup>18</sup>

First, the designer writes down the feeling of the English heading in two or three words, such as "warm" and "informal". Then the designer sets the heading of each other language, French too, in two or three typefaces, and shows them to somebody who reads the language, such as the translator. Ask: "What feeling does each one give you? Is any word hard to read?" Choose the typeface whose answer is closest to your words. The right one may not be a script typeface at all. Handwriting can reach higher than plain type,<sup>7</sup> so test the [line height](line-height.md#do-and-dont) again. Then the designer and the people who look after the brand write in the brand guidelines which typeface each language gets.

A language that cannot share your script typeface is a signal that your tokens may need a language theme, which can switch the typeface in the code and in Figma. In that theme, the languages that share Pacifico keep it, and Hindi and Arabic each get their own typeface. A developer adds the fonts of the new typefaces to the product. Without tokens, a designer makes a [text style](../design-systems/text-style.md) for each typeface, and a developer sets its font in code.

Do not use a script typeface for labels, form fields and passwords, because people have to read those exactly. To see if a heading is large enough for a script typeface, show it on a phone to somebody who reads the language and has not seen the words. If they read a word wrong, or have to guess, make it larger or choose a plainer typeface.

Sometimes somebody likes the script typeface on an invitation, and nobody knows its name. Ask who designed the invitation. Or give a photo of it to a tool such as WhatTheFont, which compares it with the fonts that it knows.<sup>19</sup>

In your guidelines, write "script typeface" in full, because "script" alone has other meanings. Name a token for what the text is for, such as `display-expressive`, where "display" means very large text, and not `script`.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Script: the short name in [Monotype's guide to type styles](https://www.monotype.com/resources/guide-type-styles). It is easy to mix up with the scripts that languages are written in
* `cursive`: the name in [CSS](https://www.w3.org/TR/css-fonts-3/#generic-font-families), the code that styles web pages, for fonts that look more like handwriting than print. It does not mean the connected letters of a script such as Arabic

### Related terms and mentions

<details>

<summary>To say which "script" you mean: a typeface, a set of symbols, or a program? (5)</summary>

* [Design token](../design-token.md): a named design decision that tools and code share. A token called `script` can be read in more than one way, so choose a clearer name
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A language that is written uses a script, and there the word means a set of symbols
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write languages, such as Latin or Arabic. This is what the word means almost everywhere else in the glossary
* [Script (programming)](../../programming-terms/script-programming.md): a set of instructions that a computer follows. A developer may think of this first when a token or a file is called `script`
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A script typeface is one way to draw a set of symbols

</details>

<details>

<summary>To use one for a brand: where does it work, and where does it not? (10)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand uses a script typeface, choose again for each language that it does not cover
* [Design system](../design-system.md): when it adds a language that the script typeface does not cover, headings in that language lose the look, so choose a typeface for it too
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that is used when yours has no shape for a character. It can replace a handwriting font with a plain one, and nothing looks broken
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Check which languages a handwriting font can show before a brand depends on it
* [Legibility](legibility.md): how easily a reader can tell characters apart. Handwriting styles are usually less legible, so use another typeface for labels and passwords
* [Letter spacing](letter-spacing.md): the name of tracking in Figma and CSS. Keep it at zero where the letters connect, because added space can break the connections
* [Line height](line-height.md): how much space each line takes up. Handwriting can reach higher than plain type, so test it again with the script typeface
* [Text style](../design-systems/text-style.md): saves the typeface and the other settings of a text together. Without tokens, a language with another typeface needs a text style of its own
* [Theme](../theme.md): the styling decisions for one context, such as a language. Under one token name, it can hold a typeface with the same feeling for each language
* [Tracking](tracking.md): an even change to the space between characters. When the letters of a handwriting style connect, added space can break the connections, so keep it at zero

</details>

<details>

<summary>To carry the feeling into another language: which letters does the typeface have, and what do readers see? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its letters connect in plain typefaces too, so connected letters alone do not look like handwriting to its readers
* [CSS](../../programming-terms/css.md): the code that styles web pages. A developer sets another typeface there for a language whose letters the first one does not have
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): some handwriting fonts, such as Pacifico, cover it as well as Latin. Check this for each font before you choose it
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi. Kalam looks like handwriting and has letters for both Hindi and English. Many other script typefaces have none for Hindi
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. Check it for each language before you choose a script typeface
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese. Kai, a style with clear handwriting features, is common in official documents and textbooks
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the rule that connects the letters of a word, as in Arabic. Keep those connections whole in every typeface, plain or handwritten
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): printed Latin letters usually stand apart, so connected letters look like handwriting
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai. Some script typefaces, such as Mali, are made for both Thai and English

</details>

<details>

<summary>To explain what it is: which words come up? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. In a typeface that looks like handwriting, characters are usually harder to tell apart
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A script typeface draws the marks in the same handwriting style as the other symbols
* [Typography](../../terms/typography.md): the work of deciding how text looks. Choosing a handwriting style is one of those decisions

</details>

<details>

<summary>Backlinks: 8 pages that link to Script (typeface)</summary>

**Typography (4):** [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Tracking](tracking.md)

**Writing systems & script terms (1):** [Script](../../language-terms/writing-systems-and-scripts/script.md)

**Programming Terms (1):** [Script (programming)](../../programming-terms/script-programming.md)

**Font terms (1):** [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Generic font families: cursive (CSS Fonts Module Level 3, W3C)](https://www.w3.org/TR/css-fonts-3/#generic-font-families)
* Foundations: [A guide to type styles (Monotype)](https://www.monotype.com/resources/guide-type-styles)

## Cited sources

1. "Scripts are based on handwriting styles, and can often be differentiated based on different tools, such as brushes, markers or pointed nibs" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
2. "The letters are often connected to each other and slanted, like in cursive writing. They can be very formal, based on classical penmanship, or very casual" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
3. "Examples: Bello, Bickham Script, FS Shepton, FS Sammy, Mistral, Snell Roundhand, Zapfino" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
4. "strangely shaped fonts (e.g., emulating handwriting or gothic style) have reduced legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
5. "Script, handwritten and display fonts mostly work for short and large applications" - Font Follows Feeling, Oliver Schöndorfer, Pimp my Type [https://pimpmytype.com/font-follows-feeling/](https://pimpmytype.com/font-follows-feeling/)
6. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the letters "elcome" in Pacifico, Dancing Script, Great Vibes, Sacramento, Parisienne and Allura. Without tracking, all the letters touched. With `0.12em`, there were gaps between them in all six fonts
7. Our own check, January 2027, of the list of characters inside the font files of the first four typefaces, from Google Fonts. We looked for the letters of one word in each language: Welcome, Добро пожаловать, नमस्ते, مرحبا and 欢迎. Those four have the English word, and each has only one of the others. We also looked at the words on a page in Chrome. Pacifico has every letter of the French, Vietnamese and Russian alphabets too, small and capital, with their accents. With the copies that Google Fonts sent to Chrome and Firefox, Kalam also had every French letter, and Aref Ruqaa all but the rare capital Ÿ. Ma Shan Zheng had no é. Kalam, Aref Ruqaa and Ma Shan Zheng had no ạ for Vietnamese. Mali had every letter for French and Vietnamese, and the letters of ยินดีต้อนรับ (welcome). At 32px, in a box one line high, Mali lost the top of ปั้น (to shape) at a line height of 1.69 in both browsers, and Noto Sans Thai did not
8. "an original and fun brush script handwriting font" - Description of Pacifico, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/DESCRIPTION.en_us.html](https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/DESCRIPTION.en_us.html)
9. "They are similar to letters used in everyday handwriting, and look like they might have been written with either a thin felt-tip pen, or a ball-point pen" - Description of Kalam, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/kalam/DESCRIPTION.en_us.html](https://raw.githubusercontent.com/google/fonts/main/ofl/kalam/DESCRIPTION.en_us.html)
10. "an Arabic typeface that aspires to capture the essence of the classical Ruqaa calligraphic style" - Description of Aref Ruqaa, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/arefruqaa/DESCRIPTION.en_us.html](https://raw.githubusercontent.com/google/fonts/main/ofl/arefruqaa/DESCRIPTION.en_us.html)
11. "Ruq’ah is still commonly used in the region of the fertile crescent as the preferred hand for everyday use" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
12. "reminiscent of fonts used to display "yinglian," the short poems and blessings traditionally posted on either side of the entryway to a home or temple" - Description of Ma Shan Zheng, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/DESCRIPTION.en_us.html](https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/DESCRIPTION.en_us.html). Google Fonts lists the font for `chinese-simplified`, and not for Traditional Chinese [https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/METADATA.pb](https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/METADATA.pb)
13. "inspired by a 6th graders' handwriting" - Description of Mali, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/mali/DESCRIPTION.en_us.html](https://raw.githubusercontent.com/google/fonts/main/ofl/mali/DESCRIPTION.en_us.html)
14. "The Arabic script is cursive, even in its printed form" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, Arabic [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
15. "A major typeface, which provides calligraphic styles for Chinese text. It shows notable handwriting features. Kai is commonly used in official documents and textbooks. Most official documents in Taiwan use Kai in full text" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.1.5 Generic font families: generic(kai) [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai)
16. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 5.2 Matching font styles [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-style-matching](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-style-matching)
17. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: one line with "Welcome", مرحبا and नमस्ते, set in Pacifico from Google Fonts, with only Pacifico in the list of fonts. Seven other handwriting fonts from Google Fonts had no shapes for the two words either: Allura, Caveat, Dancing Script, Great Vibes, Kaushan Script, Parisienne and Sacramento
18. Our own test, January 2027, in Chrome 159 on a Mac. With "Handwritten", the list had five families for Thai, three for Hindi, one for Arabic and four for Simplified Chinese [https://fonts.google.com/](https://fonts.google.com/)
19. "WhatTheFont works by searching through its database and comparing its fonts to the one in your image" - WhatTheFont, MyFonts [https://www.myfonts.com/pages/whatthefont](https://www.myfonts.com/pages/whatthefont). We have not tried it with a photo ourselves
