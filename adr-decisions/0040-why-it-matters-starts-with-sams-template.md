# 0040. "Why it matters" starts with Sam's template, in her words

**Status:** Accepted, with the parts under "What Claude proposed" still proposed
**Last updated:** 2026-12-28

### What we learned:
"Why it matters in design systems" starts with a template, and a writer fills in the blanks:

> If we zoom out to look at a design system, {topic} is part of {its larger system}, and is related to {one to three others}. It matters because {what changes for a person or a team}.

Then come one real case, told plainly, and what to check, if there is something.

**What Sam decided.**
On 2026-12-27 she wrote the first sentence of this section for Baseline, which begins "If we zoom out to look at the entire design system".
On 2026-12-28 she gave it again, as a template to fill in from the research:

> If we zoom out to look at a design system, the {topic} is part of the {system-of-systems} and related to {system-of-systems}
>
> and then describe why it matters in design systems?

She asked for a text that is "technically accurate down to specific details, but written in a way that is thoughtful, catered to the audience, and simple to understand (grade 7 reading level perhaps) why it matters in design systems."
The same day she said about Ethnologue: "the language is pretty cryptic ... What even are we trying to say here?"
And about all of it: "The glossary should be simple to read and understand."

**What Claude proposed:**

- Every page uses these words. This is Claude's reading of "fill in the template".
- The words "It matters because", and one to three related parts in the opening.
- One real case, and then what to check.
- The test: a new reader says in their own words why the term matters, and then draws the map.
- The map of the section is for checking the connections, and its words do not go on the page.
- The list of pages that keep their own openings, because Sam wrote or approved them.

**What this replaces in [0038](0038-why-it-matters-shows-how-a-change-travels.md):**

- "A page takes the move and not the words, because the same first words on every page would read as copies."
- The kinds of term, each with a form of its own. One of them followed what fails, and Sam had said that a failure "isn't why it matters in design systems, its a common mistake".
- The test that asked a reader to retell a change in at least two steps.
- The open question about design token, design system and systems thinking pages. Sam had answered it: the mental model applies "across all the clusters of docs we have in the system so far".

### Why it matters:
The rule about the move and not the words was Claude's, and not Sam's.
The template quoted her sentence, and then told every writer not to use it.
So writers wrote around it, and the pages came out hard to understand, although their facts had been checked.
She had to give the same sentence twice.

The worry behind the rule was that pages would read as copies.
People and agents often read one page and not twenty, and a start they know helps them find where a term belongs.

### Implementation notes:
The blanks can hold more than one larger system, because Sam said on 2026-12-27 that a term can belong to two parts of a system map.
Each blank is a claim, and is checked like any other.
Grade 7 is a guide. The text on Ethnologue that Sam called cryptic measured 7.8, so a low grade alone does not make a text clear.
A page gets the template when its section is next written or reviewed.
When Sam gives the words for a template, they go in as she gave them, and a limit that Claude would add is a question for her (Claude's proposal, in the README of the templates).

**Open:** on design token, design system and systems thinking pages, whether the case keeps showing what goes wrong without the term.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Why it matters in design systems"), and the other templates in that folder; `maintainer-docs/how-the-glossary-works.md`; `CONTRIBUTING.md` ("Entry format"); `AGENTS.md`.
