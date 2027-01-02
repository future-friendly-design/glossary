---
term: Small caps
slug: small-caps
aliases:
  - small capitals
keywords:
  - small capitals
level: intermediate
depth: deep
summary: In typography, small caps are glyphs shaped like capital letters but shorter, designed to sit beside lowercase letters.
related:
  - figure-styles
  - x-height
  - faux-bold
  - typeface
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-caps (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps
    type: code
  - title: Small caps (Butterick's Practical Typography)
    url: https://practicaltypography.com/small-caps.html
    type: authority
  - title: Real small caps and other OpenType Features in Apple Pages, Keynote and Numbers (Pimp my Type)
    url: https://pimpmytype.com/otf-in-pages/
    type: resource
child_of: typeface
license: CC-BY-4.0
tags:
  - typography
---

# Small caps

## Definition

In [typography](../../terms/typography.md), small caps are glyphs shaped like capital letters but shorter, designed to sit beside lowercase letters.<sup>1</sup> They are usually a little taller than a lowercase x.<sup>2</sup> A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), and the [x-height](x-height.md) is the height of short lowercase letters such as x.

Small caps are often used for words that would otherwise be in full capitals. For example, take the acronym UNICEF, a word made of first letters. In full capitals, it stands out and can disrupt the flow of the text.<sup>3</sup> In small caps, it blends in.

Small caps are one of the designs a [typeface](../../programming-terms/fonts/typeface.md) can include. Real small caps are glyphs of their own, and not capitals made smaller. Their height and how dark they look are tuned to blend in with the letters beside them.<sup>4</sup>

Not every font has small caps. When a font has none at all, a browser will usually make its own by shrinking the capitals,<sup>5</sup> which makes the strokes thinner too.

[OpenType](../../programming-terms/fonts/opentype.md) is a font file format. A font in that format can offer small caps through [OpenType features](../../programming-terms/fonts/opentype-features.md), named instructions in the file that tell software which glyphs to swap. On the web, you switch them on with [CSS](../../programming-terms/css.md), the code that styles web pages:

| What it changes | OpenType feature | CSS |
| --- | --- | --- |
| Lowercase letters become small caps. Capitals stay capitals | `smcp`<sup>6</sup> | `font-variant-caps: small-caps`<sup>7</sup> |
| Capital letters become small caps | `c2sc`, named "Small Capitals From Capitals"<sup>8</sup> | `font-variant-caps: all-small-caps`, which switches on both features<sup>9</sup> |

For text that is typed in capitals, use `all-small-caps`, because `small-caps` changes only lowercase letters. But if the font has `smcp` and no `c2sc`, both browsers in our test imitated the whole word.<sup>10</sup> Then use a font that has both, or keep the word in full capitals.

In Figma, small caps are in the type settings (in the right sidebar, under Typography), under Letter case. Figma's help page shows them with a full capital at the start, and does not say what happens to a word that is typed in capitals.<sup>11</sup> So compare the design with the website.

A typeface is the design of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) that makes the [script](../../language-terms/writing-systems-and-scripts/script.md) in a [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) look and feel cohesive.<sup>12</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). Small caps belong to scripts with letter case, which means that letters come in capital and lowercase forms. The [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Armenian](../../language-terms/writing-systems-and-scripts/armenian-script.md) scripts are four of them.<sup>13</sup> The [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md),<sup>14</sup> [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md)<sup>15</sup> and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md)<sup>16</sup> scripts have no capital letters, so they have no small caps.

Some fonts do have small caps, but not for every letter. Then the browsers in our test did not imitate the missing ones. Those letters stayed as they were typed, in lowercase or as full capitals. The full font file of EB Garamond has small caps for English, but not for Vietnamese letters with two marks, such as ế and ệ, and not for the Russian word мир. So "tiếng việt" ("Vietnamese") came out as small capitals with two ordinary letters between them.<sup>17</sup>

Some fonts also hold petite caps, which are shorter still,<sup>18</sup> or [digits](../../language-terms/writing-systems-and-scripts/digit.md) designed to sit with small caps, one of the [figure styles](figure-styles.md).<sup>19</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), small caps are part of typography, and are related to the font files in the code and to the languages you support. They matter because they make an acronym such as UNICEF, or a small heading, stand out less than in full capitals. Arabic has no capital letters, so the setting for small caps does not work in every language, and may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which text gets small caps, and what takes their place in a language that cannot use them. Then these words have a look that works in every language.

