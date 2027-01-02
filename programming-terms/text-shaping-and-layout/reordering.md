---
term: Reordering
slug: reordering
aliases:
  - glyph reordering
  - character reordering
keywords:
  - glyph reordering
  - character reordering
level: advanced
depth: deep
summary: >-
  Reordering is a step in displaying text in which software shows some symbols
  in a different order from the order they are stored in.
related:
  - matra
  - reph
  - stacking-script
  - complex-text-layout
  - bidirectional-text
  - text-shaping
child_of: text-shaping
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Reordering

## Definition

Reordering is a step in displaying text in which software shows some symbols in a different order from the order they are stored in.<sup>1</sup>

For example, the Hindi word किताब ("book") is stored with the consonant क (k) first, and then a [mark](../../language-terms/writing-systems-and-scripts/mark.md) for the vowel "i". The mark has to appear on the left of the consonant.<sup>2</sup> A mark is a [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) that is added to another symbol. Here is the word when it is correct, and in two ways when it is not. The rings show the mark:

<figure><img src="../../.gitbook/assets/reordering-three-cases.png" alt="The Hindi word किताब three times. Correct: a tall mark with a hook stands on the left of the first consonant. The tool does not reorder: the same mark stands on the right of the first consonant. No consonant before it: the mark stands at the start, on a small circle of dots, and the consonant follows. An orange ring is around the mark in the two wrong words."><figcaption><p>The same word in Noto Sans Devanagari. Left: Chrome 159. Middle: Pillow 11.3, a tool that writes text into images, with a setting that does not reorder. Right: Chrome 159, with the mark stored before the consonant. December 2026.</p></figcaption></figure>

Reordering is one part of [text shaping](text-shaping.md). Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes. A [shaping engine](shaping-engine.md), the software that does this job, does the reordering by its own rules for the [scripts](../../language-terms/writing-systems-and-scripts/script.md) that need it.<sup>3</sup> The font is not meant to do it: people who make [OpenType](../fonts/opentype.md) fonts for Devanagari are told to leave it out.<sup>4</sup> OpenType is the most common kind of font.

The stored order is usually the order in which people type and speak.<sup>5</sup> So when somebody types किताब, क appears first, and then the mark appears on its left. Nothing has gone wrong. A vowel mark in Hindi is called a [matra](../../language-terms/writing-systems-and-scripts/matra.md), and some people say vowel sign.<sup>6</sup>

Whether a script reorders has to be checked one script at a time. This glossary does not cover every script, so here are four cases to start with. Select a linked term to go to its glossary page.

| Script | What is stored | What appears | Is anything reordered? |
| --- | --- | --- | --- |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) | The consonant क, then the vowel mark for "i" | कि | Yes. This vowel mark is the only one in modern Devanagari that is written on the left<sup>7</sup> |
| Devanagari | The consonants क, र and म, with a [virama](../../language-terms/writing-systems-and-scripts/virama.md) after र. A consonant has a vowel of its own, usually "a", and this mark removes it | कर्म | Yes. The consonant र is stored before म, and appears as a small hook above म, called a [reph](../../language-terms/writing-systems-and-scripts/reph.md)<sup>8</sup> <sup>9</sup> |
| [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md) | The consonant க, then the vowel mark for "e" | கெ | Yes. The vowel mark appears on the left<sup>10</sup> |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) | The vowel symbol ไ, then the consonant ก | ไก | No. A vowel on the left is also typed and stored first<sup>11</sup> |

These scripts are related, and they still differ. Telugu and Kannada, two more relatives, have no vowel mark on the left at all.<sup>12</sup> So do not take the rule of one script for another.

A line that mixes [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) with English is put in order too. That is another job, for [bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md). It moves whole parts of a line. HarfBuzz, a widely used shaping engine, expects other software to do that first.<sup>13</sup> The two jobs are separate,<sup>14</sup> so test both.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), reordering is part of the software that shows your text, and is related to the scripts of your [languages](../../language-terms/linguistics/language.md) and to the [components](../../design-terms/component.md) that cut a text into pieces. It matters because a mark can look out of place and be right, and a repair in the wrong spot breaks the word. So your team has to decide what to change when a mark looks out of place: nothing, the software or the text. Then people read the word that was written.

Say your product is in Hindi. A tester who does not read Hindi reports a label: "This mark is in the wrong place." Nobody can tell that from the look alone. Hindi has other tall marks, which belong on the right, and in some words the mark for "i" stands in the middle. So compare first:

1. The developer copies the stored text of the label, and puts it on a plain test page twice, each time in one piece. The first line has the font of the label. Another font can place the mark in another spot.<sup>15</sup> The second line has [Noto Sans Devanagari](../fonts/noto-fonts.md), and is only there to look for a circle. The developer checks that both fonts have loaded, and that the first line uses the same font file as the label. A font that is installed on the computer can stand in for a file. Step 2 on the page about [GSUB](../fonts/gsub.md#why-it-matters-in-design-systems) says how to see that.
2. The designer opens this page in Firefox. It reordered our test words correctly,<sup>16</sup> and it also shows when a font lacks the mark, which Chrome can hide.<sup>17</sup>
3. The designer puts the label and the page side by side, in large type, and takes the first row of this table that fits. For a PDF, an image or a video, use a screenshot of the finished file as the label. In step 1, take the text and the font from the person who made the file, because text copied out of a PDF can come out wrong.

| What you see | What it means | Who does what |
| --- | --- | --- |
| A circle of dots in the line in Noto Sans Devanagari | The stored text has no consonant before the mark<sup>18</sup> | See below |
| A circle in the first line, and none in the Noto line. The label may have one or not | The font of the label has no shape for the mark<sup>17</sup> | The designer chooses another [font](../fonts/font.md), or the developer loads the whole file |
| A circle only in the label | The label shows the word in pieces, and one piece starts with the mark.<sup>19</sup> It can be a style on one letter, or a heading that appears piece by piece | The developer keeps the word in one piece, or at least each mark with its consonant. The page on text shaping says which styles are safe |
| No circle, but the mark stands on one side of its letter in the label, and on the other side in the first line | The software usually did not reorder. The stored text is not the cause, and the font is not either, because in step 1 the developer made sure that the label and the first line use the same font file | Do not touch the text. **A PDF, an image or a video:** its maker first makes it again, because it can show an older text. **Your own product:** the developer first checks that the word is in one piece, and then repairs the software. **A tool that you bought:** report it to its makers |
| No circle, and the label looks like the first line | The software is right. The text can still be wrong | Somebody who reads Hindi, such as your translator, says whether the word is right. If it is, nobody changes anything |

Look for the circle in Noto Sans Devanagari, because some fonts have no circle. In our test with such a font, a mark that was typed first looked right.<sup>20</sup>

A circle in that line has two common causes:

* **The text was cut.** Say a long message is divided into two, and the cut falls between क and its mark. The first part ends in a plain क, and the second part starts with the mark, on a circle. The developer changes the rule: cut between [grapheme clusters](../text-in-software/grapheme-cluster.md), roughly what a reader counts as one character. Then the mark stays with its consonant. If another company's service cuts the message, report it there.
* **Somebody typed the mark too early,** because it appears before its consonant. Then the stored text is wrong. A person who reads the language types the word again: first the consonant, or all the consonants that merge, and then the mark.

### Common mistake

**Changing the text when the tool is wrong.** Say a tool does not reorder, and somebody moves the mark in the text until it looks right there. Now the stored text is wrong, and tools that do reorder show it. At the start of a word, the mark usually stands on a circle of dots. Inside a word, it usually goes to the letter before it, and that is hard to notice. For example, सचिव ("secretary") becomes सिचव, with no circle and no error.<sup>21</sup> A search for सचिव does not find the wrong word. Repair the tool, and leave the text as it is.

### In practice

* **Ask the developer how text is cut, in each component that shortens or divides it.** The designer names the unit in the specification: "cut between grapheme clusters". The page on [UTF-16](../text-in-software/utf-16.md) shows how to see a wrong cut in a preview. If the browser cuts by width, the page on [truncation](../internationalization-and-localization/truncation.md) says what to do. The page on grapheme clusters has tests for a counter and for a limit. The rule does not protect every shape: the Tamil shape க்ஷ counts as two clusters, so a cut can still split it.<sup>22</sup>
* **Test a word that reorders in each tool.** हिन्दी has a vowel mark on the left, and मार्च ("March") has a reph. The page on shaping engines has a picture of both, right and wrong. Ask somebody who reads the language whether every symbol is where it belongs.

***

## References

**Parent:** [Text shaping](text-shaping.md)

### Related terms and mentions

<details>

<summary>To check a script: does it reorder? (9)</summary>

* [Complex text layout](complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Not all of them reorder: Thai almost never does
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): yes. The vowel mark for "i" is stored after its consonant and appears on its left
* [Language](../../language-terms/linguistics/language.md): check the script that each of your languages is written in, because the script decides whether symbols are reordered
* [Matra](../../language-terms/writing-systems-and-scripts/matra.md): a vowel mark. In Devanagari and Tamil, some are typed after the consonant and appear before it
* [Reph](../../language-terms/writing-systems-and-scripts/reph.md): a small hook for the consonant ra in Devanagari. The ra is stored before the consonant that the hook sits on
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Check each one, because related scripts can work differently
* [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md): how the symbols of a script behave. The rule belongs to the script, and reordering is how software follows it
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): yes. Some vowel marks appear on the left of their consonant
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): almost never. A vowel on the left is typed and stored first, so the order on screen already matches the stored order

