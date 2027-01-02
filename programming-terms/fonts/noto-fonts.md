---
term: Noto fonts
slug: noto-fonts
aliases:
  - Google Noto
  - Noto
keywords:
  - Google Noto
  - Noto
level: intermediate
depth: core
summary: >-
  The Noto fonts are a collection of free fonts, directed by Google, that aims
  to provide a font for every script in Unicode.
related:
  - tofu
  - font
  - font-coverage
  - fallback-font
  - font-subsetting
  - unicode
child_of: font
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: SIL Open Font License
    url: https://openfontlicense.org/
    type: code
  - title: Noto Fonts (project site)
    url: https://notofonts.github.io/
    type: authority
license: CC-BY-4.0
tags:
  - reference-sources
---

# Noto fonts

## Definition

The Noto fonts are a collection of free [fonts](font.md), directed by Google, that aims to provide a font for every script in Unicode.<sup>1</sup> <sup>2</sup>

For example, Noto Sans Bengali is a font family in this collection, for the [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md). A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md), and this one is used for Bengali and Assamese. A font is the file that holds the shapes software uses to show text. A [font family](typeface.md) is a set of fonts that share one design, such as its regular and its bold. [Unicode](../text-in-software/unicode.md) is the standard that aims to give every [character](../text-in-software/character.md) in every script a number.

The name Noto is short for "no tofu".<sup>3</sup> [Tofu](tofu.md) is the nickname for the empty box that people see when no font has a shape for a character.

There is no single font with everything in it, because one font cannot hold that many shapes.<sup>4</sup> So you choose from many families, and the name usually says which script a family is for.<sup>5</sup> The glossary does not cover every family, so here are some of them. Select a linked term to read about the script:

| Text | Families | How they differ |
| --- | --- | --- |
| English, Russian, Greek and others, in the [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) or [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) script | Noto Sans, Noto Serif<sup>6</sup> | Noto Serif has small finishing lines at the ends of its strokes. The Noto Sans from Google Fonts has the symbols of Hindi too<sup>7</sup> |
| [Bengali, Assamese](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) | Noto Sans Bengali, Noto Serif Bengali<sup>8</sup> | Noto Serif Bengali has strokes that go from thin to thick |
| Arabic, and others in the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Noto Sans Arabic, Noto Naskh Arabic, Noto Kufi Arabic | The makers suggest Naskh for longer texts, and Kufi for headlines and short texts<sup>9</sup> |
| Urdu | Noto Nastaliq Urdu | Letters that connect slope down along the line. This style, called Nastaliq, is the preferred one for Urdu<sup>10</sup> |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) | Noto Sans Thai, Noto Sans Thai Looped | The looped one has small loops in its letters, and is more traditional<sup>11</sup> |
| Japanese, Korean, Simplified Chinese, Traditional Chinese ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) | Noto Sans JP, KR, SC and TC, and HK for Hong Kong.<sup>12</sup> In the code, write "Noto Sans JP": Google Fonts gives an error for its longer name, "Noto Sans Japanese"<sup>13</sup> | The languages share characters, and their readers expect small differences in the shapes |

So one script can have several families, and they can look very different. Here is one Urdu word in two of them:

<figure><img src="../../.gitbook/assets/noto-fonts-two-for-urdu.png" alt="The Urdu word زندگی twice. On the left, in Noto Sans Arabic, the strokes are even and the word is low and wide. On the right, in Noto Nastaliq Urdu, the strokes go from thin to thick, and the word is much taller."><figcaption><p>The word زندگی ("life") in Noto Sans Arabic and in Noto Nastaliq Urdu, at the same size. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Four more facts about the collection:

* **It is large, and not finished.** The project says that it covers more than 1,000 languages and over 150 scripts.<sup>14</sup> A new script can be missing: on 30 December 2026, Google Fonts had a Noto family for two of the 14 scripts that Unicode added in 2024, 2025 and 2026.<sup>15</sup>
* **Families differ in what they have.** On that day, more than half of the 212 Noto families there had one [weight](font-weight.md), and five had an italic.<sup>16</sup>
* **Google makes it with others,** such as the companies Monotype and Adobe.<sup>17</sup> In about 2016, the project said that people who read each living language review the designs, and that Google decides.<sup>18</sup>
* **You may use the fonts for free,** in print, on a website and in an app, also in a product that you sell. They have the SIL Open Font License,<sup>19</sup> and the page on [SIL fonts](sil.md) has a table of what it asks.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), the Noto fonts are part of the font files that your product loads, and are related to the scripts of your languages and to your [fallback fonts](fallback-font.md), the fonts that software uses when your main font has no shape for a character. They matter because your main font covers only some scripts, and Noto has a family for most of the others. So your team has to decide which Noto families the product loads, and in which order. Then people see their language in a font that your team chose, and not in empty boxes.

Say your product is in English, in the font Inter, and it adds Bengali. Your team takes five steps:

1. **Find the families.** The designer opens [Google's page for the Noto fonts](https://fonts.google.com/noto/fonts), and types "Bengali" in the search box. On 30 December 2026, this gave three families. Two are for the Bengali-Assamese script. The third, Noto Sans Newa, has another script in its name, Newa.<sup>20</sup> If nothing comes up, look at the SIL fonts, and ask the people who write the language which font they use.
2. **Choose with somebody who reads the language,** such as your translator. The designer shows a few real sentences from the product in each family, beside the main font, and asks two questions: is every word written the way you expect, and which one do you like to read here? Noto is designed to look consistent across scripts,<sup>21</sup> and a community may prefer a [typeface](typeface.md) by its own designers, or another style. So if the answer is "none of them", show the reader other fonts. Google Fonts had nine more families for Bengali on that day.
3. **Check what the family has.** The designer checks two things. Does it have the characters of each language? Assamese uses letters that Bengali does not. [Font coverage](font-coverage.md) shows how to check. Does it have the weights that your design uses?
4. **Load it, and write the list.** The developer presses "Get font" on the page of the family at Google Fonts, and takes only the weights that the design uses. For an app, the developer adds the files to the app, and sets there which text gets which font. For a website, there are two ways, and the developer chooses together with the person who looks after privacy:
   * **From Google's server.** The site gets a line of code. Each reader's browser downloads only a part of the font, and Google receives the reader's IP address, the number of their internet connection.<sup>22</sup> These files can lack some shapes and rare characters, as the page on [font subsetting](font-subsetting.md#definition) says.
   * **From your own server.** The developer downloads the files, puts them on your site, and writes an `@font-face` rule for each one. This rule says where the file is, and under which name the page loads it. Google receives nothing. The files are larger, so a smaller copy can help, and the developer has to update them.<sup>23</sup>

   Then the developer writes the list of fonts in the [CSS](../css.md), the code that styles web pages: `font-family: "Inter", "Noto Sans Bengali", sans-serif;`.

5. **Look at the finished page.** The look alone does not show whether the page loaded the font. Many Android phones have Noto fonts of their own,<sup>24</sup> and a Mac comes with many: in our test, Noto Nastaliq Urdu and Noto Sans Adlam appeared on a page that only named them. Browsers can differ: Chrome also found Noto Sans Nag Mundari, and Firefox did not.<sup>25</sup> So the developer opens the page in Chrome, and looks in the developer tools under Rendered Fonts, as the page on fallback fonts shows. For the Bengali text, it has to say "Noto Sans Bengali" and "Network resource". "Local file" means that the font came from this computer, and other people may see another font.<sup>26</sup> Then the person who reads Bengali looks at the page too. If a word is wrong, [GSUB](gsub.md) has the steps to find the cause.

**Which order is right?** For each character, the browser usually takes the first font in the list that has it. Noto Sans Bengali also has the letters of English and the [digits](../../language-terms/writing-systems-and-scripts/digit.md) 0 to 9. So if Inter comes first, the English words in a Bengali text are in Inter. If Noto Sans Bengali comes first, they are in Noto Sans Bengali.<sup>27</sup> The team starts with Inter, so that product names and numbers look the same in every language. The Noto project does the opposite on a website that uses only Noto fonts.<sup>28</sup> So the designer looks at both orders with the person who reads Bengali, and chooses.

**When does one list go wrong?** When two languages share characters and need different families:

* **Arabic and Urdu.** With Noto Sans Arabic before Noto Nastaliq Urdu, the Urdu text was in Noto Sans Arabic in our test. So the developer writes a second list, only for Urdu: `:lang(ur) { font-family: "Inter", "Noto Nastaliq Urdu", sans-serif; }`. That is a signal: the second list may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language). This rule works only where the text has the [language tag](../internationalization-and-localization/language-tag.md) `ur`, and where no stronger or later rule sets another font.<sup>29</sup> So the developer looks under Rendered Fonts here too, as in step 5. Nastaliq is much taller: start at a [line height](../../design-terms/typography/line-height.md) of `3.5`, or `4` in semi-bold or bold, as on [Readability](../../design-terms/typography/readability.md#line-heights-to-start-from). And with Inter first, the spaces between the words come from Inter. In our test they were almost twice as wide,<sup>30</sup> so show both orders to somebody who reads Urdu.
  * **Look at icons and code in Urdu text,** because the rule reaches them too. In our test, an icon of a house became the word "home". If they lose their own font, the developer writes two rules after this one. One is for the icons, by the name of the class that they have in the code. The other is for `code:lang(ur), code:lang(ur) *`.
* **Japanese, Korean, Simplified Chinese and Traditional Chinese.** Each one needs a list of its own. The page on fallback fonts shows how, and says which font comes first.

If a word looks wrong in a Noto font, show it in a font from another maker too. If it is wrong there as well, the software is usually the cause, and step 4 on the page about GSUB says what to do. If it is right there, the Noto font is usually the cause. Then, or if you find no other font to compare with, look at the list of known problems on the [project's site](https://notofonts.github.io/). If the problem is not on the list, report it there, and name the program that showed it.<sup>31</sup>

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To choose a family: which script and which language is it for? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used for Arabic, Urdu and many other languages. Noto has several families for it, and Urdu usually needs Noto Nastaliq Urdu
* [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md): has Noto Sans Bengali and Noto Serif Bengali. Assamese uses letters that Bengali does not, so check for them
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Noto has separate families for Japanese, Korean, Simplified Chinese and Traditional Chinese, so choose one for each language
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Readers of Urdu and of Persian expect other shapes of the same digits, and some Noto fonts choose them by the language tag
* [Language](../../language-terms/linguistics/language.md): two of them can share a script and need different families, so choose by the language, and not only by the script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Most families are made for one script, so list your scripts first
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): has families with small loops in the letters, and one without them. Ask people who read Thai which one suits your text
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can give Urdu another family than Arabic
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. A family for your script can still lack a character that your language needs, so check

</details>

<details>

<summary>To find a family in the collection: under which name do you look? (7)</summary>

* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): is in Noto Sans and Noto Serif, together with Latin and Greek, so you may not need another family
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): has its own family, Noto Sans Devanagari, for languages such as Hindi. The Noto Sans from Google Fonts has most of its characters too, so with that one first in your list, the other is hardly used
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): has its own family, Noto Sans Ethiopic, for languages such as Amharic
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): is in Noto Sans and Noto Serif, together with Latin and Cyrillic, so do not look for a family with Greek in its name
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): is in Noto Sans and Noto Serif. The families for other scripts can have Latin letters too, so the order of the list decides which ones people see
* [Tofu](tofu.md): the empty box people see when no available font has a shape for a character. Find out which script it belongs to, and add the Noto family for that script
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It keeps growing, so a new script can be in it before Noto has a font