Say your team chooses EB Garamond for its small caps, and uses them for every acronym. The full font file has them. The copy that Google Fonts sent to our test page in December 2026 did not, so the browsers made their own, with thinner strokes, and without a warning. The same happened with eight other fonts from Google Fonts. The full files of all nine have small caps, and both browsers showed them, so a developer can load those files instead.<sup>20</sup>

Small caps can also mark a heading. Then your product adds Arabic, Hindi and [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md). They have no capital letters, so your team marks the heading with size, colour or [weight](../../programming-terms/fonts/font-weight.md) instead, and asks somebody who reads the script which one works. In Vietnamese or Russian, small caps can work, but only in a font that has them for every letter. If yours does not, mark the heading as you do in Arabic. In CSS, `font-variant-caps` is then `all-small-caps` for this heading in English, and `normal` in Arabic. That is a signal that your tokens may need a language theme. In Figma, the text style holds the small caps, so Arabic needs a second one. A team without tokens makes that style too, and a developer uses the CSS rules under "[Do and don't](#do-and-dont)".

### Examples

In a font that has both `smcp` and `c2sc`, what you get depends on how the word is typed:<sup>21</sup>

| Typed | With `small-caps` | With `all-small-caps` |
| --- | --- | --- |
| UNICEF | Nothing changes | All small caps |
| Settings | A full capital S, then small caps | All small caps |
| settings | All small caps | All small caps |

#### Try it in a free font

