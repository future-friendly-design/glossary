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
updated: 2027-01-02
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

For example, Andika is a [font](font.md) for people who are learning to read. Before it, some teachers had to collect letters from several fonts to get all the [characters](../text-in-software/character.md) that their language needs.<sup>2</sup> Andika has nearly all [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) characters in one design, and thousands of languages use these two scripts.<sup>3</sup> A font is the file that holds the shapes software uses to show text.<sup>4</sup> A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md).

SIL Global, previously called SIL International, is a faith-based nonprofit organization that works with language communities around the world.<sup>5</sup> [Its page of fonts](https://software.sil.org/fonts/) listed 41 fonts on 30 December 2026. You can search there for a script or a language. A search for [Bengali](../../language-terms/writing-systems-and-scripts/bengali-assamese.md), for example, found none.<sup>6</sup>

The glossary does not cover every font. This table has eight of them. Select a linked term to read about the script:

| Font | Script | Made for |
| --- | --- | --- |
| Abyssinica SIL | [Ethiopic](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) | Languages written in Ethiopic. It has every Ethiopic character up to Unicode 14.0<sup>7</sup> |
| Annapurna SIL | [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) | The more than 225 languages written in Devanagari<sup>8</sup> |
| BJCree | [Canadian Aboriginal Syllabics](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) | Cree and Naskapi, in the style that readers around James Bay prefer. It was made together with people there who speak these languages.<sup>9</sup> It lacks characters for Inuktitut, Dene and Carrier<sup>10</sup> |
| Charis | [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) | The wide range of languages written in those two scripts<sup>11</sup> |
| Gentium | Latin, Cyrillic and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) | Readable, high-quality publications by communities around the world<sup>12</sup> |
| Kanchenjunga | Kirat Rai | The Bantawa language, in a script that came into [Unicode](../text-in-software/unicode.md), the standard list of the world's characters, in 2024<sup>13</sup> |
| Padauk | Myanmar | The more than 40 languages written in the Myanmar script<sup>14</sup> |
| Scheherazade New | [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Languages written in Arabic script, and not only Arabic<sup>15</sup> |

Many of these fonts have two things that other fonts may lack:

* **Letters that are rare.** Thousands of languages use the Latin script,<sup>16</sup> and many of them have letters with a hook, with a [diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) (a small [mark](../../language-terms/writing-systems-and-scripts/mark.md) above or below), or turned upside down.<sup>17</sup> Charis was made for these languages.
* **More than one shape for the same character.** Two communities can write one character in different ways. Padauk has shapes for several languages of Myanmar,<sup>18</sup> and Abyssinica SIL has them for two languages: Gumuz, and Sebat Bet Gurage in its older [orthography](../../language-terms/writing-systems-and-scripts/orthography.md), the rules for writing a language.<sup>19</sup> <sup>20</sup>

Here are the same three characters in one font:

<figure><img src="../../.gitbook/assets/sil-fonts-one-font-two-languages.png" alt="The Ethiopic characters ቍ, ኚ and ኟ, three times in one font. For Gumuz, the line on top of the second and the third character is steeper and stands apart from the rest of the character. For Sebat Bet Gurage, the first character has another shape, with a hook on top and a ring below."><figcaption><p>ቍ, ኚ and ኟ in Abyssinica SIL, with no language set, with the language tag for Gumuz, and with the one for Sebat Bet Gurage. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

**How do you get the shape that your readers use?** On a web page, a developer marks the text with a [language tag](../internationalization-and-localization/language-tag.md), such as `lang="guk"` for Gumuz, and the browser takes the shapes for that language from the font.<sup>21</sup> Other shapes are switched on with [OpenType features](opentype-features.md), which are named groups of instructions in the font. The font's own page at SIL lists them. Not every tool can switch on every feature.<sup>22</sup>

SIL fonts have the SIL Open Font License (OFL),<sup>23</sup> a licence written for fonts.<sup>24</sup> So do the [Noto fonts](noto-fonts.md) and most of the families on Google Fonts, a free service.<sup>25</sup> <sup>26</sup> A licence is permission to use font files under specific conditions. These are the main ones:

| What you want to do | Is it allowed? | What the licence asks |
| --- | --- | --- |
| Use the font in a design, a picture, a video or a book | Yes | Nothing. You do not have to name the font<sup>27</sup> |
| Put the font inside a PDF | Yes, the whole font or a part of it<sup>28</sup> | Nothing |
| Put the font files on your website | Yes.<sup>29</sup> Use the web files that come with the font, when there are some | Keep the copyright notice and the licence with the files, as a text file, or inside the font file where the user can easily see them<sup>30</sup> |
| Put the font files in an app, also one that you sell | Yes | The same. You can leave out the fonts that you do not use<sup>31</sup> |
| Change the font, [make a smaller copy of its file](font-subsetting.md), or turn it into another format | Yes. Taking out shapes that nobody uses is a change too.<sup>32</sup> A `.woff2` file is no change only if nothing but the compression is new<sup>33</sup> | The copy needs another name, if the makers reserved the old one and have not given you written permission.<sup>34</sup> If you give the copy to others, also on a website, it keeps this licence<sup>35</sup> |
| Sell the font by itself | No<sup>36</sup> | |

This is a short version. When the new files come, the person who gets them reads [the licence itself](https://openfontlicense.org/open-font-license-official-text/), and asks a lawyer if something is not clear.

SIL does other work with languages too. It publishes [Ethnologue](../../language-terms/linguistics/ethnologue.md), a catalogue of languages,<sup>37</sup> looks after the three-letter language codes of [ISO 639-3](../../language-terms/linguistics/iso-639.md),<sup>38</sup> and proposes new characters to Unicode.<sup>39</sup> None of these is a font.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), the SIL fonts are part of the font files that your product loads, and are related to the languages you support and to the Noto fonts. They matter because a font can have every character of a language, in shapes that its readers do not use, and SIL made many of its fonts for the needs of one community. So your team has to decide when a font made for a community is the better choice, and who makes sure that you follow its licence. Then people can read their language in the shapes that they know.

Look for an SIL font when one of these is true:

* Your font lacks a symbol or a mark that the language needs, or Noto has no family for the script. For Kirat Rai, Google Fonts had no Noto family on 30 December 2026, and it had Kanchenjunga.<sup>40</sup>
* A reader says that the shapes in your font are not the ones that people use.
* The text is for people who are learning to read.

Say your product adds Cree, for people who live near James Bay in Canada. The designer shows a page in Noto Sans Canadian Aboriginal to somebody who reads Cree there. This reader can read every word, and says that the shapes are not the ones that their community is used to. Now your team takes five steps:

1. **Look for a font.** The designer searches for "Cree" on SIL's page, and finds BJCree. If SIL has nothing for your script or language, search on Google Fonts, and ask the people who write the language which fonts they use. If a font lacks one symbol, you can ask its makers to add it. SIL takes such requests, without a promise. The symbol has to be in Unicode first.<sup>41</sup>
2. **Compare the two fonts with the reader.** The designer shows the same real text from the product in both. Is every word written the way you expect? Which shapes do you know? The designer and the reader choose together. If the reader prefers the Noto font, keep that one.
3. **Take the files from SIL.** The developer downloads the font from its page at SIL. The files for the web are in the same package.<sup>42</sup> Google Fonts has some SIL fonts too. SIL says that those copies may have fewer characters, and may not support some languages properly.<sup>43</sup> In our test, six of them had none of the shapes that you switch on with a feature.<sup>44</sup> So test such a copy with text from your product and with the reader. If it works well, SIL says, use it.
4. **Keep the licence with the files.** The developer puts the file `OFL.txt` beside the font files. This matters most for a smaller copy, which is called [font subsetting](font-subsetting.md): the tool fontTools took the licence text out of the copy in our test.<sup>45</sup> For such a copy, look at the lines about copyright too, at the top of `OFL.txt`. If they say "with Reserved Font Name", give the copy a name without the words that come after it. For Charis, they are "Charis" and "SIL". For BJCree, those lines reserved no name on 30 December 2026.<sup>46</sup> The developer writes the new name into the font file, and into the [CSS](../css.md), the code that styles web pages.
5. **Add the font to the list for that language.** [Fallback font](fallback-font.md) explains the list. Use the same name in the list as in the code that loads the font: Google Fonts still says "Charis SIL", and a page that asked for "Charis" got another font.<sup>47</sup> So check under Rendered Fonts, as the page on fallback fonts shows. Then look at the finished page with the reader. [Font coverage](font-coverage.md) shows how to test real words.

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To find an SIL font: does it have one for your script? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): SIL has Scheherazade New, made for languages written in Arabic script, and not only for Arabic
* [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md): SIL has BJCree, in the style that readers of Cree and Naskapi around James Bay prefer. It is not for Inuktitut
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): SIL has several fonts for it, such as Andika for people who are learning to read, and Charis for a wide range of languages
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): SIL has Annapurna SIL, made for the more than 225 languages written in this script
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): SIL has Abyssinica SIL, with forms for Gumuz and for the older orthography of Sebat Bet Gurage
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): SIL has Gentium, which covers Latin and Cyrillic too, so one family can serve all three
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): thousands of languages use it, many with letters that other fonts leave out. Charis was made for these languages
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. SIL has fonts for scripts that few other fonts serve, so search for yours on its page