</details>

<details>

<summary>To put Noto in your product: what do you set up? (8)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): a brand's font may not cover every script. Noto can fill the gap, and the two have to look good in one line
* [CSS](../css.md): the code that styles web pages. It holds the list of fonts, and a name in that list does nothing on a device that does not have the font, unless the page loads it
* [Design system](../../design-terms/design-system.md): write in it which Noto family each script uses, so that every team loads the same ones
* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. List the Noto families in the order that each language needs
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. Load only the families you need before you cut one down, and check that the copy covers the characters people type
* [Font weight](font-weight.md): how thick the strokes are. Many Noto families have only one weight, so check each family for the weights your design uses
* [Language tag](../internationalization-and-localization/language-tag.md): the code for the language of a text. Without it, a rule that is only for Urdu or Japanese does not work
* [Line height](../../design-terms/typography/line-height.md): the space that each line takes up. Noto Nastaliq Urdu is taller than Noto Sans Arabic, so a line that fits one can be too small for the other

</details>

<details>

<summary>To check Noto with your readers: what can it not promise? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. A newly added one may not be in Noto yet, so check the ones your languages need
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the family you add, because the collection is not finished
* [GSUB](gsub.md): the list of shapes to swap in a font. Its page uses a Noto font to find out whether your font or the software is the cause of a wrong word
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Look at where the marks sit in a real word, with somebody who reads the script
* [Readability](../../design-terms/typography/readability.md): how easy it is to read a text. Its page has a line height to start from for Noto Nastaliq Urdu, more than twice the one for English
* [SIL fonts](sil.md): free fonts from SIL Global, under the same licence. Look there when Noto lacks your script, or when readers do not know its shapes
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A community may expect a form that Noto does not show
* [Typeface](typeface.md): the design that a font carries. Noto aims to look consistent across scripts, and readers may prefer one made by their own designers