</details>

<details>

<summary>To fix a mark on the wrong side: what do you change? (7)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. When the tool is the cause, leave the stored order as it is, because moving a mark breaks the word in tools that shape text
* [Design system](../../design-terms/design-system.md): write down who repairs what: the developer or the maker of a tool the software, and a reader of the language the text
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. The instructions in a Devanagari font expect glyphs that software has already put in order
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. A vowel mark that appears before its consonant can be correct, so ask a reader before you change anything
* [OpenType](../fonts/opentype.md): the most widely used format for font files. For Devanagari, a font in this format is not meant to do the reordering
* [Shaping engine](shaping-engine.md): the software that does the reordering, by its own rules for the scripts that need it. A mark on the wrong side usually means that a tool did not do it
* [Virama](../../language-terms/writing-systems-and-scripts/virama.md): a mark that removes the vowel of a consonant. When a font shows it between two consonants, the mark for "i" stands after it, and that is the right place

</details>

<details>

<summary>To compare two fonts: which one is the cause? (3)</summary>

* [Font](../fonts/font.md): the file that holds the shapes. When the "i" in Devanagari is on the wrong side, another font will usually not move it, so look at the tool first
* [GSUB](../fonts/gsub.md): the part of a font that lists which glyphs to swap. Its page shows how to see whether a word comes from the file that you are testing
* [Noto fonts](../fonts/noto-fonts.md): a free collection of fonts for many scripts. The test uses one of them because some fonts show no circle of dots

</details>

<details>

<summary>To cut or count text: how do you keep a syllable together? (6)</summary>

* [Component](../../design-terms/component.md): a reusable part of an interface. One that divides a message can leave a vowel mark without its consonant, on a circle of dots
* [Grapheme cluster](../text-in-software/grapheme-cluster.md): roughly what a reader sees as one character. Ask for text to be cut by these, so a consonant keeps its vowel mark
* [Segmentation](../text-in-software/segmentation.md): dividing text into units, such as words. It finds the places where text can usually be cut safely
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. If you cut the last stored one from कि, the symbol on the left is the one that goes
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short so that it fits. When the browser cuts by width, it can cut inside a syllable in Devanagari, so its page says what to do there
* [UTF-16](../text-in-software/utf-16.md): a way of storing text in pieces of one size. Code that cuts by these pieces can take a vowel mark off its consonant, and its page has a test for that

</details>

<details>

<summary>To tell reordering from mixed directions: which one went wrong? (5)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): runs from right to left. When it shares a line with English, whole parts of the line are put in order, and not one symbol
* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): text with two directions in one line. Its order is worked out in another step, so test both
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): runs from right to left. A Hebrew name in an English line tests the direction, and not the reordering on this page
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): a direction of writing. Devanagari runs this way and still reorders symbols inside a syllable
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. A script that runs this way does not have to reorder symbols inside a syllable

</details>

<details>

<summary>Backlinks: 32 pages that link to Reordering</summary>

**Text shaping & layout terms (3):** [Complex text layout](complex-text-layout.md) · [Shaping engine](shaping-engine.md) · [Text shaping](text-shaping.md)

