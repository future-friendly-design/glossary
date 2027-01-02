# Font terms

## Fonts provide the shapes of written content

When your [design system](../../design-terms/design-system.md) chooses a [typeface](typeface.md), it is choosing the visual identity of written content. In programming, each typeface comes as one or more font files, which software loads and then reads during [text shaping](../text-shaping-and-layout/text-shaping.md). Text needs both: the font, and a [shaping engine](../text-shaping-and-layout/shaping-engine.md), the software that uses it.

A [font](font.md) is a file that holds the shape for each [character](../text-in-software/character.md) of text, called a [glyph](glyph.md), plus instructions for how to swap and place those glyphs during the text shaping process. A font has a limited number of glyphs specific to the [script](../../language-terms/writing-systems-and-scripts/script.md) or scripts it was designed to support.

Text shaping happens before text appears on a screen: software reads the font file and picks the right shapes (glyphs) for each character of text and decides where they go. When the text contains a character the font doesn’t have a glyph for, the software either borrows a shape from another font, called a [fallback font](fallback-font.md), or shows an empty box, called [tofu](tofu.md).

### Why it matters

Choosing fonts for a multilingual product needs to be done with care. A font that looks right in the English [brand](../../design-terms/design-tokens/brand.md) deck may have no [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) glyphs which means you need to choose a fallback font.

#### Example

Set a page in a font made only for the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), then show an Amharic name in it. The name does not appear in the style you chose. It appears as empty boxes, or in whatever unrelated font the operating system finds first. Neither outcome is a type decision anyone made on purpose.

#### Find the page you need

| What you see, or what you want to do | Page to open |
| --- | --- |
| Empty boxes in place of text | [Tofu](tofu.md). If the boxes are only on old phones, open [Unicode Standard](../text-in-software/unicode-standard.md) too |
| Some characters, or one language, in another style than the rest | [Fallback font](fallback-font.md) |
| A bold that looks smeared, or dots that run together | [Faux bold](faux-bold.md) |
| Slanted text in a language whose script has no italic | [Faux italic](faux-italic.md) |
| Medium, the weight between regular and bold, that looks like regular | [Font weight](font-weight.md) |
| Prices that do not line up in a column | [Figure styles](../../design-terms/typography/figure-styles.md) |
| A word that is right on the website, and broken in a video, an image or a PDF | [Text shaping](../text-shaping-and-layout/text-shaping.md). [OpenType](opentype.md) has the case of a certificate |
| Letters that stand apart everywhere, and should connect | [Shaping engine](../text-shaping-and-layout/shaping-engine.md) |
| A mark, such as an accent, that hangs beside its letter, or touches it | [GPOS](gpos.md) |
| A mark on the wrong side of its letter, or on a circle of dots | [Reordering](../text-shaping-and-layout/reordering.md) |
| Arabic text that starts at the wrong side | [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) |
| A reader says that one character has the wrong shape | [Glyph](glyph.md) |
| A reader says: "These are not our letters" | [SIL fonts](sil.md) |
| A label that moved when the font changed | [Ascent and descent](ascent-and-descent.md) |
| Pages that load slowly because of their fonts | [Font subsetting](font-subsetting.md), and [Variable font](variable-font.md) |
| You look for a font for a language or its script | [Noto fonts](noto-fonts.md), then [SIL fonts](sil.md) |
| You want to know whether you may use a font on a website or in an app | [Font](font.md) says who checks this. [SIL fonts](sil.md) has a table for one licence that many free fonts have |

#### When you add a language

First find somebody who reads the language, such as your translator, because most steps need this person. Ask which script their readers use, and which kind of it, such as Simplified or Traditional Chinese. Then follow these steps.

1. **[Font coverage](font-coverage.md).** The designer checks whether your font has the characters of each language.
2. **[Typeface](typeface.md).** The designer shows your font to the reader. If it lacks characters, or its shapes look wrong to the reader, they choose another typeface together. A new typeface needs step 1 again. The designer also lists the weights that it has ([Font weight](font-weight.md)).
3. **[Font](font.md).** If you chose a new font, the person who gets the new files reads in the licence whether you may use the font on your website, in your app and in your design tool.
4. **[Text shaping](../text-shaping-and-layout/text-shaping.md).** The designer lists the other tools that show your text, such as the ones that make PDF files and videos. The people who use them test each one now, because it takes time to find another tool.
5. **[GSUB](gsub.md) and [GPOS](gpos.md).** The designer and the reader test the font with real words. The developer loads the font on a test page and in a test version of the app, puts the words there, and checks which font was used. For Chinese, Japanese and Korean, use the test page and the questions on [Glyph](glyph.md) in place of these two pages, because each of these languages can need other shapes for the same character. If a word is wrong and the font is the cause, go back to step 2.
6. **[Variable font](variable-font.md) and [Fallback font](fallback-font.md).** The developer and the designer choose which files to load. Then the developer loads them in the product, and writes the list of fonts for each language.
7. **[Faux bold](faux-bold.md) and [Faux italic](faux-italic.md).** The designer and the developer look for faked styles. Then they decide with the reader how this language shows titles and [emphasis](../../design-terms/design-tokens/emphasis.md), and look for faked styles again.
8. **[Font subsetting](font-subsetting.md).** For a website, the developer asks of each font: is it already cut down, or in slices (several small files)? Fonts from Google's server and from the [Fontsource](https://fontsource.org/) packages are. These lack [small caps](../../design-terms/typography/small-caps.md) and other extra shapes, and for Chinese and Korean also many rare characters, so if you need those, start from the whole font. A file that you downloaded from its makers, or from Google Fonts, is usually whole. If a font is whole, or nobody knows, take the steps on [Font subsetting](font-subsetting.md), which uses slices for Chinese, Japanese and Korean. Then the reader looks at the words of step 5 again. If no font is whole, this step is done: a font for Arabic or Hindi may stay larger than the one for English.
9. **[Ascent and descent](ascent-and-descent.md) and [Tofu](tofu.md).** The designer looks at the finished screens with the reader. Does the text fit its line and its button, and is there no empty box?

