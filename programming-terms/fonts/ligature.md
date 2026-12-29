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
updated: 2026-12-29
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

A ligature is a single [glyph](glyph.md), a shape in a font, that stands for two or more characters at once.<sup>1</sup>

Ligatures are one of the results of [text shaping](../text-shaping-and-layout/text-shaping.md). Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes. A [shaping engine](../text-shaping-and-layout/shaping-engine.md), the software that does it, swaps the separate shapes for the single one.<sup>2</sup>

Some ligatures are a style choice, while others are part of how a [script](../../language-terms/writing-systems-and-scripts/script.md) is written, and a word looks wrong without them. For example, the [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) letters lam (ل) and alef (ا) are written together as لا, which is one shape.<sup>3</sup>

### Why it matters in design systems

Type "fi" in many fonts and look closely. The two letters appear as one merged shape. You typed two [characters](../text-in-software/character.md), and the software showed one glyph from the [font](font.md). That glyph is a ligature.<sup>4</sup>

In English this is an improvement, not a need, and nothing breaks if the two letters are shown apart.<sup>5</sup>

That is not true everywhere. The [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) has only a few ligatures in use today, and other scripts use many.<sup>6</sup> In some of them a ligature is not an improvement. It is the correct way to write.

There are three kinds you will meet most often:

| Kind                                           | Example                                              | To begin with | Can you switch it off?                                                                                      |
| ---------------------------------------------- | ---------------------------------------------------- | ------------- | ----------------------------------------------------------------------------------------------------------- |
| Required                                       | The Arabic letters lam (ل) and alef (ا) appear as لا | On            | Not with the normal controls. The script needs it, and tools are advised not to offer a switch.<sup>7</sup> |
| Standard                                       | `f` and `i` appear as one "fi" glyph                 | On            | Yes.<sup>8</sup>                                                                                            |
| Discretionary, which means left to your choice | `c` and `t` appear as one merged "ct" glyph          | Off           | Yes. You switch it on for a special effect.<sup>9</sup>                                                     |

[Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) has ligatures too. When consonants meet with no vowel between them they can merge, so the consonants क and ष, with a [virama](../../language-terms/writing-systems-and-scripts/virama.md) (the mark that removes a vowel) between them, become क्ष. A merged shape like this is called a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md).<sup>10</sup>

It helps to keep three levels apart:

* **The script** sets whether a ligature is expected. Arabic expects lam and alef to merge into one shape, in almost every style of the script.<sup>11</sup>
* **The font** has to hold the merged glyph, and an instruction that says when to use it.<sup>12</sup>
* **The software** that shapes the text, the shaping engine, has to follow that instruction.<sup>13</sup>

So when a product adds a language written in Arabic script, choose a font that has the required ligatures, and check that each tool your team uses shows them.

A ligature changes what is shown, not what is stored. The text still holds two characters, and they can be shown as two glyphs or as one.<sup>14</sup>

In design tools and in code you may see their short names, `rlig` for required, `liga` for standard and `dlig` for discretionary. Each one is a named group of instructions in the font, and these groups are called [OpenType features](opentype-features.md), after [OpenType](opentype.md), the most widely used font format.<sup>15</sup>

A ligature is also not the same as [joining](../../language-terms/writing-systems-and-scripts/joining.md). In Arabic, most letters connect to their neighbours, but each letter keeps a glyph of its own. In a ligature, two or more glyphs are replaced by one.<sup>16</sup>

### Common mistake

Treating ligatures as one switch. A type guideline that says "ligatures off" is usually thinking of English, where a ligature is a style choice. The same word also covers the lam and alef of Arabic, which is not a style choice at all. Write the rule by kind instead: standard and discretionary ligatures are yours to choose, and required ligatures are not yours to switch off. [CSS](../css.md), the code that styles web pages, already separates the two. Even the setting `font-variant-ligatures: none` leaves required ligatures in place.<sup>17</sup>

### In practice