</details>

<details>

<summary>To look elsewhere: what if SIL has no font for you? (2)</summary>

* [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md): used for Bengali and Assamese. SIL's page had no font for it, so look at the Noto fonts
* [Noto fonts](noto-fonts.md): another free collection, under the same licence. Try both with your readers, because the shapes can differ

</details>

<details>

<summary>To check the font with real text: does it have what your readers need? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. Check that the font covers every one your language needs, and then test real words
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark that changes a sound or a meaning. Many fonts leave out the less common ones, and SIL fonts often have them
* [Font coverage](font-coverage.md): the characters a font has shapes for. When your font stops short of a language, compare what Noto and SIL cover
* [Glyph](glyph.md): the shape a font holds for a character. An SIL font can hold several for one character, so find out which form your readers use
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Test real words that carry marks, and not only a list of single characters
* [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md): the rules for writing one language with a script. A language can have an older and a newer one, so ask which one your readers use before you choose a font
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Test the less common ones your language uses, such as letters with an added hook
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Languages that share the Myanmar script use different forms, and SIL's font Padauk has several of them

</details>

<details>

<summary>To add an SIL font to a product: what do you set up? (7)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): when a brand's font lacks characters for a language, an SIL font may have them. Compare the two fonts in one line of text
* [CSS](../css.md): the code that styles web pages. If you make a smaller copy of an SIL font, the name in this code may have to change too
* [Design system](../../design-terms/design-system.md): write in it which languages use an SIL font, and who looks after the licence file, so that the file is not lost in the next release
* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. List the SIL font for the language that it was chosen for
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. The licence counts this as a change, so the smaller file may need a new name
* [Language tag](../internationalization-and-localization/language-tag.md): the code for the language of a text. In some SIL fonts, it brings out the shapes that one language uses
* [OpenType features](opentype-features.md): named groups of instructions in a font. SIL fonts keep other shapes of a character there, and not every tool can switch them on

