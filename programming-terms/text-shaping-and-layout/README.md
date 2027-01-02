# Text shaping & layout terms

## Text shaping and layout make text display correctly

In programming, there are many processes that happen under the hood to ensure text is stored and displayed properly. Text shaping and layout make sure each piece of text you see on your screen is displayed correctly for the [script](../../language-terms/writing-systems-and-scripts/script.md) and [language](../../language-terms/linguistics/language.md) it is written in. The shapes and the instructions for using them come from a [font](../fonts/font.md): see [Font terms](../fonts/) for what is inside one.

### Why it matters

Computers store text as numbers. [Unicode](../text-in-software/unicode.md) is the standard that aims to give every [character](../text-in-software/character.md) in every [script](../../language-terms/writing-systems-and-scripts/script.md) its own number.

Before that text appears on a screen, software has to pick the right shapes from a font and decide where each one goes. That step is called text shaping. When a [design system](../../design-terms/design-system.md) supports multiple languages, writing systems, and scripts, the text shaping process becomes more important.

For example, in English and many other languages that use the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), text shaping looks like it does nothing: one character comes in, one [glyph](../fonts/glyph.md) goes out, placed to the right of the last one. French is one of these languages, so a team that adds it usually has nothing to set here. It does have to plan for longer text ([text expansion](../internationalization-and-localization/text-expansion.md)), and for accents on capitals, such as É, which need room in the [line height](../../design-terms/typography/line-height.md).

For many other scripts it has much more to work out, and each script has its own mix. In [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), most [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) change shape depending on their neighbours. In [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), one [mark](../../language-terms/writing-systems-and-scripts/mark.md) can stand on top of another. In [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the script of Hindi, some consonants merge into a single form, and one vowel mark appears before the consonant it was typed after.

A tool that places glyphs without shaping them will show Arabic as separate letters and Devanagari with its vowel marks in the wrong place, using a font that is perfectly capable of doing better.

So the people who use each tool test it with real words. It is not enough that the font has the characters. The page on [shaping engines](shaping-engine.md) has words to start with, and shows what is right and what is wrong.

#### Find the page you need

| What you see, or what you want to do | Page to open |
| --- | --- |
| Arabic letters that stand apart, or run in the wrong order | [Shaping engine](shaping-engine.md) |
| A word that is right on the website, and broken in a video, an image or a PDF | [Text shaping](text-shaping.md) |
| A mark on the wrong side of its letter, or on a circle of dots | [Reordering](reordering.md) |
| A mark that hangs beside its letter, or touches it | [GPOS](../fonts/gpos.md) |
| Arabic text that starts at the left edge in Figma, Word, InDesign or another tool | [Complex text layout](complex-text-layout.md) |
| A line with Arabic and English in the wrong order | [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) |
| Letters that stay stuck together in a heading with [letter spacing](../../design-terms/typography/letter-spacing.md) | [Ligature](../fonts/ligature.md) |
| Your team wants to buy a tool, and needs to know whether it works for your languages | [Shaping engine](shaping-engine.md) |
| Empty boxes in place of text | [Tofu](../fonts/tofu.md). This is about a missing font, and not about shaping |

If this is new to you, start with [Text shaping](text-shaping.md).

***

### Terms by topic

{% hint style="info" %}
This glossary does not cover every shaping feature. Select a linked term to navigate to its glossary page to learn more.

If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}



#### The shaping step

Text shaping is the main term of this section. A shaping engine is the software that does it, and its page has questions for the seller of a tool. Complex text layout is another name for text shaping in some scripts, and its page has the settings for Figma, Word, InDesign and other tools.

[**Text shaping**](text-shaping.md)

Text shaping is the step in which software picks the right shapes from a font for a piece of text and decides where each one goes, before the text appears on a screen.

[**Shaping engine**](shaping-engine.md)

A shaping engine is the software that does text shaping: it reads a font's instructions and uses them to pick the right shapes for a piece of text and put each one in the right place.

[**Complex text layout**](complex-text-layout.md)

Complex text layout is a name for text shaping in the scripts where shaping has the most to do.

#### What shaping does to the glyphs

Shaping swaps glyphs for other glyphs, moves them relative to one another, and in some scripts changes the order they appear in. An [OpenType](../fonts/opentype.md) font, the most common kind, has a list for each of the first two jobs: GSUB for the swaps, and GPOS for the places. The shaping engine changes the order by rules of its own.

[**GSUB**](../fonts/gsub.md)

GSUB is the part of a font file that lists which glyphs to swap for other glyphs, and when.

[**GPOS**](../fonts/gpos.md)

GPOS is the part of a font file that tells software where to place each glyph in relation to the glyphs around it.

[**Ligature**](../fonts/ligature.md)

A ligature is a single glyph, a shape in a font, that stands for two or more characters at once.

[**Reordering**](reordering.md)

Reordering is a step in displaying text in which software shows some symbols in a different order from the order they are stored in.



#### Laying out the lines

Layout here means fitting the shapes into lines: which way each line runs, where a line may break, and what happens when the text does not fit. In a language such as Thai, which has no spaces between words, software first has to find the words before it can break a line. That is a job for segmentation, and its page says what to ask a developer for. The five pages below are in other sections of the glossary.

[**Bidirectional text**](../../language-terms/writing-systems-and-scripts/bidirectional-text.md)

Bidirectional text refers to both [left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md) (LTR) and [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) (RTL) text appearing in the same line.

[**Segmentation**](../text-in-software/segmentation.md)

Segmentation is the process of dividing text into meaningful units, such as sentences, words, or the units that a reader counts as one character.

[**Text direction**](../../language-terms/writing-systems-and-scripts/text-direction.md)

Text direction is a script rule that defines the intended direction of reading and writing the symbols in the script, such as left to right, right to left, or top to bottom.

[**Truncation**](../internationalization-and-localization/truncation.md)

Truncation is cutting text short so it fits the space it is given, usually with an ellipsis (…) to show that some of it is hidden.

[**Vertical text**](../../terms/vertical-text.md)

Vertical text refers to the text direction script rule that defines reading and writing the script in columns running from top to bottom.

***

### Where to go next

* Many of the instructions shaping relies on live inside the font file: see [Font terms](../fonts/).
* The characters going into shaping are covered in [Text encoding & character terms](../text-in-software/).
* Which direction a line runs, and what happens when two directions meet, is covered in [Writing systems & scripts](../../language-terms/writing-systems-and-scripts/).
