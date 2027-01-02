---
term: Faux italic
slug: faux-italic
aliases:
  - fake italic
  - synthetic oblique
  - faux oblique
keywords:
  - fake italic
  - synthetic oblique
  - faux oblique
level: intermediate
depth: deep
summary: >-
  Faux italic is an imitation of italic text that software makes by slanting the
  shapes of an upright font, because it has no italic font to use.
related:
  - faux-bold
  - typeface
  - variable-font
  - font
child_of: font
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-style (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style
    type: code
  - title: Using b and i elements (W3C Internationalization)
    url: https://www.w3.org/International/questions/qa-b-and-i-tags
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Faux italic

## Definition

Faux italic is an imitation of italic text that software makes by slanting the shapes of an upright font, because it has no italic font to use.<sup>1</sup> <sup>2</sup>

For example, here are an English word, in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and the Russian word тигр ("tiger"), in [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md):

<figure><img src="../../.gitbook/assets/faux-italic-latin-cyrillic.png" alt="The words fan and тигр, three times each. Upright, then faux italic, where the same shapes lean to the right, then the real italic, where f, a, т, и and г have other shapes."><figcaption><p>Upright, faux italic and real italic, in Noto Serif. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

In the faux italic, the upright shapes lean over.<sup>3</sup> In the real italic, a type designer drew new shapes, usually closer to handwriting.<sup>4</sup> In Russian, the т of the real italic looks like an "m". So slanting may not suit Cyrillic.<sup>5</sup>

"Faux" is French for false, and the same thing is called fake italic or synthetic oblique. An oblique is a style whose shapes are only slanted. A type designer can make a real oblique. When the browser slants the shapes, the result is a faux italic.

A real italic is usually a [font](font.md) of its own, a file with the shapes that software uses to show text. The web's font specification says that it is always better than a faked one.<sup>6</sup> A [variable font](variable-font.md), one file with a range of styles, may have no italic. Then the browser slants its upright shapes.<sup>7</sup>

Figma, a design tool, does not make a faux italic, its support team said in January 2025.<sup>8</sup> Browsers do. So a slant can appear in the product that no design shows.

Its partner is [faux bold](faux-bold.md), where the software thickens the shapes.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), faux italic is part of the code that shows your text, and is related to [emphasis](../../design-terms/design-tokens/emphasis.md), what makes one part stand out, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because italic has a meaning in English, and many [scripts](../../language-terms/writing-systems-and-scripts/script.md) have no tradition of putting italic words into upright text.<sup>9</sup> A script is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more languages. Italic may not suit every language, so the setting for italic, or the [weight](font-weight.md) that takes its place, may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language). So your team has to decide what takes the place of italic where it does not suit the language. Then people can see in their own language which words are a title, and which words matter.

Say your product sells books, and it shows each title in italic. In English, italic can mean three things: emphasis, a title, or a phrase from another language.<sup>10</sup> Then the product adds Japanese and Hindi. The fonts for them have no italic, so the browser slants the titles. In Japanese, the slant can make the text harder to read.<sup>11</sup> And readers of Japanese and Hindi may expect a title to be marked in another way. Here is what we found for five languages:

| Language | A title | Emphasis |
| --- | --- | --- |
| [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) | Song titles stand in quotation marks, in one guide for subtitles.<sup>12</sup> For book titles, the sources on this page give no rule. Sources differ on slanted letters: some print uses them, in some cases leaning to the left,<sup>13</sup> and the same guide says not to use italic at all<sup>14</sup> | Sometimes the writer makes the connecting lines in a word longer<sup>15</sup> |
| [Chinese](../../language-terms/writing-systems-and-scripts/cjk.md) | Between 《 and 》, the rule in mainland China.<sup>16</sup> A wavy line under the title is another way<sup>17</sup> | Dots under the characters,<sup>18</sup> or thicker strokes<sup>19</sup> |
| [Hindi](../../language-terms/writing-systems-and-scripts/devanagari.md) | In quotation marks, in one guide for subtitles<sup>20</sup> | Quotation marks, in Microsoft's guide for Hindi.<sup>21</sup> Italic is not a tradition,<sup>22</sup> and people disagree on bold |
| [Japanese](../../language-terms/writing-systems-and-scripts/cjk.md) | Between 『 and 』<sup>23</sup> | Often another typeface, or brackets. Dots beside the characters are traditional, and less common.<sup>24</sup> Sometimes the word is written in [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), one of the scripts of Japanese<sup>25</sup> |
| [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) | Song titles stand in quotation marks, in one guide for subtitles.<sup>26</sup> For book titles, the sources on this page give no rule. In newspapers and magazines, names of things are often bold<sup>27</sup> | In newspapers and magazines, bold. Italic is used there for other things, such as captions and quoted speech.<sup>28</sup> The guide for subtitles says not to use it<sup>29</sup> |

