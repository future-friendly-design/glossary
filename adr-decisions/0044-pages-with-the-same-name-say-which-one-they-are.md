# 0044. Pages with the same name say which one they are

**Status:** Accepted, with the parts under "What Claude proposed" still proposed
**Last updated:** 2027-01-01

### What we learned:
One word can mean something else in each part of the system, and have more than one page.
"Script" is a set of symbols in writing, a style of typeface in typography, and instructions for a computer in programming.

**What Sam decided,** on 2027-01-01, about the page on script typefaces:

> For script typeface, we also need to call out that this is not to be confused with script from writing systems or script in programming! When we have the same term with different entires based on the part of the system its used in we should call that out across all touchpoints and be sure we are linking to the right term always.

So it is called out, at every touchpoint, and each link leads to the right one.
She has seen the idea of a box, and not its wording.

**What Claude proposed:**

- A box under the title of each page, with the same few words for a meaning in every box.
- The page is clear without the box: the field in brackets in the title, and a first sentence that says which meaning it is.
- The bare word as a title only for the meaning used most in the glossary.
- The full title as link text in the sidebar, on cards and in groups, and words such as "script typeface" in a sentence.
- When the other meaning has no page with the same name, a sentence at the end of the Definition, and only when somebody could do the wrong thing.

**What was turned down, by Claude:**

- Only a box. Somebody who comes from search first sees the title and the summary, and an AI agent may read one section.
- One page that lists the meanings ([0009](0009-disambiguation-hub-entries-may-use-custom-sections.md)). It is one more page to open, and each page already says where the others are.
- The same box for every second meaning. Character has a box inside its Definition, with a source and an explanation, because the other meaning there is the page Han characters, which has another name.

### Why it matters:
A designer and a developer can say the same word and mean different things.
A reader on the wrong page finds the right one before they read on.

### Implementation notes:
Script had a box before this record, in Sam's words, and it keeps them where they are still true.
It said that the computing sense "is out of scope in this glossary", which is false once that sense has a page.
So a new page gets its sentence in such a box, a sentence that it makes false is corrected, and Sam sees the words first (Claude's proposal).
No check looks for a link to the wrong meaning. A script can compare the words of a link with the titles, and it cannot see the meaning when the word fits, so a person reads the sentence.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Pages with the same name"); `maintainer-docs/entry-templates/short-pages.md`; `maintainer-docs/entry-templates/page-roles.md`; `CONTRIBUTING.md` ("Frontmatter"); `AGENTS.md`.
