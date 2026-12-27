---
term: SIL fonts
slug: sil
aliases:
  - SIL
  - SIL Global fonts
keywords:
  - SIL
  - SIL Global fonts
level: intermediate
depth: core
summary: SIL fonts are a collection of free fonts from SIL Global, many of them made for languages that other fonts do not support well.
related:
  - font
  - noto-fonts
  - font-coverage
  - iso-639
  - ethnologue
  - unicode-standard
child_of: font
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: SIL Open Font License, official text
    url: https://openfontlicense.org/open-font-license-official-text/
    type: code
  - title: Fonts (SIL Language Technology)
    url: https://software.sil.org/fonts/
    type: authority
license: CC-BY-4.0
tags:
  - reference-sources
---

# SIL fonts

## Definition

SIL fonts are a collection of free fonts from SIL Global, many of them made for languages that other fonts do not support well.<sup>1</sup>

A [font](font.md) is the file that holds the shapes software uses to show text.<sup>2</sup> The collection includes fonts for [Ethiopic](../../language-terms/writing-systems-and-scripts/ethiopic-script.md),<sup>3</sup> [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md),<sup>4</sup> [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md),<sup>5</sup> Myanmar<sup>6</sup> and [Canadian Aboriginal Syllabics](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md),<sup>7</sup> as well as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md).<sup>8</sup> Each of these is a [script](../../language-terms/writing-systems-and-scripts/script.md), the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and rules used to write one or more languages.

### Why it matters in design systems

Imagine making a reading book for children in your own language and finding that no single font has every symbol the language uses. Literacy teachers have faced exactly this. Some of them had to collect symbols from several fonts to get all the characters their language needs.<sup>9</sup> A page built that way mixes shapes from fonts that were never designed to sit together.

Andika, a font for people who are learning to read, was made partly to end that patchwork.<sup>10</sup> SIL makes many other fonts too, and many of them are for scripts that few other fonts serve.

This glossary does not list every SIL font. These are a few to explore; select a linked term to navigate to its glossary page.

| Font             | Script                                                                                                    | Made for                                                                                         |
| ---------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Abyssinica SIL   | Ethiopic                                                                                                  | Languages written in Ethiopic. It has every Ethiopic character up to Unicode 14.0.<sup>11</sup>                                                |
| Andika           | Latin and Cyrillic                                                                                        | Materials for people who are learning to read.<sup>12</sup>                                      |
| Annapurna SIL    | Devanagari                                                                                                | The more than 225 languages written in Devanagari.<sup>13</sup>                                  |
| BJCree           | Canadian Aboriginal Syllabics                                                                             | Cree and Naskapi communities in Canada, in the style of syllabics they prefer.<sup>14</sup> It has the characters for the Algonquian languages only,<sup>15</sup> so check it for any other language.      |
| Charis           | Latin and Cyrillic                                                                                        | The wide range of languages written in those two scripts.<sup>16</sup>                           |
| Gentium          | Latin, Cyrillic and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md)                                                           | Readable, high-quality publications by communities around the world.<sup>17</sup>                |
| Padauk           | Myanmar                                                                                                   | The [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md) that use the Myanmar script.<sup>18</sup>                                    |
| Scheherazade New | Arabic                                                                                                    | Languages written in Arabic script, including languages other than Arabic.<sup>19</sup>          |

Not every SIL font has "SIL" in its name. Abyssinica SIL does, and Padauk and Andika do not.<sup>20</sup>

Two things are worth knowing about many of these fonts. First, they hold the different [glyphs](glyph.md) that different communities use for the same symbol. Padauk includes the alternate forms that different language communities use for the Myanmar script,<sup>21</sup> and Abyssinica SIL includes forms for two languages written in Ethiopic: Gumuz, and Sebat Bet Gurage in its older [orthography](../../language-terms/writing-systems-and-scripts/orthography.md).<sup>22</sup> <sup>23</sup> Second, they hold the symbols that a script's usual fonts leave out. Charis was made for the thousands of languages that use Latin script,<sup>24</sup> and many of them use letters with a hook added, a [diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) (a small [mark](../../language-terms/writing-systems-and-scripts/mark.md) above or below) or a shape turned upside down.<sup>25</sup>