The rules for titles in Arabic, Hindi and Thai come from guides for subtitles. A shop may do it in another way. So show the table to somebody who reads the language, such as your translator, before you use it.

**Is your language not here,** such as [Bengali](../../language-terms/writing-systems-and-scripts/bengali-assamese.md)? The designer asks a reader two questions, with a page of the product on the screen: how do you write the title of a book, and how do you make one word stand out? Then the designer writes both answers in the specification, and the developer adds a rule for that language, as under "[In practice](#in-practice)".

### Common mistake

**Thinking that italic and slanted are the same thing.** Some [typefaces](typeface.md) have a real italic, some have a drawn oblique, and some have neither. A browser can show an "italic" for all three, and does not say which one you see. So a slanted word on the screen does not prove that the font has an italic. The designer asks a developer which font files the product loads.

### In practice

* **Mark the meaning, and not the look.** In the code, a developer marks a title as a title (`<cite>`) and emphasis as emphasis (`<em>`). In the design, the designer names a [text style](../../design-terms/design-systems/text-style.md) for its job, such as `title`, and not `italic`. Then each language can show the two in its own way.<sup>30</sup>
* **Let the translator type the brackets or [quotation marks](../../language-terms/writing-systems-and-scripts/punctuation-mark.md).** They are part of the text, like a comma. A [design token](../../design-terms/design-token.md), a named design decision, cannot hold them. For गोदान, the title of a Hindi novel, the translator types “गोदान”.<sup>31</sup>
* **Then write a rule for each language.** The developer takes the italic away and puts in what the reader chose. This is in the [CSS](../css.md), the code that styles web pages:<sup>32</sup>
  * Titles stand upright: `cite:lang(ja), cite:lang(hi) { font-style: normal; }`.
  * Emphasis in Japanese, if the reader chose dots: `em:lang(ja) { font-style: normal; text-emphasis: dot; }`.
  * Emphasis in Hindi, with quotation marks that the translator types: `em:lang(hi) { font-style: normal; }`. Titles and emphasis then have the same marks. If the reader wants to tell them apart, use bold for emphasis: the developer adds `font-weight: 700;` to this rule, and loads a real bold. It does not show in text that is already bold.

  The rules work only where the text has the right [language tag](../internationalization-and-localization/language-tag.md), here `ja` or `hi`. They also reach longer tags, such as `hi-Latn`, Hindi in Latin letters. Ask the reader about such text too.
* **Forbid the faked slant as well,** in each language whose reader does not want it, in case somebody forgets a rule. For three languages: `:lang(ar), :lang(hi), :lang(ja) { font-synthesis-style: none; }`.<sup>33</sup> A real italic or oblique in the font still works. A stronger rule in your CSS can win over this one, and over the rules above. Do this after the step above. If you only forbid the slant, titles and emphasis look like the text around them.<sup>34</sup>
* **Look for faked slants, and ask a reader.** Under "[In practice](faux-bold.md#in-practice)", the page on faux bold has one test for both, faked bold and faked italic, with who does each step. Then the designer shows the finished screen to somebody who reads the language, points at a title and at a stressed word, and asks about each one: is it clear why this stands out?

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Fake, pseudo or synthesized: other words for "faux" in [Google Fonts Knowledge](https://fonts.google.com/knowledge/glossary/faux_fake_pseudo_synthesized)
* Synthetic oblique: the name in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-4/). Oblique means that the regular shapes are sloped, and not drawn again

### Related terms and mentions

<details>

<summary>To find out whether an italic is real: where do you look? (4)</summary>

* [Faux bold](faux-bold.md): the same kind of imitation for bold, made by thickening the regular shapes. Its page has one test that finds both
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In a real italic, some letters have another shape, such as "f" and "a" in many fonts, so look at those first
* [Typeface](typeface.md): the design that a font carries. Some families have a real italic, some have a drawn slant, and some have neither
* [Variable font](variable-font.md): one file that holds a range of styles. It can have an axis for italic or for slant, so check for one before you call its italic faux

</details>

<details>

<summary>To add a language: what happens to italic there? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a font for several scripts sometimes leaves Arabic out of its italic, so Arabic text may be slanted by the software
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Their fonts almost never have an italic, so slanted text there was almost always made by the software
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): many of its italic letters have other shapes than the upright ones, so slanting the upright letters gives the wrong shapes for those
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): the script of Hindi. Italic is not a tradition there, and sources differ on bold, so ask a reader what to use
* [Language](../../language-terms/linguistics/language.md): italic can mark a title or stress in English. Ask people who read the other language how they mark those
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a real italic for it usually has shapes of its own, so it is a better choice than letters that software slants
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Many scripts have no tradition of putting italic words into upright text
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): italic exists here, for captions and quoted speech. Emphasis is bold, so an English italic does not become a Thai italic

