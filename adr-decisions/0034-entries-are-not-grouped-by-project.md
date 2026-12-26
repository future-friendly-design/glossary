# 0034. Entries say what a term affects, and are not grouped by project

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
An agent that planned a voice app with only the glossary found Phoneme through the word "speech", because no page used words such as "voice assistant".
Claude's first answer was to open each point under "Why it matters in design systems" with a project, such as "A voice assistant", and to plan the work on the entries around projects.
Sam Gordashko turned that down on 2026-12-26: "I don't wan't to group anything by a project, thats not the point of the glossary."
Claude proposed the rest: each point opens with what the term affects in a design system, such as line height or form fields, and a project can still be mentioned in a sentence, so that somebody who searches for it finds the term.

### Why it matters:
The glossary explains how terms are connected, and that holds for any project.
A page arranged by project would hide the connection behind one use of it.

### Implementation notes:
Sam suggested another way to help people who arrive with a project: "We could add some metadata as project types that it could be helpful in for example."
It is not built, and the field's name and its list of types are not decided.
GitBook's documentation does not say whether an AI tool that reads the published site sees a page's frontmatter, so that has to be checked first.

**Added 2026-12-26:** the points no longer each open with one thing the term affects, because the section now follows how a change travels ([0038](0038-why-it-matters-shows-how-a-change-travels.md)). Not grouping by project still holds.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Why it matters in design systems"), moved there on 2026-12-26 from `maintainer-docs/how-the-glossary-works.md`; `language-terms/linguistics/phoneme.md` was the first example.