SIL fonts are released under the SIL Open Font License (OFL),<sup>26</sup> a licence written for fonts.<sup>27</sup> A licence is permission to use font files under specific conditions.

| Question                                         | Answer                                                                                                                                 |
| ------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| Can we use the fonts in designs and on websites? | Yes, and the work does not need to credit the font.<sup>28</sup> Serving the font files to browsers is covered by the next row.         |
| Can we include the font files in our product?    | Yes, even in a product you sell, as long as each copy of the font comes with its copyright notice and the licence.<sup>29</sup>         |
| Can we change the font?                          | Yes, in any way.<sup>30</sup> If you share the changed font, it must stay under the OFL.<sup>31</sup>                                   |
| Can a changed font keep its name?                | Not if its makers reserved that name in the licence, unless they give written permission.<sup>32</sup>                                 |
| Is cutting a font down to a smaller file a change? | Yes. Removing any part of a font for a web page, even shapes nobody uses, counts as a change, so the naming rule normally applies.<sup>33</sup> |
| Can we sell the font on its own?                 | No.<sup>34</sup>                                                                                                                       |

The OFL is not only for SIL's fonts. The [Noto fonts](noto-fonts.md), a collection designed to cover all of Unicode, use it too,<sup>35</sup> and so do most of the [font families](typeface.md) (sets of fonts that share one design) on Google Fonts, a free font service from Google.<sup>36</sup> So a font under the OFL is not necessarily an SIL font. Because Noto and SIL fonts are free to use in the same ways, the choice between them comes down to the script and its readers. Noto aims for every script, and SIL's fonts were made around the needs of particular language communities, as the first table shows.

The fonts and the organization that makes them are two different things. SIL Global, previously called SIL International, is a faith-based nonprofit organization that works with language communities around the world.<sup>37</sup> Its staff propose new characters to [Unicode](../text-in-software/unicode.md), the standard that aims to give every [character](../text-in-software/character.md) its own number, when a local language needs them.<sup>38</sup> SIL Global is the Language Coding Agency for [ISO 639-3](../../language-terms/linguistics/iso-639.md). It receives and registers requests for new and changed codes.<sup>39</sup> ISO 639-3 is the set of three-letter codes for all known human [languages](../../language-terms/linguistics/language.md).<sup>40</sup> Its first list of codes went beyond an older, shorter ISO list, and the living languages it added came mainly from [Ethnologue](../../language-terms/linguistics/ethnologue.md), SIL's catalogue of the world's languages.<sup>41</sup>

SIL fonts matter most when your [brand](../../design-terms/design-tokens/brand.md) font has no glyphs for a language, because its [font coverage](font-coverage.md) stops short, and Noto does not cover that language either, or shows it in a form its readers do not use. SIL's web page of fonts groups them by the region where they are most used,<sup>42</sup> so look there for the script you need. Add the font you choose to the product's list of [fallback fonts](fallback-font.md) for that script, and keep its licence file with the font files you ship. If you cut it down with [font subsetting](font-subsetting.md), check whether the smaller file needs a new name. Then ask people who read the language to check real text in it, because a font can have every character, and some of them in a form that its readers do not use.

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To find an SIL font: does it have one for your script? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): SIL has Scheherazade New, made for languages written in Arabic script, and not only for Arabic
* [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md): SIL has BJCree, in the style that Cree and Naskapi communities in Canada prefer
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): SIL has several fonts for it, such as Andika for people who are learning to read, and Charis for a wide range of languages
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): SIL has Annapurna SIL, made for the more than 225 languages written in this script
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): SIL has Abyssinica SIL, with forms for Gumuz and for the older orthography of Sebat Bet Gurage
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): SIL has Gentium, which covers Latin and Cyrillic too, so one family can serve all three
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): thousands of languages use it, many with letters that other fonts leave out. Charis was made for these languages
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. SIL has fonts for scripts that few other fonts serve, so look in its catalogue for yours

</details>

<details>

