# 0038. "Why it matters" shows how a change travels

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
"Why it matters in design systems" shows the term as one part of a system: when to pay attention to it, and how one change leads to the next.
On many pages the section had become a list of separate effects, and the templates asked for that: "Keep up to about four points as bullets".
Sam Gordashko saw it on Autonym on 2026-12-26: the section "seems to have lost its systems thinking perspective".
She named her own section on Script as the one "to benchmark against".

**Who decided what.**
Sam asked for the approach to be adapted to each cluster, and for a table where the section gets long: "But the concept of using systems thinking as a mental model still applies."
About a separate section for examples, she said: "some entries they will be helpful, in others they will end up being overkill."
After her two notes on Autonym were in, she approved it: "looks great! You can go ahead to roll it out".
Claude reads that as a yes to the approach on that page, for the other pages too.
The wording of the rules, the three kinds of term, the test and the rules for guidance tables are Claude's.

**What was turned down, by Claude:**

- **Bullets with one effect in each.** Fresh AI readers of the old Autonym could not say what leads to what.
- **A sentence for writers to fill in:** "When ___ changes, [term] changes, so ___ has to change". Script and Line height both failed it, and "has to" pushes a writer to claim more than the source does.
- **Numbered steps.** A draft of Autonym with them was easier to retell, but it put parts in an order that was not true.
- **A table with the usual order of parts in each cluster.** A writer who tried the rules on Kerning did not need it.

### Why it matters:
The glossary exists to show how terms are connected.
Each fact on a page can be right while the connections are gone, and a check of the facts does not notice.

### Implementation notes:
Two AI readers retold sections without their titles. The longest path was one step on the old Autonym, and two or more on Script, the new Autonym and Line height.
The tests were small, with a few readers and one run each, so they are hints.
Pages change when their cluster is reviewed.
Writing systems & scripts is Sam's own text, so those pages stay as they are.
The pages to copy win over the rules, because Sam wrote or approved them.

**Open:** the form on design token, design system and systems thinking pages, where the section says what goes wrong without the term and what a team can do with it.
Sam has said "its just the mental model that we need to apply across all the clusters of docs we have in the system so far", and Claude reads that as true for those pages too. Whether they keep that form is still a question for her, so their template stays as it is.

**Added 2026-12-26, tables:** when the section is a table, the table is enough, and no paragraph is added after it to make a chain (Claude's proposal, after Sam's note on Language; see [0039](0039-a-page-does-not-say-that-something-is-advice.md)).

**Added 2026-12-26, after 20 more pages were written this way (Claude's proposals):** a fourth kind of term, one made of requirements, where the section follows what fails when one part is missing.
Every "so" is checked by itself, because reviewers found more wrong links between facts than wrong facts.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Why it matters in design systems" and "Guidance"); `CONTRIBUTING.md` ("Entry format"); `language-terms/linguistics/autonym.md`.
