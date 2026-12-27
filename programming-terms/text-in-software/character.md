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
updated: 2026-12-26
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

A character is the basic unit of text that software encodes and numbers.<sup>1</sup> [Unicode](unicode.md), the standard for representing the world's [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md) in software, gives each character a unique identification number, known as a [code point](code-point.md).

For example, the English letter `A`, the numeral digit `7`, and the Devanagari symbol `न` are each one character.

{% hint style="info" %}
To avoid confusion when working with multi-language [design systems](../../design-terms/design-system.md), you should know:

The word carries a second, older sense. Unicode records that _character_ is also the English name for the [ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) written elements of Chinese origin,<sup>2</sup> the [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) this glossary covers under [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md) and classifies as [logographic](../../language-terms/writing-systems-and-scripts/logographic.md).

When a Unicode specification or this glossary says "character" without qualification, it means the encoded unit, not that sense.
{% endhint %}

### Why it matters in design systems

Unicode also uses character to mean an abstract character,<sup>3</sup> which is a unit of information used for organizing, controlling, or representing text.<sup>4</sup> In software, when you change the [font](../fonts/font.md) used to visualize text in a particular [language](../../language-terms/linguistics/language.md), the [glyphs](../fonts/glyph.md) will change but the characters they represent remain the same.

For languages with a writing system that combines [marks](../../language-terms/writing-systems-and-scripts/mark.md) and symbols to change the meaning of a single character, a [grapheme cluster](grapheme-cluster.md) is what a reader counts as one character on screen, which is often several characters combined.

For example, `é` can be one character or two. A reader sees one either way, but stored as a single [precomposed character](precomposed-character.md) it is one, and stored as the letter `e` followed by a [combining acute accent mark](combining-mark.md) it is technically two.

This matters in search indexing and when your design system has form inputs with character counters. You need to be sure the software is counting the grapheme cluster as a single character `é` to match the mental model of the person filling in the form. In search it's important to use [normalization](normalization.md) to ensure search results are accurate regardless of whether the same name was typed as a precomposed `é` or as `e` plus an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md).<sup>5</sup>

***

## References

**Parent:** [Characters, encoding & text model](../../terms/characters-encoding.md)

**Also called:**

* Abstract character: a name in the [Unicode glossary](https://www.unicode.org/glossary/#abstract_character), used when it matters that the unit has no fixed shape

### Related terms and mentions

<details>

<summary>To set a limit or a counter: what does the software count? (5)</summary>

* [Combining mark](combining-mark.md): a character that attaches to the one before it, such as an accent. Software may count it separately, so a name can use up a limit sooner than its owner expects
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there that a counter in a form counts what a reader counts, so that every form gives the same answer
* [Grapheme cluster](grapheme-cluster.md): what a reader counts as one character. Use it for a limit or a counter that people see, so that `é` never counts as two
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. In a script that uses many, such as Devanagari, a word can have twice as many characters as a reader counts
* [Precomposed character](precomposed-character.md): one character with its accent built in. `é` stored this way counts as one, and the same `é` stored as a letter and an accent counts as two

</details>

<details>

<summary>To search for a name: why is it not found? (2)</summary>

* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark on a letter, such as an accent. Software can store it in two ways, so test the search with accented names and not only with plain English ones
* [Normalization](normalization.md): rewriting text into one consistent form. Without it, a search for José can miss a José whose `é` was stored in the other way

</details>

<details>

<summary>To find out why it looks wrong: is it the character or its shape? (3)</summary>

* [Code point](code-point.md): the number Unicode gives a character. Send it to a developer when a letter looks wrong, because `U+00E9` says exactly which character you mean
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. Another font changes how a letter looks and not which letter is stored, so it cannot repair a wrong character
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. When no available font has one, a reader may see an empty box, although the character is still stored

</details>

<details>

<summary>To support more languages: is one letter always one character? (3)</summary>

* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. A limit that suits English names can be too short for names in another language, so test it with real ones
* [Unicode](unicode.md): the standard that gives every character a number. The number is the same in all software that follows it, so a name can move from one product to another and keep its characters
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. In some of them a letter and its marks are several characters, although a reader sees one unit

</details>

<details>

<summary>To talk about it without a mix-up: what do people mean by "character"? (4)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. Its symbols are called characters in English too, so ask which meaning somebody has in mind
* [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md): a word for a symbol that stands for an idea. Unicode uses it for Chinese characters, and this glossary does not, because most of them stand for words
* [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md): a type of script whose symbols stand for words or parts of words. It is the more exact word for Chinese characters, so use it when you do not mean the unit in software
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. This glossary says "symbol" for what a reader sees and "character" for what software stores

</details>

<details>

<summary>Backlinks: 107 pages that link to Character</summary>

**Text encoding & character terms (18):** [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Unicode](unicode.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (36):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (2):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Typography (12):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (2):** [Separator](../../design-terms/design-tokens/separator.md) · [Syntax](../../design-terms/design-tokens/syntax.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (18):** [Ascent and descent](../fonts/ascent-and-descent.md) · [Fallback font](../fonts/fallback-font.md) · [Faux bold](../fonts/faux-bold.md) · [Faux italic](../fonts/faux-italic.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Font subsetting](../fonts/font-subsetting.md) · [Font weight](../fonts/font-weight.md) · [Glyph](../fonts/glyph.md) · [GPOS](../fonts/gpos.md) · [GSUB](../fonts/gsub.md) · [Ligature](../fonts/ligature.md) · [Noto fonts](../fonts/noto-fonts.md) · [OpenType](../fonts/opentype.md) · [OpenType features](../fonts/opentype-features.md) · [SIL fonts](../fonts/sil.md) · [Tofu](../fonts/tofu.md) · [Variable font](../fonts/variable-font.md)

**Internationalization & localization terms (11):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [CLDR](../internationalization-and-localization/cldr.md) · [Collation](../internationalization-and-localization/collation.md) · [ICU](../internationalization-and-localization/icu.md) · [Input method editor (IME)](../internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Language tag](../internationalization-and-localization/language-tag.md) · [Pseudolocalization](../internationalization-and-localization/pseudolocalization.md) · [Text expansion](../internationalization-and-localization/text-expansion.md) · [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (3):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Reference sources](../../terms/reference-sources.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Character (Unicode Glossary)](https://www.unicode.org/glossary/#character)

## Cited sources

1. "The basic unit of encoding for the Unicode character encoding" - Unicode Glossary: Character, sense 3 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
2. "The English name for the ideographic written elements of Chinese origin" - Unicode Glossary: Character, sense 4 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
3. "Synonym for abstract character" - Unicode Glossary: Character, sense 2 [https://www.unicode.org/glossary/#character](https://www.unicode.org/glossary/#character)
4. "A unit of information used for the organization, control, or representation of textual data" - Unicode Glossary: Abstract Character [https://www.unicode.org/glossary/#abstract\_character](https://www.unicode.org/glossary/#abstract_character)
5. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
