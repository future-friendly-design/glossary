---
term: Fallback font
slug: fallback-font
aliases:
  - font stack
  - font fallback
keywords:
  - font stack
  - font fallback
level: intermediate
depth: deep
summary: "A fallback font is a font that software uses when your main font is not available, or has no shape for a character in the text."
related:
  - font-coverage
  - font-subsetting
  - font
child_of: font
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-family (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family
    type: code
  - title: CSS Fonts Module Level 3 (W3C)
    url: https://www.w3.org/TR/css-fonts-3/
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Fallback font

## Definition

A fallback font is a font that software uses when your main font is not available, or has no shape for a character in the text.<sup>1</sup>

You may be looking at a fallback right now. This word is Amharic: ሰላም ("selam", "peace"). It is written in [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). A [font](font.md) is the file that holds the shapes software uses to show text.<sup>2</sup> The font that this page uses for English may have no shapes for Ethiopic. Then the word is in a fallback, and may look heavier or larger than the words around it. If you see three empty boxes, called [tofu](tofu.md), the browser found no font to use.<sup>3</sup>

Figma, a design tool, uses a fallback too. When your font has no shape for a [character](../text-in-software/character.md), one unit of text, Figma shows that character in a font from [Noto](noto-fonts.md), a free collection for many scripts.<sup>4</sup>

On a website, your team can choose the fallbacks. A developer lists the fonts in [CSS](../css.md), the code that styles web pages:

```css
font-family: "Noto Sans", "Noto Sans Ethiopic", sans-serif;
```

This list, in order of preference, is often called a font stack. Noto Sans is the main font here, and the others are fallbacks. A fallback is not a fault: here the team chose Noto Sans Ethiopic on purpose, as the [typeface](typeface.md) (the design) for Ethiopic. The last item, `sans-serif`, is a generic name: the browser chooses a font of one kind, here one with plain ends on its strokes.<sup>5</sup>

When no font in the list has a shape for a character, the browser usually looks for one on the device,<sup>6</sup> a fallback that your team did not choose. That font can differ between browsers.<sup>7</sup>

On a website, there are three reasons for a fallback. In the last two, the main font is not available, or not yet:

| Why a fallback steps in | What the reader sees | What the team decides |
| --- | --- | --- |
| The main font has no shape for a character.<sup>8</sup> That is a gap in its [font coverage](font-coverage.md) | Usually that character in another font, and the rest in the main font | Which font to use for each script, and for each language where languages share characters |
| The main font is still being downloaded | This depends on the CSS setting `font-display`. With `swap`, the reader sees a fallback almost at once. With `block`, the reader sees no text for a short time, and then a fallback. In both, the main font replaces the fallback once it has loaded. If nobody chooses a setting, the browser decides<sup>9</sup> | Which setting to use. The CSS draft has `swap` for a logo, `block` for icons, and `fallback` for body text: like `swap`, but a main font that comes late is not used. So use `swap` for a script that many devices have no font for, or empty boxes can stay. And which fallback has proportions close to the main font's, so that the page moves less when the fonts change<sup>10</sup> |
| The main font is not on the device,<sup>11</sup> and the browser cannot download it: for example, the CSS has no `@font-face`, the rule that says where the font file is,<sup>12</sup> or the site that holds the file is down<sup>13</sup> | The text in the next font in the list that the browser can use | Which fonts come next, and how close they look to the main font, because this reader sees only the fallback |

The browser chooses a font for each character,<sup>14</sup> so one word can be shown in two or three fonts. Software then [shapes](../text-shaping-and-layout/text-shaping.md) each part by itself, picking and placing its shapes, called [glyphs](glyph.md). So in a script whose symbols connect, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), the symbols may stand apart where the font changes.<sup>15</sup>

