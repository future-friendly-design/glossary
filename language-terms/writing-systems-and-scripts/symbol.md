---
term: Symbol
slug: symbol
aliases: []
level: foundational
depth: deep
summary: A symbol is an individual visual element that makes up a script.
related:
  - character
  - glyph
  - grapheme
  - mark
  - script
  - script-rules
child_of: script
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Standard Annex #44: General Category Values'
    url: https://www.unicode.org/reports/tr44/#General_Category_Values
    type: code
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Symbol

## Definition

A symbol is an individual visual element that makes up a [script](script.md). A [mark](mark.md) is a kind of symbol that modifies or accompanies another symbol, changing how it is pronounced, what it means, or how it functions. A [digit](digit.md) is a symbol for a whole number from zero to nine. The [script rules](script-rules.md) define how symbols can be combined and determine the layout and direction for any [language](../linguistics/language.md) that uses the script in its [writing system](writing-system.md).

The term symbol is used to describe the visual elements of any script in general, because each script has its own name for them.

| Script type                   | What its symbols are called | Example |
| ----------------------------- | --------------------------- | :-----: |
| [Alphabet](alphabet.md)       | letters                     |   A, b  |
| [Abjad](abjad.md)             | consonant letters           |   ب, ت  |
| [Syllabary](syllabary.md)     | syllable symbols            |   あ, い  |
| [Logographic](logographic.md) | characters                  |   山, 川  |

### Why it matters in design systems

In a [design system](../../design-terms/design-system.md) the symbol of a script is rarely where you make a decision, it matters because it's a shared reference point for language support across linguistics, [typography](../../terms/typography.md), and computer programming. While these disciplines are all related to a design system, they are unique, and often use the same terms to mean different things, which can get pretty confusing!

The goal is to understand how the concept of a symbol, regardless of its script-specific name, maps to related terms across linguistics, typography, and computer programming, so you can make user-friendly design decisions specific to the language you are working on.

From a linguistics perspective, the [symbol](symbol.md) sits inside a larger structure: a [script](script.md) is the set of symbols a language is written with, and that script is one part of the language's [writing system](writing-system.md).

When a written language is read, the smallest symbol, or combination of symbols, that distinguishes one meaning from another is a [grapheme](../../programming-terms/text-in-software/grapheme.md). For example, "e" is one symbol and one grapheme; é is two symbols, a letter plus an [accent mark](diacritic.md), but still one grapheme.

When a written language is to be printed or shown on a screen, [typography](../../terms/typography.md) refers to the specific shape a [font](../../programming-terms/fonts/font.md) draws for a symbol as a [glyph](../../programming-terms/fonts/glyph.md). For example, the "e" and é you see on this page are glyphs. The same symbol in the same [font family](../../programming-terms/fonts/typeface.md) can have more than one glyph. For example "e", "_e_", "**e**", "_**e**_", are the same symbol represented as four different glyphs.

In computer programming, there is a universal coding standard called [Unicode](../../programming-terms/text-in-software/unicode.md). What this glossary calls a symbol, Unicode refers to as a [character](../../programming-terms/text-in-software/character.md). Each character is given a unique ID number called a [code point](../../programming-terms/text-in-software/code-point.md). In its character categories, Unicode uses the term "symbol" for math symbols like +, currency symbols like $, modifier symbols, and other symbols such as © and emoji 🔠.<sup>1</sup>

In design systems, the designers and developers working on software, websites, and other user interfaces use "character" as the abstract unit used to measure a single piece of text. For example, if a form had a limit of how much text could be entered into the input, both "e" and é would usually be measured as one character of the allowed text (an é stored as a letter plus a separate accent can count as two).

_In case you missed it, "character" is also the name for the symbols within a logographic script._

### Common mistake

A common mistake is assuming that all languages that have the same script in their writing system use the same symbols for the same purpose. It's important to look at the [orthography](orthography.md) of each language alongside the symbols.\
\
For example, English and French both use the [Latin script](latin-script.md). However, the English orthography requires speech wrapped in the curly quote symbol, “like this”, while French requires guillemets with a space sitting inside each one, « like this ».<sup>2</sup>