**Writing systems & script terms (25):** [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Matra](../../language-terms/writing-systems-and-scripts/matra.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Virama](../../language-terms/writing-systems-and-scripts/virama.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Font terms (3):** [Font](../fonts/font.md) · [Glyph](../fonts/glyph.md) · [GSUB](../fonts/gsub.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

</details>

### Further learning

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

## Cited sources

1. "A reordering operation moves a glyph from its original ("logical") position in the sequence to some other ("visual") position" - Shaping operations, HarfBuzz Manual [https://harfbuzz.github.io/shaping-operations.html](https://harfbuzz.github.io/shaping-operations.html)
2. "Because Devanagari and other Indic scripts have some dependent vowels that must be depicted to the left side of their consonant letter, the software that renders the Indic scripts must be able to reorder elements in mapping from the logical (character) store to the presentational (glyph) rendering" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
3. "For many of the scripts supported in Unicode, these steps involve script-specific layout rules, including complex joining, reordering, and positioning behavior. Implementing these rules is the job of the shaping engine" - Why do I need a shaping engine?, HarfBuzz Manual [https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html](https://harfbuzz.github.io/why-do-i-need-a-shaping-engine.html)
4. "OpenType fonts should not have substitutions that attempt to perform the re-ordering" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
5. Logical Order: "The order in which text is stored in the memory representation. For the most part, logical order corresponds to the typing order and the phonetic order" - Unicode Glossary [https://www.unicode.org/glossary/#logical\_order](https://www.unicode.org/glossary/#logical_order)
6. "The storage of plain text in Devanagari and all other Indic scripts generally follows phonetic order; that is, a CV syllable with a dependent vowel is always encoded as a consonant letter C followed by a vowel sign V in the memory representation" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
7. "In modern usage the Devanagari script has only one character denoting a left-side dependent vowel sign" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. "Reph - The above-base form of the letter "Ra" that is used in Devanagari when "Ra" is the first consonant in the syllable and is not the base consonant" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
9. "Reph's original position is always at the beginning of the syllable, (i.e. it is not reordered at the character reordering stage). However, it will be reordered according to the basic-forms shaping results" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
10. Of three Tamil vowel marks, U+0BC6, U+0BC7 and U+0BC8: they "are reordered in front of the consonant to which they are applied. When occurring in a syllable, these vowels are rendered to the left side of their consonant" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
11. "In the Thai encoding, the letter-sized glyphs that are placed before (left of) the base consonant letter, in full or partial representation of a vowel sign, are, in fact, encoded as separate characters that are typed and stored before the base consonant character" - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
12. "Other Indic scripts either have no such vowel signs (Telugu and Kannada) or include as many as three of these signs (Bengali/Bangla, Tamil, and Malayalam)" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
13. "Before sending your string to HarfBuzz, you may need to apply the bidi algorithm to it" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
14. "This reordering is not commonly seen in non-Indic scripts and occurs independently of any bidirectional character reordering that might be required" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
15. "if the cluster is split by a visible virama, this creates two syllables and the pre-base vowel sign appears after the last consonant with the virama" - Hindi, Devanagari orthography notes (Richard Ishida) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html). The font decides whether the virama is visible
16. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: कि, किताब, हिन्दी, सचिव, मार्च and कर्म, in Noto Sans Devanagari
17. Our own test, December 2026, on a Mac, with a copy of Noto Sans Devanagari from which we took the mark ि, and Kohinoor Devanagari as the next font. Firefox 162 showed a circle of dots inside किताब, हिन्दी and सचिव. Chrome 159 took the consonant from the next font too, and showed no circle
18. "Combining marks and signs that do not occur in conjunction with a valid base are considered invalid" and "a shaping engine implementation might treat an invalid mark as a separate cluster and display the stand-alone mark positioned on some default base glyph, such as a dotted circle" - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
19. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, in Noto Sans Devanagari and Noto Sans Tamil. The circle appeared when the vowel mark was the first character of a text or a word, and when bold, a larger size, padding or a border was given to the mark alone. A single Thai or Arabic vowel mark showed no circle in Noto Sans Thai and Noto Sans Arabic
20. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with a copy of Noto Sans Devanagari without the dotted circle (U+25CC): किताब with the mark stored first looked like the correct word
21. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: with the vowel mark stored before च, सचिव is shown as सिचव. In the same way, the mark went to the letter before it in राशि, अधिक and शक्ति. It stood on a circle at the start of किताब and क्षितिज, and when it was stored between the two consonants that merge in शक्ति
22. "Do not break within certain combinations with Indic_Conjunct_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 49, rule GB9c [https://www.unicode.org/reports/tr29/tr29-49.html](https://www.unicode.org/reports/tr29/tr29-49.html). The list is in the Unicode data, where a script is covered if its vowel-cancelling mark is marked Linker: "094D ; InCB; Linker # Mn DEVANAGARI SIGN VIRAMA" but "0BCD ; InCB; Extend # Mn TAMIL SIGN VIRAMA" - DerivedCoreProperties, Version 18.0.0 [https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt](https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt)
