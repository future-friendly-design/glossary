---
term: Orthography
slug: orthography
aliases:
  - spelling system
keywords:
  - spelling system
level: intermediate
depth: deep
summary: >-
  Orthography is the set of language-specific rules for using a script to write
  a particular language: its spelling, capitalization, and punctuation
  conventions.
related:
  - dialect
  - script
  - writing-system
  - segmentation
  - input-method-editor
  - autonym
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: W3C Internationalization (i18n)
    url: https://www.w3.org/International/
    type: authority
  - title: CSS Color Module Level 4
    url: https://www.w3.org/TR/css-color-4/
    type: code
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Orthography

## Definition

Orthography is the set of language-specific rules for using a script to write a particular language: its spelling, capitalization, and punctuation conventions.

A [writing system](writing-system.md) is made of two parts: a [script](script.md) and an orthography. The script supplies the [symbols](symbol.md); the orthography is the [language](../linguistics/language.md)-specific layer that decides how one language uses them.

Two languages can share the same script and still follow different orthographies.\
\
Here are some of the rules an orthography sets, with examples of how the same script (Latin) changes between languages:

| Rule included in orthography | What it sets               | Example                        | Differs between        |
| ---------------------------- | -------------------------- | ------------------------------ | ---------------------- |
| Spelling                     | Which letters spell a word | `color` vs `colour`            | US and British English |
| Capitalization               | Which words take a capital | every noun capitalized, or not | German and English     |
| Punctuation                  | Which marks, placed how    | `"…"` vs `« … »`               | English and French     |
| Numbers                      | How digits are grouped     | `1,000.5` vs `1 000,5`         | English and French     |

### Why it matters in design systems

Orthography is rarely where you make a decision on its own. It matters because each discipline a [design system](../../design-terms/design-system.md) spans handles the language layer differently, and a script the [font](../../programming-terms/fonts/font.md) can render is still not a language the system writes correctly.

To a linguist, the orthography is the set of rules a community agrees on for writing their language: how words are spelled, what gets a capital, which marks separate a sentence.

To [typography](../../terms/typography.md), those rules decide which shapes actually appear: the quotation marks French expects are not the ones English expects, and a capital letter is a different [glyph](../../programming-terms/fonts/glyph.md) from its lowercase form.

To a computer, much of the orthography lives in [locale](../../programming-terms/internationalization-and-localization/locale.md) data, not in the font or the script. [Unicode](../../programming-terms/text-in-software/unicode.md)'s [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions, such as quotation marks and number formats, as machine-readable data.

So getting the script on screen is necessary, not sufficient. The symbols render, but the spelling, casing, and punctuation rules a native speaker reads as correct all live in the orthography on top.

#### Example

American and British English share one language and the same [Latin script](latin-script.md), but follow different orthographies: `color` and `organize` in one, `colour` and `organise` in the other.<sup>1</sup><sup>2</sup> Same words, same letters available, different spelling rules. Orthographies can differ more deeply than spelling, down to the script itself: Serbian is written in both [Cyrillic](cyrillic.md) and Latin,<sup>3</sup> which makes it two writing systems for one language.

### Common mistake

**The right script does not mean the right language support.** A font with full Latin glyphs has no opinion on whether the spelling is `color` or `colour`, whether every noun is capitalized (in German, it is), or which quotation marks French expects.<sup>4</sup> Those live in the orthography, not the script. Choosing a script gets the symbols on screen; it says nothing about the spelling, casing, and punctuation rules a language expects. A language code alone does not settle it either, since some languages (Serbian, Kurdish) use more than one orthography.

**Code has its own orthography, and it does not follow the user's locale.** The text a person reads should follow their language: a Canadian reader should see `colour` and `centre`, not `color` and `center`. But the CSS property that sets text colour is spelled `color`, the US way, in every stylesheet in the world, no matter what language the page is in.<sup>5</sup> A [design-token](../../design-terms/design-token.md) type named `color` is the same. The mistake is "correcting" `color` to `colour` in the code because the site is Canadian. The browser does not recognize a property called `colour`, so it throws that whole declaration away and the colour silently never applies.<sup>6</sup>