[Alegreya](https://fonts.google.com/specimen/Alegreya) is a free font that has both features. The preview on its page cannot switch them on, so try this:<sup>21</sup>

1. On that page, select "Get font". If a tip opens, select "Get font" again. Then select "Download all", and open the zip file.
2. Drag `Alegreya-VariableFont_wght.ttf`, and not the file with Italic in its name, onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Tester", select the text, and type UNICEF Settings settings in its place.
4. Select the button beside `smcp`. The words look as in the middle column of the table. Then select the one beside `c2sc` too, and they look as in the last column.

Then ask a developer for the font file that your website loads, and test it in the same way. Type words from your product, in each language that has capital letters. With `smcp` on, every lowercase letter has to become a small capital, also the ệ in Việt and the ffi in office. With `c2sc` on too, so do the capitals. If a button is not there, or a letter stays as it was, use another font for your small caps, or leave such words without them. Arabic, Hindi, Thai and Chinese have no capital letters, so turn small caps off there, as under "[Do and don't](#do-and-dont)". Then look at a label in each of these languages in Chrome. It has to be as large as other text of the same [font size](font-size.md).

### Do and don't

| Do | Don't |
| --- | --- |
| Check that the font on the site holds small caps for [every letter that your languages use](../../programming-terms/fonts/font-coverage.md), with real words, typed as they are in the product, such as Việt in Vietnamese. The font in your design tool can be another copy. In CSS, `font-synthesis-small-caps: none` stops the browser from imitating small caps.<sup>22</sup> A developer can set it for a test, so that the gap is easy to see. | Use the small caps button of a word processor. Butterick's Practical Typography, a style guide, says that it makes imitations, even when the font has real small caps.<sup>23</sup> |
| Give small caps a [text style](../design-systems/text-style.md) of their own, with extra [tracking](tracking.md), an even change to the space between characters (called [letter spacing](letter-spacing.md) in Figma and CSS). For text in capitals and small caps,<sup>24</sup> the same guide suggests starting between `0.05em` and `0.12em`, which is 5 to 12 percent of the [font size](font-size.md).<sup>25</sup> It also says to use small caps sparingly, and with [kerning](kerning.md) on.<sup>24</sup> | Reuse the spacing of the text around them. |
| Ask for `smcp` and `c2sc` by name when somebody makes a smaller copy of a font file, which is called [font subsetting](../../programming-terms/fonts/font-subsetting.md). | Expect the tool to keep them. One widely used tool keeps a short list of features unless told otherwise, and these two are not on it.<sup>26</sup> |
| Turn small caps off for a script without letter case, and choose its tracking again. The CSS is [below this table](#turn-small-caps-off-for-a-language). | Leave `all-small-caps` on for every language. In our test, Chrome 159 shrank Arabic, Hindi and Thai words to about 70 percent,<sup>27</sup> although the CSS rules forbid it.<sup>28</sup> Firefox 162 did not. |

#### Turn small caps off for a language

If your labels have the class name `label`, a developer writes `.label:lang(ar), .label:lang(fa), .label:lang(hi), .label:lang(th), .label:lang(ur), .label:lang(zh) { font-variant-caps: normal }`, and adds your other languages without letter case, or without small caps in your font. For the same six languages, also set the tracking to zero, with `.label:lang(ar), .label:lang(fa), .label:lang(hi), .label:lang(th), .label:lang(ur), .label:lang(zh) { letter-spacing: 0 }`. Add other languages whose symbols [connect](../../language-terms/writing-systems-and-scripts/joining.md) or [hang from a line](../../language-terms/writing-systems-and-scripts/hanging-baseline.md), such as [Bengali](../../language-terms/writing-systems-and-scripts/bengali-assamese.md). The page on tracking says what other scripts expect, such as those of Japanese. Added space can make Arabic text look broken,<sup>29</sup> and it can break the line along the top of a Hindi word.<sup>30</sup> Some Hindi and Bengali text is still spaced out on purpose.<sup>30</sup> Before you add space there, ask somebody who reads the language, as the page on letter spacing says. [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) normally get no extra space, and Thai keeps it at zero too. The rules work when the [language is set](../../programming-terms/internationalization-and-localization/language-tag.md) on the label or on an element around it.<sup>31</sup> They have to win over the rules that set the small caps and the tracking, so they come after those, with a selector that is at least as specific.

### Common mistake

**Letting software fake them.** Fake small caps are an imitation of the same kind as [faux bold](../../programming-terms/fonts/faux-bold.md). Butterick's Practical Typography describes them as too tall, with vertical strokes that are too light.<sup>32</sup> At a glance the text still looks like small caps, so compare it with the words around it.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Small capitals: in the [CSS documentation on MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps) and in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)

### Related terms and mentions

<details>

<summary>To use real small caps: does the font hold them? (8)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. Decide there whether the browser may imitate small caps when the font holds none
* [Faux bold](../../programming-terms/fonts/faux-bold.md): bold that software imitates when there is no bold font. Browsers usually imitate small caps too, when the font holds none
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Not every font has small caps, so check before you design with them
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. A font can have every letter of a language, and small caps for only some of them
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. It can remove the small caps, so a font that has them can arrive on the site without them
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Real small caps are glyphs of their own, not capitals made smaller
* [OpenType](../../programming-terms/fonts/opentype.md): the font file format that can offer small caps through named features
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. `smcp` changes lowercase letters into small caps, and `c2sc` changes capitals

</details>

<details>

<summary>To translate a label in small caps: does the other script have capitals? (14)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has no capitals, so it has no small caps. Turn the style off, and mark the label in another way
* [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md): has capital and lowercase letters, so a font can hold small caps for Armenian
* [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md): its symbols hang from a line along the top, so start with a tracking of zero, and turn small caps off
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has capital and lowercase letters. Check that the font holds small caps for Cyrillic, and not only for Latin
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): has no capitals, so a heading in small caps loses that style when it is translated into Hindi
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): has capital and lowercase letters, so test the small caps with real Greek text
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used for Chinese and Japanese. They have no capital letters, and normally get no extra space between them
* [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md): a line near the top that symbols hang from, as in Hindi. Added space can break the stroke that runs along it, so start with a tracking of zero there
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): has no letter case, so it has no capitals and no small caps
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): the script rule that makes the letters of a word connect, as in Arabic. Added space can break the connections, so set the tracking to zero there
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. The CSS that turns small caps off for a language works only where the page has it
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has capital and lowercase letters, and small caps let an acronym such as UNICEF blend in with the words around it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Small caps only work in a script that has capital and lowercase letters
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): has no capital letters, so mark a heading with size, colour or weight instead

</details>

<details>

<summary>To set them in a design: which settings go with them? (11)</summary>

* [Design system](../design-system.md): when its font changes, or another copy of the font is used, the small caps may be imitated, and that is easy to miss
* [Design token](../design-token.md): a named design decision that tools and code share. If small caps are on in English and off in Arabic, the decision needs a value for each language
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Some fonts hold digits that are designed to sit with small caps
* [Figure styles](figure-styles.md): the different designs of digits in a font. Some fonts have digits that are made to sit beside small caps
* [Font size](font-size.md): the number that sets how large text is. In a language with no capital letters, a larger one can make a heading stand out in place of small caps
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes are. In a script without capitals, a heavier weight can show what small caps show in English, if the font for that script has one
* [Kerning](kerning.md): a change to the space between specific glyphs, usually a pair. One style guide says to turn it on for small caps
* [Letter spacing](letter-spacing.md): the name of tracking in Figma and CSS. Small caps often get a little more of it. In Arabic it has to be zero, and in Hindi start at zero
* [Text style](../design-systems/text-style.md): saves the font, the size and the other settings of a text together. Give small caps a text style of their own, because they usually need more tracking than the text around them
* [Theme](../theme.md): the styling decisions for one context, such as a language. A theme for Arabic can show a heading with a heavier weight where English has small caps
* [Tracking](tracking.md): an even change to the space between characters. Give small caps more tracking than the text around them

