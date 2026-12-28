# 0038. "Why it matters" shows how a change travels

**Status:** Accepted, with the opening, the form and the test replaced by [0040](0040-why-it-matters-starts-with-sams-template.md)
**Last updated:** 2026-12-28

> Revision note (2026-12-28): the section now starts with a template that Sam gave, and every page uses its words.
> [0040](0040-why-it-matters-starts-with-sams-template.md) replaces the rule below that a page "takes the move and not the words", the kinds of term with a form of their own, the test, and the open question about design token, design system and systems thinking pages.
> What still holds: the term is one part of a system, and every "so" is checked by itself.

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

**Added 2026-12-27, the opening:** pages written with these rules could still open too close to the subject.
Sam said about several of them: "its lost the systems thinking approach to writing the why it matters in design systems sections."
About Baseline she said: "WE also don't mention a design system until the end of the section."
She then proposed a new first sentence for Baseline, "If we zoom out to look at the entire design system, the baseline is a part of the typography text rendering part of the system for horizontal languages that run ....".
Claude tidied it and wrote the second sentence, and she said to the two together: "yes this is good."
Later that day she changed "part" to "parts" in the first sentence: "text rendering part should be parts because typography and text rendering ad two parts of a system map".
So a term can belong to more than one part of the map. The examples of parts in the template are Claude's.
She asked for it to be passed on to the agents "who are struggling to understand how to write this section from a systems thinking perspective". The rest of that section is not approved yet.
What the opening teaches is Claude's reading: zoom out and name the part or parts of the system map that the term belongs to, say what it helps a team decide on something they know, say when to pay attention to it, then follow one real case, and only then zoom in to the technology.
A page takes the move and not the words, because the same first words on every page would read as copies.
To make room in the template, the small trial behind "An AI reader has to be Opus" moved here: Opus caught the sentence that Sam had found 2 of 2 times, and Sonnet 0 of 4.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Why it matters in design systems" and "Guidance"); `CONTRIBUTING.md` ("Entry format"); `language-terms/linguistics/autonym.md`.