So orthography forks into two layers that must not be mixed. The words a person reads follow their locale. The words the computer reads follow the code's own fixed spelling, which never changes for anyone.

### In practice

* **Localize the human-facing text, not the code:** pull UI spelling, quotation marks, and capitalization from locale data, and keep CSS properties, [token names](../../design-terms/design-tokens/token-name.md), and identifiers in their canonical form. The two layers never merge, no matter how the rest of the site is spelled.
* **Treat orthography as configurable, not implied:** where a language has more than one orthography, let the choice be set (a locale variant, a user preference) rather than assuming it from the language or the script. This connects to [segmentation](../../programming-terms/text-in-software/segmentation.md) (line-breaking and capitalization rules differ by orthography) and [input methods](../../programming-terms/internationalization-and-localization/input-method-editor.md) (how users type the orthography they want).
* **Punctuation and casing are orthography, not afterthoughts:** quotation marks, decimal separators, and capitalization conventions vary by language, so they belong in [localization](../../programming-terms/internationalization-and-localization/localization.md) data, not hardcoded UI strings.
* **Orthographies change:** which orthography a language uses, and which is current or preferred, is community-specific and shifts over time (spelling reforms, script revivals), so treat a language's current convention as something to verify with its speakers, not a constant you hardcode once.

***

### Related terms and mentions

[Abjad](abjad.md) · [Agglutinative language](../linguistics/agglutinative-language.md) · [Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CJK](cjk.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Creole](../linguistics/creole.md) · [Cyrillic script](cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Devanagari script](devanagari.md) · [Dialect](../linguistics/dialect.md) · [Endangered language](../linguistics/endangered-language.md) · [Ethiopic script](ethiopic-script.md) · [Font](../../programming-terms/fonts/font.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glottolog](../linguistics/glottolog.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Grapheme](../../programming-terms/text-in-software/grapheme.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Lexifier](../linguistics/lexifier.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Phoneme](../linguistics/phoneme.md) · [Pidgin](../linguistics/pidgin.md) · [Punctuation mark](punctuation-mark.md) · [Reph](reph.md) · [Script](script.md) · [Script rules](script-rules.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shirorekha](shirorekha.md) · [SILICON](../linguistics/silicon.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Token name](../../design-terms/design-tokens/token-name.md) · [Tone mark](tone-mark.md) · [Typography](../../terms/typography.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [W3C Internationalization (i18n)](https://www.w3.org/International/)
* Code & specs: [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/)

### Sources

1. "colour noun UK (US color)" - Cambridge Dictionary: colour [https://dictionary.cambridge.org/dictionary/english/colour](https://dictionary.cambridge.org/dictionary/english/colour)
2. "organize verb [ T ] (UK usually organise)" - Cambridge Dictionary: organize [https://dictionary.cambridge.org/dictionary/english/organize](https://dictionary.cambridge.org/dictionary/english/organize)
3. "For example, Serbian is written in both Cyrillic and Latin script" - Unicode CLDR: Script Names [https://cldr.unicode.org/translation/displaynames/script-names](https://cldr.unicode.org/translation/displaynames/script-names)
4. "Dutch, English, Italian, Portuguese, Spanish, and Turkish use a left quotation mark and a right quotation mark for opening and closing quotations, respectively." ... "French, Greek, Russian, and Slovenian, among others, use the guillemets" - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
5. "Foreground Color: the color property" ... "This property specifies the primary foreground color of the element. This is used as the fill color of its text content" - W3C: CSS Color Module Level 4 [https://www.w3.org/TR/css-color-4/](https://www.w3.org/TR/css-color-4/)
6. "If the error is a property name or value, such as an unrecognized property name or invalid data type, the property-value declaration is ignored." - MDN: CSS error handling [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Error\_handling](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Error_handling)
