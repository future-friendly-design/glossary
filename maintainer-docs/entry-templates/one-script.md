# Template: one script

For a page about a single script, such as Arabic, Thai or Hangul.
It is a guide to setting the script up in a design system: where the script's rules leave no room to be creative, and where they do.
It also makes gaps easy to see. Many scripts are endangered or have little written about them, so "Not yet documented, contributions welcome" is a real value for a cell, and an empty cell is not.

Read [every-page.md](every-page.md) for the parts that all pages share.
For a family of scripts, use [family-of-scripts.md](family-of-scripts.md).

**Pages to copy:** [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) for the shape of the whole page. For the rules table:

| The script | Copy |
| --- | --- |
| Runs right to left, and needs shaping | [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) |
| Runs left to right, and needs shaping | [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) |
| Needs shaping only in some cases | [Hangul](../../language-terms/writing-systems-and-scripts/hangul.md) |

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition`, then the info callout | Every one |
| `### {Script} profile` | Every one: a table of what identifies the script |
| `### {Script} rules and digital use considerations` | Every one: a table with sources |
| `### In practice` | Every one |
| `***` | Every one |
| `## References` | Every one |
| `### Related terms and mentions` | Every one |
| `### Further learning` | Every one |
| `## Cited sources` | Every one |

There is no "Why it matters in design systems". The last column of the rules table does that job, and is where a script fact points to a design decision (proposed).

`depth` is `core`, even though the page has In practice. The value for a designer is in the rules table and In practice, so this is not a mistake in the depth.

## Definition

The first sentence says that it is a script, links Script, and is the same as `summary`. The second names the type of script. There are two patterns:

- **The name has "script" in it:** "The {Name} script is used to write {languages}. It is an [alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md) ...". The link to Script is on the word inside the name.
- **It does not** (Devanagari, Hangul, Ol Chiki): "{Name} is a [script](../../language-terms/writing-systems-and-scripts/script.md) used to write {languages}. It is an ...".

Then one real sample, checked against a source, led in with "For example". Then who made the script and when, with a source, where that is known.

## The info callout

One callout comes after the Definition, and no other note repeats it:

```markdown
{% hint style="info" %}
This glossary doesn't cover every {Script} property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}
```

## The profile table

It identifies the script and nothing more.
The lead-in is: "These properties of {Script} apply to any language that uses it in its writing system. Beyond the script rules below, each language also defines its own conventions for using the script, known as its orthography.", with language, writing system, script rules and orthography linked.

Two columns, `| Property | {Script} |`, and these rows in this order:

| Row | What it holds |
| --- | --- |
| Autonym | The script's own name, in the script |
| Languages | Every language named anywhere on the page, even if it is only in a rules cell or the Definition |
| Letter case | Whether it has uppercase and lowercase |
| Marks | The kinds of mark, each linked |
| Numerals | Which digits it uses |
| Script type | Linked to the page for the type |
| Symbols | The kinds of symbol by name, not a chart of them |

Link the name of the property where it has a page.
Unicode block and complex text layout are in the rules table, not here.
Sources are optional here, because the same facts have theirs in the Definition or the rules table. Add one when a reader could doubt the claim, as Armenian does for Letter case.

## The rules table

The lead-in is: "If your design system supports languages that use {Script}, here are some considerations to keep in mind:".

Three columns: `| Rule or feature | How it works in {Script} | Design systems |`.

- Sort the rows A to Z by the words in the first column, and link each name.
- Every cell in the last column says something. A row that changes nothing in the design work belongs in the profile table.
- Each fact is in one cell only. Other cells point to it, as in "see OpenType above". To test this, correct one fact: it should take one edit.
- Number the claims in reading order, from the Definition through both tables. When you add or move a row, renumber the claims and the list of sources. For a simple script, the OpenType and Text shaping cells usually need no source.
- Show a feature that can be seen, with the real letters, such as كَتَبَ beside كتب, and not only in words.

**Rows on every script page.** They are there even when the answer is "not required", so that a missing row never looks like something nobody checked.

| Row | What it holds |
| --- | --- |
| Bidirectional text | On left-to-right scripts too, and never "not applicable": a line becomes bidirectional when a right-to-left name is placed in it. The design cell says that the inserted text needs the Unicode bidirectional algorithm, and to isolate content you do not control. The source for left-to-right scripts is the abstract of [UAX #9](https://www.unicode.org/reports/tr9/): "This annex describes specifications for the positioning of characters in text containing characters flowing from right to left, such as Arabic or Hebrew" |
| Complex text layout | Only the signal, "Not required" or "Yes, shaping required", and a pointer to the OpenType and Text shaping rows |
| Font (open source) | A free font that covers the script, usually from the Noto project, and a reminder to check every language you support |
| OpenType | The font's side: which features the font file must hold. For a simple script, standard features and no required shaping. For a complex one, the script's real features, looked up for that script in Microsoft's script development documents, the Unicode chapter or [r12a](https://r12a.github.io/scripts/), and given a source. Never copy one script's list to another, and never list right-to-left order as an OpenType feature |
| Text direction | The direction, linked to its own page. For a right-to-left script, this row holds mirroring: start and end in place of left and right, and which icons flip. Say that not everything flips, such as charts and media controls. Mirroring comes from the direction of the script, not from bidirectional text |
| Text shaping | The software's side. A correct font is needed and is not enough: a tool that places glyphs without shaping shows the script wrong, so test in real design tools. For a simple script, "Not required", because any tool shows it with the font |
| Unicode block | Each block, linked to its own chart, and a real note on font coverage |

**Rows only where the script has the feature:** joining, conjuncts, reordering, tone marks, matras, stacking, final forms, localized forms and so on.

**A Line height row of its own** where the script's marks or stacks need more room between lines, as on Thai. In a test, an agent said that the advice was easy to miss inside the Tone marks row. This is a newer row; see the state below.

## In practice

Four bullets: cover the script with a font, test it with real text and readers, use the conventions that [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes for each language, and an invitation to contribute what is not documented, with links to `CONTRIBUTING.md` and the [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool).
Leave out the OpenType features here, because the rules table has them.

## State

| | |
| --- | --- |
| State | Settled |
| Last changed | 2026-12-26: a Line height row of its own, because an agent that followed the Thai page did not find the advice (Claude's proposal). Before that, 2026-07-10: the rows that every page has, sorted A to Z |
| Older shape | None. All 23 pages have the same sections and all seven shared rows. All 23 have the References layout |
| With a Line height row | Arabic, Devanagari, Latin and Thai. Nobody has checked yet which other scripts need one |
| Small slip | On [Syloti Nagri](../../language-terms/writing-systems-and-scripts/syloti-nagri.md), the Font row is out of A to Z order |
| Before you edit | The text on these pages is Sam's own writing. Agents add only the part below the `***`. They may link a word that already stands above it (Claude's reading), and correct a fact that a primary source shows to be wrong, with the source, and tell her about the fact afterwards. The full rule is in [How to convert a cluster, "Before you start"](../convert-a-cluster.md#before-you-start). Suggest any other change to her |
