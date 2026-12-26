---
term: Writing system
slug: writing-system
aliases: []
level: foundational
depth: deep
summary: >-
  A writing system defines the symbols and rules for writing a specific
  language.
related:
  - language
  - script
  - orthography
  - latin-script
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Internationalization Glossary: writing system (W3C)'
    url: https://www.w3.org/TR/i18n-glossary/
    type: authority
  - title: Language support in fonts (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/using_type/language_support_in_fonts
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Writing system

## Definition

A writing system defines the symbols and rules for writing a specific language.

[Symbols](symbol.md) belong to a [script](script.md), and they follow their own [script rules](script-rules.md) regardless of the [language](../linguistics/language.md) they are applied to.

When a community sets rules on how a script can be used to write their specific language it becomes an [orthography](orthography.md).

A single language may use more than one script within one writing system (Japanese mixes four scripts: [kanji](han-characters.md), hiragana, katakana, and Latin<sup>1</sup>), or more than one writing system (Serbian can be written in either Cyrillic or Latin script depending on context<sup>2</sup>).

### Why it matters in design systems

The goal is to zoom in and look at a part of a writing system, identify which [typography](../../terms/typography.md) properties it maps to, and make user-friendly decisions when working with text in a [design system](../../design-terms/design-system.md).

This is especially important when working with languages that are not commonly documented inside digital design systems.

#### Example

For example, both French and Vietnamese languages use the [Latin script](latin-script.md) in their writing systems. However, the orthography of each calls for differences in the [marks](mark.md) used to modify the Latin symbols, which map to the [line-height](../../design-terms/typography/line-height.md) typographic property.

* French - one mark per letter
* Vietnamese - stacks multiple marks per letter<sup>3</sup>

Stacked marks take up more vertical space on a letter.<sup>4</sup> That extra height needs room between lines, which is what line height controls. That would mean a larger value for the line-height when working with the Vietnamese language compared to French.

Or returning to the Serbian example from above, websites with automatic translations may assign the Latin script to render when Serbia as a location is detected from the user's profile. However, understanding that there is an alternate writing system of Cyrillic may change the website to allow for a user setting to choose between Latin and Cyrillic for a more optimal user experience.

### Common mistake

> "We support the Latin [alphabet](alphabet.md), so we can easily support Vietnamese." - Some well intentioned team member who didn't know better

Checking that a [font](../../programming-terms/fonts/font.md) has the right [glyphs](../../programming-terms/fonts/glyph.md) at the script level and stopping there without checking the writing system layered on top of it.

The glyphs render, so the language looks supported, right up until Vietnamese's stacked vowel-and-tone marks collide with a line-height you set for English. Later on you get complaints that the quotation marks are incorrect when the website is in French.

The script was covered; the writing system was not. That is two different checks, and only one of them passed.

### In practice

Check support at both levels, because a font passing the script check tells you nothing about the writing-system check.

* Script level: can the font draw and position the symbols and marks at all.
* Writing-system level: does the language's own behaviour survive, line-height room for stacked marks, plus locale-correct casing, hyphenation, quotation marks, and number formatting.

For multi-language design systems, map out all the font properties that need to change for each language, line-height is going to be one of them. Vietnamese needs more vertical room than French at the same size; if line-height is a single hardcoded number, the language with the tallest mark stacks is the one that clips.

When a language has more than one writing system, let the reader choose instead of guessing from location. A Serbian reader may want Cyrillic or Latin; detecting "Serbia" and forcing one script decides for them. A setting beats a guess.

***

## References

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (5)</summary>

* [Language](../linguistics/language.md): a system of words and grammar. One language can have more than one writing system, as Serbian does, so let readers choose instead of guessing from their location
* [Orthography](orthography.md): the rules one language has for using a script. This is the half of a writing system that a font check misses, such as the quotation marks in French
* [Script](script.md): a set of symbols, marks and rules for writing. It is one half of a writing system, so supporting the script is not the same as supporting the language
* [Script rules](script-rules.md): say how the symbols of a script behave, such as which way they run. You can plan these once, because they stay the same in every writing system that uses the script
* [Symbol](symbol.md): one visual element of a script. Two writing systems can share the same symbols and use them for different purposes, so check each language

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (4)</summary>

* [Alphabet](alphabet.md): a type of script with separate letters for consonants and vowels. "We support the Latin alphabet" does not mean that you support Vietnamese
* [Design system](../../design-terms/design-system.md): where teams share design decisions. For each language, write down which text settings have to change, starting with line height
* [Han characters script](han-characters.md): called kanji in Japanese. The Japanese writing system mixes them with hiragana, katakana and Latin, so one line of text can need four scripts
* [Latin script](latin-script.md): shared by the writing systems of English, French, Vietnamese and many more. A design tested only in English can still fail in the others

</details>

<details>

<summary>To show it on screen: what does it need to look right? (5)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. It can draw every symbol of a script, and still does not know the spelling or number formats of a language
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When all the glyphs appear, the language looks supported, but marks can still run into the line above
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A value set for English or French can be too small for Vietnamese, so do not save one fixed number for every language
* [Mark](mark.md): a symbol that is added to another symbol. How many can stack on a letter depends on the writing system: one in French, more than one in Vietnamese
* [Typography](../../terms/typography.md): the work of deciding how written text looks. A value that works for French can cut off Vietnamese, although both use the Latin script, so check it for each language

</details>

<details>

<summary>Backlinks: 62 pages that link to Writing system</summary>

**Writing systems & script terms (38):** [Abjad](abjad.md) · [Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [CJK](cjk.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Ideographic](ideographic.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Logosyllabary](logosyllabary.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Pictographic](pictographic.md) · [Reph](reph.md) · [Script](script.md) · [Script rules](script-rules.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (3):** [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Phoneme](../linguistics/phoneme.md)

**Typography (5):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (6):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md)

**Text encoding & character terms (7):** [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Internationalization Glossary: writing system (W3C)](https://www.w3.org/TR/i18n-glossary/)
* Resource library: [Language support in fonts (Google Fonts Knowledge)](https://fonts.google.com/knowledge/using_type/language_support_in_fonts)

## Cited sources

1. "For example, the modern Japanese writing system uses four scripts: Han ideographs, Hiragana, Katakana and Latin (Romaji)." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
2. "For example, Serbian is written in both Cyrillic and Latin script" - Unicode CLDR: Script Names [https://cldr.unicode.org/translation/displaynames/script-names](https://cldr.unicode.org/translation/displaynames/script-names)
3. "In the modern Vietnamese alphabet, there are 12 vowel letters and 5 tone marks" ... "U+1EA8 Ẩ LATIN CAPITAL LETTER A WITH CIRCUMFLEX AND HOOK ABOVE. Normalization Form D decomposes this combination into the combining character sequence" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
4. "typo/hheaAscender value should leave open room for stacked diacritics." ... "This can lead to very loose line heights if the bounding box is exceedingly tall. This mainly occurs in families featuring Vietnamese, Devanagari, Arabic, or other tall scripts." - Google Fonts Guide: Vertical metrics [https://googlefonts.github.io/gf-guide/metrics.html](https://googlefonts.github.io/gf-guide/metrics.html)
