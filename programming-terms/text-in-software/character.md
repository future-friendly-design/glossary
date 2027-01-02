---
term: Character
slug: character
aliases:
  - abstract character
keywords:
  - abstract character
level: foundational
depth: core
summary: A character is the basic unit of text that software encodes and numbers.
related:
  - glyph
  - code-point
  - grapheme-cluster
  - unicode
  - characters-encoding
child_of: characters-encoding
status: voice-passed
updated: 2027-01-01
contributors:
  - sam-gordashko
further_reading:
  - title: Character (Unicode Glossary)
    url: https://www.unicode.org/glossary/#character
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Character

## Definition

A character is the basic unit of text that software encodes and numbers.<sup>1</sup> For example, the English letter "A", the numeral digit 7, and the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) न are each one character.

[Unicode](unicode.md), the standard for representing the world's [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md) in software, gives each character a unique identification number, known as a [code point](code-point.md). A [character encoding](character-encoding.md) is the rule for storing that number.

A character is not one particular shape.<sup>2</sup> A shape in a [font](../fonts/font.md) is called a [glyph](../fonts/glyph.md). In software, when you change the font used to visualize text in a particular [language](../../language-terms/linguistics/language.md), the glyphs will change but the characters they represent remain the same.

A character is also not always what a reader counts as one. For example, é can be one character or two. A reader sees one either way, but stored as a single [precomposed character](precomposed-character.md) it is one, and stored as the letter "e" followed by a [combining acute accent mark](combining-mark.md) it is technically two.

A [grapheme cluster](grapheme-cluster.md) is roughly what a reader counts as one character on screen. For languages with a writing system that combines [marks](../../language-terms/writing-systems-and-scripts/mark.md) and symbols, one cluster is often several characters combined.

{% hint style="info" %}
To avoid confusion when working with multi-language [design systems](../../design-terms/design-system.md), you should know:

The word carries a second, older sense. Unicode records that _character_ is also the English name for the [ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) written elements of Chinese origin,<sup>3</sup> the symbols this glossary covers under [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md) and classifies as [logographic](../../language-terms/writing-systems-and-scripts/logographic.md).

When a Unicode specification or this glossary says "character" without qualification, it means the encoded unit, not that sense.
{% endhint %}

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a character is part of content, the words that people read and type in your product, and is related to the [components](../../design-terms/component.md) that count what people type, such as a text field, and to grapheme clusters. It matters because people count what they see, and software can count something else. So your team has to decide what the character counter in a form counts. When it counts grapheme clusters, its number comes close to what the person counts.

This matters in search indexing and when your design system has form inputs with character counters. You need to be sure the software is counting the grapheme cluster as a single character é to match the mental model of the person filling in the form. In search it's important to use [normalization](normalization.md) to ensure search results are accurate regardless of whether the same name was typed as a precomposed é or as "e" plus an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md).<sup>4</sup>

Say somebody types the name दीपिका (Deepika) into a text field with a counter. The name is written in Devanagari, and a reader sees three units: दी, पि and का. Each one is a consonant with a vowel mark, and each vowel mark is a character of its own. So a counter that counts characters shows 6, and one that counts grapheme clusters shows 3.<sup>5</sup>

If the specification of the text field says "count grapheme clusters", a developer builds the counter that way once. Then every form that uses the component shows 3 for this name. Test the counter with names whose accents or vowel marks are characters of their own, such as दीपिका. A Hindi name such as नमन has none, so both ways of counting give 3, and the test shows nothing.

Other limits can still stop a name. On a web page, a text field can have one of its own, called `maxlength`. It counts the stored pieces of the text, and this name has 6. So in our test, a `maxlength` of 3 cut दीपिका to दीप.<sup>6</sup> A database, the place where a product keeps its saved data, can have one too. Ask a developer to take the `maxlength` away, and to raise the limit of the database until the longest names you test with are saved whole, in each language you support. A longer name is always possible, so the form also needs a message that says a text is too long.

***

## References

**Parent:** [Characters, encoding & text model](../../terms/characters-encoding.md)

**Also called:**