<summary>To check the font with real text: does it have what your readers need? (9)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Check that the font covers every one your language needs, and then test real words
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark that changes a sound or a meaning. Many fonts leave out the less common ones, and SIL fonts often have them
* [Font coverage](font-coverage.md): the characters a font has shapes for. When your font stops short of a language, compare what Noto and SIL cover
* [Glyph](glyph.md): the shape a font holds for a character. An SIL font can hold several for one symbol, so find out which form your readers use
* [Language](../../language-terms/linguistics/language.md): ask people who read it to check real text, because a font can have every character, and some in a form they do not use
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Test real words that carry marks, and not only a list of single characters
* [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md): the rules for writing one language with a script. A language can have an older and a newer one, so ask which one your readers use before you choose a font
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Test the less common ones your language uses, such as letters with an added hook
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Languages that share the Myanmar script use different forms, and SIL's font Padauk has several of them

</details>

<details>

<summary>To add an SIL font to a product: what do you set up? (4)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): when a brand's font lacks characters for a language, an SIL font may have them. Compare the two fonts in one line of text
* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. List the SIL font as the fallback for its script
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. The licence counts this as a change, so the smaller file may need a new name
* [Noto fonts](noto-fonts.md): another free collection, under the same licence, so the same licence rules apply to its files. Check each font for a reserved name before you change the font

</details>

<details>

<summary>To tell SIL's work apart: is it a font, a code or a catalogue? (5)</summary>

* [Ethnologue](../../language-terms/linguistics/ethnologue.md): SIL's catalogue of the world's languages. It tells you about a language, and has no fonts
* [ISO 639](../../language-terms/linguistics/iso-639.md): the standard for language codes. SIL looks after its three-letter set, ISO 639-3, so ask SIL when a language has no code
* [SILICON](../../language-terms/linguistics/silicon.md): a different organization with a name that looks alike. It does not make the SIL fonts
* [Typeface](typeface.md): the design that a font carries. Not every one from SIL has "SIL" in its name: Padauk does not
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. SIL's staff propose new characters to it, when a language needs them

</details>

<details>

<summary>Backlinks: 10 pages that link to SIL fonts</summary>

**Font terms (5):** [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Noto fonts](noto-fonts.md)