Chrome and Firefox can also put a letter together from parts, such as the Vietnamese ễ or the Yoruba ẹ́, and the [marks](../../language-terms/writing-systems-and-scripts/mark.md) can end up in the wrong place.<sup>16</sup> <sup>17</sup> [Font coverage](font-coverage.md#why-it-matters-in-design-systems) says when each browser does this, and what to do about a name in English text. For text in Vietnamese, a developer writes a list of its own, with a font that has the ễ first.<sup>18</sup> In CSS, `:lang(vi)` starts that rule.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a fallback font is part of [typography](../../terms/typography.md), and is related to the [languages](../../language-terms/linguistics/language.md) you support, to [line height](../../design-terms/typography/line-height.md), the space that one line of text takes up, and to the list of fonts in your [CSS](../css.md). It matters because some readers see this font instead of your main font. If this font does not fit, marks can be cut off, or a label can be too big for its button. One list may not suit every language, so it may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../../design-terms/design-token.md) (named design decisions) that changes with the active language. So your team has to decide which font to put in that list for each script or language, and which line height leaves room for marks, such as [accents](../../language-terms/writing-systems-and-scripts/diacritic.md). Then those readers are more likely to get text that they can read and that fits its button.

Say your product adds a language, and your main font has no shapes for its script. The labels in that language are then in a fallback. They can look bigger or smaller than your other labels, even at the same [font size](../../design-terms/typography/font-size.md).<sup>19</sup> Fonts for different scripts can also need different room above and below the [baseline](../../design-terms/typography/baseline.md), the invisible line that text is lined up on.<sup>20</sup> A font stores that room as its [ascent and descent](ascent-and-descent.md).

When the line height is left to the font (`normal` in CSS), the line can get taller, and the button with it. The first font in the list that loads sets the least height of every line.<sup>21</sup> With a set line height, the line usually does not grow, and the marks above or below a symbol can reach past it and be cut off.

In Figma, a [text style](../../design-terms/design-systems/text-style.md) holds one [font family](typeface.md), and no fallback fonts.<sup>22</sup> So the person or AI agent who writes the code has to look for the list in the code or in the design tokens, which can hold the whole list.<sup>23</sup> The design file can show another fallback than the product, so check both.

### Common mistake

Judging the fallback on your own screen. Somebody who designs or builds the product often has fonts that a customer's phone does not. If the main font is one of them, that person may never see the fallback.

### In practice

* **Put a font in the list for every script you support,** and check that it has the characters of each language you support. Then the device does not have to choose. A name in the list does not load a font, so the page has to load its file too.
* **Give Japanese, Korean, Simplified Chinese and Traditional Chinese a list each** ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)). These languages can share characters, but readers of each expect small differences in the shapes.<sup>24</sup> In one shared list with a Chinese font first, Japanese text can get Chinese shapes. In CSS, a developer can write `:lang(ja) { font-family: "Noto Sans", "Noto Sans JP", sans-serif; }` for Japanese.<sup>25</sup> In Figma, choose the font for each language yourself, because Figma may pick the wrong version of a character.<sup>26</sup>

  Chinese needs three rules, in this order, and the page has to load both Chinese fonts, as step 4 on the page about [Noto fonts](noto-fonts.md#why-it-matters-in-design-systems) shows:<sup>27</sup>

  ```css
  :lang(zh) { font-family: "Noto Sans SC", "Noto Sans", sans-serif; }
  :lang(zh-Hant), :lang(zh-TW), :lang(zh-HK), :lang(zh-MO) { font-family: "Noto Sans TC", "Noto Sans", sans-serif; }
  :lang(zh-Hans) { font-family: "Noto Sans SC", "Noto Sans", sans-serif; }
  ```

  The first rule reaches all text with the tag `zh`, or with one that starts with `zh-`, and gives it a font for Simplified Chinese. The second one then gives Traditional Chinese its own font. The third one is for tags such as `zh-Hans-HK`, which Firefox takes for Traditional. Text with no tag gets none, so tag it first. Text in Traditional Chinese needs more than `zh`, or it stays in the first font. Text with another tag, such as `yue` for Cantonese, needs that tag in one of the rules. For readers in Hong Kong, add a rule before the third one, for `:lang(zh-HK), :lang(zh-Hant-HK)`, with Noto Sans HK. In place of `"Noto Sans"`, write your own main font, such as `"Inter"`.

* **Choose which font comes first in each of these lists.** Many fonts for another script also have English letters, the [digits](../../language-terms/writing-systems-and-scripts/digit.md) 0 to 9, spaces and common [punctuation](../../language-terms/writing-systems-and-scripts/punctuation-mark.md). The first font in the list that has them draws them.<sup>28</sup>
  * **For most languages in another script, such as Arabic, Hindi and Thai, start with the main font,** when product names and numbers have to look the same in every language. The Noto project does the opposite on a website that uses only Noto fonts: it puts the font for your most important script first.<sup>29</sup> So show a page of your product in both orders to somebody who reads the language, and choose.
  * **For Chinese, start with the Chinese font.** The main font's ellipsis (…) can sit too low for Chinese, and its quotation marks (“ ”) can be too narrow for Simplified Chinese.<sup>30</sup> The English words in that text are then usually in the Chinese font too. The Noto project puts Noto Sans first, for Chinese, Japanese and Korean.<sup>29</sup>
  * **For Japanese and Korean, start with the main font, and check the ellipsis and the long dash.** They come from the main font too. If they look wrong to somebody who reads the language, put the font for the language first.
  * **If your main font has only some of the characters of the language, or has them in the shapes of another language, put the font for the language first.** Otherwise one sentence can mix two fonts, or show the wrong shapes.
* **Check that the rule for a language works.** `:lang(ja)` works only for text with a matching [language tag](../internationalization-and-localization/language-tag.md), the code for the language of the text, such as `ja`. Another rule can also override it. And it reaches icons and code in that text too, so look whether they keep their own font. The page on Noto fonts says what to do if they do not.
* **End the list with a generic name that fits your main font,** such as `serif` for a font with small finishing lines. The browser then has a font to try when the others are not available.<sup>31</sup> But the font behind the generic name can change with the character, the language and the person's own settings,<sup>32</sup> so still choose a font for each script.
* **Choose fallbacks that sit well beside the main font.** Compare [weight](font-weight.md), how big the symbols look, and the room above and below the baseline, in text that mixes your scripts. If both fonts have the same script, compare the same words. They match when neither font stands out in a line at the size of your product. If they do not match, adjust or replace the fallback before you change the main font. In CSS, `size-adjust` makes a font look larger or smaller. It needs an `@font-face` rule,<sup>33</sup> so it does not work for a font that the device picks.
* **Check that the fallback is correct, not only present.** Chrome's developer tools, its panels for inspecting a web page, show which font was really used. For each of your languages, right-click a word, and select Inspect. Then open the tab Computed, and look at its end, under Rendered Fonts.<sup>34</sup> The name there is the one inside the font file, which can differ from the name in your CSS.<sup>35</sup> It has to be the font that you chose for this language, such as "Noto Sans TC" for Traditional Chinese. To see the font of one symbol, put it alone on a test page. Chrome can add a word, such as "Thin", that is not the weight on the page. If that font is missing, or a font that is not in your list is there, check the language tag, the rule and the loading, in this order. Your main font can be there too, for spaces, digits and English words. "Network resource" beside the font means that the page loaded its file. "Local file" means that the font is installed on this computer, and other people may see another one.<sup>36</sup> In Firefox, the tab Fonts lists the fonts of the part that you selected.<sup>37</sup> A letter that Chrome built is listed there under the main font,<sup>38</sup> so check where its marks are. Then show words from your product in the fallback to somebody who reads the language, as [Font coverage](font-coverage.md#in-practice) explains.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Font stack: the ordered list of fonts, with the main one first, as in [MDN's guide to styling text](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals). Every font after the first one is a fallback
* Font fallback: what software does when it moves on to another font, as in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-3/)

