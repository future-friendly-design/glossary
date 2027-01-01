# 0041. Facts about the term are in the Definition, and "Why it matters" only connects

**Status:** Accepted, with the parts under "What Claude proposed" still proposed
**Last updated:** 2027-01-01

### What we learned:
"Why it matters in design systems" brings no new fact about the page's term.
Those facts are in the Definition, and the section builds on them.

**What Sam decided,** on 2026-12-28, about the page on Ethnologue:

> If you want to call to free pages in the why it matters, then in the defintiion we should explain that there is a free and paid version of the resource and the information differs. WE shouldn't be introduciing new facts about the topic in the why it matters to a design system section. That section is about connecting the dots from the topic to the rest of the glossary and other not-yet documented parts of a design system.

The same day she asked about the example there: "How is any of this related to ethnolog or SIL Global?"
And about two pages on resources, she said that the Definition was "missing the governing agency and a link to the actual resource".

**What Claude proposed,** from those words:

- Somebody in the real case uses the page's term, and each paragraph says what the term does there.
- A page about a resource, a standard or an organization says early in the Definition who runs it, and links to the resource itself. Its first sentence can link who runs it.
- A fact about another part of the system, such as what a script needs, can still be in "Why it matters", with its source or a link.

**What we turned down:** letting the case bring in a fact about the term where the story needs it, with its own source.
Pages did that before, also for facts with a correct source.

### Why it matters:
A reader met a fact for the first time in the middle of an example, and stopped to ask what it was.
Somebody who opens a page only for its Definition missed the fact.

### Implementation notes:
A few words that explain the term again are not a new fact, because some readers see only one section.
When a case needs a fact about the term, put the fact in the Definition first, with its source.
Older pages are checked when they are next reviewed.

2027-01-01: [0042](0042-settings-in-tools-and-code-have-their-own-section.md) adds that where a setting is in a tool is no fact about the term, so a list of settings can have a section of its own.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Definition" and "Why it matters in design systems"); `maintainer-docs/entry-templates/README.md`; `CONTRIBUTING.md` ("Entry format"); [0040](0040-why-it-matters-starts-with-sams-template.md).