If you add several languages, do step 1 for all of them together, steps 2 to 7 for one language at a time, and steps 8 and 9 for all of them at the end. If two languages use the same font, you read its licence only once.

Fonts are only one part of the work. [Trace a language's requirements](../../language-terms/linguistics/language.md#trace-a-languages-requirements) goes through the other parts, such as the direction of the text and the way dates are written.

***

### Terms by topic

{% hint style="info" %}
This glossary does not cover every font format, feature, and control. Select a linked term to navigate to its glossary page to learn more.

If there is a term you would like to see added, head to the [contributing page](../../CONTRIBUTING.md).
{% endhint %}



#### The font and its design

Font is the main term of this section. The other pages are about what a font holds, what happens when something is missing in it, and where fonts come from.

Typeface and font are used interchangeably in conversation, but they mean different things in a spec, a licence and a build. A typeface is the design. A font is the file that holds it, as a set of glyphs.

[**Typeface**](typeface.md)

A typeface is the design of symbols and marks that makes the script in a writing system look and feel cohesive.

[**Font**](font.md)

A font is a file that holds the shapes software uses to show text.

[**Glyph**](glyph.md)

A glyph is a visual shape that a font holds for one or more characters.

[**Ascent and descent**](ascent-and-descent.md)

Ascent and descent are two measurements in a font that tell software how much room to leave above and below the baseline.

[**Font weight**](font-weight.md)

Font weight is how thick the strokes of a font are, from very thin to very heavy.

[**Variable font**](variable-font.md)

A variable font is a kind of font file that holds a range of styles of a typeface, such as its weights, in a single file.

One more term shares the word "script" without sharing the meaning. A script typeface is a style of typeface that imitates handwriting; a [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). In programming, a [script](../script-programming.md) is a set of instructions that a computer follows. The category of typeface comes from Latin type; other scripts have handwriting-based styles of their own.

[**Script (typeface)**](../../design-terms/typography/script-typeface.md)

In typography, a script typeface is a typeface drawn to look like handwriting.



#### Inside the font file

Beyond the shapes themselves, a font carries the instructions that text shaping reads: which glyphs to swap for others, where to place each one, and which optional styles a designer can switch on.

[**OpenType**](opentype.md)

OpenType is a font file format, and it is the most widely used one.

[**OpenType features**](opentype-features.md)

OpenType features are named groups of instructions inside a font file, each one telling software how to swap or place the font's glyphs for one purpose.

[**GSUB**](gsub.md)

GSUB is the part of a font file that lists which glyphs to swap for other glyphs, and when.

[**GPOS**](gpos.md)

GPOS is the part of a font file that tells software where to place each glyph in relation to the glyphs around it.

[**Ligature**](ligature.md)

A ligature is a single glyph, a shape in a font, that stands for two or more characters at once.



#### When the font falls short

A font holds shapes only for the characters it was made for. When the text needs something the font does not have, software borrows a shape from another font, shows an empty box, or fakes a style the font does not include. The pages below say how to notice these things before your readers do, and what your team can decide.

[**Font coverage**](font-coverage.md)

Font coverage is the set of characters that a font file has glyphs for.

[**Fallback font**](fallback-font.md)

A fallback font is a font that software uses when your main font is not available, or has no shape for a character in the text.

[**Tofu**](tofu.md)

Tofu is the nickname for the empty box that appears in place of a character when no font available to the software has a glyph for it.

[**Faux bold**](faux-bold.md)

Faux bold is an imitation of bold text that software makes by thickening the shapes of a regular font, because it has no bold font to use.

[**Faux italic**](faux-italic.md)

Faux italic is an imitation of italic text that software makes by slanting the shapes of an upright font, because it has no italic font to use.



#### Getting fonts to people

These pages say where to look for a font for your script, what a free licence asks of you, and how to make a font file smaller, so that a page can load faster.

[**Noto fonts**](noto-fonts.md)

The Noto fonts are a collection of free fonts, directed by Google, that aims to provide a font for every script in Unicode.

[**SIL fonts**](sil.md)

SIL fonts are a collection of free fonts from SIL Global, many of them made for languages that other fonts do not support well.

[**Font subsetting**](font-subsetting.md)

Font subsetting is the practice of making a smaller copy of a font file by keeping only the glyphs and instructions needed for a chosen set of characters.

***

### Where to go next

* The right font alone is not enough: see [Text shaping & layout terms](../text-shaping-and-layout/) for the step that puts the glyphs in the right places.
* How type is sized and spaced once the font is chosen is covered in [Typography](../../design-terms/typography/).
* What the scripts a font must cover actually require is covered in [Writing systems & scripts](../../language-terms/writing-systems-and-scripts/).
