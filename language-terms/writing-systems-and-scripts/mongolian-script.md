---
term: Mongolian script (traditional)
slug: mongolian-script
aliases:
  - classical Mongolian script
  - Hudum Mongol bichig
keywords:
  - classical Mongolian script
  - Hudum Mongol bichig
level: advanced
depth: core
summary: >-
  The traditional Mongolian script is used to write Mongolian, written
  vertically from top to bottom in columns that run left to right.
related:
  - alphabet
  - cyrillic
  - joining
  - vertical-text
  - complex-text-layout
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Technical Note #57: Encoding and Shaping of the Mongolian Script'
    url: https://www.unicode.org/notes/tn57/
    type: code
  - title: Noto Sans Mongolian (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Mongolian
    type: design-tool
  - title: Unicode Mongolian code chart (U+1800)
    url: https://www.unicode.org/charts/PDF/U1800.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Mongolian script (traditional)

## Definition

The traditional Mongolian [script](script.md) is used to write Mongolian, written vertically from top to bottom in columns that run left to right.<sup>1</sup> It is an [alphabet](alphabet.md), with separate letters for consonants and vowels. The script is cursive, so the letters of a word normally join,<sup>2</sup> and many take different initial, medial, final, and isolate forms depending on their position.<sup>3</sup> It was created around the beginning of the thirteenth century, during the reign of Genghis Khan, and derives from the Old Uyghur script,<sup>4</sup> itself an adaptation of Sogdian Aramaic, a Semitic script written horizontally from right to left.<sup>5</sup>

For example, the script's own name ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ ("Mongol bichig", "Mongol script") joins its letters into one cursive line. Set properly it runs vertically, top to bottom in a column; many tools, this page included, display it horizontally instead, the very vertical-layout gap the rules below describe.

{% hint style="info" %}
This glossary doesn't cover every Mongolian script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Mongolian script profile

These properties of the traditional Mongolian script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Mongolian script (traditional)                                                                                  |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ                                                                                                    |
| Languages                            | Mongolian (used especially in Inner Mongolia, China)                                                            |
| Letter case                          | None (no uppercase and lowercase)                                                                               |
| [Marks](mark.md)                     | None (no combining vowel or [tone marks](tone-mark.md)); free variation selectors are appended to pick a letter's shape variant |
| Numerals                             | Mongolian digits (U+1810 to U+1819), alongside common ASCII digits                                              |
| Script type                          | [Alphabet](alphabet.md) (cursive)                                                                               |
| [Symbols](symbol.md)                 | Letters for consonants and vowels, joining cursively, many with initial, medial, final, and isolate forms       |

### Mongolian script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the traditional Mongolian script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Mongolian script                                                                                                                                                                                                                                                                                                                                                   | Design systems                                                                                                                                                                                                                                                                                                                       |
| --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs vertically in left-to-right columns, but a run can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                                                                     | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly within its line or column; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>6</sup>                                                                                     |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required: vertical layout, cursive joining, positional forms, and variation selectors                                                                                                                                                                                                                                                                                     | Genuinely different work, and Mongolian's encoding model is, in Unicode's words, "in many respects ... the most complicated" of any script within Unicode<sup>7</sup>; see the Joining, OpenType, Text shaping, and Variation selectors rows below, and budget for it rather than treating it as a horizontal script turned sideways |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Mongolian](https://fonts.google.com/noto/specimen/Noto+Sans+Mongolian) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)                                                                                          | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                               |
| [Joining](joining.md)                                                                         | Letters connect cursively, most taking an initial, medial, final, or isolate form depending on their position in the word                                                                                                                                                                                                                                                              | The font's [OpenType](../../programming-terms/fonts/opentype.md) rules select the positional form and the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) applies it at render time, the step that turns stored characters into positioned [glyphs](../../programming-terms/fonts/glyph.md)                                         |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the [OpenType features](../../programming-terms/fonts/opentype-features.md) that carry Mongolian's positional forms (see the Joining row above) and its variation-selector shapes (see the Variation selectors row below); these positional and variant glyph forms are presentation forms the font has to supply, not separately encoded characters<sup>8</sup> | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs. See the Text shaping row below                                                                                                                                                                      |
| [Text direction](text-direction.md)                                                           | [Vertical](../../terms/vertical-text.md), top to bottom, in columns that run left to right<sup>9</sup>                                                                                                                                                                                                                                                                                 | You cannot reuse horizontal-layout assumptions, so verify your layout stack can set vertical, left-to-right columns, not just horizontal lines                                                                                                                                                                                       |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and selects each letter's correct positional and variant form from its context<sup>10</sup>                                                                                                            | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders Mongolian wrong even with a fully-featured font, and vertical layout compounds it. Test in the actual design tools your team uses, not just the browser                                                                |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Mongolian, [U+1800 to U+18AF](https://www.unicode.org/charts/PDF/U1800.pdf) (plus Mongolian Supplement)                                                                                                                                                                                                                                                                                | A Latin or [Cyrillic](cyrillic.md) font will not render it, so confirm [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, the positional forms, and the variation selectors                                                                                                                               |
| Variation selectors                                                                           | When the correct letter shape cannot be derived automatically, a free variation selector is appended to force it                                                                                                                                                                                                                                                                       | Some letter shapes cannot be predicted algorithmically, so a free variation selector has to be appended to the letter to force the right form,<sup>11</sup> get this wrong and the text shows the wrong forms, not just unstyled                                                                                                     |

### In practice

* **Confirm vertical layout before you commit a typeface or a tool:** verify the font ships the cursive joining and positional forms AND that your layout stack can set vertical, left-to-right columns, not just horizontal lines. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real vertical line, not a row of glyphs:** set a real Mongolian word in a vertical column and confirm the letters join, pick up their positional forms, and show the intended shapes (adding free variation selectors where a shape cannot be derived automatically). Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) and vertical text varies, so test early.
* **Check the orthography, and which script the community uses:** Mongolian is written in the traditional script in Inner Mongolia and largely in [Cyrillic](cyrillic.md) in Mongolia, so do not assume one system. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Classical Mongolian script: used by [Omniglot](https://www.omniglot.com/writing/mongolian.htm), which gives "classical" and "traditional" as two words for the same script
* Hudum Mongolian: the name [the Unicode Standard](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/) uses to tell it apart from the related systems Todo, Manchu and Sibe

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (7)</summary>

* [Alphabet](alphabet.md): the type of script traditional Mongolian is. Consonants and vowels each have their own letters
* [Joining](joining.md): the script rule that makes letters connect. Most Mongolian letters change shape for the start, middle or end of a word, or for standing alone
* [Mark](mark.md): a symbol that is added to another symbol. The Mongolian script has no vowel marks, because its vowels are letters
* [Script](script.md): a set of symbols, marks and rules for writing. Mongolian has two in use, traditional Mongolian and Cyrillic, so ask which one your readers use
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Mongolian letters join and which way Mongolian runs
* [Symbol](symbol.md): one visual element of a script. In the Mongolian script, the letters are its symbols
* [Tone mark](tone-mark.md): a mark that shows the tone of a syllable. The Mongolian script has none

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (7)</summary>

* [Arabic script](arabic-script.md): runs right to left. A vertical column can still hold an Arabic name, so test one, because the two scripts run in different directions
* [Bidirectional text](bidirectional-text.md): text with two directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Mongolian text around them
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Right-to-left](right-to-left.md): the direction of scripts such as Arabic and Hebrew. Mongolian does not run this way: its text runs down, and its columns go from left to right
* [Text direction](text-direction.md): the script rule that says which way text runs. Traditional Mongolian runs from top to bottom, so a layout made for horizontal lines cannot simply be reused
* [Truncation](../../programming-terms/internationalization-and-localization/truncation.md): cutting text short to fit its space. In vertical Mongolian text the line ends at the bottom, so that is where text is cut
* [Vertical text](../../terms/vertical-text.md): text that runs from top to bottom, in columns. The next column is on the right in traditional Mongolian and on the left in Japanese, so each needs its own setting

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers traditional Mongolian, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Mongolian, it also needs instructions for changing the shape of a letter inside a word
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Mongolian, check the joined shapes of the letters too, not only the basic ones
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. One Mongolian letter can have several, for different places in a word
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. It is split by script, so a product adds Noto Sans Mongolian for Mongolian text
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the instructions for joining Mongolian letters, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The ones to look for tell software when to use the start, middle and end shapes of Mongolian letters
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin or Cyrillic will not show traditional Mongolian

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Letter spacing](../../design-terms/typography/letter-spacing.md): adds or removes space between characters. Mongolian letters connect, and added space can break them apart, so do not reuse a value chosen for Latin

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The different shapes of a Mongolian letter come from the font, and are not separate characters
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Mongolian joins its letters and is vertical too, so plan for more work than turning horizontal text on its side
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Tools can use different ones, so test a vertical Mongolian word in every tool your team uses, not only in the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Mongolian looks wrong even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The Mongolian ones are in two blocks, Mongolian and Mongolian Supplement, so check what your font covers in each

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (7)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. When a menu names the traditional Mongolian script, show its own name too: ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Find out which script your readers use before you look up Mongolian, because there are two
* [Cyrillic script](cyrillic.md): another script for writing Mongolian. A font made for Cyrillic does not show traditional Mongolian, so supporting one script does not give you the other
* [Language](../linguistics/language.md): the traditional Mongolian script is used to write Mongolian, which is written in the Cyrillic script too
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. Mongolian is largely written in Cyrillic in Mongolia, and in the traditional script in Inner Mongolia, China
* [Orthography](orthography.md): the rules one language has for using a script. The rules for Mongolian in the traditional script are not the rules for Mongolian in Cyrillic
* [Writing system](writing-system.md): a script together with the orthography of one language. Mongolian has two, so let readers choose, instead of guessing from where they are

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Write down which of your tools can set Mongolian columns, and which components have been tested in them
* [Design token](../../design-terms/design-token.md): saves one design decision. Name it for its role, such as body text, so that it can stand for one typeface in Latin text and another in Mongolian text
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in traditional Mongolian can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 32 pages that link to Mongolian script (traditional)</summary>