* **Find the control before you write the rule.** On the web it is the CSS property `font-variant-ligatures`, where the value `common-ligatures` covers the standard kind.<sup>18</sup> In Figma, the Details tab of the Type menu lists Ligatures and Rare Ligatures under Letterforms.<sup>19</sup> Rare Ligatures is Figma's name for the discretionary kind.<sup>20</sup> Make the same choice in both places, so the design and the built product match.
* **Expect letter spacing to remove them.** When [letter spacing](../../design-terms/typography/letter-spacing.md) is anything other than zero, the CSS rules tell browsers not to use optional ligatures, because a merged pair cannot be spaced evenly with the letters around it.<sup>21</sup> So a heading set with wide letter spacing loses its "fi" ligature, and that is the intended result. Required ligatures are kept.
* **Test required ligatures with a real word.** With the letter spacing at zero, put a word in which alef comes directly after lam, such as سلام ("salām", "peace"), into each tool and each font your team uses, and you should see the one merged glyph, لا. If you see lam and alef as two shapes, look at whether they connect. If they connect, the font lacks the ligature, or it is one of the few modern styles without it.<sup>22</sup> If they stand apart, the tool may not be shaping the text, or the font lacks the instructions for joining too. Ask someone who reads the script to check, because a missing ligature is easy to overlook when you do not.

***

## References

**Parent:** [Glyph](glyph.md)

### Related terms and mentions

<details>

<summary>To write a rule about ligatures: may you switch them off? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): lam and alef appear as one shape in almost every style, so a rule such as "ligatures off" must not touch them
* [CSS](../css.md): the code that styles web pages. Even `font-variant-ligatures: none` leaves the required ligatures in place
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): consonants with no vowel between them can merge. A rule made for English ligatures does not fit them
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): it has only a few ligatures today. One such as "fi" is a style choice, and nothing breaks without it
* [Letter spacing](../../design-terms/typography/letter-spacing.md): a change to the space between all the characters. When it is not zero, browsers are told to leave out the optional ligatures, so "fi" comes apart on purpose
* [OpenType features](opentype-features.md): named instructions in a font. `rlig` is for required ligatures, `liga` for standard ones and `dlig` for ones that start switched off
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The script decides whether a ligature is needed or only looks nice

</details>

<details>

<summary>To find out why one is missing: is it the font or the tool? (6)</summary>

* [Font](font.md): the file that holds the shapes. It needs the merged shape and an instruction for when to use it, so a new font can lose a ligature
* [GSUB](gsub.md): the part of a font that lists which glyphs to swap. If the swap is not listed there, the font is the cause
* [OpenType](opentype.md): the most widely used format for font files. It has a place for ligatures, and a font has only the ones its maker put in
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that makes the swap. If the font has a required ligature and it does not appear, try another tool
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. A tool that skips it shows lam and alef as two shapes
* [Virama](../../language-terms/writing-systems-and-scripts/virama.md): a mark that removes a vowel. Between two consonants of Devanagari it asks software to merge them, so check that it is in the text

</details>

<details>

<summary>To name what you see: is it a ligature or something else? (3)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. A ligature still counts as two or more of them in the stored text
* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): a ligature of two or more consonants, in scripts such as Devanagari
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): letters that connect and each keep a glyph of their own. In a ligature, one glyph takes the place of several

</details>

<details>

<summary>Backlinks: 18 pages that link to Ligature</summary>

**Font terms (3):** [Glyph](glyph.md) · [GSUB](gsub.md) · [OpenType features](opentype-features.md)

**Writing systems & script terms (11):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (1):** [Tracking](../../design-terms/typography/tracking.md)

**Text shaping & layout terms (2):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Normalization](../text-in-software/normalization.md)

</details>

### Further learning

