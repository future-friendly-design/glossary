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
status: voice-passed
version_added: 0.1
updated: 2026-06-23T00:00:00.000Z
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

A symbol is an individual visual element that makes up a [script](script.md). A [mark](mark.md) is a kind of symbol that modifies or accompanies another symbol, changing how it is pronounced, what it means, or how it functions. The [script rules](script-rules.md) define how symbols can be combined and determine the layout and direction for any [language](../linguistics/language.md) that uses the script in its [writing system](writing-system.md).

The term symbol is used to describe the visual elements of any script in general, because each script has its own name for them.

| Script type                   | What its symbols are called | Example |
| ----------------------------- | --------------------------- | :-----: |
| [Alphabet](alphabet.md)       | letters                     |   A, b  |
| [Abjad](abjad.md)             | consonant letters           |   ب, ت  |
| [Syllabary](syllabary.md)     | syllable symbols            |   あ, い  |
| [Logographic](logographic.md) | characters                  |   山, 川  |

### Why it matters in design systems

In a [design system](../../design-terms/design-system.md) the symbol of a script is rarely where you make a decision, it matters because it's a shared reference point for language support across linguistics, typography, and computer programming. While these disciplines are all related to a design system, they are unique, and often use the same terms to mean different things, which can get pretty confusing!

The goal is to understand how the concept of a symbol, regardless of its script-specific name, maps to related terms across linguistics, typography, and computer programming, so you can make user-friendly design decisions specific to the language you are working on.

From a linguistics perspective, the [symbol](symbol.md) sits inside a larger structure: a [script](script.md) is the set of symbols a language is written with, and that script is one part of the language's [writing system](writing-system.md).

When a written language is read, the smallest symbol, or combination of symbols, that distinguishes one meaning from another is a [grapheme](../../programming-terms/text-in-software/grapheme.md). For example, `e` is one symbol and one grapheme; `é` is two symbols, a letter plus an [accent mark](diacritic.md), but still one grapheme.

When a written language is to be printed or shown on a screen, [typography](../../terms/typography.md) refers to the specific shape a [font](../../programming-terms/fonts/font.md) draws for a symbol as a [glyph](../../programming-terms/fonts/glyph.md). For example, the `e` and `é` you see on this page are glyphs. The same symbol in the same font family can have more than one glyph. For example `e`, _`e`_, **`e`**, _**`e`**_, are the same symbol represented as four different glyphs.

In computer programming, there is a universal coding standard called [Unicode](../../programming-terms/text-in-software/unicode.md). What this glossary calls a symbol, Unicode refers to as a [character](../../programming-terms/text-in-software/character.md). Each character is given a unique ID number called a [code point](../../programming-terms/text-in-software/code-point.md). In its character categories, Unicode uses the term `symbol` for math symbols like `+`, currency symbols like `$`, modifier symbols, and other symbols such as `©` and emoji `🔠`.<sup>1</sup>

In design systems, the designers and developers working on software, websites, and other user interfaces use `character` as the abstract unit used to measure a single piece of text. For example, if a form had a limit of how much text could be entered into the input, both `e` and `é` would usually be measured as one character of the allowed text (an `é` stored as a letter plus a separate accent can count as two).

_In case you missed it, `character` is also the name for the symbols within a logographic script._

### Common mistake

A common mistake is assuming that all languages that have the same script in their writing system use the same symbols for the same purpose. It's important to look at the [orthography](orthography.md) of each language alongside the symbols.\
\
For example, English and French both use the [Latin script](latin-script.md). However, the English orthography requires speech wrapped in the curly quote symbol, `“like this”`, while French requires guillemets with a space sitting inside each one, `« like this »`.<sup>2</sup>

Another common mistake is assuming that a symbol means the same thing in every discipline. A designer names a hero image export `hero image (16:9)` in their design tool, where the colon is just an aspect ratio. They push the file to a shared repository and email a copy to the client, and both break. Why?

On the client's Windows computer the file will not open, because Windows forbids the `:` in filenames (it is the drive-letter separator, as in `C:`).<sup>3</sup>

The developer hits the same kind of break, because in code the `:`, `(`, `)`, and the spaces already mean something specific, so the computer reads them as instructions instead of as part of the name.