</details>

<details>

<summary>To replace italic: what can show a title or emphasis? (6)</summary>

* [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md): used for Bengali and Assamese. This page found no rule for titles there, so ask a reader the two questions
* [Design system](../../design-terms/design-system.md): where you switch faux italic off, decide on another way to show emphasis, or the emphasis is lost
* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. Mark the meaning in the text, and not only the slant, so each language can show it in its own way
* [Font weight](font-weight.md): how thick the strokes are. Bold can take the place of italic, when the font for that language has a real bold
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): one of the scripts of Japanese. A word written in it can stand out, as italic does in English. That is the choice of the writer, and no style can do it
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma or a question mark. Quotation marks differ by language, so the translator types them, and no style can

</details>

<details>

<summary>To save the choice for one language: what do you set up? (5)</summary>

* [CSS](../css.md): the code that styles web pages. `font-synthesis-style: none` keeps text upright when there is no italic and no drawn oblique, and you can set it for one language only
* [Design token](../../design-terms/design-token.md): a design decision with a name. It can hold a weight or a colour for emphasis, and not the brackets around a title, because those are part of the text
* [Language tag](../internationalization-and-localization/language-tag.md): a short code for the language of a text, such as `ja`. The browser needs it to use the rule for that language
* [Text style](../../design-terms/design-systems/text-style.md): a set of text settings with a name. Name it for its job, such as title, because in another language a title may not be italic
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. A theme for Hindi can keep the text upright, where English has italic

</details>

<details>

<summary>Backlinks: 11 pages that link to Faux italic</summary>

