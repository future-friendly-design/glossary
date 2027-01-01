# Template: a family of scripts

For a page that gathers several scripts, as a family or a group.
A family has no single name of its own, letter case or set of rules, so the [template for one script](one-script.md) does not fit.
The page is a map of the family: it says what carries over from one member to another, and what does not.
Its main message is to check each script, and never the family as a whole.

Read [every-page.md](every-page.md) for the parts that all pages share.

**Pages to copy:** [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md), a family with a common ancestor, and [CJK](../../language-terms/writing-systems-and-scripts/cjk.md), a group that shares engineering concerns.

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition`, then the info callout | Every one |
| `### What unites the members` | Every one: a table of shared features |
| `### Members` | Every one: a table of the scripts |
| `### In practice` | Every one |
| `***` | Every one |
| `## References` | Every one |
| `### Related terms and mentions` | Every one |
| `### Further learning` | Every one |
| `## Cited sources` | Every one |

There is no "Why it matters in design systems". The last column of the first table does that job.

## What is particular to this kind

**Frontmatter.** `depth: core`, with `writing-systems-scripts` in `tags`. It is an ordinary term, so it has no `entry_type`.

**Definition.** Say what kind of group it is ("a family of related scripts", "a collective term for ...") and what unites it.
Then say plainly that it is a family and not a single script, so you design for each one. Give the source for that warning, as Brahmic scripts does with Unicode's.
Do not show a sample from one member here, because that puts one member ahead of the others. The Example column in the Members table does the showing.

**The info callout** is the same as on a page about [one script](one-script.md), with the family's name.

**What unites the members.** Three columns: `| Shared feature | Across the {family} | Design systems |`.
The last column says what carries over in the design work.
What does not carry over is in the Definition, in the last column of Members, and in In practice.

**Members.** Four columns: `| Script | Languages | Example | Distinctive in the family |`. CJK writes "group" in place of "family".

- The lead-in says that the list is not complete. Add rows and links as pages are written.
- Link the script where it has a page.
- Example is the script's own name, copied from its page. Leave it empty where there is no page.
- The last column says how that script differs from the shared pattern. Check it for each script, and link the terms it names.

**In practice.** Cover the exact script you need, with a font. Reuse what you have built, and test each member again. Check each script and not the family. End with the invitation to contribute, as on a page about one script.

**Sources.** Number the claims in the tables, in reading order.

## State

| | |
| --- | --- |
| State | Settled |
| Last changed | 2026-07-07: the first version, made from the template for one script |
| Older shape | None. Both pages match, and both have the References layout |
| Before you edit | The text on these pages is Sam's own writing. Agents add only the part below the `***`. They may link a word that already stands above it (Claude's reading), and correct a fact that a primary source shows to be wrong, with the source, and tell her about the fact afterwards. The full rule is in [How to convert a cluster, "Before you start"](../convert-a-cluster.md#before-you-start). Suggest any other change to her |