The colon never changed. What it meant changed in every system it crossed: an aspect ratio to the designer, a forbidden character to Windows, reserved syntax in code.

### In practice

* **Check the orthography, not just the script, before reusing symbols across languages:** two languages can share a script and still differ in which symbols they use and how, like English's curly quotes versus French's guillemets. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions such as quotation marks as machine-readable data, and the [internationalization](../../programming-terms/internationalization-and-localization/internationalization.md) libraries built on it can apply the right symbol for the language automatically.<sup>4</sup>
* **When the rules are not lookup-able, capture them, because you may be the source:** for an under-resourced or newly digitized language, the conventions often are not in any library yet; they live with the people who read and write it. Get them from fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md) next to the symbols, and contribute them upstream so the next team can find them. CLDR's [Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and brand-new locales, which is how "I know the rule but it is not online" becomes part of the commons.<sup>5</sup>
* **Keep machine-facing names to a safe character set:** name tokens, files, [components](../../design-terms/component.md), and assets with plain ASCII (letters, digits, hyphens, underscores) and leave emojis, accents, quotes, and slashes for human-readable content, so a name that works in your design tool does not break when it becomes a filename or a code identifier.<sup>6</sup>

***

### Related terms and mentions

[Abjad](abjad.md) · [Abugida](abugida.md) · [Alphabet](alphabet.md) · [Alphasyllabary](alphasyllabary.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [CJK](cjk.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](../../design-terms/component.md) · [Cyrillic script](cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Devanagari script](devanagari.md) · [Diacritic](diacritic.md) · [Ethiopic script](ethiopic-script.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Featural script](featural-alphabet.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Greek script](greek-script.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Harakat](harakat.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Ideographic](ideographic.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Kerning](../../design-terms/typography/kerning.md) · [Language](../linguistics/language.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Latin script](latin-script.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Logographic](logographic.md) · [Logosyllabary](logosyllabary.md) · [Mark](mark.md) · [Matra](matra.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](mongolian-script.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Orthography](orthography.md) · [Phoneme](../linguistics/phoneme.md) · [Pictographic](pictographic.md) · [Punctuation mark](punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Reph](reph.md) · [Script](script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Stacking script](stacking-script.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Tone mark](tone-mark.md) · [Tracking](../../design-terms/typography/tracking.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Tsheg](tsheg.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical text](../../terms/vertical-text.md) · [Virama](virama.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Unicode Standard Annex #44: General Category Values](https://www.unicode.org/reports/tr44/#General_Category_Values)

### Sources

1. Unicode's General Category "Symbol" (S) covers math, currency, modifier, and other symbols including emoji; the elements of writing systems are instead encoded as Letters (category L, whose Other\_Letter value covers Han characters and syllabary symbols) or Marks (category M) - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
2. "Dutch, English, Italian, Portuguese, Spanish, and Turkish use a left quotation mark and a right quotation mark for opening and closing quotations, respectively." ... "French, Greek, Russian, and Slovenian, among others, use the guillemets" ... "Of these languages, at least French inserts space between text and quotation marks." - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
3. "The following reserved characters: < (less than) > (greater than) : (colon)" - Microsoft: Naming Files, Paths, and Namespaces [https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)
4. "The delimiters supply common delimiters for bracketing quotations. The quotation marks are used with simple quoted text" - Unicode Locale Data Markup Language (UTS #35) [https://www.unicode.org/reports/tr35/tr35-general.html#Delimiter\_Elements](https://www.unicode.org/reports/tr35/tr35-general.html#Delimiter_Elements)
5. "contributors from Unicode Consortium members, other organizations and the public at large are invited to review the data for their languages and countries, and propose new translations of terms or modifications, including language translations entirely new to the repository." ... "If you would like to add data for a new locale, see Adding New Locales." - Unicode CLDR Survey Tool [https://cldr.unicode.org/index/survey-tool](https://cldr.unicode.org/index/survey-tool)
6. "Portable Filename Character Set The set of characters from which portable filenames are constructed. A B C D E F G H I J K L M N O P Q R S T U V W X Y Z a b c d e f g h i j k l m n o p q r s t u v w x y z 0 1 2 3 4 5 6 7 8 9 . _ -" - The Open Group Base Specifications, Issue 8: Definitions [https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1\_chap03.html](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html)
