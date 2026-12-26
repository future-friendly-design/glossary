---
term: Hebrew script
slug: hebrew-script
aliases:
  - hebrew
  - hebrew alphabet
keywords:
  - hebrew
  - hebrew alphabet
level: intermediate
depth: core
summary: >-
  The Hebrew script is used to write Hebrew, Yiddish, Ladino, and other Jewish
  languages.
related:
  - abjad
  - arabic-script
  - right-to-left
  - bidirectional-text
  - complex-text-layout
status: voice-passed
version_added: 0.1
updated: 2026-07-04T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Hebrew Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/hebrew
    type: code
  - title: Noto Sans Hebrew (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Hebrew
    type: design-tool
  - title: Unicode Hebrew code chart (U+0590)
    url: https://www.unicode.org/charts/PDF/U0590.pdf
    type: authority
  - title: Bidirectionality and RTL (Material Design 3)
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Hebrew script

## Definition

The Hebrew [script](script.md) is used to write Hebrew, Yiddish, Ladino, and other Jewish languages.<sup>1</sup> It is an [abjad](abjad.md): in Hebrew, vowels are normally left unwritten, though they can be shown with optional points added to the consonants.<sup>2</sup>

For example, the greeting שלום ("shalom", "hello") is written right to left, ending in ם, the form the letter mem takes at the end of a word.

{% hint style="info" %}
This glossary doesn't cover every Hebrew script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Hebrew script profile

These properties of the Hebrew script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Hebrew script                                                                                                                                                                                 |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | אלף־בית עברי                                                                                                                                                                                  |
| Languages                            | Hebrew, Yiddish, Ladino (Judezmo), and others                                                                                                                                                 |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                                                             |
| [Marks](mark.md)                     | Vowel points (niqqud), the dagesh, and cantillation marks, positioned above, below, or within the consonants as [combining marks](../../programming-terms/text-in-software/combining-mark.md), e.g. שלום shown with niqqud as שָׁלוֹם                       |
| Numerals                             | Common ASCII digits, written left to right even though embedded in right-to-left running text (see Bidirectional text below); a traditional additive system using Hebrew letters is also used |
| Script type                          | [Abjad](abjad.md)                                                                                                                                                                             |
| [Symbols](symbol.md)                 | Consonants, five of which take a distinct word-final form (see Marks for how vowels can be shown)                                                                                             |

### Hebrew script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Hebrew script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Hebrew script                                                                                                                                                                                                                                                       | Design systems                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Hebrew text commonly shares a line with embedded Latin brand names, numbers, or URLs, which run left to right inside the right-to-left line                                                                                                                                             | Any embedded [left-to-right](left-to-right.md) word or number needs the Unicode bidirectional algorithm to reorder it correctly, or the line reads scrambled<sup>3</sup>. Isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                                                                                                                                                                 |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required to place points and marks                                                                                                                                                                                                                                                                   | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support. Get it wrong and the text renders incorrectly, not just unstyled                                                                                                           |
| Dagesh                                                                                        | A dot placed inside a letter; it is not a vowel, it is a [mark](mark.md) that changes how the consonant is pronounced (in ב, כ, and פ it switches the sound; in most other letters it traditionally marks a doubled consonant)<sup>4</sup><sup>5</sup>                                                            | Optional and often omitted, like niqqud: the same word may render with or without it, so treat both forms as the same word in search and matching                                                                                                                                                                                                                                                                                                                            |
| Final letterforms                                                                             | Five consonants (final kaf, mem, nun, pe, and tsadi) take a distinct form at the end of a word<sup>6</sup>                                                                                                                                                                              | These are separate encoded [characters](../../programming-terms/text-in-software/character.md), so confirm the font renders them and test a word that ends in a final-form letter                                                                                                                                                                                                                                                                                                                                                     |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Hebrew](https://fonts.google.com/noto/specimen/Noto+Sans+Hebrew) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                                                                                       |
| [Joining](joining.md)                                                                         | Not applicable: Hebrew letters are unconnected, each keeping its shape wherever it sits in a word<sup>7</sup>                                                                                                                                                                           | So no positional-form (joining) logic is needed, and [letter spacing](../../design-terms/typography/letter-spacing.md) is less constrained, since the letters never connect                                                                                                                                                                                                                                                                                                  |
| Niqqud (vowel points)                                                                         | Optional vowel [marks](mark.md), positioned above, below, or within the consonants and, in Hebrew, normally omitted outside liturgical and learning texts                                                                                                                                           | Test that points stay correctly positioned on their consonants when shown, not just that the base consonants render.<sup>8</sup> Cantillation marks follow the same combining-mark mechanics but are liturgical-only, used for chanting biblical text;<sup>9</sup> most products never need them, but test them too if you support religious-text use cases                                                                                                                  |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for mark positioning (niqqud, dagesh)<sup>10</sup>, beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution                                                                           | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs. See the Text shaping row below for the render-time side (right-to-left ordering is separate: see Bidirectional text above)                                                                                                                                                                                                      |
| [Text direction](text-direction.md)                                                           | [Right to left](right-to-left.md)<sup>11</sup>                                                                                                                                                                                                                                          | The base direction of the whole document or [component](../../design-terms/component.md) is right to left, so the layout is mirrored: navigation, alignment, and [spacing](../../design-terms/design-tokens/spacing.md) flip to the opposite side. Use logical CSS properties (start/end) instead of physical left/right, so one component serves both directions. Not everything flips, though: elements like media-player controls keep their orientation<sup>12</sup>. See Bidirectional text above for embedded content that runs the other way |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and positions any niqqud or dagesh marks                                 | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the marks wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                                                                                                                                          |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Hebrew, [U+0590 to U+05FF](https://www.unicode.org/charts/PDF/U0590.pdf)                                                                                                                                                                                                                | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, including the final forms and vowel points                                                                                                                                                                                                                                                                                                                 |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Hebrew glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, not just the base consonants. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a glyph grid:** type a word that ends in a final-form letter, such as שלום, and confirm the final form renders; then test a line that mixes a Hebrew phrase with a Latin name or a number and confirm the [bidirectional](bidirectional-text.md) order holds. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Check the orthography, not just the script, before reusing symbols across languages:** Hebrew, Yiddish, and Ladino all use the Hebrew script and still differ in how they use it, down to how each handles vowels. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Hebrew alphabet: an everyday name, used for example in [the notes on Hebrew by r12a](https://r12a.github.io/scripts/hebr/he.html). In this glossary, Hebrew is an abjad, not an alphabet

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (7)</summary>

* [Abjad](abjad.md): the type of script Hebrew is. Its letters are consonants, and in the Hebrew language the vowels are normally left out
* [Arabic script](arabic-script.md): an abjad that runs right to left, as Hebrew does. Most Arabic letters connect, but Hebrew letters do not
* [Joining](joining.md): a script rule that makes letters connect. Hebrew letters do not connect. Five of them have another shape at the end of a word, and each of those is a character of its own
* [Mark](mark.md): a symbol that is added to another symbol. Hebrew vowel marks are optional, so search has to match a word with them and without them
* [Script](script.md): a set of symbols, marks and rules for writing. Hebrew is one, and several languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as which way Hebrew runs and where its marks sit
* [Symbol](symbol.md): one visual element of a script. In Hebrew, the consonants and the marks are its symbols

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Hebrew text around them
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. The same component can hold Hebrew and English, so test it with both directions in one line
* [Left-to-right](left-to-right.md): the opposite direction to Hebrew. Numbers, web addresses and Latin names run this way inside a Hebrew line
* [Right-to-left](right-to-left.md): the direction Hebrew runs in. On the web, a developer has to set it, because naming the language as Hebrew does not set the direction
* [Spacing](../../design-terms/design-tokens/spacing.md): the empty space between and around things. In a Hebrew layout, space on the left of a word ends up on the wrong side, so name the sides "start" and "end", not "left" and "right"
* [Text direction](text-direction.md): the script rule that says which way text runs. Hebrew runs right to left, so navigation and alignment are mirrored, but fast-forward and rewind buttons are not

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Hebrew, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Hebrew, it also needs instructions for placing the marks
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Hebrew, check the vowel marks and the five letters with a different shape at the end of a word
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A missing one can show as an empty box, so test a word with an end-of-word letter, such as שלום
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. It is split by script, so a product adds Noto Sans Hebrew for Hebrew text
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the instructions for placing Hebrew marks, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The ones to look for in Hebrew place the vowel marks, and the dot inside a letter that changes how the letter is said
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Choose one that is drawn for Hebrew, and for every language you support that uses the script

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. Five Hebrew letters have a different shape at the end of a word, and each of those shapes is a character of its own
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. Hebrew vowel marks are saved this way, separate from the consonant
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Hebrew needs it to place marks, but not to join letters, because Hebrew letters do not connect
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Tools can use different ones, so test a Hebrew word with vowel marks in every tool your team uses, not only in the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Hebrew marks are in the wrong place even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The Hebrew ones are in one block, so check that a font covers all of it, with the vowel marks

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Letter spacing](../../design-terms/typography/letter-spacing.md): adds or removes space between characters. Hebrew letters do not connect, so there are no joined letters to pull apart

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (6)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. The Hebrew script is called אלף־בית עברי, and in a menu that name needs its direction set too
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up Hebrew, Yiddish and Ladino one by one, because one language's choices may be wrong for another
* [Language](../linguistics/language.md): the Hebrew script is used to write several, such as Hebrew, Yiddish and Ladino
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Hebrew and Yiddish each need their own
* [Orthography](orthography.md): the rules one language has for using a script. Hebrew, Yiddish and Ladino share the Hebrew script, but write vowels in different ways
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can pass a check for the Hebrew script and still fail for one language, so check each one

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. It can set a font for Hebrew, but each tool still has to place the marks, so test every tool
* [Design token](../../design-terms/design-token.md): saves one design decision. Name it for its role, such as body text, so that it can stand for one typeface in Latin text and another in Hebrew text
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Hebrew can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 65 pages that link to Hebrew script</summary>

**Writing systems & script terms (35):** [Abjad](abjad.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Harakat](harakat.md) · [Hiragana script](hiragana.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (6):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Small caps](../../design-terms/typography/small-caps.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (2):** [Design token](../../design-terms/design-token.md) · [Spacing](../../design-terms/design-tokens/spacing.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Font terms (7):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (5):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Character](../../programming-terms/text-in-software/character.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Hebrew Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/hebrew)
* Design tools: [Noto Sans Hebrew (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Hebrew)
* Foundations: [Unicode Hebrew code chart (U+0590)](https://www.unicode.org/charts/PDF/U0590.pdf)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. The Hebrew script is used for writing the Hebrew language as well as Yiddish, Judezmo (Ladino), and a number of other languages - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
2. Vowels and various other marks are written as points, which are applied to consonantal base letters; these marks are usually omitted in Hebrew, except for liturgical texts and other special applications - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
3. In addition to digits, embedded words from English and other scripts written from left to right also produce bidirectional text. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. It is not a vowel but rather a diacritic that affects the pronunciation of a consonant - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
5. Dagesh 05BC is used in pointed text with 3 consonant letters (and one final form) to indicate that they map to 'hard' sounds ... In pre-Modern Hebrew, gemination was indicated using 05BC - Hebrew orthography notes (r12a) [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
6. Variant forms of five Hebrew letters are encoded as separate characters in this block, as in Hebrew standards including ISO/IEC 8859-8. These variant forms are generally used in place of the nominal letterforms at the end of words - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
7. Arabic, Syriac and Mandaic are cursive scripts even when typeset, unlike Hebrew and Samaritan, where letters are unconnected - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
8. In Hebrew, most diacritic marks are optional in most circumstances, and are omitted in most text. When they occur, they need to be correctly positioned relative to the base character - Developing OpenType Fonts for Hebrew Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/hebrew](https://learn.microsoft.com/en-us/typography/script-development/hebrew)
9. Cantillation marks are used in publishing liturgical texts, including the Bible - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
10. The 'mark' feature positions mark glyphs in relation to a base glyph, or a ligature glyph - Developing OpenType Fonts for Hebrew Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/hebrew](https://learn.microsoft.com/en-us/typography/script-development/hebrew)
11. The Hebrew script is written from right to left - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
12. Note that not all images and icons should be mirrored. For example, common icons such as the fast-forward and rewind icons in media players, use the same orientation in both LTR and RTL layouts - Mirroring (Microsoft Learn, Globalization) [https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring](https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring)