**Font terms (5):** [Faux bold](faux-bold.md) · [Font](font.md) · [Font weight](font-weight.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (4):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Design tokens (1):** [Emphasis](../../design-terms/design-tokens/emphasis.md)

**Internationalization & localization terms (1):** [Language tag](../internationalization-and-localization/language-tag.md)

</details>

### Further learning

* Code & specs: [font-style (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style)
* Foundations: [Using b and i elements (W3C Internationalization)](https://www.w3.org/International/questions/qa-b-and-i-tags)

## Cited sources

1. "If no italic or oblique face is available, oblique faces can be synthesized by rendering non-obliqued faces with an artificial obliquing operation" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
2. "Synthetic font faces are a fallback strategy to provide an approximation to the requested font when a font family lacks a suitable face" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
3. "synthesize an oblique face by geometrical shearing of each glyph" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
4. "Italic forms are generally cursive in nature while oblique faces are typically sloped versions of the regular face" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
5. "synthesized approaches may not be suitable for scripts like Cyrillic, where italic forms are very different in shape" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
6. "It is always better to use an actual italic font rather than rely on a synthetic version" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
7. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the variable fonts Public Sans (Latin), Noto Sans Arabic, Noto Sans Thai, Noto Sans Devanagari and Noto Sans JP, which hold no italic and no slant. Both browsers slanted the text
8. "this is not a bug but rather a feature that Figma doesn’t currently support" (about faux italic) - Figma Community Support, Figma Forum, 17 January 2025 [https://forum.figma.com/suggest-a-feature-11/be-able-to-set-to-italic-with-the-blinker-font-8093/index2.html](https://forum.figma.com/suggest-a-feature-11/be-able-to-set-to-italic-with-the-blinker-font-8093/index2.html)
9. "Many scripts lack the tradition of mixing a cursive form within text rendered with a normal face" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
10. "An English document may use italicization for emphasis, document titles and idiomatic phrases in a foreign language" - Using b and i elements, W3C Internationalization [https://www.w3.org/International/questions/qa-b-and-i-tags](https://www.w3.org/International/questions/qa-b-and-i-tags)
11. "Fonts used for Chinese, Japanese, Korean and other logographic scripts tend not to include these variants and synthesizing them might impede the legibility or change the meaning of the text" - font-synthesis, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
12. "Use double quotes for song lyrics and song titles." - Arabic Timed Text Style Guide, Netflix [https://backlothelp.netflix.com/hc/en-us/articles/215517947](https://backlothelp.netflix.com/hc/en-us/articles/215517947)
13. "Arabic text does use slanting letters. In some cases the letters may be slanted to the left" - Arabic orthography notes, Richard Ishida (r12a), Italics & oblique [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
14. "Do not use italics at all in Arabic." - Arabic Timed Text Style Guide, Netflix [https://backlothelp.netflix.com/hc/en-us/articles/215517947](https://backlothelp.netflix.com/hc/en-us/articles/215517947)
15. "Emphasis can sometimes be expressed by stretching the baseline of one or more words." - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
16. "the names of books as well as chapters should be quoted using double angle brackets" - Requirements for Chinese Text Layout (CLREQ), W3C [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/)
17. "Underlining the title with a wavy line" - Chinese orthography notes, Richard Ishida (r12a), Titles [https://r12a.github.io/scripts/hani/zh.html](https://r12a.github.io/scripts/hani/zh.html)
18. "For horizontal writing mode, emphasis marks are placed under the characters" - Requirements for Chinese Text Layout (CLREQ), W3C [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/)
19. "In body text, characters in Hei style with thicker strokes typically indicate emphasis." - Requirements for Chinese Text Layout (CLREQ), W3C [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/)
20. "Use quotes instead for album, book, film and program titles." - Hindi Timed Text Style Guide, Netflix [https://backlothelp.netflix.com/hc/en-us/articles/115003196707](https://backlothelp.netflix.com/hc/en-us/articles/115003196707)
21. "Quotation marks are used when you want to emphasize something." - Hindi Style Guide, Microsoft (PDF), read in December 2026 [https://download.microsoft.com/download/2/b/5/2b543b85-0ed4-49a7-8b3a-98ffa7addcfb/hin-ind-StyleGuide.pdf](https://download.microsoft.com/download/2/b/5/2b543b85-0ed4-49a7-8b3a-98ffa7addcfb/hin-ind-StyleGuide.pdf)
22. "Italicisation and bolding are not traditionally used for highlighting text in Devanagari." - Hindi orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
23. "the Japanese person may find that the content communicates better if they use wakiten (boten marks) for emphasis, corner brackets for 『document names』" - Using b and i elements, W3C Internationalization [https://www.w3.org/International/questions/qa-b-and-i-tags](https://www.w3.org/International/questions/qa-b-and-i-tags)
24. "Selecting a different typeface and enclosing text within brackets are generally used and popular emphasis methods. Attaching emphasis dots is not very common but one of the long-established and traditional methods typically used in kanbun composition (classic Chinese text)". The article in the source before this one counts the dots among the usual ways - Requirements for Japanese Text Layout (JLREQ), W3C Working Group Note, 3.3.9 Composition of Emphasis Dots [https://www.w3.org/TR/jlreq/#composition\_of\_emphasis\_dots](https://www.w3.org/TR/jlreq/#composition_of_emphasis_dots)
25. "Japanese sometimes uses katakana characters to create visual emphasis." - Japanese orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/jpan/ja.html](https://r12a.github.io/scripts/jpan/ja.html)
26. "Song titles should be placed in quotation marks." - Thai Timed Text Style Guide, Netflix [https://backlothelp.netflix.com/hc/en-us/articles/220448308](https://backlothelp.netflix.com/hc/en-us/articles/220448308)
27. "It’s common to see bold (or sometimes bold italic) used this way for inline emphasis and names of things" - Thai italics part 1: Usage, Ben Mitchell, Fontpad [https://www.fontpad.co.uk/thai-italics-1/](https://www.fontpad.co.uk/thai-italics-1/)
28. "Thai italics are used for meta-text and to convey the ‘about’ voice. They are not for emphasis or names of things, which use bold instead." - Thai italics part 1: Usage, Ben Mitchell, Fontpad [https://www.fontpad.co.uk/thai-italics-1/](https://www.fontpad.co.uk/thai-italics-1/)
29. "Do not use italics." - Thai Timed Text Style Guide, Netflix [https://backlothelp.netflix.com/hc/en-us/articles/220448308](https://backlothelp.netflix.com/hc/en-us/articles/220448308)
30. "If, however, you had used i without distinguishing the different semantics, you’d have to hunt through every page for relevant i tags and change them individually" - Using b and i elements, W3C Internationalization [https://www.w3.org/International/questions/qa-b-and-i-tags](https://www.w3.org/International/questions/qa-b-and-i-tags)
31. "The default quote marks for Hindi are “ at the start, and ” at the end." - Hindi orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
32. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: with these lines, titles in Japanese and Hindi stood upright, Japanese emphasis stood upright with dots, and Hindi emphasis stood upright in the real bold. Without the language tag, all of them were slanted. The rules for `hi` and `ja` also worked with `hi-IN`, `hi-Latn`, `ja-JP` and `ja-Latn`
33. "none Synthesis of oblique faces is not allowed" - CSS Fonts Module Level 4, W3C Working Draft: 2.8.2. Controlling synthesized oblique: The font-synthesis-style property [https://www.w3.org/TR/css-fonts-4/#font-synthesis-style](https://www.w3.org/TR/css-fonts-4/#font-synthesis-style)
34. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: emphasis and titles in Arabic, Hindi, Japanese and English, in fonts without an italic. With only this line, they looked the same as the text around them