* Code & specs: [font-variant-ligatures (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures)
* Design tools: [Use OpenType features (Figma Learn)](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
* Foundations: [Unicode Glossary: Ligature](https://www.unicode.org/glossary/#ligature)

## Cited sources

1. "A glyph representing a combination of two or more characters" - Unicode Glossary: Ligature [https://www.unicode.org/glossary/#ligature](https://www.unicode.org/glossary/#ligature)
2. "correctly shaping a text run in any script may still involve Unicode normalization, ligature substitutions, mark positioning, kerning, and applying other font features" - Script-specific shaping, HarfBuzz Manual [https://harfbuzz.github.io/script-specific-shaping.html](https://harfbuzz.github.io/script-specific-shaping.html)
3. "When supported by the style of the font, lam-alef ligatures are considered obligatory" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
4. "it is common for the "f, i" letter sequence to appear in print as the single ligature glyph" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
5. "While ligatures like "ﬁ" are optional typographic refinements, some languages require certain substitutions to be made in order to display text correctly" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
6. "In the Latin script, there are only a few in modern use, such as the ligatures between “f” and “i” or “f” and “l”. Other scripts make use of many ligatures, depending on the font and style" - Unicode Glossary: Ligature [https://www.unicode.org/glossary/#ligature](https://www.unicode.org/glossary/#ligature)
7. "This feature is used for ligatures that are required for correct display of a script"; its UI suggestion is "Control of this feature should not generally be exposed to the user" - Registered features, p-t: 'rlig', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
8. "This feature covers the ligatures which the designer/manufacturer judges should be used in normal conditions"; its UI suggestion is that it "should be active by default", and "Discretionary feature: can be applied to glyph runs based on document markup, user control or other application criteria" - Registered features, k-o: 'liga', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
9. "This feature covers those ligatures which may be used for special effect, at the user’s preference"; its UI suggestion is "This feature should be off by default" - Registered features, a-e: 'dlig', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ae](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
10. "Consonant conjuncts (aka 'conjuncts') - Ligatures of two or more consonants" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
11. "The lam-alef type of ligatures are extremely common in the Arabic script. These ligatures occur in almost all font designs, except for a few modern styles" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
12. "A lookup table for the 'liga' feature maps sequences of glyphs to corresponding ligatures" - Registered features, k-o: 'liga', OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko)
13. "The GSUB table provides a way to describe such substitutions, enabling applications to apply such substitutions during text layout and rendering to achieve desired results" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
14. "Sequences such as “fi” may be displayed with two independent glyphs or with a ligature glyph" - The Unicode Standard, Version 18.0, Chapter 2: General Structure [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
15. "There are several font formats that a program might encounter, each of which has a set of standard text-shaping rules. The dominant format is OpenType" - What is HarfBuzz?, HarfBuzz Manual [https://harfbuzz.github.io/what-is-harfbuzz.html](https://harfbuzz.github.io/what-is-harfbuzz.html)
16. "When a string of glyphs can be replaced with a single ligature glyph, the first glyph is substituted with the ligature" - GSUB: Glyph Substitution Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gsub](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub)
17. "Required ligatures, needed for correctly rendering complex scripts, are not affected by the settings above, including ‘none’" - CSS Fonts Module Level 3, W3C Recommendation, 6.4 Ligatures: the font-variant-ligatures property [https://www.w3.org/TR/css-fonts-3/#font-variant-ligatures-prop](https://www.w3.org/TR/css-fonts-3/#font-variant-ligatures-prop)
18. "These values control the most common ligatures, like for fi, ffi, th, or similar. They correspond to the OpenType values liga and clig" - font-variant-ligatures (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures)
19. The Details tab of the Type menu lists Ligatures and Rare Ligatures under Letterforms - Use OpenType features (Figma Learn) [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
20. "(As an example, "discretionary ligatures" became "rare ligatures.")" - An ode to OpenType: Fall in love with the secret world of fonts, Figma blog (Marcin Wichary, 2019) [https://www.figma.com/blog/opentype-font-features/](https://www.figma.com/blog/opentype-font-features/)
21. "When the effective spacing between two characters is not zero (due to either justification or a non-zero value of letter-spacing), user agents should not apply optional ligatures, i.e. those that are not defined as required for fundamentally correct glyph shaping" - CSS Text Module Level 3, W3C, Tracking: the letter-spacing property [https://www.w3.org/TR/css-text-3/#letter-spacing-property](https://www.w3.org/TR/css-text-3/#letter-spacing-property)
22. "The lam-alef type of ligatures are extremely common in the Arabic script. These ligatures occur in almost all font designs, except for a few modern styles" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