</details>

<details>

<summary>Backlinks: 57 pages that link to Noto fonts</summary>

**Font terms (15):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (26):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (4):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Line height](../../design-terms/typography/line-height.md) · [Readability](../../design-terms/typography/readability.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

**Design systems (2):** [Style](../../design-terms/design-systems/style.md) · [Theme](../../design-terms/theme.md)

**Internationalization & localization terms (2):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [Language tag](../internationalization-and-localization/language-tag.md)

**Text shaping & layout terms (3):** [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (4):** [Combining mark](../text-in-software/combining-mark.md) · [Full-width](../text-in-software/full-width.md) · [Plane / Basic Multilingual Plane](../text-in-software/plane-bmp.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Code & specs: [SIL Open Font License](https://openfontlicense.org/)
* Foundations: [Noto Fonts (project site)](https://notofonts.github.io/)

## Cited sources

1. "We do intend to support all scripts encoded by Unicode" "Google provides the direction, planning, and final aesthetic decisions" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
2. "Noto is a collection of high-quality fonts for all modern and ancient languages" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
3. "The name is also short for “no tofu,” as the project aims to eliminate the tofu-like blank rectangles that appear when no font is available for your text" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
4. "A single file is not possible, because there are many more glyphs in Noto than can fit into a single font" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
5. "Each supported script has at least one font in a basic style, usually called Noto Sans [script] Regular" - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
6. "The main Noto Sans and Noto Serif families (without any suffixes) have letters for languages that use the Latin, Cyrillic, and Greek alphabets" - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
7. Our own look, January 2027, at Noto Sans, version 2.015. The file to download from Google Fonts and the slices for websites have all 128 characters from U+0900 to U+097F, and the whole file joined the consonants of क्ष and हिन्दी. On the site of the Noto project, the files under "Full" have them too, and the files under "Hinted" and "Unhinted" have none [https://notofonts.github.io/](https://notofonts.github.io/)
8. Our own search for "Bengali", on 30 December 2026: Noto Sans Bengali, Noto Serif Bengali and Noto Sans Newa - Noto fonts, Google Fonts [https://fonts.google.com/noto/fonts](https://fonts.google.com/noto/fonts). On the serif designs: "modulated strokes and visible stroke endings" - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
9. "Noto Kufi Arabic is more simplified than Noto Sans Arabic, and is suitable for headlines and short texts", and of Noto Naskh Arabic: "suitable for longer texts" - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
10. "Nasta'liq became the preferred writing style for Urdu" - Urdu, Nastaliq orthography notes (Richard Ishida) [https://r12a.github.io/scripts/arab/ur.html](https://r12a.github.io/scripts/arab/ur.html)
11. Of the looped families: "in the more traditional style that includes loops". Of Noto Sans Thai: "in the more modern loopless style" - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
12. "These fonts are available in these language variants" - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
13. `name: "Noto Sans JP"` and `display_name: "Noto Sans Japanese"` - the file that describes the font, Google Fonts [https://github.com/google/fonts/blob/main/ofl/notosansjp/METADATA.pb](https://github.com/google/fonts/blob/main/ofl/notosansjp/METADATA.pb). In January 2027, the address of Google Fonts for websites gave an error for "Noto Sans Japanese"
14. "in more than 1,000 languages and over 150 writing systems" - Noto dashboard, Noto Fonts project site [https://notofonts.github.io/](https://notofonts.github.io/)
15. Our own look at the list of families, on 30 December 2026. The two are Noto Sans Sunuwar and Noto Serif Todhri - Google Fonts [https://fonts.google.com/noto/fonts](https://fonts.google.com/noto/fonts). The 14: seven in version 16.0 (2024), four in 17.0 (2025) and three in 18.0 (2026) - Supported Scripts, The Unicode Consortium [https://www.unicode.org/standard/supported.html](https://www.unicode.org/standard/supported.html)
16. Our own count, on 30 December 2026: 114 of 212 families had one weight. The five with an italic are Noto Sans, Noto Sans Display, Noto Serif, Noto Serif Display and Noto Serif Tamil - Google Fonts [https://fonts.google.com/noto/fonts](https://fonts.google.com/noto/fonts)
17. "Google has developed Noto with Monotype, Adobe, and leading experts from around the world" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
18. "We then work with reviewers who are native readers of the languages (for living languages)" and "Google provides the direction, planning, and final aesthetic decisions". The page gives its state "As of September 2016" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
19. "This Font Software is licensed under the SIL Open Font License, Version 1.1" - fonts/LICENSE, notofonts.github.io repository [https://github.com/notofonts/notofonts.github.io/blob/main/fonts/LICENSE](https://github.com/notofonts/notofonts.github.io/blob/main/fonts/LICENSE)
20. Our own search for "Bengali", on 30 December 2026. In the whole catalogue, nine more families had the Bengali script - Noto fonts, Google Fonts [https://fonts.google.com/noto/fonts](https://fonts.google.com/noto/fonts)
21. "Noto provides pan-language harmony, yet maintains authenticity" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
22. "Such HTTP requests include (1) the IP address used by the respective user to access the Internet" and "the developer will download the entire font file, as opposed to pieces of it, which is the case when the Google Fonts Web API delivers fonts" - Frequently Asked Questions, Google Fonts [https://fonts.google.com/faq](https://fonts.google.com/faq)
23. "When a font is loaded from the website operator’s servers, Google does not receive any kind of data related to the visits to the website" and "developers must manually update self-hosted fonts" - Frequently Asked Questions, Google Fonts [https://fonts.google.com/faq](https://fonts.google.com/faq)
24. "Both Android and ChromeOS have switched to Noto" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
25. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac with macOS 26.6: the code named each of 104 Noto fonts that come with macOS, and had no `@font-face` rule for it. Chrome used all of them. Firefox used 102, and not Noto Sans Nag Mundari and Noto Serif Hmong Nyiakeng. A font with a wrong name was not used
26. Our own test, December 2026, in Chrome 159 on a Mac. The two labels are in the source of the developer tools: "Network resource" and "Local file" - Chrome DevTools [https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts](https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts)
27. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with Inter and Noto Sans Bengali in both orders
28. "put the font family for your most important script/language at the very beginning", with an exception for Chinese, Japanese and Korean. Its questions and answers say that Noto Sans can be the fallback for another main font - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
29. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac. Without the tag, the same word was in Noto Sans Arabic. It was too when a rule for a class came later, or when its selector had two classes. Icons (Material Icons) and `code` lost their own fonts to the Urdu rule. A later rule for the class of the icons, and a later `code:lang(ur)`, brought them back
30. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, at a font size of 34px: a space between two Urdu words was 8.5px wide from Inter, and 4.5px from Noto Nastaliq Urdu
31. "See the reported issues in Noto fonts and report new issues" - Noto dashboard, Noto Fonts project site [https://notofonts.github.io/](https://notofonts.github.io/)