### Related terms and mentions

<details>

<summary>To choose the fallback yourself: what goes in the list? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean. They share characters whose shapes differ by language, so make a list for each language
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): if none of the fonts in your list covers it, each device looks for a font of its own, or shows empty boxes
* [Font coverage](font-coverage.md): the characters a font has shapes for. A fallback usually steps in where the coverage of your main font stops
* [Language](../../language-terms/linguistics/language.md): two languages that share characters can need different fonts, such as Chinese and Japanese. So choose by language, and not only by script
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Add the families for the scripts you support, usually after your main font
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Put a font in the list for each script you support
* [SIL fonts](sil.md): free fonts from SIL Global. One of them may be the better fallback when readers use forms of a symbol that other fonts do not have
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Check that the fallback has a shape for every symbol and mark that your language uses

</details>

<details>

<summary>To get the list into the product: where is it kept? (6)</summary>

* [CSS](../css.md): the code that styles web pages. A developer lists the fonts there in order, so hand over the order as well as the names
* [Design system](../../design-terms/design-system.md): can name a list of fonts instead of one font, so that each product does not have to choose its own fallbacks
* [Design token](../../design-terms/design-token.md): a named design decision that tools and code share. It can hold one font name or the whole list, so check which, or the fallbacks can be left out of the code
* [Language tag](../internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Without it, a list that is only for Japanese is not used
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. A theme for Japanese can hold a list with a Japanese font, under the same token name
* [Typography](../../terms/typography.md): the work of deciding how text looks. That work covers the fallbacks too, because for some readers they are the font on the page

</details>

<details>

<summary>To find out why one word looks different: did a fallback step in? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a script in which most letters connect. When the font changes inside a word, look for letters that stand apart at that place
* [Character](../text-in-software/character.md): software chooses a font for each character, so one word can be shown in two fonts
* [Combining mark](../text-in-software/combining-mark.md): a mark stored as a character of its own. When the main font does not have it, the symbol it belongs to can change font too
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. When the main font has no shape for a symbol with its diacritic, look for one symbol in another font, or, in Chrome, for a mark in the wrong place
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. A character whose glyph was left out of the copy can be shown in a fallback, although the full font has the glyph
* [Glyph](glyph.md): the shape a font holds for a character. When the main font has none for a character, software usually looks in the next font
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. A change of font inside a word splits this step, so symbols that should connect can come apart
* [Tofu](tofu.md): the empty box people see when software finds no font with a shape for the character. A box in place of an icon can mean that the icon font did not load, or that it has no shape for the icon

</details>

<details>

<summary>To match the fallback with the main font: what do you compare? (8)</summary>

* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Most fonts have 0 to 9, so in a text in Bengali they can come from your main font, beside Bengali letters from another one
* [Faux bold](faux-bold.md): bold that software imitates. The fallback may have no bold, so the same style can be real bold in one script and imitated in another
* [Font size](../../design-terms/typography/font-size.md): the number that sets how large text is. The fallback gets the same one, and can still look larger or smaller
* [Font weight](font-weight.md): how thick the strokes are. The fallback can look heavier or lighter than the main font, so compare them in one line
* [OpenType features](opentype-features.md): named instructions in a font file. The fallback may not have the feature you switched on, such as digits that line up, and nothing warns you
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma or a question mark. Languages share some of them, so the first font in the list decides how they look
* [Typeface](typeface.md): the design that a font carries. Compare the design of the fallback with the design of your main font, in one line of mixed text
* [x-height](../../design-terms/typography/x-height.md): the height of the short lowercase letters. If it is different in the fallback, that text looks like another size. In CSS, `font-size-adjust` can make the two match, and the page on x-height says what to check. It is not `size-adjust`, which goes in the `@font-face` rule that loads a font, and makes all of that font larger or smaller by a percentage

</details>

<details>

<summary>To keep the layout steady: what can change when a fallback steps in? (6)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. The fallback has numbers of its own, so the text can jump
* [Baseline](../../design-terms/typography/baseline.md): the invisible line that text is lined up on. When the main font did not load, the fallback decides how high this line is, so a word can move up or down beside an icon
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. The kerning in a font works only between its own glyphs, so in a browser a glyph from the fallback has none with a glyph from the main font beside it
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. When it is left to the font (`normal` in CSS), lines can sit further apart where part of the text is in a fallback
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a symbol that attaches to another symbol. In a fallback, with a set line height, marks can reach past the line, so test words with marks above and below
* [Text style](../../design-terms/design-systems/text-style.md): text properties saved under one name, such as the font family and the line height. Text in a fallback gets that same line height, so test the style with both fonts

</details>

<details>

<summary>Backlinks: 63 pages that link to Fallback font</summary>

**Font terms (16):** [Ascent and descent](ascent-and-descent.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (26):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (7):** [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [Pidgin](../../language-terms/linguistics/pidgin.md)

**Typography (5):** [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Line height](../../design-terms/typography/line-height.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [x-height](../../design-terms/typography/x-height.md)

**Design systems (1):** [Text style](../../design-terms/design-systems/text-style.md)

**Programming Terms (1):** [CSS](../css.md)

**Internationalization & localization terms (2):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [Language tag](../internationalization-and-localization/language-tag.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Code point](../text-in-software/code-point.md) · [Combining mark](../text-in-software/combining-mark.md) · [Unicode](../text-in-software/unicode.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-family (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Foundations: [CSS Fonts Module Level 3 (W3C)](https://www.w3.org/TR/css-fonts-3/)

## Cited sources

1. "A user agent iterates through the list of family names until it matches an available font that contains a glyph for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
2. "A font provides a resource containing the visual representation of characters" "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation, section 1 [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "If a particular character cannot be displayed using any font, the user agent should indicate by some means that a character is not being displayed" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
4. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
5. "have stroke endings that are plain" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1.1 [https://www.w3.org/TR/css-fonts-3/#generic-font-families](https://www.w3.org/TR/css-fonts-3/#generic-font-families)
6. "a user agent may use a system font fallback procedure to locate an appropriate font that does" "If there are no more font families to be evaluated and no matching face has been found, then the user agent performs a system font fallback procedure to find the best match for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, sections 2 and 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
7. "The result of this procedure may vary across user agents" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
8. "font selection is done one character at a time, so that if an available font does not have a glyph for a needed character, the latter fonts are tried" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
9. "Gives the font face a short block period (3s is recommended in most cases) and an infinite swap period" "the browser draws the text immediately with a fallback if the font face isn't loaded, but swaps the font face in as soon as it loads" "The font display policy is user-agent-defined". Both `swap` and `block` are for "small pieces of text", and of `fallback` it says: "This value should be used for body text" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, section 4.9 [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/). Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: a font for the script Nag Mundari arrived after five seconds. With `swap` it replaced the boxes in Firefox, and with `fallback` the boxes stayed
10. "Authors are advised to use fallback fonts in their font lists that closely match the metrics of the downloadable fonts to avoid large page reflows where possible" - CSS Fonts Module Level 3, W3C Recommendation, section 4.8 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
11. "The browser will select the first font in the list that is installed or that can be downloaded using a @font-face at-rule" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
12. "The @font-face rule allows for linking to fonts that are automatically fetched and activated when needed" - CSS Fonts Module Level 3, W3C Recommendation, section 4.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
13. "If for some reason the site serving the font is unavailable, the default serif font will be used", about a list that ends with `serif` - CSS Fonts Module Level 3, W3C Recommendation, section 4.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
14. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
15. "if you change the font, font size, script, language, or direction within your string, then you will need to shape each run independently and output them independently" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
16. Our own test, December 2026: eight fonts with an ê, an â and separate marks, but no ễ and no ấ, among them DM Sans, Figtree and Instrument Sans, each with Noto Sans, Newsreader or Open Sans after it in the list. Chrome 159 on a Mac built both letters from the parts every time, and Firefox 162 took them from the next font every time. In DM Sans and Figtree, the two marks of the ễ ran into each other. With four fonts that have no separate tilde, both browsers took the letters from the next font
17. Our own test, December 2026, in Firefox 162 on a Mac, with Superclarendon first, which has ẹ and no separate accent, and Georgia or Arial second. Chrome 159 took the whole letter from the second font
18. Our own test, December 2026: the eight fonts of source 16, with a rule for `:lang(vi)` that puts Noto Sans, Newsreader or Open Sans first. In Chrome 159 and Firefox 162 on a Mac, seven Vietnamese words, Nguyễn among them, then came whole from that font every time
19. "For any given font size, the apparent size and legibility of text varies across fonts" - CSS Fonts Module Level 3, W3C Recommendation, section 3.6 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
20. "different scripts prefer different line metrics. Noto tries to provide suitable line metrics for each script rather than forcing all scripts to fit one" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
21. "Metrics from fonts other than the first available font only impact the layout bounds of an inline box with line-height: normal" - CSS Inline Layout Module Level 3, W3C [https://www.w3.org/TR/css-inline-3/](https://www.w3.org/TR/css-inline-3/). Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: with the line height left to the font, a line of English was 1.21 times the font size with Inter first in the list, and 2.12 times with Noto Sans Arabic first
22. "fontName: FontName" - TextStyle, Figma Plugin API [https://developers.figma.com/docs/plugins/api/TextStyle/](https://developers.figma.com/docs/plugins/api/TextStyle/) ; "readonly family: string" - FontName, Figma Plugin API [https://developers.figma.com/docs/plugins/api/FontName/](https://developers.figma.com/docs/plugins/api/FontName/)
23. "Represents a font name or an array of font names (ordered from most to least preferred)" - Design Tokens Format Module 2025.10, Design Tokens Community Group [https://www.designtokens.org/tr/2025.10/format/](https://www.designtokens.org/tr/2025.10/format/)
24. "text in Simplified Chinese, Traditional Chinese, Japanese, and Korean languages may share the same code point for an ideographic character, but speakers of these languages expect the glyphs used to vary in small details from language to language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
25. "the CSS selector syntax may be used to create language-sensitive typography", with an example that uses `*:lang(ja)` - CSS Fonts Module Level 3, W3C Recommendation, section 5.6 [https://www.w3.org/TR/css-fonts-3/#font-matching-examples](https://www.w3.org/TR/css-fonts-3/#font-matching-examples)
26. "For people writing in Chinese, Japanese, or Korean, Figma may choose the wrong version of a character. To fix that, you can select your text and update the font to use the specific Noto font for your language" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
27. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with the three fonts loaded by the page. Text with the tags `zh`, `zh-CN`, `zh-SG`, `zh-Hans` and `zh-Hans-CN` was in Noto Sans SC. Text with `zh-TW`, `zh-HK`, `zh-MO`, `zh-Hant`, `zh-Hant-TW` and `zh-Hant-HK` was in Noto Sans TC. A rule for `:lang(zh-Hans)` reached only `zh-Hans` and `zh-Hans-CN`. Text with no tag, or with `yue` or `cmn-Hans`, got neither font. A rule for `:lang(zh-HK), :lang(zh-Hant-HK)` reached both tags for Hong Kong. Without the rule for `:lang(zh-Hans)` at the end, Firefox gave `zh-Hans-HK`, `zh-Hans-MO` and `zh-Hans-TW` a font for Traditional Chinese, and Chrome did not. With it, both gave them Noto Sans SC. Chrome did not accept the short form `:lang(zh-Hant, zh-TW)`
28. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: Inter and Noto Sans, each before and after Noto Sans Arabic, Devanagari, Thai, SC, JP and KR. English words, digits, spaces, curly quotation marks, the dash and the ellipsis came from the first font every time
29. "put the font family for your most important script/language at the very beginning". For Chinese, Japanese and Korean, the same paragraph recommends Noto Sans first, and its example for a Japanese website has Noto Sans, Noto Sans JP and sans-serif, in that order. Its questions and answers say that Noto Sans can be the fallback for another main font - Use Noto fonts, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/use/](https://notofonts.github.io/noto-docs/website/use/)
30. "An ellipsis in Chinese consists of six dots, takes up the space of two Hanzi characters, and is horizontally and vertically centered within its character frame" "the characters, including Han characters (Hanzi) and punctuation, used in Chinese composition are squares with the ratio of 1:1" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/). Our own test, December 2026: Noto Sans, Inter and Helvetica Neue, each before Noto Sans SC in the list, in Chrome 159 and Firefox 162 on a Mac. Both marks came from the first font every time: the quotation marks were less than half as wide as in Noto Sans SC, and the dots of the ellipsis sat at the bottom of the line
31. "Authors are encouraged to append a generic font family as a last alternative for improved robustness" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
32. "the generics may be composite faces (with different typefaces based on such things as the Unicode range of the character, the language of the containing element, user preferences and system settings, among others)" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
33. "The size-adjust descriptor defines a multiplier for glyph outlines and metrics associated with this font, to allow the author to harmonize the designs of various fonts when rendered at the same font-size" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026, section 4.4 [https://www.w3.org/TR/css-fonts-5/](https://www.w3.org/TR/css-fonts-5/)
34. "open Elements > Computed, scroll all the way down, and, under Rendered Fonts, discover that Chrome found Courier New in local files" - Apply other effects, Chrome DevTools documentation [https://developer.chrome.com/docs/devtools/rendering/apply-effects](https://developer.chrome.com/docs/devtools/rendering/apply-effects)
35. "It overrides the font family names contained in the underlying font data" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, section 4.2, about `font-family` in `@font-face` [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/). Our own test, January 2027, in Chrome 159 on a Mac: the font Figtree, loaded under the name "Brand Sans". The data behind Rendered Fonts said Figtree
36. "Network resource" and "Local file", the two labels in the source of Chrome's developer tools - Chrome DevTools [https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts](https://github.com/ChromeDevTools/devtools-frontend/blob/main/front_end/panels/elements/PlatformFontsWidget.ts). In our test, January 2027, text in regular was listed as "Noto Sans SC Thin", because Thin is the first style in that variable font
37. "The top section of the Font Editor shows the fonts used by the currently inspected element" - Edit fonts, Firefox Source Docs [https://source.firefox.dev/docs/devtools-user/page_inspector/how_to/edit_fonts/index.html](https://source.firefox.dev/docs/devtools-user/page_inspector/how_to/edit_fonts/index.html)
38. Our own test, December 2026: the ễ in DM Sans, Figtree and Instrument Sans, with Noto Sans after them in the list, in Chrome 159 on a Mac. For each one, the data behind Rendered Fonts named the main font, with two glyphs