</details>

<details>

<summary>To tell SIL's work apart: is it a font, a code or a catalogue? (5)</summary>

* [Ethnologue](../../language-terms/linguistics/ethnologue.md): SIL's catalogue of the world's languages. It tells you about a language, and has no fonts
* [ISO 639](../../language-terms/linguistics/iso-639.md): the standard for language codes. SIL looks after its three-letter set, ISO 639-3, so ask SIL when a language has no code
* [Language](../../language-terms/linguistics/language.md): the name of a language can stand in all three: a font made for it, a code for it, and a page in the catalogue. Only the font shows its text
* [SILICON](../../language-terms/linguistics/silicon.md): a different organization with a name that looks alike. It does not make the SIL fonts
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. SIL's staff propose new characters to it, when a language needs them

</details>

<details>

<summary>Backlinks: 11 pages that link to SIL fonts</summary>

**Font terms (6):** [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Glyph](glyph.md) · [Noto fonts](noto-fonts.md)

**Language & linguistic terms (3):** [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Text encoding & character terms (1):** [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Code & specs: [SIL Open Font License, official text](https://openfontlicense.org/open-font-license-official-text/)
* Foundations: [Fonts (SIL Language Technology)](https://software.sil.org/fonts/)

## Cited sources

1. "SIL designs and maintains free, open-source fonts", and "specialized fonts for minority-language and complex scripts" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
2. "they have had to hunt for and then tediously assemble letters from a variety of fonts in order to get all of the characters they need for their particular language" - Andika, SIL Writing Systems Technology [https://software.sil.org/andika/](https://software.sil.org/andika/)
3. "It supports a near-complete range of Unicode characters for the Latin and Cyrillic scripts. These two scripts are used to write thousands of languages around the world" - Andika, SIL Writing Systems Technology [https://software.sil.org/andika/](https://software.sil.org/andika/)
4. "a file containing a collection of glyphs and related supporting information used to render text" - Glossary, Computers and Writing Systems (SIL, archived site) [https://scripts.sil.org/cms/scripts/page.php?id=glossary&site\_id=nrsi](https://scripts.sil.org/cms/scripts/page.php?id=glossary&site_id=nrsi)
5. "SIL Global (previously SIL International) is a global, faith-based nonprofit that works with local communities around the world to develop language solutions" - About Language Technology, SIL Language Technology [https://software.sil.org/about/](https://software.sil.org/about/)
6. Our own search for "Bengali", on 30 December 2026: "No fonts match your search" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
7. "Abyssinica SIL includes full support for Unicode 14.0 Ethiopic ranges" - Abyssinica SIL, SIL Writing Systems Technology [https://software.sil.org/abyssinica/](https://software.sil.org/abyssinica/)
8. "Annapurna SIL is a Devanagari font family with broad support for the 225+ languages that are written with this beautiful script" - Annapurna SIL, SIL Writing Systems Technology [https://software.sil.org/annapurna/](https://software.sil.org/annapurna/)
9. "The BJCree (Baie-James Cree) font is a Canadian Syllabics font in the style preferred by Cree and Naskapi communities of Canada. It was originally designed in collaboration with the persons who speak these languages around James Bay" and "Its design is based on the preferred style of Canadian Syllabics used by speakers in that region" - BJCree, SIL Writing Systems Technology [https://software.sil.org/bjcree/](https://software.sil.org/bjcree/)
10. "Notably absent in this release is support for languages that use syllabics from other language families spoken in Canada: that is Athabaskan (Carrier, Dene) and Eskimo-Aleut (Inuktitut)" - BJCree: Character Set Support, SIL Writing Systems Technology [https://software.sil.org/bjcree/charset/](https://software.sil.org/bjcree/charset/)
11. "Charis is a Unicode-based font family that supports the wide range of languages that use the Latin and Cyrillic scripts" - Charis, SIL Writing Systems Technology [https://software.sil.org/charis/](https://software.sil.org/charis/)
12. "A serif typeface family designed to enable the diverse ethnic groups around the world who use the Latin, Cyrillic and Greek scripts to produce readable, high-quality publications" - Fonts (entry for Gentium), SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/)
13. "A font family for the Kirat Rai script used to write the Bantawa language" - Fonts, SIL Language Technology [https://software.sil.org/fonts/](https://software.sil.org/fonts/). The script came with version 16.0, in 2024 - Supported Scripts, The Unicode Consortium [https://www.unicode.org/standard/supported.html](https://www.unicode.org/standard/supported.html)
14. "More than 40 languages use Myanmar script for their writing system. Padauk fully supports all of these languages" - Padauk, SIL Writing Systems Technology [https://software.sil.org/padauk/](https://software.sil.org/padauk/)
15. "its character inventory has been extended to cover the Unicode Arabic repertoire for non-Arabic languages" - Scheherazade New, SIL Writing Systems Technology [https://software.sil.org/scheherazade/](https://software.sil.org/scheherazade/)
16. "Charis has sought to provide an extended Latin font for the thousands of languages that use Latin script" - Charis, SIL Writing Systems Technology [https://software.sil.org/charis/](https://software.sil.org/charis/)
17. "They might have a hook added to a letter’s stem, or a diacritic (accent mark) above or below the letter, or perhaps have been rotated 180°" - Charis, SIL Writing Systems Technology [https://software.sil.org/charis/](https://software.sil.org/charis/)
18. "A wealth of alternate character forms used by different language communities are included in Padauk" - Padauk, SIL Writing Systems Technology [https://software.sil.org/padauk/](https://software.sil.org/padauk/)
19. "support for the variants required for the Sebat Bet Gurage \[sgw] and Gumuz \[guk] languages" - Abyssinica SIL, SIL Writing Systems Technology [https://software.sil.org/abyssinica/](https://software.sil.org/abyssinica/)
20. "Eight graphic variations to the regular velar syllable glyphs used in the 1998 orthography were not incorporated into the standards, instead they would be handled in publishing as a typeface stylistic preference" - A Review of Shifts in Gurage Orthography, section 4, Unicode Technical Note 49 [https://www.unicode.org/notes/tn49/UTN49-Gurage-Orthography-v1.pdf](https://www.unicode.org/notes/tn49/UTN49-Gurage-Orthography-v1.pdf). On the newer spelling: "The Ethiopic Extended-B block contains characters for the modern Gurage orthography, which covers the Inor, Mesqan, Sebatbeit, and Soddo languages" - The Unicode Standard, Version 18.0, section 19.1.1 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
21. "OpenType support for the Sebat Bet Gurage \[sgw] and Gumuz \[guk] languages" - Abyssinica SIL: Font Features [https://software.sil.org/abyssinica/features/](https://software.sil.org/abyssinica/features/). On the same way of working, in another font: "Any alternate features defined in Urdu will be displayed" - Using SIL Fonts on Web Pages [https://software.sil.org/fonts/webfonts/](https://software.sil.org/fonts/webfonts/). Tested in December 2026 with the copy of Abyssinica SIL on Google Fonts, in Chrome 159 and Firefox 162 on a Mac
22. "Applications also differ in which types of features they support. For example, Adobe InDesign supports stylistic set features (ss##) but offers no easy way to control character variant features" - Characters and Font Features, SIL Language Technology [https://software.sil.org/fonts/features/](https://software.sil.org/fonts/features/)
23. "All of our fonts are released under the SIL Open Font License" - Fonts FAQ, SIL Language Technology [https://software.sil.org/fonts/faq/](https://software.sil.org/fonts/faq/)
24. "The widely used, community-approved, free, libre, and open source license specifically designed for fonts and related software" - SIL Open Font License home [https://openfontlicense.org/](https://openfontlicense.org/)
25. "The large-scope Noto font collection designed to cover all of Unicode is re-released and re-licensed under the OFL" - History, SIL Open Font License [https://openfontlicense.org/history/](https://openfontlicense.org/history/)
26. "The Google Fonts service has now published over 1500 font families, the vast majority commissioned and released under the OFL" - History, SIL Open Font License [https://openfontlicense.org/history/](https://openfontlicense.org/history/)
27. "you can use them for books, graphics, videos, websites, signage, objects, etc. - and you do not need to include the license, copyright, or any other acknowledgement" - Using OFL fonts, SIL Open Font License [https://openfontlicense.org/how-to-use-ofl-fonts/](https://openfontlicense.org/how-to-use-ofl-fonts/)
28. "Yes, either in full or a subset. The restrictions regarding font modification and redistribution do not apply, as the font is not intended for use outside the document" - OFL-FAQ, question 1.12, SIL Open Font License [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
29. Of loading the fonts on a web page: "This is recommended and explicitly allowed by the licensing model because it is distribution" - OFL-FAQ, question 2.1, SIL Open Font License [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
30. "provided that each copy contains the above copyright notice and this license. These can be included either as stand-alone text files, human-readable headers or in the appropriate machine-readable metadata fields within text or binary files as long as those fields can be easily viewed by the user" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
31. "At a minimum you must include the copyright statement, the license notice and the license text" and "only the fonts you use and the copyright and license that apply to them" - OFL-FAQ, question 1.20, SIL Open Font License [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
32. "Removing any parts of the font when delivering a webfont to a browser, including unused glyphs and smart font code, is considered modification. This is permitted by the OFL but would not normally allow the use of RFNs" - OFL-FAQ, question 2.6, SIL Open Font License [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
33. "A change in font format normally is considered modification" and "only if the original font data remains unchanged except for WOFF compression" - OFL-FAQ, questions 2.2 and 2.2.1, SIL Open Font License [https://openfontlicense.org/ofl-faq/](https://openfontlicense.org/ofl-faq/)
34. "No Modified Version of the Font Software may use the Reserved Font Name(s) unless explicit written permission is granted by the corresponding Copyright Holder" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
35. "The Font Software, modified or unmodified, in part or in whole, must be distributed entirely under this license, and must not be distributed under any other license" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
36. "Neither the Font Software nor any of its individual components, in Original or Modified Versions, may be sold by itself" - SIL Open Font License, official text, Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
37. "is the comprehensive reference work that catalogs all known living languages" - Ethnologue, SIL Global [https://www.sil.org/resources/publications/ethnologue](https://www.sil.org/resources/publications/ethnologue)
38. "SIL Global functions as the Language Coding Agency for Set 3 of the ISO 639 language code standard", and "SIL is responsible for receiving and registering Change Requests", and "The ISO 639-3/LCA receives and reviews applications for requesting new language codes and for the change of existing ones" - About ISO 639-3, ISO 639-3 Language Coding Agency (SIL Global) [https://iso639-3.sil.org/about](https://iso639-3.sil.org/about)
39. "The team regularly submits proposals to the Unicode Consortium when new characters are needed for local languages" - About Language Technology, SIL Language Technology [https://software.sil.org/about/](https://software.sil.org/about/)
40. Our own look at the list of families, on 30 December 2026 - Google Fonts [https://fonts.google.com/](https://fonts.google.com/)
41. "the minimal requirement is that the symbol makes it into The Unicode Standard" "You can send us your requests, but please understand that we are unlikely to add symbols where the user base is very small unless they have been accepted into Unicode" - Fonts FAQ, SIL Language Technology [https://software.sil.org/fonts/faq/](https://software.sil.org/fonts/faq/)
42. "Our font packages include special versions of our fonts in WOFF or WOFF2 format" - Using SIL Fonts on Web Pages, SIL Language Technology [https://software.sil.org/fonts/webfonts/](https://software.sil.org/fonts/webfonts/)
43. "They may support fewer characters and character behaviors and so may not support some languages properly" "If it works well then use it!" - Fonts FAQ, SIL Language Technology [https://software.sil.org/fonts/faq/](https://software.sil.org/fonts/faq/)
44. Our own look, January 2027, at the files that Google Fonts sent for Chrome: Abyssinica SIL, Andika, Charis SIL, Gentium Plus, Padauk and Scheherazade New. None held a stylistic set or a character variant, and the whole files of all six do. The shapes that follow the language tag (`locl`) were still there in the five that have them
45. Our own test, December 2026, with fontTools 4.68 and its default settings, on Noto Sans Bengali and Noto Sans Canadian Aboriginal: the copyright line stayed, and the fields for the licence (13 and 14) were gone
46. "Copyright (c) 1997-2026 SIL Global (https://www.sil.org/) with Reserved Font Names "Charis" and "SIL"" - OFL.txt of Charis [https://raw.githubusercontent.com/silnrsi/font-charis/master/OFL.txt](https://raw.githubusercontent.com/silnrsi/font-charis/master/OFL.txt). The same file of BJCree names none [https://raw.githubusercontent.com/silnrsi/font-bjcree/master/OFL.txt](https://raw.githubusercontent.com/silnrsi/font-bjcree/master/OFL.txt)
47. Our own test, 30 December 2026, in Chrome 159 and Firefox 162 on a Mac, with the font from Google Fonts [https://fonts.google.com/specimen/Charis+SIL](https://fonts.google.com/specimen/Charis+SIL)