Another common mistake is assuming that a symbol means the same thing in every discipline. A designer names a hero image export `hero image (16:9)` in their design tool, where the colon is just an aspect ratio. They push the file to a shared repository and email a copy to the client, and both break. Why?

On the client's Windows computer the file will not open, because Windows forbids the `:` in filenames (it is the drive-letter separator, as in `C:`).<sup>3</sup>

The developer hits the same kind of break, because in code the `:`, `(`, `)`, and the spaces already mean something specific, so the computer reads them as instructions instead of as part of the name.

The colon never changed. What it meant changed in every system it crossed: an aspect ratio to the designer, a forbidden character to Windows, reserved syntax in code.

### In practice

* **Check the orthography, not just the script, before reusing symbols across languages:** two languages can share a script and still differ in which symbols they use and how, like English's curly quotes versus French's guillemets. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions such as quotation marks as machine-readable data, and the [internationalization](../../programming-terms/internationalization-and-localization/internationalization.md) libraries built on it can apply the right symbol for the language automatically.<sup>4</sup>
* **When the rules are not lookup-able, capture them, because you may be the source:** for an under-resourced or newly digitized language, the conventions often are not in any library yet; they live with the people who read and write it. Get them from fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md) next to the symbols, and contribute them upstream so the next team can find them. CLDR's [Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and brand-new locales, which is how "I know the rule but it is not online" becomes part of the commons.<sup>5</sup>
* **Keep machine-facing names to a safe character set:** name tokens, files, [components](../../design-terms/component.md), and assets with plain ASCII (letters, digits, hyphens, underscores) and leave emojis, accents, quotes, and slashes for human-readable content, so a name that works in your design tool does not break when it becomes a filename or a code identifier.<sup>6</sup>

***

## References

**Parent:** [Script](script.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (9)</summary>

* [Abjad](abjad.md): a type of script that usually leaves short vowels out. Its symbols are called consonant letters, such as ب and ت
* [Alphabet](alphabet.md): a type of script with letters for consonants and vowels. Its symbols are called letters, such as "A" and "b"
* [Diacritic](diacritic.md): a small mark added to a symbol to change its sound or meaning. The accent in é is one, added to the symbol "e"
* [Grapheme](../../programming-terms/text-in-software/grapheme.md): the smallest unit of writing that can tell one meaning from another. é is two symbols, a letter and an accent, but one grapheme
* [Logographic](logographic.md): a type of script where each symbol stands for a word or a meaningful unit. Its symbols are called characters, such as 山 and 川
* [Mark](mark.md): a kind of symbol that changes or goes with another symbol. When you list the symbols a language needs, count its marks as well as its letters
* [Script](script.md): a set of symbols, marks and rules for writing. Every symbol belongs to a script, and each script has its own name for its symbols
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how they combine and which way they run
* [Syllabary](syllabary.md): a type of script where each symbol stands for a whole syllable, such as あ and い

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (8)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things, such as its quotation marks. If a language is missing, people who read and write it can propose its data
* [Digit](digit.md): a symbol for a whole number from zero to nine. Many scripts have digits of their own, and 0 to 9 are used with many scripts
* [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md): the work that makes a product ready for other languages and places. Its code libraries can choose the right quotation marks for a language
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Two languages can share a script and still use its symbols differently
* [Latin script](latin-script.md): shared by English and French, but they use different symbols for speech: “like this” and « like this »
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, such as `en-US`. Software uses it to look up symbols such as quotation marks, so do not fix one language's choice in the code
* [Orthography](orthography.md): the rules one language has for using a script. They decide which symbols are used and how, such as the quotation marks in French
* [Writing system](writing-system.md): a script together with the orthography of one language. The script brings the symbols, and the orthography says how to use them

</details>

<details>

<summary>To show it on screen: what does it need to look right? (4)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Each language has different requirements for the symbols a font needs to have
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. The same symbol can have more than one, such as "e" in regular and in bold
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. It gives the same symbol another shape, such as the "a" in two typefaces, and the symbol stays the same
* [Typography](../../terms/typography.md): the work of deciding how text looks. In typography, the shape that a font draws for a symbol is called a glyph

</details>

<details>

<summary>To store and search text: how is it saved, and will it match? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the word Unicode uses for what this glossary calls a symbol. In design tools and code, it is a unit for measuring text
* [Code point](../../programming-terms/text-in-software/code-point.md): the number that Unicode gives to a character. An accented symbol can be stored as one code point or as two
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It uses the word "symbol" for a smaller group, such as +, $ and ©

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Component](../../design-terms/component.md): a reusable piece of a user interface. Keep emojis, accents and slashes out of its name, so that the name works in code
* [Design system](../../design-terms/design-system.md): where teams share design decisions. Designers, developers and language experts may use the word "symbol" to mean different things, so agree on it first
* [Design token](../../design-terms/design-token.md): saves one design decision. Use letters, digits and your separator in its name, because symbols such as `:` can mean something else in code

