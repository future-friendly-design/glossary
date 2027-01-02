---
term: Arabic script
slug: arabic-script
aliases:
  - arabic
  - arabic alphabet
keywords:
  - arabic
  - arabic alphabet
level: intermediate
depth: core
summary: >-
  The Arabic script is used to write Arabic, Persian, Urdu, and many other
  languages of the Middle East, South Asia, and Africa.
related:
  - abjad
  - hebrew-script
  - joining
  - harakat
  - bidirectional-text
  - complex-text-layout
child_of: abjad
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Arabic Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/arabic
    type: code
  - title: Noto Sans Arabic (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Arabic
    type: design-tool
  - title: Unicode Arabic code chart (U+0600)
    url: https://www.unicode.org/charts/PDF/U0600.pdf
    type: authority
  - title: Bidirectionality and RTL (Material Design 3)
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Arabic script

## Definition

The Arabic [script](script.md) is used to write Arabic, Persian, Urdu, and many other languages of the Middle East, South Asia, and Africa.<sup>1</sup> It is an [abjad](abjad.md): short vowels are normally left out for the reader to supply, though they can be shown with optional marks.<sup>2</sup> That abjad label describes how it writes Arabic; for some other [languages](../linguistics/language.md), such as Kashmiri and Uyghur, every vowel is written and the same script works as a full [alphabet](alphabet.md).<sup>3</sup>

For example, the greeting مرحبا ("marhaba", "hello") is written as a run of consonants ending in a long vowel, most of them joining into cursive forms.

{% hint style="info" %}
This glossary doesn't cover every Arabic script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Arabic script profile

These properties of the Arabic script apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Arabic script                                                                                                                                                                                                                           |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | الأبجدية العربية                                                                                                                                                                                                                        |
| Languages                            | Arabic, Persian, Urdu, Pashto, Sindhi, Kashmiri, Uyghur, and many others                                                                                                                                                                |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                                                                                                       |
| [Marks](mark.md)                     | [harakat](harakat.md) (short-vowel marks) and other tashkil such as shadda and sukun, e.g. كتب ("ktb") shown with harakat as كَتَبَ                                                                                                     |
| Numerals                             | Arabic-Indic [digits](digit.md) ٠ to ٩ (Persian and Urdu use a separate Extended Arabic-Indic set ۰ to ۹), written left to right even though embedded in right-to-left running text (see Bidirectional text below); common ASCII digits also appear |
| Script type                          | [Abjad](abjad.md) (also an [alphabet](alphabet.md) for some languages, see Definition)                                                                                                                                                  |
| [Symbols](symbol.md)                 | Consonants and long vowels, with short vowels normally unwritten                                                                                                                                                                        |

### Arabic script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Arabic script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Arabic script                                                                                                                                                                                                                                                                                                                          | Design systems                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Arabic text commonly shares a line with embedded Latin brand names, numbers, or URLs, which run left to right inside the right-to-left line                                                                                                                                                                                                                | Any embedded [left-to-right](left-to-right.md) word or number needs the Unicode bidirectional algorithm to reorder it correctly, or the line reads scrambled<sup>4</sup>. Isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                                                                                                                                                                |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Yes, shaping required                                                                                                                                                                                                                                                                                                                                      | Handled by the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and applied at render time by the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md); see the OpenType and Text shaping rows below for what your font needs to support. Get it wrong and the text renders incorrectly, not just unstyled                                                                                                          |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Arabic](https://fonts.google.com/noto/specimen/Noto+Sans+Arabic) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)                                                                    | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                                                                                      |
| [Harakat](harakat.md)                                                                         | Optional short-vowel [marks](mark.md) sit above and below the consonants and are normally omitted                                                                                                                                                                                                                                                          | When they are shown, they have to stay correctly positioned on their consonants, so test mark placement, not just the base letters. And because they are normally omitted, the same word may be typed or stored with or without them (كتب vs. كَتَبَ): treat both as the same word in search, autocomplete, and duplicate checks                                                                                                                                            |
| [Joining](joining.md)                                                                         | Letters connect cursively, most taking an isolated, initial, medial, or final form depending on their position in the word<sup>5</sup>                                                                                                                                                                                                                     | The join is structural, not decorative: you cannot add [letter spacing](../../design-terms/typography/letter-spacing.md) that pulls the joined letters apart                                                                                                                                                                                                                                                                                                                |
| [Ligature](../../programming-terms/fonts/ligature.md) (lam-alef)                              | The lam-alef combination (ل + ا) forms an obligatory ligature (لا), not two separate letters, where the font's style supports it<sup>6</sup>                                                                                                                                                                                                               | Confirm the font ships it; it is expected, not optional                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [Line height](../../design-terms/typography/line-height.md) | The [ascenders](../../design-terms/typography/ascender.md) and [descenders](../../design-terms/typography/descender.md) of Arabic letters tend to reach further from the [baseline](../../design-terms/typography/baseline.md) than Latin ones,<sup>7</sup> and harakat, the short-vowel marks, add more height above and below, so the line height needs to be significantly higher than for Latin text<sup>8</sup> | Set the line height for Arabic from real Arabic text, not from a value chosen for English, and test it with harakat if your product shows them. With too little room, letters and marks can touch the next line or be cut off. If you use [vertical trim](../../design-terms/typography/vertical-trim.md), check that nothing ends up outside the text box |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font must include the specific [OpenType features](../../programming-terms/fonts/opentype-features.md) for positional-form substitution (joining), the lam-alef ligature, and mark positioning (harakat), beyond plain [glyph](../../programming-terms/fonts/glyph.md) substitution                                                                                                              | A font can cover the characters and still leave these features out, so confirm it actually ships them, not just the base glyphs<sup>9</sup>. See the Text shaping row below for the render-time side                                                                                                                                                                                                                                                                        |
| [Text direction](text-direction.md)                                                           | [Right to left](right-to-left.md)<sup>10</sup>                                                                                                                                                                                                                                                                                                              | The base direction of the whole document or [component](../../design-terms/component.md) is right to left, so the layout is mirrored: navigation, alignment, and [spacing](../../design-terms/design-tokens/spacing.md) flip to the opposite side. Use logical CSS properties (start/end) instead of physical left/right, so one component serves both directions. Not everything flips, though: elements like media-player controls keep their orientation<sup>11</sup>. See Bidirectional text above for embedded content that runs the other way |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Shaping happens at render time: the platform's [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) reads the font's OpenType features (see OpenType above) and turns the stored characters into correctly joined, positioned glyphs                                                                                        | A correct font is necessary but not sufficient: a tool or pipeline that places glyphs without shaping renders the script wrong even with a fully-featured font. Test in the actual design tools your team uses, not just the browser                                                                                                                                                                                                                                        |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Arabic, [U+0600 to U+06FF](https://www.unicode.org/charts/PDF/U0600.pdf), plus [Arabic Supplement](https://www.unicode.org/charts/PDF/U0750.pdf), [Arabic Extended-A](https://www.unicode.org/charts/PDF/U08A0.pdf), and [Arabic Presentation Forms A](https://www.unicode.org/charts/PDF/UFB50.pdf) and [B](https://www.unicode.org/charts/PDF/UFE70.pdf) | A font can cover the letters Arabic itself uses and still be missing characters some of this script's languages need (Persian, Urdu, Pashto, Sindhi, and Uyghur, among others, each use letters that Arabic does not), and the Presentation Forms blocks hold legacy precomposed shapes some older systems still expect. Check [font coverage](../../programming-terms/fonts/font-coverage.md) across all of them for the languages you support, not just the base block    |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships the Arabic glyphs AND the [shaping rules](../../programming-terms/text-shaping-and-layout/text-shaping.md) that position them, not just the base letters. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not a glyph grid:** type a connected word such as كتب and confirm the letters join and pick up their positional forms; then test a line that mixes an Arabic phrase with a Latin name or a number and confirm the [bidirectional](bidirectional-text.md) order holds. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) varies, so test early.
* **Check the orthography, not just the script, before reusing symbols across languages:** Arabic, Persian, and Urdu all use the Arabic script and still differ in which symbols and digits they use and how they are set. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Parent:** [Abjad](abjad.md)

**Also called:**

* Arabic alphabet: an everyday name, used for example in [the notes on Arabic by r12a](https://r12a.github.io/scripts/arab/arb.html). It can also mean only the letters that the Arabic language uses

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (10)</summary>

* [Abjad](abjad.md): the type of script Arabic is when it writes the Arabic language. The letters are consonants and long vowels, and short vowels are normally left out
* [Alphabet](alphabet.md): a type of script with letters for both consonants and vowels. The Arabic script works as one for languages such as Kashmiri and Uyghur, where every vowel is written
* [Harakat](harakat.md): the optional marks for short vowels in the Arabic script. The same word can be stored with or without them, so search has to match both
* [Hebrew script](hebrew-script.md): an abjad that runs right to left, as Arabic does. Hebrew letters do not connect, but most Arabic letters do
* [Joining](joining.md): the script rule that makes letters connect. Most Arabic letters change shape for the start, middle or end of a word, or for standing alone
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In Arabic, lam (ل) and alef (ا) become لا. This is expected, not a style choice, so check that the font has it
* [Mark](mark.md): a symbol that is added to another symbol. When a product shows Arabic vowel marks, test that each one stays in place on its letter
* [Script](script.md): a set of symbols, marks and rules for writing. Arabic is one, and many languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Arabic letters join and which way Arabic runs
* [Symbol](symbol.md): one visual element of a script. In the Arabic script, the letters and the marks are its symbols

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate text that people type (set it apart in the code), so that it cannot change the order of the Arabic text around it
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. One component can often serve Arabic and English, so make a separate version only when the Arabic layout is truly different
* [Left-to-right](left-to-right.md): the opposite direction to Arabic. Numbers, web addresses and Latin names run this way inside an Arabic line
* [Right-to-left](right-to-left.md): the direction Arabic runs in. On the web, a developer has to set it, because naming the language as Arabic does not set the direction
* [Spacing](../../design-terms/design-tokens/spacing.md): the empty space between and around things. In an Arabic layout, space on the left of a word ends up on the wrong side, so name the sides "start" and "end", not "left" and "right"
* [Text direction](text-direction.md): the script rule that says which way text runs. Arabic runs right to left, so navigation and alignment are mirrored, but the controls of a media player are not

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers the Arabic script, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Arabic, it also needs instructions for joining the letters and placing the marks
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Persian, Urdu and other languages use letters that Arabic does not, so check every language you support
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. One Arabic letter may have four, and the letters beside it decide which one is shown
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. It is split by script, so a product adds Noto Sans Arabic for Arabic text
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the instructions for joining Arabic letters, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The ones that join Arabic letters are not style choices, so a rule that turns all features off breaks the words
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has nothing to offer Arabic text

</details>

<details>

<summary>To make words stand out: do bold and italic work in this script? (2)</summary>

* [Faux bold](../../programming-terms/fonts/faux-bold.md): an imitation of bold that software makes when there is no bold font. In Arabic, it can make the dots of a letter run together, so load a real bold
* [Faux italic](../../programming-terms/fonts/faux-italic.md): an imitation of italic that software makes by slanting the shapes. Sources differ on slanted letters in Arabic, so ask a reader how to show a title

</details>

<details>

<summary>To space the text well: will one value work for every language? (6)</summary>

* [Ascender](../../design-terms/typography/ascender.md): the part of a letter that reaches up, such as the top of "b". In Arabic, these parts can reach much further up than in Latin, and vowel marks add more height
* [Baseline](../../design-terms/typography/baseline.md): the invisible line that symbols are lined up on. Arabic letters tend to reach further from it than Latin ones
* [Descender](../../design-terms/typography/descender.md): the part of a letter that drops below the line the letters sit on, such as the tail of "g". In Arabic, these parts can reach much further down, so they can touch the next line
* [Letter spacing](../../design-terms/typography/letter-spacing.md): adds or removes space between characters. Keep it at zero for Arabic, because extra space can pull joined letters apart
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. Choose the value with real Arabic text, not from English, and test with vowel marks if your product shows them
* [Vertical trim](../../design-terms/typography/vertical-trim.md): removes the extra space above and below text, down to the top of the capitals. Arabic has none, so leave its text untrimmed

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. An Arabic letter and the vowel mark on it are two characters, as in بَ
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Direction is a separate job, so Arabic can run the correct way and still have letters that do not join
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Tools can use different ones, so test a joined Arabic word in every tool your team uses, not only in the browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, Arabic comes out as separate letters even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The Arabic ones are in several blocks, so a font that covers only the main block can miss letters that other languages need

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (8)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. The Arabic script is called الأبجدية العربية, and in a menu that name needs its direction set too
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates. For counting, it lists six word forms for the Arabic language and two for English, so plan for labels with more than two forms
* [Digit](digit.md): a symbol for a whole number from zero to nine. The digits used with Arabic and with Persian are two sets, and some readers expect 0 to 9
* [Language](../linguistics/language.md): the Arabic script is used to write many, such as Arabic, Persian, Urdu and Pashto
* [Language family](../linguistics/language-family.md): languages that share an origin. Hindi and Urdu are in one family, but Urdu is written in the Arabic script, so it needs a different font and a right-to-left layout
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. With `ar-EG`, for Arabic in Egypt, numbers can appear in the digits of the Arabic script, so leave room for those as well as 0 to 9
* [Orthography](orthography.md): the rules one language has for using a script. Arabic, Persian and Urdu share the Arabic script, but differ in some symbols and digits
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can pass a check for the Arabic script and still fail for one language, so check each one

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. It can set a font for Arabic, but each tool still has to join the letters, so test every tool
* [Design token](../../design-terms/design-token.md): saves one design decision. Name it for its role, such as body text, so that it can stand for one typeface in Latin text and another in Arabic text
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in the Arabic script can bring its own typeface and line height, and set the letter spacing to zero, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 88 pages that link to Arabic script</summary>

**Writing systems & script terms (34):** [Abjad](abjad.md) · [Alphabet](alphabet.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Digit](digit.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Harakat](harakat.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shirorekha](shirorekha.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (3):** [Ethnologue](../linguistics/ethnologue.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md)

**Typography (18):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Programming Terms (1):** [Script (programming)](../../programming-terms/script-programming.md)

**Font terms (18):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Variable font](../../programming-terms/fonts/variable-font.md)

**Internationalization & localization terms (6):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Full-width](../../programming-terms/text-in-software/full-width.md) · [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Arabic Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/arabic)
* Design tools: [Noto Sans Arabic (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Arabic)
* Foundations: [Unicode Arabic code chart (U+0600)](https://www.unicode.org/charts/PDF/U0600.pdf)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. The Arabic script is used for writing the Arabic language and has been extended to represent a number of other languages, such as Persian, Urdu, Pashto, Sindhi, and Uyghur, as well as many African languages - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
2. Vowels and various other marks may be written as combining marks called tashkil, which are applied to consonantal base letters. In normal writing, however, these marks are omitted - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
3. "When this script is used to represent the Arabic language, short vowels diacritics are omitted. In that case, the Arabic script is referred to as an 'abjad'... when this script is used to write some other languages (such as Kashmiri, Uighur, and most African languages), all vowels are represented, including short vowels. The Arabic script is then an 'alphabet'." - W3C: An Introduction to Writing Systems & Unicode [https://www.w3.org/International/questions/qa-scripts](https://www.w3.org/International/questions/qa-scripts)
4. In addition to digits, embedded words from English and other scripts written from left to right also produce bidirectional text. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. Most letters in Arabic, Syriac and Mandaic assume different forms depending on their position in a word ... Dual-joining characters have four distinct forms, for isolated, final, medial, and initial contexts, respectively - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
6. When supported by the style of the font, lam-alef ligatures are considered obligatory - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
7. "the ascenders and descenders of Arabic letters tend to travel further from the baseline that is usual in Latin script text" - Arabic, Modern Standard orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
8. "With the addition of diacritics above and below the letters, the line height needs to be significantly higher than for Latin script text" - Arabic, Modern Standard orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
9. Apply feature 'isol' to get the isolated form of characters ... Apply feature 'fina' to get final form glyphs ... Apply feature 'medi' to get medial form glyphs ... Apply feature 'init' to get initial form glyphs ... Apply feature 'rlig' to compose any mandatory ligatures, like 'lam alef' ... Apply feature 'mark' to position diacritic glyphs to the base glyph - Developing OpenType Fonts for Arabic Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/arabic](https://learn.microsoft.com/en-us/typography/script-development/arabic)
10. The Arabic script is written from right to left - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
11. Note that not all images and icons should be mirrored. For example, common icons such as the fast-forward and rewind icons in media players, use the same orientation in both LTR and RTL layouts - Mirroring (Microsoft Learn, Globalization) [https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring](https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring)