**Writing systems & script terms (13):** [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Joining](joining.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (1):** [Letter spacing](../../design-terms/typography/letter-spacing.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (7):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Unicode Technical Note #57: Encoding and Shaping of the Mongolian Script](https://www.unicode.org/notes/tn57/)
* Design tools: [Noto Sans Mongolian (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Mongolian)
* Foundations: [Unicode Mongolian code chart (U+1800)](https://www.unicode.org/charts/PDF/U1800.pdf)

## Cited sources

1. The Mongolian script is written vertically from top to bottom in columns running from left to right - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
2. The Mongolian script is cursive, and the letters constituting a word are normally joined together - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
3. Many letters also have distinct glyph forms depending on their position within a word. These positional forms are classified as initial, medial, final, or isolate - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
4. The Mongolian script was created around the beginning of the thirteenth century, during the reign of Genghis Khan. It derives from the Old Uyghur script - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
5. Old Uyghur itself was an adaptation of Sogdian Aramaic, a Semitic script written horizontally from right to left - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
6. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
7. The encoding model for Mongolian is somewhat different from that for any other script within Unicode, and in many respects it is the most complicated - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
8. The various positional and variant glyph forms of a letter are considered presentation forms and are not encoded separately - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
9. Mongolian text runs top to bottom in vertical lines and (unusually) the lines flow left to right - Mongolian Layout Requirements (mlreq), W3C [https://www.w3.org/TR/mlreq/](https://www.w3.org/TR/mlreq/)
10. It is the responsibility of the rendering system to select the correct glyph form for a letter according to its context - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
11. When a glyph form that cannot be predicted algorithmically is required (for example, when writing a foreign word), the user needs to append an appropriate variation selector to the letter to indicate to the rendering system which glyph form is required - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