**Language & linguistic terms (3):** [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Text encoding & character terms (1):** [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Code & specs: [SIL Open Font License, official text](https://openfontlicense.org/open-font-license-official-text/)
* Foundations: [Fonts (SIL Language Technology)](https://software.sil.org/fonts/)

## Cited sources

1. "SIL designs and maintains free, open-source fonts", and "specialized fonts for minority-language and complex scripts" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
2. "a file containing a collection of glyphs and related supporting information used to render text" - Glossary, Computers and Writing Systems (SIL, archived site) [https://scripts.sil.org/cms/scripts/page.php?id=glossary&site\_id=nrsi](https://scripts.sil.org/cms/scripts/page.php?id=glossary&site_id=nrsi)
3. "Abyssinica SIL is an Ethiopic font (often called Ge’ez) based on calligraphic traditions" - Abyssinica SIL, SIL Writing Systems Technology [https://software.sil.org/abyssinica/](https://software.sil.org/abyssinica/)
4. "Annapurna SIL supports a full range of the writing systems that use Devanagari" - Annapurna SIL, SIL Writing Systems Technology [https://software.sil.org/annapurna/](https://software.sil.org/annapurna/)
5. "This font is an OpenType-enabled font family that supports the Arabic script" - Scheherazade New, SIL Writing Systems Technology [https://software.sil.org/scheherazade/](https://software.sil.org/scheherazade/)
6. "More than 40 languages use Myanmar script for their writing system. Padauk fully supports all of these languages" - Padauk, SIL Writing Systems Technology [https://software.sil.org/padauk/](https://software.sil.org/padauk/)
7. "The BJCree font supports all of the characters in the Unified Canadian Aboriginal Syllabics blocks which are required by the “Algonquian” languages" - BJCree, SIL Writing Systems Technology [https://software.sil.org/bjcree/](https://software.sil.org/bjcree/)
8. "SIL's Writing Systems Technology team has created very comprehensive fonts for Latin, Cyrillic and Greek script character sets: Andika, Charis, Doulos SIL, Galatia SIL, and Gentium" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
9. "they have had to hunt for and then tediously assemble letters from a variety of fonts in order to get all of the characters they need for their particular language" - Andika, SIL Writing Systems Technology [https://software.sil.org/andika/](https://software.sil.org/andika/)
10. "This results in potentially confusing publications. The Andika literacy font addresses these and other issues with clear, simply designed letters" - Andika, SIL Writing Systems Technology [https://software.sil.org/andika/](https://software.sil.org/andika/)
11. "Abyssinica SIL includes full support for Unicode 14.0 Ethiopic ranges" - Abyssinica SIL, SIL Writing Systems Technology [https://software.sil.org/abyssinica/](https://software.sil.org/abyssinica/)
12. "Andika is a sans-serif font family designed and optimized especially for use as a literacy font. It supports a near-complete range of Unicode characters for the Latin and Cyrillic scripts" - Andika, SIL Writing Systems Technology [https://software.sil.org/andika/](https://software.sil.org/andika/)
13. "Annapurna SIL is a Devanagari font family with broad support for the 225+ languages that are written with this beautiful script" - Annapurna SIL, SIL Writing Systems Technology [https://software.sil.org/annapurna/](https://software.sil.org/annapurna/)
14. "The BJCree (Baie-James Cree) font is a Canadian Syllabics font in the style preferred by Cree and Naskapi communities of Canada" - BJCree, SIL Writing Systems Technology [https://software.sil.org/bjcree/](https://software.sil.org/bjcree/)
15. "Notably absent in this release is support for languages that use syllabics from other language families spoken in Canada" - BJCree: Character Set Support, SIL Writing Systems Technology [https://software.sil.org/bjcree/charset/](https://software.sil.org/bjcree/charset/)
16. "Charis is a Unicode-based font family that supports the wide range of languages that use the Latin and Cyrillic scripts" - Charis, SIL Writing Systems Technology [https://software.sil.org/charis/](https://software.sil.org/charis/)
17. "A serif typeface family designed to enable the diverse ethnic groups around the world who use the Latin, Cyrillic and Greek scripts to produce readable, high-quality publications" - Fonts (entry for Gentium), SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
18. "Padauk is a Unicode Myanmar font family with broad support for writing systems that use the Myanmar script" - Padauk, SIL Writing Systems Technology [https://software.sil.org/padauk/](https://software.sil.org/padauk/)
19. "its character inventory has been extended to cover the Unicode Arabic repertoire for non-Arabic languages" - Scheherazade New, SIL Writing Systems Technology [https://software.sil.org/scheherazade/](https://software.sil.org/scheherazade/)
20. The catalogue lists the fonts by these names: "Abyssinica SIL A font based on Ethiopic calligraphic traditions", "Padauk A fully capable Unicode 16.0 font supporting all the Myanmar script characters", and "Andika A sans serif Latin and Cyrillic script font designed especially for literacy use" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
21. "A wealth of alternate character forms used by different language communities are included in Padauk" - Padauk, SIL Writing Systems Technology [https://software.sil.org/padauk/](https://software.sil.org/padauk/)
22. "support for the variants required for the Sebat Bet Gurage \[sgw] and Gumuz \[guk] languages" - Abyssinica SIL, SIL Writing Systems Technology [https://software.sil.org/abyssinica/](https://software.sil.org/abyssinica/)
23. "Eight graphic variations to the regular velar syllable glyphs used in the 1998 orthography were not incorporated into the standards, instead they would be handled in publishing as a typeface stylistic preference" - A Review of Shifts in Gurage Orthography, section 4, Unicode Technical Note 49 [https://www.unicode.org/notes/tn49/UTN49-Gurage-Orthography-v1.pdf](https://www.unicode.org/notes/tn49/UTN49-Gurage-Orthography-v1.pdf). On the newer spelling: "The Ethiopic Extended-B block contains characters for the modern Gurage orthography, which covers the Inor, Mesqan, Sebatbeit, and Soddo languages" - The Unicode Standard, Version 18.0, section 19.1.1 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
24. "Charis has sought to provide an extended Latin font for the thousands of languages that use Latin script" - Charis, SIL Writing Systems Technology [https://software.sil.org/charis/](https://software.sil.org/charis/)
25. "They might have a hook added to a letter’s stem, or a diacritic (accent mark) above or below the letter, or perhaps have been rotated 180°" - Charis, SIL Writing Systems Technology [https://software.sil.org/charis/](https://software.sil.org/charis/)
26. "All of our fonts are released under the SIL Open Font License" - Fonts FAQ, SIL Language Technology [https://software.sil.org/fonts/faq/](https://software.sil.org/fonts/faq/)
27. "The widely used, community-approved, free, libre, and open source license specifically designed for fonts and related software" - SIL Open Font License home [https://openfontlicense.org/](https://openfontlicense.org/)
28. "you can use them for books, graphics, videos, websites, signage, objects, etc. - and you do not need to include the license, copyright, or any other acknowledgement" - Using OFL fonts, SIL Open Font License [https://openfontlicense.org/how-to-use-ofl-fonts/](https://openfontlicense.org/how-to-use-ofl-fonts/)
29. "Original or Modified Versions of the Font Software may be bundled, redistributed and/or sold with any software, provided that each copy contains the above copyright notice and this license" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
30. "The OFL allows any types of modification" - Modifying and redistributing OFL fonts, SIL Open Font License [https://openfontlicense.org/how-to-modify-ofl-fonts/](https://openfontlicense.org/how-to-modify-ofl-fonts/)
31. "The Font Software, modified or unmodified, in part or in whole, must be distributed entirely under this license, and must not be distributed under any other license" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
32. "No Modified Version of the Font Software may use the Reserved Font Name(s) unless explicit written permission is granted by the corresponding Copyright Holder" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
33. "Removing any parts of the font when delivering a webfont to a browser, including unused glyphs and smart font code, is considered modification. This is permitted by the OFL but would not normally allow the use of RFNs" - OFL-FAQ, question 2.6, SIL Open Font License [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
34. "Neither the Font Software nor any of its individual components, in Original or Modified Versions, may be sold by itself" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
35. "The large-scope Noto font collection designed to cover all of Unicode is re-released and re-licensed under the OFL" - History, SIL Open Font License [https://openfontlicense.org/history/](https://openfontlicense.org/history/)
36. "The Google Fonts service has now published over 1500 font families, the vast majority commissioned and released under the OFL" - History, SIL Open Font License [https://openfontlicense.org/history/](https://openfontlicense.org/history/)
37. "SIL Global (previously SIL International) is a global, faith-based nonprofit that works with local communities around the world to develop language solutions" - About Language Technology, SIL Language Technology [https://software.sil.org/about/](https://software.sil.org/about/)
38. "The team regularly submits proposals to the Unicode Consortium when new characters are needed for local languages" - About Language Technology, SIL Language Technology [https://software.sil.org/about/](https://software.sil.org/about/)
39. "SIL Global functions as the Language Coding Agency for Set 3 of the ISO 639 language code standard", and "SIL is responsible for receiving and registering Change Requests", and "The ISO 639-3/LCA receives and reviews applications for requesting new language codes and for the change of existing ones" - About ISO 639-3, ISO 639-3 Language Coding Agency (SIL Global) [https://iso639-3.sil.org/about](https://iso639-3.sil.org/about)
40. "ISO 639-3 is a set of codes that defines three-letter identifiers for all known human languages" - About ISO 639-3, ISO 639-3 Language Coding Agency (SIL Global) [https://iso639-3.sil.org/about](https://iso639-3.sil.org/about)
41. "The large number of living languages in the initial inventory of ISO 639-3 beyond those already included in ISO 639-2 was derived primarily from Ethnologue (15th edition)" - About ISO 639-3, ISO 639-3 Language Coding Agency (SIL Global) [https://iso639-3.sil.org/about](https://iso639-3.sil.org/about)
42. "Fonts are grouped by the region where they're most used" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