</details>

<details>

<summary>To explain what they are: which words come up? (8)</summary>

* [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md): how software changes letters to capitals. An uppercase setting shows other characters, and small caps in a font only change the shapes. In Turkish, the small capital of i needs its dot, so test that too
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. The `smcp` feature changes how a lowercase a looks, and the character stays a lowercase a
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. Small caps need a script with capitals, and a font that has a small capital for every letter of the language
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A typeface is a design for symbols and marks, and small caps are one part of it
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Small caps are another design for some of the symbols
* [Typography](../../terms/typography.md): the work of deciding how text looks. Small caps are one way to make a word stand out less than capitals do
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Small caps can only be used when its script has capitals
* [x-height](x-height.md): the height of short lowercase letters. Small caps are usually a little taller

</details>

<details>

<summary>Backlinks: 12 pages that link to Small caps</summary>

**Typography (5):** [Figure styles](figure-styles.md) · [Font size](font-size.md) · [Letter spacing](letter-spacing.md) · [Tracking](tracking.md) · [x-height](x-height.md)

**Font terms (5):** [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (1):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-variant-caps (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps)
* Foundations: [Small caps (Butterick's Practical Typography)](https://practicaltypography.com/small-caps.html)
* Resource library: [Real small caps and other OpenType Features in Apple Pages, Keynote and Numbers (Pimp my Type)](https://pimpmytype.com/otf-in-pages/)

## Cited sources

1. "Small caps are short capital letters designed to blend with lowercase text" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
2. "They're usually slightly taller than lowercase letters" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
3. 'c2sc': "It is generally used for words which would otherwise be set in all caps, such as acronyms, but which are desired in small-cap form to avoid disrupting the flow of text" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
4. "The color and height of real small caps have been calibrated to blend well with the normal uppercase and lowercase letters" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
5. "if small-caps or all-small-caps is specified but small-caps glyphs are not available for a given font, user agents should simulate a small-caps font, for example by taking a normal font and replacing the glyphs for lowercase letters with scaled versions of the glyphs for uppercase characters" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
6. 'smcp': "This feature turns glyphs for lowercase characters into small capitals" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
7. "small-caps Enables display of small capitals (OpenType feature: smcp)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
8. 'c2sc': "Small Capitals From Capitals" and "This feature turns capital characters into small capitals" - Registered features, a-e, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
9. "all-small-caps Enables display of small capitals for both upper and lowercase letters (OpenType features: c2sc, smcp)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
10. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: UNICEF and "Settings" with `font-variant-caps: all-small-caps`, in Cormorant SC, and in a copy of Vollkorn from which we had taken `c2sc`. Both fonts have `smcp`. With `font-synthesis-small-caps: none`, the words had another width, so they had been imitated
11. "Adjust the letter case. Choose from uppercase, lowercase, capitalize, and small caps", and an example with the words "Small caps", in which the S is a full capital and the other letters are smaller - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
12. "A typeface (or font family) is a design of letters, numbers and other symbols, to be used in printing or for electronic display" - Glossary: Font family/Family/Typeface, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
13. 'smcp': "Script/language sensitivity: Used for bicameral scripts (i.e. those with case differences), such as Latin, Greek, Cyrillic, and Armenian" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
14. "There is no case distinction" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
15. "There is no case distinction" - Hebrew orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
16. "There is no case distinction" - Hindi orthography notes (Devanagari), Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
17. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with `font-variant-caps: small-caps`, and again with `all-small-caps`, and the full font files. In EB Garamond and in Raleway, ế, ệ and the Russian word мир stayed in lowercase. In Roboto, ế and ệ did. With `all-small-caps`, МИР and the Ệ in VIỆT stayed full capitals in EB Garamond and in Raleway, and in Roboto the Ệ did. In Alegreya, all of these letters became small capitals. The files are at [https://github.com/google/fonts/tree/main/ofl](https://github.com/google/fonts/tree/main/ofl)
18. 'pcap': "Some fonts contain an additional size of capital letters, shorter than the regular smallcaps and whimsically referred to as petite caps" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
19. 'smcp': "Forms related to small capitals, such as oldstyle figures, may be included" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
20. Our own test, December 2026, on a Mac. The word "UNICEF" was set in EB Garamond with `font-variant-caps: all-small-caps`, once with `font-synthesis-small-caps: none` and once without. With the font from the Google Fonts CSS address, `none` brought back full-size capitals in Chrome 159 and Firefox 162, so the small ones had been imitated. With the full file, `none` changed nothing. It was the same with Alegreya, Cormorant Garamond, Playfair Display, Raleway, Roboto, Source Sans 3, Spectral and Vollkorn. The full file of EB Garamond is at [https://github.com/google/fonts/tree/main/ofl/ebgaramond](https://github.com/google/fonts/tree/main/ofl/ebgaramond)
21. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with the full font files of EB Garamond, Alegreya, Raleway and Vollkorn, and with `font-synthesis-small-caps: none`, so that nothing was imitated. In January 2027, we did the steps with Alegreya, version 2.009, and Wakamai Fondue, in both browsers. The letters of tiếng việt became small capitals too. In Mukta, another font, the ffi in office stayed in lowercase, as one shape. Its page on Google Fonts has no switch for features. The licence of Alegreya is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/alegreya](https://github.com/google/fonts/tree/main/ofl/alegreya). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/)
22. "This property controls whether user agents are allowed to synthesize small caps font faces when a font family lacks small caps faces" and "none Synthesis of small caps faces is not allowed" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.8.3 Controlling synthesized small caps: The font-synthesis-small-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-small-caps](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-synthesis-small-caps)
23. "Don't click on the small-cap formatting box in your word processor. Ever" and "It produces inferior counterfeits. (Even when you're using a font with real small caps.)" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
24. "The rules for all caps also apply to small caps: use small caps sparingly, add letterspacing, and turn on kerning" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
25. "Set the letter-spacing property in the range 0.05em to 0.12em" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
26. "By default, 'calt', 'ccmp', 'clig', 'curs', 'dnom', 'frac', 'kern', 'liga', 'locl', 'mark', 'mkmk', 'numr', 'rclt', 'rlig', 'rvrn', and all features required for script shaping are preserved" - subset, fontTools documentation [https://fonttools.readthedocs.io/en/latest/subset/index.html](https://fonttools.readthedocs.io/en/latest/subset/index.html)
27. Our own test, December 2026, on a Mac. The Arabic word أخبار was 182.5px wide at a font size of 100px in Noto Sans Arabic. With `font-variant-caps: all-small-caps` it was 127.8px wide in Chrome 159 and still 182.5px in Firefox 162. The Hindi word समाचार in Noto Sans Devanagari shrank in the same way. A word in Hebrew, Thai, Chinese and Japanese gave the same result. With `font-synthesis-small-caps: none`, or with `small-caps` as the value, all the words kept their size. In January 2027, at 16px, words in 16 languages without letter case, such as Persian and Khmer, shrank in Chrome 159 only. The rule with `:lang(th)` kept the Thai word at its size
28. "when a user agent simulates small capitals, it must not attempt to simulate alternates for codepoints which are considered caseless" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.6 Capitalization: the font-variant-caps property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-caps-prop)
29. "languages that use the Arabic script expect connected letters to remain visually connected, as in the following example. Applying letter spacing may lead to the text looking broken" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
30. "The top bar is broken in letter spacing and the space letter is added between orthographic syllable", "Letter spacing in Indian Languages is used . In some of the languages like Bengali it is more prevalent" and "In Hindi, which is the largest speaking language in India the character spacing is sometimes used" - Indic Layout Requirements, W3C Working Draft, 6. Letter Spacing [https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing](https://www.w3.org/TR/2020/WD-ilreq-20200529/#h_letter_spacing)
31. "The :lang() CSS pseudo-class matches elements based on the language they are determined to be in" - :lang(), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:lang](https://developer.mozilla.org/en-US/docs/Web/CSS/:lang). In our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, `.label:lang(ar)` worked with `lang` on the label and with `lang` on the element around it. `:lang(ar) .label` did nothing when `lang` was only on the label. In January 2027, the two rules set both properties back for `ar`, `fa`, `hi` and `ur`, only the small caps for `th`, and nothing for `en`. `:lang(zh)` set the small caps back for `zh` and for `zh-Hans`. With Thai and Chinese in the second rule too, their letter spacing was zero
32. "compared to the other characters in the font, the fake small caps that result are too tall, and their vertical strokes are too light" - Small caps, Butterick's Practical Typography [https://practicaltypography.com/small-caps.html](https://practicaltypography.com/small-caps.html)