* Abstract character: a name in the [Unicode glossary](https://www.unicode.org/glossary/#abstract_character), where it means a unit of information

### Related terms and mentions

<details>

<summary>To set a limit or a counter: what does the software count? (7)</summary>

* [Combining mark](combining-mark.md): a character that attaches to a character before it, such as an accent. Software may count it separately, so a name can use up a limit sooner than its owner expects
* [Component](../../design-terms/component.md): a reusable part of an interface, such as a text field. Change what the counter counts there once, and every form that uses it gives the same answer
* [Design system](../../design-terms/design-system.md): a set of related systems for the design decisions that teams, tools and technologies share. Say there that a counter in a form counts what a reader counts, so that every form gives the same answer
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use it for a limit or a counter that people see, so that é never counts as two
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Names can be longer in one than in another, so try a limit with real names in each
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. In a script that uses many, such as Devanagari, a word can have twice as many characters as a reader counts
* [Precomposed character](precomposed-character.md): one character that can also be stored as several. é stored this way counts as one, and é stored as "e" and an accent counts as two

</details>

<details>

<summary>To search for a name: why is it not found? (2)</summary>

* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Software can store é in two ways, so test the search with the accent stored in each way, and not only with plain English names
* [Normalization](normalization.md): rewriting text into one consistent form. Without it, a search for José can miss a José whose é was stored in the other way

</details>

<details>

<summary>To find out why it looks wrong: is it the character or its shape? (4)</summary>

* [Character encoding](character-encoding.md): the rule for storing the number of a character. If one tool saves with one rule and another reads with a different one, other characters appear, and a new font does not help
* [Code point](code-point.md): the number Unicode gives a character. Ask a developer for the numbers of the stored text, because é can be `U+00E9`, or `U+0065` with `U+0301`
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Another font changes how a character looks and not which one is stored, so it cannot repair a wrong character
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. When no available font has one, a reader may see an empty box, although the character is still stored

</details>

<details>

<summary>To support more languages: does a reader count the way software does? (3)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. A vowel mark is a character of its own, so the name दीपिका has six characters, and a reader sees three units
* [Unicode](unicode.md): the standard that gives every character a number. It allows é as one character or as two, so two products can show the same name and count it differently
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. In some of them a symbol and its marks are several characters, although a reader sees one unit

</details>

<details>

<summary>To talk about it without a mix-up: what do people mean by "character"? (4)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. Its symbols are called characters too, so ask if somebody means those or the unit in software
* [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md): a word for a symbol that stands for an idea. Unicode uses it for Chinese characters, and this glossary does not, because most of them stand for words
* [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md): a type of script whose symbols stand for words or parts of words. Say "Han characters" for the symbols themselves, and "logographic" for the type of script
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual element of a script. What this glossary calls a symbol, Unicode calls a character, so ask which field somebody speaks from

</details>

<details>

<summary>Backlinks: 112 pages that link to Character</summary>

**Text encoding & character terms (18):** [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Unicode](unicode.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (37):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (3):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [SILICON](../../language-terms/linguistics/silicon.md) · [UNESCO Atlas of the World's Languages in Danger](../../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md)

**Typography (17):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (2):** [Separator](../../design-terms/design-tokens/separator.md) · [Syntax](../../design-terms/design-tokens/syntax.md)

**Font terms (17):** [Ascent and descent](../fonts/ascent-and-descent.md) · [Fallback font](../fonts/fallback-font.md) · [Faux bold](../fonts/faux-bold.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Font subsetting](../fonts/font-subsetting.md) · [Font weight](../fonts/font-weight.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [GSUB](../fonts/gsub.md) · [Ligature](../fonts/ligature.md) · [Noto fonts](../fonts/noto-fonts.md) · [OpenType](../fonts/opentype.md) · [OpenType features](../fonts/opentype-features.md) · [SIL fonts](../fonts/sil.md) · [Tofu](../fonts/tofu.md) · [Variable font](../fonts/variable-font.md)

**Internationalization & localization terms (11):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [CLDR](../internationalization-and-localization/cldr.md) · [Collation](../internationalization-and-localization/collation.md) · [ICU](../internationalization-and-localization/icu.md) · [Input method editor (IME)](../internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Language tag](../internationalization-and-localization/language-tag.md) · [Pseudolocalization](../internationalization-and-localization/pseudolocalization.md) · [Text expansion](../internationalization-and-localization/text-expansion.md) · [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (3):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Reference sources](../../terms/reference-sources.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Character (Unicode Glossary)](https://www.unicode.org/glossary/#character)

## Cited sources

1. "The basic unit of encoding for the Unicode character encoding" - Unicode Glossary: Character, sense 3 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
2. "refers to the abstract meaning and/or shape, rather than a specific shape" - Unicode Glossary: Character, sense 1 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
3. "The English name for the ideographic written elements of Chinese origin" - Unicode Glossary: Character, sense 4 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
4. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
5. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: for दीपिका, `[..."दीपिका"].length` gives 6 characters, U+0926 U+0940 U+092A U+093F U+0915 U+093E, and `Intl.Segmenter` finds 3 grapheme clusters
6. "The length is measured in UTF-16 code units" - HTML attribute: maxlength, MDN [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength). Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: we put दीपिका into a text field with a `maxlength` of 3, with the browser's own command for typing text, and दीप was left. With 6 the whole name fitted
