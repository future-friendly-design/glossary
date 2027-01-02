# Systems map: Typography, 2026-12-28

AI drafted this map from sources and from tests in two browsers.
No type designer, and nobody who reads Arabic, Hindi, Thai or Japanese, has reviewed it.
It is working material for the typography pages, and nothing in it is a decision.

Short names in square brackets, such as [CSS-text], are in the [source list](#sources).
"Definition" means that the step follows from the definition of the term, or from arithmetic.
"Run" means tested on 2026-12-28, on one Mac: Chrome 159, and Firefox 162 where it says "both browsers".
Fonts came from Google Fonts.
Most runs are described [at the end](#the-runs). The others are described in the line that uses them.

## 1. The whole system

### The seven parts, the same words as on the [Linguistics map](linguistics-systems-map.md)

The names of the parts are proposed names.
"Typography" and "text rendering" are words the [Baseline](../../design-terms/typography/baseline.md) page uses for parts of the system.

| Part | What it is, for this cluster |
| --- | --- |
| **Language** | The languages the design system supports, and the people who use them |
| **Writing** | The script and the orthography: which symbols and marks there are, and the rules they follow |
| **Typography** | How written text looks. Here it is split in two, see below |
| **Code** | What software reads. Here it is split in two, see below |
| **Content** | The words and numbers in a product |
| **Components** | The reusable pieces that hold text, such as a button, a table row or a card, with their padding and widths |
| **Language data** | Facts about languages kept by others. No page in this cluster needs it |

### Where Typography and Code are split

"The typeface's design" and "the text settings" are proposed names, used as plain words and not as terms.

| Inside | Piece | What is in it | Who decides |
| --- | --- | --- | --- |
| Typography | **The typeface's design** | Baseline, cap height, x-height, ascenders, descenders, kerning pairs, small caps, figure styles, a handwriting look | The type designer. A team changes it by choosing another typeface |
| Typography | **The text settings** | Font size, line height, tracking, vertical trim, measure | The team. It saves them in a text style or a token |
| Code | **The font** | The file: shapes, numbers such as the ascent and descent, kerning, features | The type designer makes it. Somebody can make a smaller copy |
| Code | **Text rendering** | The browser or design tool: it picks the font, the shapes and the places, and applies the settings | The software |

**Legibility and readability are not parts.**
They are what a person gets when all the parts have done their work.
On the map they stand between the components and the person.

- On this map the typeface is typography and the font is code. The kerning is designed as typography and arrives as data in the font, so a page says both.
- A **text style** and a **design token** are not parts. They carry a setting from Typography to every component that uses it.

### The lines between the parts

| From | Verb | To |
| --- | --- | --- |
| Language | is written with | writing |
| Writing | decides which measurements and settings make sense in | typography |
| Typeface's design | is delivered to software by | the font |
| Text settings | are saved in | a text style or token |
| Text style or token | carries the settings to | text rendering and components |
| Font | gives shapes, kerning and numbers to | text rendering |
| Text rendering | places the lines of text in | components |
| Content | fills | components |
| Components | show text to | a person |

```mermaid
flowchart TD
  L[Language] -->|is written with| W[Writing<br/>script, orthography]
  W -->|decides which measurements<br/>and settings make sense in| TD
  W -->|decides which values fit in| TS
  subgraph T[Typography]
    TD[The typeface's design<br/>baseline, heights, kerning,<br/>small caps, figures]
    TS[The text settings<br/>size, line height, tracking,<br/>trim, measure]
    TD -->|makes the team check| TS
  end
  subgraph C[Code]
    F[The font<br/>shapes, kerning, ascent, descent]
    R[Text rendering<br/>browser or design tool]
    F -->|gives shapes and numbers to| R
  end
  TD -->|is delivered by| F
  TS -->|are saved in| S([Text style or token])
  S -->|carries the settings to| R
  R -->|places the lines in| P[Components<br/>button, table, card]
  N[Content] -->|fills| P
  P -->|show text that is legible<br/>and readable, or not, to| H((A person))
```

**The two events that move everything.**
On nearly every page the change starts in one of two places, and this is what makes the pages one system:

1. **The typeface changes.** The heights, the kerning, the small caps and the digits change with it. The numbers in the text style stay the same.
2. **A language is added.** Its script may have no capitals, may join its letters, or may be shown in another font.

### Where each term stands, and the one line only it has

| Term | Where | Its own line, in short |
| --- | --- | --- |
| [Typography](../../terms/typography.md) | The part itself | Several settings that only work together: one changes > check the others |
| [Baseline](../../design-terms/typography/baseline.md) | Typeface's design | Moves up or down > the text moves, the centred icon does not |
| [Cap height](../../design-terms/typography/cap-height.md) | Typeface's design | Capitals get taller > the icon lined up with their middle has to move |
| [x-height](../../design-terms/typography/x-height.md) | Typeface's design | Lowercase looks smaller at the same 16px > the team raises the size |
| [Ascender](../../design-terms/typography/ascender.md) | Typeface's design | Reaches up to the line above > the line height has to go up |
| [Descender](../../design-terms/typography/descender.md) | Typeface's design | Reaches down to the next line or the button's edge > less room under it |
| [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) | Font | Two numbers in the file > place the text in its line, even when nothing is drawn there |
| [Kerning](../../design-terms/typography/kerning.md) | Typeface's design, carried in the font | Comes with the font and only works inside one font > nobody can set it with a token |
| [Tracking](../../design-terms/typography/tracking.md) | Text setting | One value added everywhere > pulls apart what a script keeps together |
| [Letter spacing](../../design-terms/typography/letter-spacing.md) | Typeface's design, and a text setting | One decision, three ways to write it: `50`, `0.05em` or `5%` > design and code differ when somebody copies the number |
| [Line height](../../design-terms/typography/line-height.md) | Text setting | How much room each line gets |
| [Leading](../../design-terms/typography/leading.md) | A word for a text setting | One word, two amounts > the design and the code differ |
| [Vertical trim](../../design-terms/typography/vertical-trim.md) | Text setting | Cuts the box to the letters > now the font sets the height of the button |
| [Line length](../../design-terms/typography/line-length.md) | Text setting | Characters in a line > the maximum width has to follow the typeface and the script |
| [Measure](../../design-terms/typography/measure.md) | A word for a text setting | A number of characters in a guideline > somebody turns it into a width |
| [Small caps](../../design-terms/typography/small-caps.md) | Typeface's design | Asked for but not in the font > the browser fakes them, and nobody is told |
| [Figure styles](../../design-terms/typography/figure-styles.md) | Typeface's design | Digits of different widths > prices do not line up |
| [Script typeface](../../design-terms/typography/script-typeface.md) | Typeface's design | The handwriting look covers few scripts > the next language loses it |
| [Legibility](../../design-terms/typography/legibility.md) | The result, one character | A shape can be taken for another > something is copied wrongly |
| [Readability](../../design-terms/typography/readability.md) | The result, a block of text | Many settings together > one change can tire the reader |
| [Vertical text](../../terms/vertical-text.md) | Writing | The line runs down > height and width change places |

---

## 2. The terms

### Typography

- **Kind, part:** the name of the part itself.
- **Why people use it:** "Typography is the visual component of the written word" [Butterick].
- **When a team meets it:** the typeface changes, or a language is added.
- **Lines**
  1. A text style holds several values > the typeface changes > the same numbers now give another look (x-height, cap height, width of the symbols) > the team checks size, line height and tracking again. Definition, and the pages of those terms.
  2. A language is added > two languages in one script can need other values: English and Vietnamese > the line height goes up > buttons and rows grow > a theme gives the token another value.
  3. The way to the screen: the typeface is delivered by the font > the browser or tool places the text with the settings > the component shows it.
- **Matters when:** the typeface or the languages change.
- **Case:** Vietnamese, as in line 2.
- **Readers:** designer: a text style is one decision made of several. Developer: which values reach the code. Linguist: which part of the writing system touches which setting. AI agent: never change one value alone.
- **Not true for:** nothing in it depends on a script.

### Cap height, x-height, Ascender, Descender

| Term | Its line | Sources | Not true for |
| --- | --- | --- | --- |
| [Cap height](../../design-terms/typography/cap-height.md) | New typeface > taller capitals > their middle is higher > the icon that was set to it is too low > the team moves it up by half the difference | [GF], [CSS-inline], Lora and Cormorant Garamond measured | Scripts with no capitals, such as Arabic, Hebrew, Devanagari, Thai, Han |
| [x-height](../../design-terms/typography/x-height.md) | New typeface > shorter lowercase > the text looks smaller at 16px > the team chooses 18 > the line and the button grow | [GF], [MDN], Open Sans and Georgia measured | The same scripts |
| [Ascender](../../design-terms/typography/ascender.md) | New typeface or script > taller parts > touch the line above > line height up > rows grow | [GF], [alreq] | "Above the x-height" holds only where there is an x-height |
| [Descender](../../design-terms/typography/descender.md) | What is below the text: the next line, or the edge of the button | [GF], [alreq], [CSS-inline] | A script whose symbols do not sit on a bottom baseline |

- **Readers, all four:** designer: what to look at again when the typeface changes. Developer: the number in the font is not the reach of one glyph. Linguist: which scripts have the measurement at all. AI agent: do not carry a rule from one script to another.
- **x-height and apparent size:** a peer-reviewed review supports "looks bigger": "Faces with larger x-height fractions appear to be bigger than those with smaller fractions" [Legge]. It also says that this is "not proven by rigorous laboratory studies".

### Ascent and descent

- **Kind, part:** two numbers in the font. Code. They stand on the border: designed with the typeface, read by software.
- **Lines**
  1. New font > other ascent and descent > the text sits higher or lower in the same line height > a label looks off-centre.
  2. Line height left to the font (`normal`, Auto) > a second font's numbers can push lines apart. With a number they do not: "Metrics from fonts other than the first available font only impact the layout bounds of an inline box with line-height: normal" [CSS-inline]. The second half belongs to [Fallback font](../../programming-terms/fonts/fallback-font.md).
- **Not the same as** ascender and descender: a mark can reach past the ascent. True in every script.
- **Case:** ฎู goes below the descent in Noto Sans Thai Looped.
- **Readers:** designer: why a label moved when the size did not. Developer: `ascent-override`, three pairs. Linguist: tall marks can pass the limit. AI agent: do not read them as the height of a letter.

### Kerning

- **Kind, part:** an adjustment between particular glyphs. Designed with the typeface, carried in the font.
- **What it is:** "a kerning pair is the same adjustment, but determined by the type designer", with "instructions embedded directly within in a font file" [GF-kern; "within in" is theirs].
- **Why people use it:** so that a word looks evenly spaced. Some pairs "tend to look gappy and loose" without it [Monotype].
- **When a team meets it:** a new headline font.
- **Lines**
  1. Pairs live in the font > the font changes > other pairs, or none > the gap in a large headline changes > nobody touched a setting. Its own line.
  2. The team cannot repair it in the system: no token adds pairs > it is decided when the font is chosen. Its own line too.
  3. Kerning works between glyphs of **one** font. Run: "T" in Inter beside "o" in Lora was as wide as the two alone; in Inter alone they moved closer. So where a fallback font shows one letter inside a word, that letter has no kerning with its neighbours.
- **Matters when:** the font changes and type is large.
- **Case, run:** a headline changes from Raleway to Open Sans. In Raleway the "o" of "To" moves under the "T", by 11% of the font size: at 60 pixels, about 7 pixels. The Open Sans on Google Fonts has no kerning feature in its file, and the "o" does not move. Same words, size and tracking. The run shows that the gap is wider; whether it looks wrong is judged by eye.
- **Readers:** designer: test "To", "Yo", "AV" before choosing. Developer: `font-kerning` cannot add pairs. Linguist: some Arabic and Devanagari fonts have kerning too. AI agent: "kerning" in a request often means tracking.
- **Not true for:** a monospaced font (Courier New: no change, run), and Japanese set with no extra space.

### Tracking

- **Kind, part:** a text setting. Typography, applied by text rendering.
- **Why people use it:** "usually helps with the readability of all-caps text" [GF-track]; small text; to take space away in very large type. None is called primary.
- **When a team meets it:** a small label, a label in capitals, a large headline.
- **Lines**
  1. **Its own line.** One value goes between all characters > some writing keeps symbols together > the space can pull them apart. What happens depends on the script **and** on the software:

     | Text, tracking on | What the source expects | What happened in the run |
     | --- | --- | --- |
     | Arabic كتب محمد | "must not apply spacing" if the connections would break [CSS-text] | **Nothing inside the words,** in both browsers: كتب was 187.8 wide with and without it. The label did not break, and the style had no effect inside the words |
     | Hindi नमस्ते | Space "after each syllable" [ilreq] | Both browsers broke the bar along the top. **Firefox kept स्ते together, at `0.12em` Chrome split it into स् and ते** (at `0.05em` it still looked whole in both) |
     | Thai อยู่ | Not looked up | Marks stayed with their consonant, in both browsers |
     | Latin, plain typeface | Letters stand apart | Space after every letter |
     | Latin, connected handwriting (Pacifico, `0.12em`) | Not found | **The connections broke,** Chrome |
     | Latin with a ligature (`office` in EB Garamond) | "user agents should not apply optional ligatures" [CSS-text] | The ligature came apart, Chrome |

  2. More space > a wider label > the button has to grow. Run: SETTINGS at 14px in Inter: 69 pixels, 75 at `0.05em`, 83 at `0.12em`, the value a reader must be able to set (WCAG 2.2, 1.4.12, Level AA: a requirement).
- **Matters when:** a value chosen for one script reaches text in another.
- **Case:** a button label style with `0.05em`: English in capitals gets easier to read > the product adds Hindi > the same style breaks the bar > the theme sets zero for Hindi > the word is whole again. Hindi is the stronger case, because it can be seen in a browser.
- **Limits:** space did not break Arabic words in either browser. It may in other software: MDN warns that "Applying letter spacing may lead to the text looking broken" [MDN-ls]. Setting zero for joined scripts is still sound, because Figma, InDesign, Safari and phones were not tested.
- **Readers:** designer: decide it for each language. Developer: zero for Arabic and Hindi, by theme or `:lang()`; test both browsers. Linguist: the unit is a syllable, a joined group or a letter, by script. AI agent: never copy a Latin value.
- **Not true for:** "all the characters" is what the setting asks for; the software makes exceptions, as above.

### Letter spacing

- **Kind, part:** the space between the characters. Every font comes with its own, so it starts in the typeface's design. It is also the name of the text setting in Figma and CSS that adds or removes space, which typographers call tracking. A full page since 2026-12-29, and a pointer to Tracking before.
- **Its line:** a guideline says 50 > `0.05em` in CSS > `5%` in Figma > a Figma variable reads the number as pixels > the same decision comes out differently in design and code.
- **Readers:** designer: which box takes which unit. Developer: em, so that it follows the text size. Linguist: how much space can be added depends on the script. AI agent: convert, do not copy the number.

### Leading

- **Kind, part:** a word for a text setting. It stands on the line between people and tools, not in a part.
- **Line:** a guideline says "24 point leading" > in print that is the whole step, in CSS only the extra (L = line-height - (A + D) [CSS-inline]) > somebody adds 24 to the font's own height > the lines are too far apart > cards and rows differ between design and site.
- **Case in numbers:** Open Sans at 16px sets aside about 22 (107% + 29%, run). 24 as the whole step gives 24. 24 as extra gives about 46.
- **Matters when:** a number is handed over.
- **Readers:** designer: ask which one. Developer: save it as `line-height`. Linguist: Japanese has two words for the two amounts. AI agent: do not turn "leading" into a CSS value without asking.
- **Not true for:** "baseline to baseline" in Japanese.

### Vertical trim

- **Kind, part:** a text setting that changes how text meets spacing. Typography > text rendering > components.
- **Why people use it:** Figma says that it "allows text layers to behave like other components in your layout" [Figma].
- **When a team meets it:** a label looks too high or too low with equal padding.
- **Lines**
  1. **Its own line.** Without trim, the line height sets the height of the box, and the font does not matter. With trim, the box ends at the letters > **the font now sets the height of the button.** Run, 16px text, 24px line, 12px padding:

     | Font | Not trimmed | Trimmed to capitals and baseline |
     | --- | --- | --- |
     | Open Sans | 48 | 35.4 |
     | Inter | 48 | 35.6 |
     | EB Garamond | 48 | 34.4 |

     So: trim is switched on > the button loses about 13 pixels > the padding has to be chosen again > a new font changes the height once more, by about a pixel here.
  2. The script decides whether the edge exists: no capitals, no cap height that means something.
  3. The language: Ế in Inter reaches 110 where H reaches 73, per 100 of font size (run) > at 16px about 6 pixels stand outside the box > leave room, or do not trim.
- **Matters when:** trim is switched on, the font changes, or the label is translated.
- **Case:** line 1, from Open Sans to EB Garamond.
- **Support, run:** Chrome refused `leading-trim`; the property is `text-box`. MDN does not list the CJK edges as valid, but Firefox 162 accepted `text-box: trim-both ideographic ideographic` and cut a Japanese label from 24 to 16.5 pixels. Chrome 159 did not. This is December 2026.
- **Readers:** designer: note that the component is trimmed. Developer: `text-box`, not `leading-trim`. Linguist: marks above and below are outside the box. AI agent: do not compare padding of trimmed and untrimmed.
- **Not true for:** capitals as an edge, in a script without them. Devanagari: the bottom baseline is not where its symbols line up.

### Measure

- **Kind, part:** a text setting that belongs to the width of a component. Typography > components.
- **Why people use it:** controlling it "helps readers' attention flow easily from one line to the next" [USWDS].
- **When a team meets it:** a wide page, a new typeface, a new script.
- **Lines**
  1. **Its own line.** The column keeps its width > the typeface changes > more or fewer characters fit > the measure changes though nobody touched the layout. Run, one English text at 16px in 600 pixels:

     | Typeface | Characters in a line, on average |
     | --- | --- |
     | Montserrat | 69 |
     | Open Sans | 79 |
     | EB Garamond | 92 |

  2. A wider column > longer lines > harder to find the start of the next line [Butterick-line] > a maximum width > or more line height: "Generally, longer lines need more generous line spacing" [GF-meas]. This is common advice with mixed evidence, so the width comes first (January 2027).
  3. Script: a CJK character is about twice as wide > half as many.
- **Matters when:** the column, the typeface or the script changes.
- **Case:** Open Sans to EB Garamond: 79 becomes 92, over Butterick's 90 and over the 80 in WCAG 2.2, 1.4.8 (Level AAA) > the team makes the column narrower or the text larger.
- **Limits:** long lines are not simply slower. A study on screens found that long lines (100 characters) were read **faster** than very short ones (25), with the same comprehension, and that people judged the long ones "least easy to read" and 55 "easiest to read" [Dyson]. For some readers long lines are a "significant barrier" [WCAG-148].
- **Readers:** designer: a maximum width for text. Developer: `em` or `rem`, not `px`; `ch` is not a character count. Linguist: count in the script itself. AI agent: a number without its script means nothing.
- **Not true for:** the numbers in Thai, where marks add to the count and not to the length; vertical text, where the measure is a height.

### Small caps

- **Kind, part:** a set of glyphs that a typeface may include. Typography, carried in the font.
- **Why people use it:** for "words which would otherwise be set in all caps, such as acronyms", to avoid "disrupting the flow of text" [OpenType].
- **When a team meets it:** an acronym, a small heading.
- **Lines**
  1. **Its own line: the silent fake.** The text style asks for small caps > the font that arrives has none > the browser shrinks capitals > thinner strokes, and no warning > the acronym blends in badly.
  2. The font on the site is not always the whole font. **Case, run:** EB Garamond has real small caps in its file (`smcp` and `c2sc`). The copy that Google Fonts sent to the page in December 2026 did not, and both browsers faked them. With the whole file, the same CSS showed the real ones. Seen side by side, the fake UNICEF is lighter than the words around it.
  3. Script without case > nothing to change > the meaning that the style carried is lost > another way to show it. Run: Arabic and Hindi labels were the same width with and without `small-caps`. With `all-small-caps`, Chrome 159 shrank them to 70% and Firefox 162 did not.
- **Matters when:** the font changes, somebody serves another copy of it, or the label is translated.
- **Readers:** designer: check the font on the site and not only in the design tool. Developer: `font-synthesis-small-caps: none` makes the gap visible. Linguist: only scripts with two cases. AI agent: do not add small caps to an Arabic or Hindi style.
- **Not true for:** every script without letter case.

### Figure styles

- **Kind, part:** sets of glyphs for the same digits. Typography, carried in the font.
- **Why people use it:** tabular figures are "essential for one purpose: vertically aligned columns" [Butterick-fig]; oldstyle fits running text; lining fits capitals.
- **When a team meets it:** a table of prices, a timer.
- **Lines**
  1. **Its own line.** The digits have different widths > the amounts do not line up, or a timer moves as it counts > harder to compare. The font decides, and so does the text style that asks for tabular.
  2. Asking is not enough: if the font has no tabular set, nothing changes and nothing warns.
  3. A script's own digits: run, Noto Sans Thai: ๑๑๑๑ was 218 wide and ๐๐๐๐ 228, also with `tabular-nums`. In Noto Sans Arabic and Devanagari the native digits were equal. So test the digits that the product shows.
- **Matters when:** numbers stand in a column or change, and the font changes.
- **Case, run in both browsers:** a price table at 16px moves from Open Sans to DM Sans, and the style asks for `tabular-nums` in both. Open Sans: `1,111.11` and `8,000.00` are both 63 pixels wide. DM Sans: 36 and 69. The DM Sans file on Google Fonts has no `tnum` feature. The decimal points and digits no longer stand under each other.
- **Limits:** the OpenType specification says "Tabular widths will generally, but not always, be the default" [OpenType]. Of 18 families from Google Fonts that were tried (not a sample), 10 had digits of different widths by default, Inter, Montserrat and Lora among them. So in some fonts all digits have the same width to begin with, and in others they do not.
- **Readers:** designer: test with kerning off, and with a line of each of the ten digits, because in some fonts only one digit has another width. Developer: `tabular-nums` does nothing without the feature. Linguist: other digits are other characters, not a style. AI agent: check the font before promising aligned columns.
- **Not true for:** a monospaced font has only one width.

### Script (typeface)

- **Kind, part:** a kind of typeface. Typography, in the design of the typeface.
- **Why people use it:** the feeling of handwriting for a brand.
- **When a team meets it:** a brand picks one for headings; then a language is added.
- **Lines**
  1. **Its own line.** A brand uses a handwriting typeface > the font covers few scripts > a heading in another script is shown in a fallback > the words are there and the feeling is gone > the team chooses a style for that script with somebody who reads it.
  2. In Arabic, joined letters are not a sign of handwriting.
  3. Connected letters in Latin > tracking pulls them apart (run, see Tracking) > the text style for it needs zero.
  4. Harder to tell apart > not for labels and fields. This belongs to Legibility.
- **Matters when:** the brand has such a typeface and adds a script.
- **Case, run in both browsers:** Pacifico, listed by Google Fonts as handwriting, holds Latin, Cyrillic and Vietnamese [GF-pac]. "Welcome" looked like brush writing; مرحبا and नमस्ते, with the same style, were shown in plain fonts from the computer.
- **Readers:** designer: a partner typeface for each script. Developer: name that font in the list. Linguist: "script" has two meanings. AI agent: `script` in a token name is ambiguous.
- **Not true for:** "looks like handwriting because the letters connect" is a Latin idea.

### Legibility

- **Kind:** a result, seen on single characters. Not a part.
- **Line:** typeface, size and colour together > two shapes too alike > a password, code or parcel number is copied wrongly. Its own, because it happens to one character.
- **Case:** the brand changes to a handwriting typeface > a second typeface for labels and fields.
- **Note:** "legibility does affect readability" [GF-leg], so the two are related and not two halves.
- **Readers:** designer: a test string for each script. Developer: `slashed-zero`, and its trap. Linguist: dots in Arabic. AI agent: never use a Latin test for another script.
- **Not true for:** the x-height advice, in scripts without lowercase.

### Readability

- **Kind:** a result, seen on a block of text.
- **Line:** many settings meet here > one of them changes > the reader gets tired, though every symbol is clear.
- **Note:** it also depends on "the person's unique attributes" and "what the text itself says" [GF-read]. Typography is one of three.
- **Matters when:** there is a lot to read.
- **Readers:** designer: choose size, line height and measure together. Developer: a box that can grow. Linguist: test with a reader of the language. AI agent: the WCAG numbers are what a page must survive, not a recipe.
- **Not true for:** word spacing in scripts without spaces between words.

### Vertical text

- **Kind, part:** a script rule. Writing.
- **Line:** a language is set top to bottom > the line runs down > line height becomes the width of a column, and measure its height > the component turns with it. "The line-height property always refers to the logical height" [CSS-wm].
- **Case, run:** a button with 保存 is 64 × 40. Vertical, with left and right padding fixed by name: 56 × 48. With logical padding (`padding-inline`): 40 × 64, the same button turned.
- **Not true for:** scripts that are not set vertically. Latin letters inside vertical text usually rotate.

---

## 3. Easy to mix up: which page has the detail

The other pages may still say the connection from their own side; see [the README](README.md#which-page-has-the-detail).

| Question | Home | The others |
| --- | --- | --- |
| Adding or removing space between all characters; what each script expects | [Tracking](../../design-terms/typography/tracking.md) | Letter spacing: what to set for each script, in a short table. Script typeface: one line on connected letters |
| The space that a font comes with; the value in Figma and CSS; pixels in a variable | [Letter spacing](../../design-terms/typography/letter-spacing.md) | Tracking: how to convert its number |
| Space between two glyphs; what is in the font | [Kerning](../../design-terms/typography/kerning.md) | Tracking: "adds to it", one line |
| "Kerning" said for tracking | [Tracking](../../design-terms/typography/tracking.md), Common mistake | Kerning: the Figma field |
| How much room a line gets; which value | [Line height](../../design-terms/typography/line-height.md) | All others: link, no values |
| What the word in a guideline means | [Leading](../../design-terms/typography/leading.md) | Line height: one line |
| Taking the space above and below away; height of a trimmed button | [Vertical trim](../../design-terms/typography/vertical-trim.md) | Cap height: one step in its chain |
| Lining an icon up with the capitals | [Cap height](../../design-terms/typography/cap-height.md) | Baseline: the icon that does **not** move |
| Text that looks smaller at the same size | [x-height](../../design-terms/typography/x-height.md) | Readability, Legibility: one line |
| Lines that touch | [Ascender](../../design-terms/typography/ascender.md) (above), [Descender](../../design-terms/typography/descender.md) (below) | Line height: how to fix it |
| The number in the font file | [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) | Ascender, Descender: last paragraph |
| Telling one character from another; slashed zero | [Legibility](../../design-terms/typography/legibility.md) | Figure styles: link |
| Moving through a paragraph; WCAG 1.4.12 as a whole | [Readability](../../design-terms/typography/readability.md) | Tracking, Line height: their own value only |
| Characters in a line; the maximum width; `ch` | [Line length](../../design-terms/typography/line-length.md) | Readability: one row. Measure: the word, and the ruler sentence |
| Capitals that blend in; faked small caps | [Small caps](../../design-terms/typography/small-caps.md) | [Faux bold](../../programming-terms/fonts/faux-bold.md): the same idea for weight |
| Digits that line up | [Figure styles](../../design-terms/typography/figure-styles.md) | [OpenType features](../../programming-terms/fonts/opentype-features.md): one row |
| A brand's handwriting style in another script | [Script typeface](../../design-terms/typography/script-typeface.md) | Legibility: labels and fields |
| Which font shows a missing character | [Fallback font](../../programming-terms/fonts/fallback-font.md) | Kerning, Script typeface: one step |

**In one line each**

- **Kerning, tracking, letter spacing:** one pair, from the font. All characters, changed by the team. The space itself, and the name of the setting in Figma and CSS.
- **Line height, leading, vertical trim:** the room for a line. An older word for it, or only the extra part. Taking the extra away at the first and last line.
- **Ascender, ascent:** a part of one glyph. A number for the whole font.
- **Cap height, x-height:** to the top of the capitals. To the top of the short lowercase letters. Neither exists for a script without case.
- **Legibility, readability, measure:** one character. A block of text. One of the things that decides the second.
- **Small caps, figure styles:** other shapes for letters. Other shapes or widths for the same digits. Both need a font that holds them.
- **When the font does not have it:** small caps are faked, figures stay as they are, and a script typeface is replaced by a fallback.

## 4. Limits

### No page may claim

- That tracking breaks Arabic words in every browser. Chrome 159 and Firefox 162 left them whole.
- That every browser puts the space after a Devanagari syllable. Chrome 159 did not.
- That tabular figures are the default in most fonts, or that `tabular-nums` makes columns line up in any font.
- That a font "has" small caps because the design tool shows them.
- That Google Fonts removes small caps. What was tested is one copy it sent in December 2026.
- That long lines are read more slowly, or that one measure is best. In the one study opened, reading speed and people's own opinion pointed different ways, and the quoted numbers are for Latin or for CJK.
- That WCAG asks for a line height of 1.5, a tracking of 0.12em or lines under 80 characters. WCAG 2.2, 1.4.12 (Level AA) asks that nothing is lost when a reader sets such values, and 1.4.8 (Level AAA) that a reader can get them.
- That cap height, x-height or small caps apply to all text. They apply to scripts with two cases.
- That a script typeface can be found for every script, or that the joined letters of Arabic are a style.
- That studies prove the effect of x-height on apparent size.
- That a gap, an icon or a label "is wrong" from a measurement alone. That is judged by eye, so it "can look" wrong.
- That a token or a text style can add kerning, small caps or figures to a font.
- "Most" without a source. For all pages, "it matters when" is what the sources carry.
- A result from a run without the browser and the month. It can change with the next version.

### Not tested, not found

- Not tested: Figma, InDesign, Safari, Windows, phones, screen readers.
- Not found: a W3C text on tracking in Thai, or on connected handwriting typefaces in Latin.
- Not searched for: a peer-reviewed study on measure outside Latin.
- Dyson and Haselgrove 2001, often quoted for 55 characters: the paper could not be opened, so only the 1998 abstract was used.
- Firefox has no result for the Pacifico and `office` tracking rows.
- The quotes on the cluster's pages were looked for at their sources on 2026-12-28: 327 were found by script, and twelve from Google Fonts, which the script cannot read, in a browser. One that the script reported as missing, on Vertical text, is there: the source page uses special hyphens.
- Not opened again: two more quotes from Google Fonts on Line height and one on Typography, the Apple pages, and Material 3.

## Sources

| Name | Address |
| --- | --- |
| alreq | https://www.w3.org/TR/2025/DNOTE-alreq-20251002/ |
| Butterick, -fig, -line | https://practicaltypography.com/what-is-typography.html, https://practicaltypography.com/alternate-figures.html, https://practicaltypography.com/line-length.html |
| CSS-inline | https://www.w3.org/TR/2024/WD-css-inline-3-20241218/ |
| CSS-text | https://www.w3.org/TR/2026/CRD-css-text-3-20260814/ |
| CSS-wm | https://www.w3.org/TR/css-writing-modes-4/ |
| Dyson | Dyson and Kipping, Visible Language 32.2, 1998, abstract: https://journals.uc.edu/index.php/vl/article/view/5671 |
| Figma | https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties |
| GF, MDN | Google Fonts Knowledge and MDN, the pages cited on each term's page |
| GF-kern, -leg, -meas, -read, -track | https://fonts.google.com/knowledge/glossary/kerning_kerning_pairs, https://fonts.google.com/knowledge/glossary/legibility, https://fonts.google.com/knowledge/glossary/measure_line_length, https://fonts.google.com/knowledge/glossary/readability, https://fonts.google.com/knowledge/glossary/tracking_letter_spacing |
| GF-pac | https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/METADATA.pb |
| ilreq | https://www.w3.org/TR/2020/WD-ilreq-20200529/ |
| Legge | Legge and Bigelow, Journal of Vision 11(5):8, 2011: https://jov.arvojournals.org/article.aspx?articleid=2191906 |
| MDN-ls | https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing |
| Monotype | https://support.monotype.com/en/articles/8949273-glossary |
| OpenType | https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae (small caps), https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt (`tnum`) |
| USWDS | https://designsystem.digital.gov/components/typography/ |
| WCAG-148 | https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html |

**The quotes, in full where the text above cuts them**

- [CSS-text]: "it must not apply spacing between any pair of that script’s typographic letter units at all". It is a rule for when the browser cannot stretch the connections.
- [ilreq]: "the space needs to be introduced after each syllable for correct representation".
- [Dyson]: "Long lines (100 characters) were found to be read faster than very short lines (25 characters), while comprehension remained constant" and "The long lines were considered least easy to read, and moderate line lengths (55 characters per line) easiest to read".
- [WCAG-148]: "For people with some reading or vision disabilities, long lines of text can become a significant barrier".

## The runs

Widths were measured at 100px unless another size is given.

- Tracking: the same word with `letter-spacing` 0 and `0.1em`. Control: SETTINGS grew by 80, eight times ten.
- Kerning (Chrome only): "To" with `font-kerning: normal` and `none`. Raleway 109.3 and 120.5, Open Sans 115.2 and 115.2.
- Digits: `1111` and `0000`, with and without `tabular-nums`. Control: Inter 163 and 252 became 259 and 259. Different by default: Inter, Raleway, Montserrat, Poppins, Playfair Display, Work Sans, Lora, DM Sans, Alegreya, Pacifico. Equal: Open Sans, Roboto, Source Sans 3, Lato, EB Garamond, Newsreader, Noto Sans, IBM Plex Sans.
- Small caps: "unicef" with `font-synthesis-small-caps: none`. The Google Fonts copy of EB Garamond did not change, the whole file did.
- Features in a font file: read from the files in https://github.com/google/fonts, folder `ofl`.
- Measure: one English text of about 1,660 characters, divided by its number of lines.
- Trim (all three fonts in Chrome; Open Sans and EB Garamond gave the same text height in Firefox): a box with 12px padding, and `text-box: trim-both cap alphabetic`.
