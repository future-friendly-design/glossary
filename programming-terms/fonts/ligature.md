---
term: Ligature
slug: ligature
aliases: []
level: foundational
depth: deep
summary: >-
  A ligature is a single glyph, a shape in a font, that stands for two or more
  characters at once.
related:
  - glyph
  - gsub
  - opentype-features
  - conjunct
child_of: glyph
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-ligatures (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures
    type: code
  - title: Use OpenType features (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features
    type: design-tool
  - title: 'Unicode Glossary: Ligature'
    url: https://www.unicode.org/glossary/#ligature
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Ligature

## Definition

A ligature is a single glyph, a shape in a font, that stands for two or more characters at once.<sup>1</sup>

For example, here are three texts with their ligatures and without them:

<figure><img src="../../.gitbook/assets/ligature-three-kinds.png" alt="Three texts, each shown twice. In the word office, the two f and the i are one connected shape, and then three separate letters. In the Arabic word سلام, two letters cross in one shape, and then stand side by side as two upright strokes. In a line of code, an equals sign with a slash through it stands between a and b, and then an exclamation mark and an equals sign."><figcaption><p>From top to bottom: an English word in Newsreader, the Arabic word سلام ("peace") in Noto Sans Arabic, and a line of code in Fragment Mono. For the Arabic word on the right, we took the ligature out of a copy of the font. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

In the word "office", the ligature is a style choice.<sup>2</sup> In Arabic, the letters ل (lam) and ا (alef) are written as one shape, لا, in almost every style, so the word looks wrong without it.<sup>3</sup> In the line of code, somebody typed `!` and `=`, which often means "is not equal to". The font shows them as one sign.

A ligature changes what people see, and not what is stored. The text still holds two or more [characters](../text-in-software/character.md).<sup>4</sup> A [shaping engine](../text-shaping-and-layout/shaping-engine.md), a part of the software, makes the change while it shows the text. This step is called [text shaping](../text-shaping-and-layout/text-shaping.md). The [font](font.md) has to hold the merged [glyph](glyph.md), and an instruction that says when to use it.<sup>5</sup> These instructions are in a part of the font called [GSUB](gsub.md).

These are the most common kinds. The short names are [OpenType features](opentype-features.md), names for groups of instructions in a font:

| Kind | Example | Before you change anything | Can you change it? |
| --- | --- | --- | --- |
| Required, `rlig` | The letters ل and ا become لا | On | Leave it on. Tools are told not to offer a switch<sup>6</sup> |
| Standard, `liga` | "f" and "i" become one "fi" | On, in a font that has it | You can switch it off<sup>7</sup> |
| Discretionary, `dlig`, which means that you choose | "c" and "t" become one "ct" | Off | You can switch it on<sup>8</sup> |
| Code signs, in fonts for code | `!=` becomes one sign | On in some fonts, off in others<sup>9</sup> | You can switch it off. It can be in `liga`, or in `calt`, contextual alternates: shapes that change because of their neighbours |

The [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) uses only a few ligatures today, and some other [scripts](../../language-terms/writing-systems-and-scripts/script.md) can use many, depending on the font and the style.<sup>10</sup> A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the script of Hindi, the consonants क and ष can merge into क्ष. Joined consonants like these are called a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md).<sup>11</sup> Not every conjunct is one glyph: in हिन्दी ("Hindi"), many fonts only take the upright line off the न.

Four details are easy to miss:

* **Letters that connect are not always a ligature.** In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), most letters of a word connect, which is called [joining](../../language-terms/writing-systems-and-scripts/joining.md). Each letter can still have a glyph of its own.
* **Not every لا is a single glyph.** [Noto Sans Arabic](noto-fonts.md) makes it from two glyphs, drawn only for this pair.<sup>12</sup> So it is not a ligature there in the strict sense. But readers need the shape just as much, so people call it a ligature too.
* **Some icon fonts use ligatures.** The code holds a name, such as `home`, and the font shows an icon in its place.<sup>13</sup>
* **A few are one stored character.** Examples are ﬁ, which can stand in place of "f" and "i", and the [Armenian](../../language-terms/writing-systems-and-scripts/armenian-script.md) և. In French, œ is part of the spelling, although its official name has the word ligature. Switching ligatures off changes none of these,<sup>14</sup> and a search for "fi" can miss the ﬁ: see [Normalization](../text-in-software/normalization.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a ligature is part of [typography](../../terms/typography.md), and is related to your fonts, to [letter spacing](../../design-terms/typography/letter-spacing.md) and to the scripts of your languages. It matters because one setting for ligatures can suit one text and spoil another. So your team has to decide which text keeps its ligatures, and where they are switched off. Then people can read each text as it was meant.

Say a designer spaces out an English heading with the word "Office". In Figma, a design tool, the new space can be missing after each "f", until somebody switches off the ligatures.<sup>15</sup> On a web page, the browser separates the letters by itself, because letter spacing switches off ligatures that are only a style choice.<sup>16</sup> So the design and the finished page can look different.

This is a plan to start from:

| Text | Ligatures | Who does what |
| --- | --- | --- |
| Paragraphs and headings | Keep what the font does | Nobody has to do anything |
| A heading in English with added letter spacing | Off | The designer switches off Ligatures in the Figma [text style](../../design-terms/design-systems/text-style.md), the saved settings for this heading: type settings, Details tab, Letterforms.<sup>17</sup> Browsers switch them off by themselves |
| Code samples | Off | In the [CSS](../css.md), the code that styles web pages, the developer writes `font-variant-ligatures: none;` in the rule that sets the font of the code, below the font. A part inside with a `font` of its own needs the line too.<sup>18</sup> The designer switches off Ligatures and Contextual Alternates in Figma |
| A heading with a curve that you do not want, such as the one in "ct" | Discretionary ones off | The designer switches off Rare Ligatures, Figma's name for this kind, under Letterforms too.<sup>17</sup> The developer takes out the CSS that asks for them, `discretionary-ligatures` or `"dlig"` |
| Arabic, Hindi and other text that needs them | Always on, in headings too | Nobody adds letter spacing to text in the Arabic script, not even in a heading.<sup>19</sup> Persian and Urdu use this script too. Start at zero for Hindi too, as the page on [letter spacing](../../design-terms/typography/letter-spacing.md#definition) says. `font-variant-ligatures: none` does not touch required ligatures<sup>20</sup> |
| Icons that are made with ligatures | On, with no letter spacing | The developer opens a page with icons after each change. If people see nothing, or a word such as `home`, in place of an icon, the developer finds the cause. Often the icon font did not load, or a rule for text has reached the icon<sup>21</sup> |

**Why off in code?** A person who learns to write code has to see which keys to press. And ≠ is also a character of its own, so a reader can take one for the other. Butterick's Practical Typography, a style guide, says to skip ligatures in code that other people will read.<sup>22</sup> Some people also listen to a page, with a screen reader. In our test, Chrome gave such tools the two signs that were typed.<sup>23</sup>

Then the designer looks at the finished page. In the spaced heading, the gaps are even. If "ffi" is still one shape, the developer looks for a line that asks for `liga`, and takes it out. In the heading that had a curve between two letters, the curve is gone. If it stays, and nothing in the CSS asks for it, the font usually holds it in `liga` or `calt`. Put your own font file in [the test below](#try-it-in-a-free-font), type the word, and click the button beside `liga` until it says "Off". If the curve stays, do the same with `calt`. For `liga`, the designer switches off Ligatures in Figma, and the developer writes `h1:lang(en) { font-variant-ligatures: no-common-ligatures; }` for headings in English. This works only on text with an English [language tag](../internationalization-and-localization/language-tag.md). Pairs such as "fi" come apart too. For `calt`, it is Contextual Alternates, and `no-contextual`. The developer does this only for a language that shows the curve.<sup>24</sup> If neither button helps, try the one beside `clig`, and use the CSS line for `liga` if it helps. If no button helps, choose another font for the heading. In the code, `!` and `=` are two signs. In an Arabic word such as سلام, the letters ل and ا are still one shape. You may not see letter spacing in Arabic on the page, so the developer looks for it in the code, and takes it out.

### Common mistake

**Treating ligatures as one switch.** Somebody who writes "ligatures off" in a guideline is usually thinking of English. Write a rule for each kind of text, as in [the plan above](#why-it-matters-in-design-systems). The CSS value `none` changed nothing in Arabic in our test, but a feature tag can still break it: `font-feature-settings: "rlig" 0` took the shape لا apart.<sup>25</sup>

### In practice

* **Test the required ligature لا inside a word.** Set the letter spacing to zero, and copy سلام into each tool and each font that you use. The designer compares it with the picture at the top, and somebody who reads the language says whether the word is right. If ل and ا are two upright strokes that connect at the bottom, there are two usual causes:
  * The font shows two strokes, and a few modern fonts do so on purpose.<sup>26</sup> If the reader says that the word is wrong, choose another font.
  * A line of CSS has switched the shape off. The developer takes it out.

  If they do not connect at all, the font or the tool does not join the letters. In all these cases, the page on [GSUB](gsub.md#why-it-matters-in-design-systems) shows how to find the cause, and how to see that the word comes from your font.

#### Try it in a free font

[Alegreya](https://fonts.google.com/specimen/Alegreya) is a free font with two of the kinds in the table, `liga` and `dlig`. The preview on its page cannot switch them, so try this:<sup>27</sup>

1. On that page, select "Get font". If a tip opens, select "Get font" again. Then select "Download all", and open the zip file.
2. Drag `Alegreya-VariableFont_wght.ttf`, and not the file with Italic in its name, onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Tester", select the text, and type The act in its place. The "T" and the "h" are one shape already.
4. Select the button beside `dlig`, and a curve connects the "c" and the "t". Select it again, so that it says "Off", and the curve is gone. Then select the button beside `liga` until it says "Off", and the "T" and the "h" come apart.

Ask a developer for your own font file, and test it in the same way, with words from your product. The first click on a button gives "On", the second "Off", and the third "Default" again.

***

## References

**Parent:** [Glyph](glyph.md)

### Related terms and mentions

<details>

<summary>To write a rule about ligatures: may you switch them off? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): lam and alef appear as one shape in almost every style, so a rule such as "ligatures off" must not touch them
* [CSS](../css.md): the code that styles web pages. Even `font-variant-ligatures: none` leaves the required ligatures in place
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): consonants with no vowel between them can merge. A rule made for English ligatures does not fit them
* [Language tag](../internationalization-and-localization/language-tag.md): a short code for the language of a text, such as `en`. A rule for one language works only where the tag is right
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): it has only a few ligatures today. One such as "fi" is a style choice, and nothing breaks without it
* [Letter spacing](../../design-terms/typography/letter-spacing.md): a change to the space between all the characters. When it is not zero, browsers are told to leave out the optional ligatures, so "fi" comes apart on purpose
* [OpenType features](opentype-features.md): named instructions in a font. `rlig` is for required ligatures, `liga` for standard ones and `dlig` for ones that start switched off
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The script decides whether a ligature is needed or only looks nice

</details>

<details>

<summary>To find out why one is missing: is it the font or the tool? (7)</summary>

* [Font](font.md): the file that holds the shapes. It needs the merged shape and an instruction for when to use it, so a new font can lose a ligature
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. If the swap is not listed there, the font is the cause
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Its Arabic font draws لا with two glyphs, so a count of glyphs does not show whether the shape is right
* [OpenType](opentype.md): the most widely used format for font files. It has a place for ligatures, and a font has only the ones its maker put in
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that makes the swap. If the font has a required ligature and it does not appear, look for a line of CSS that switches it off, and then try another tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. A tool that skips it shows lam and alef as two shapes
* [Virama](../../language-terms/writing-systems-and-scripts/virama.md): a mark that removes a vowel. Between two consonants of Devanagari it asks software to merge them, so check that it is in the text

</details>

<details>

<summary>To name what you see: is it a ligature or something else? (6)</summary>

* [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md): its և looks like a ligature and is one stored character, so switching ligatures off does not take it apart
* [Character](../text-in-software/character.md): one unit of text, such as a letter. A ligature still counts as two or more of them in the stored text
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): two or more consonants that join, in scripts such as Devanagari. Often they become one glyph, and sometimes the first one only loses its upright line
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect and each keep a glyph of their own. In a ligature, one glyph takes the place of several
* [Normalization](../text-in-software/normalization.md): turning text into one agreed form. One of the forms turns the single character ﬁ into "f" and "i", which helps a search
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A ligature is one shape made for two or more of them

</details>

<details>

<summary>To plan your text styles: which text keeps its ligatures? (4)</summary>

* [Design system](../../design-terms/design-system.md): write one rule for each kind of text, such as headings, code and Arabic, and not one switch for all
* [Language](../../language-terms/linguistics/language.md): a ligature can be a detail in one language and needed in another, so ask somebody who reads it
* [Text style](../../design-terms/design-systems/text-style.md): text settings with one name. Switch ligatures off in the style and not in one heading, so the next heading has them off too
* [Typography](../../terms/typography.md): the work of deciding how written text looks. Ligatures can help a paragraph and get in the way in code

</details>

<details>

<summary>Backlinks: 20 pages that link to Ligature</summary>

**Font terms (3):** [Glyph](glyph.md) · [GSUB](gsub.md) · [OpenType features](opentype-features.md)

**Writing systems & script terms (11):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (2):** [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Tracking](../../design-terms/typography/tracking.md)

**Text shaping & layout terms (2):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Normalization](../text-in-software/normalization.md) · [Surrogate pair](../text-in-software/surrogate-pair.md)

</details>

### Further learning

* Code & specs: [font-variant-ligatures (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures)
* Design tools: [Use OpenType features (Figma Learn)](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
* Foundations: [Unicode Glossary: Ligature](https://www.unicode.org/glossary/#ligature)

## Cited sources

1. "A glyph representing a combination of two or more characters" - Unicode Glossary: Ligature [https://www.unicode.org/glossary/#ligature](https://www.unicode.org/glossary/#ligature)
2. "While ligatures like "ﬁ" are optional typographic refinements, some languages require certain substitutions to be made in order to display text correctly" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
3. "Almost all the writing styles of the Arabic script use a special shape when the letters lam and alef are joined", and "Ignoring this ligature, as shown in Figure 24, leads to incorrectly rendered text" - Text Layout Requirements for the Arabic Script (ALREQ), W3C [https://www.w3.org/TR/alreq/](https://www.w3.org/TR/alreq/)
4. "Sequences such as “fi” may be displayed with two independent glyphs or with a ligature glyph" - The Unicode Standard, Version 18.0, Chapter 2: General Structure [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
5. "A lookup table for the 'liga' feature maps sequences of glyphs to corresponding ligatures" - Registered features, k-o: 'liga', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko)
6. "This feature is used for ligatures that are required for correct display of a script"; its UI suggestion is "Control of this feature should not generally be exposed to the user" - Registered features, p-t: 'rlig', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt)
7. "This feature covers the ligatures which the designer/manufacturer judges should be used in normal conditions"; its UI suggestion is that it "should be active by default" - Registered features, k-o: 'liga', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko)
8. "This feature covers those ligatures which may be used for special effect, at the user’s preference"; its UI suggestion is "This feature should be off by default" - Registered features, a-e: 'dlig', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae)
9. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac. By itself, `!=` became one sign in Fragment Mono, through `calt`, and in Monaspace Neon, through `liga`. In Spline Sans Mono it did so only with `dlig` switched on
10. "In the Latin script, there are only a few in modern use, such as the ligatures between “f” and “i” or “f” and “l”. Other scripts make use of many ligatures, depending on the font and style" - Unicode Glossary: Ligature [https://www.unicode.org/glossary/#ligature](https://www.unicode.org/glossary/#ligature)
11. "Consonant conjuncts (aka 'conjuncts') - Ligatures of two or more consonants" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
12. Our own test, December 2026: the glyphs that HarfBuzz, a shaping engine, chose for سلام. Noto Sans Arabic gave one glyph for ل and one for ا, both made only for this pair. Arial, Tahoma and Geeza Pro gave one glyph for the two
13. "This example uses a typographic feature called ligatures, which allows rendering of an icon glyph simply by using its textual name" - Material Icons Guide, Google Fonts [https://developers.google.com/fonts/docs/material_icons](https://developers.google.com/fonts/docs/material_icons)
14. "LATIN SMALL LIGATURE OE", with "French" in the note below it - NamesList.txt, Unicode Character Database, version 18.0 [https://www.unicode.org/Public/18.0.0/ucd/NamesList.txt](https://www.unicode.org/Public/18.0.0/ucd/NamesList.txt). Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, in EB Garamond: with `font-variant-ligatures: none`, "cœur" and a word with the character ﬁ kept their width, and an ordinary "fi" came apart. Looking for "fi" on a page with only the ﬁ, by code, Chrome found it and Firefox did not
15. "when I type the word “Office”, the letter spacing is not showing the way I set after each lowercase “f”", and "Turning the ligatures off fixed the problem!" - two posts in the Figma Forum, 15 April 2025 [https://forum.figma.com/report-a-problem-6/can-t-adjust-letter-spacing-between-2-lowercase-f-39560](https://forum.figma.com/report-a-problem-6/can-t-adjust-letter-spacing-between-2-lowercase-f-39560). We did not try it in Figma ourselves
16. "When the effective spacing between two characters is not zero (due to either justification or a non-zero value of letter-spacing), user agents should not apply optional ligatures, i.e. those that are not defined as required for fundamentally correct glyph shaping" - CSS Text Module Level 3, W3C, Tracking: the letter-spacing property [https://www.w3.org/TR/css-text-3/#letter-spacing-property](https://www.w3.org/TR/css-text-3/#letter-spacing-property). In our test in Chrome 159 and Firefox 162 on a Mac, "office" came apart in five fonts, and سلام did not change in eight. A line with `font-feature-settings: "liga"` kept "office" together
17. Letterforms include: Ligatures, Rare Ligatures, Contextual Alternates - Use OpenType features (Figma Learn), read in December 2026 [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features). Rare Ligatures is the name there for the discretionary kind. We read the page and did not try these settings
18. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, in Fragment Mono. The line worked below `font` in the same rule. When a rule with `font` came after it, or stood on a part inside the code, `!=` was one sign again, until that part had the line too
19. "Authors should avoid applying letter-spacing to cursive scripts unless they are prepared to accept non-interoperable results" - CSS Text Module Level 3, W3C, Cursive Scripts [https://www.w3.org/TR/css-text-3/#cursive-tracking](https://www.w3.org/TR/css-text-3/#cursive-tracking)
20. "Required ligatures, needed for correctly rendering complex scripts, are not affected by the settings above, including ‘none’" - CSS Fonts Module Level 3, W3C Recommendation, 6.4 Ligatures: the font-variant-ligatures property [https://www.w3.org/TR/css-fonts-3/#font-variant-ligatures-prop](https://www.w3.org/TR/css-fonts-3/#font-variant-ligatures-prop). In our test in Chrome 159 and Firefox 162 on a Mac, `none` took `!=` apart in Fragment Mono and in Monaspace Neon, and changed nothing in Arabic in eight fonts and in Hindi in three
21. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with a font in which we made "home" a standard ligature. Letter spacing, and `font-variant-ligatures: none`, both showed the word. With `font-feature-settings: "liga"` on the icon, as in Google's guide, the icon stayed
22. "So if you’re preparing your code for others to read—whether on screen or on paper—skip the ligatures" - Ligatures in programming fonts, Butterick’s Practical Typography [https://practicaltypography.com/ligatures-in-programming-fonts-hell-no.html](https://practicaltypography.com/ligatures-in-programming-fonts-hell-no.html)
23. Our own test, December 2026: the accessibility tree of Chrome 159, which screen readers use, held `a != b` for text in Fragment Mono. We did not try a screen reader
24. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with two copies of Alegreya in which we moved the curve in "ct" from `dlig` to `liga` and to `calt`. `no-discretionary-ligatures` left the curve in place. `no-common-ligatures` took it away in the first copy, and `no-contextual` in the second. In a third copy, with the curve in `clig`, `no-common-ligatures` took it away too. With `:lang(en)`, it went only in the English heading, and stayed in a French one and in one with no tag. A tag for small caps on the same heading still worked. Wakamai Fondue showed the same for both features
25. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, in Noto Sans Arabic, Arial, Tahoma and five other fonts
26. "These ligatures occur in almost all font designs, except for a few modern styles" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/). In our look at the font Cairo, December 2026, لا is one glyph, drawn as two upright strokes
27. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Alegreya, version 2.009, and Wakamai Fondue. Its page on Google Fonts has no switch for features. The licence of Alegreya is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/alegreya](https://github.com/google/fonts/tree/main/ofl/alegreya). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/)