</details>

<details>

<summary>Backlinks: 100 pages that link to Symbol</summary>

**Writing systems & script terms (42):** [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [CJK](cjk.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Diacritic](diacritic.md) · [Digit](digit.md) · [Ethiopic script](ethiopic-script.md) · [Featural script](featural-alphabet.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Logographic](logographic.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Pictographic](pictographic.md) · [Punctuation mark](punctuation-mark.md) · [Reph](reph.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

**Language & linguistic terms (6):** [Creole](../linguistics/creole.md) · [Endangered language](../linguistics/endangered-language.md) · [Glottolog](../linguistics/glottolog.md) · [ISO 639](../linguistics/iso-639.md) · [Language](../linguistics/language.md) · [SILICON](../linguistics/silicon.md)

**Typography (19):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Programming Terms (1):** [Script (programming)](../../programming-terms/script-programming.md)

**Font terms (19):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Variable font](../../programming-terms/fonts/variable-font.md)

**Internationalization & localization terms (3):** [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (5):** [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Unicode Standard Annex #44: General Category Values](https://www.unicode.org/reports/tr44/#General_Category_Values)

## Cited sources

1. Unicode's General Category "Symbol" (S) covers math, currency, modifier, and other symbols including emoji; the elements of writing systems are instead encoded as Letters (category L, whose Other\_Letter value covers Han characters and syllabary symbols) or Marks (category M) - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
2. "Dutch, English, Italian, Portuguese, Spanish, and Turkish use a left quotation mark and a right quotation mark for opening and closing quotations, respectively." ... "French, Greek, Russian, and Slovenian, among others, use the guillemets" ... "Of these languages, at least French inserts space between text and quotation marks." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
3. "The following reserved characters: < (less than) > (greater than) : (colon)" - Microsoft: Naming Files, Paths, and Namespaces [https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)
4. "The delimiters supply common delimiters for bracketing quotations. The quotation marks are used with simple quoted text" - Unicode Locale Data Markup Language (UTS #35) [https://www.unicode.org/reports/tr35/tr35-general.html#Delimiter\_Elements](https://www.unicode.org/reports/tr35/tr35-general.html#Delimiter_Elements)
5. "contributors from Unicode Consortium members, other organizations and the public at large are invited to review the data for their languages and countries, and propose new translations of terms or modifications, including language translations entirely new to the repository." ... "If you would like to add data for a new locale, see Adding New Locales." - Unicode CLDR Survey Tool [https://cldr.unicode.org/index/survey-tool](https://cldr.unicode.org/index/survey-tool)
6. "Portable Filename Character Set The set of characters from which portable filenames are constructed. A B C D E F G H I J K L M N O P Q R S T U V W X Y Z a b c d e f g h i j k l m n o p q r s t u v w x y z 0 1 2 3 4 5 6 7 8 9 . _ -" - The Open Group Base Specifications, Issue 8: Definitions [https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1\_chap03.html](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html)
