# 0045. The word that people look up counts

**Status:** Accepted, with the parts under "What Claude proposed" still proposed
**Last updated:** 2027-01-01

### What we learned:
Two names can mean the same thing, such as measure and line length.
What counts is the word that people look up, and not only which word is the term of the field.

**What Sam decided,** on 2027-01-01.
Only Measure had a page, with "line length" as another name.
Asked if Line length should be a short page that leads to Measure, or the main page, she said:

> we should match the approach between tracking, leading and letter spacing for example. Letter spacing got an entry. As a designer with 10 years experience I have no idea what measure is and I wouldn't think to look for it. I would look for line length to understand what the token name in my system means.

So Line length gets an entry, and the word that people look up counts.
What each of the two pages holds is not decided.

**What Claude proposed,** from those words, for Line length and Measure too:

- Every second name that people look up gets a full page.
- The word that people look up has the numbers, the tables and the steps. The word of the field has a shorter page that leads there.
- The page that is there already changes in the same pull request: the other name leaves its `aliases`, and the detail moves.
- Two names for the same thing are in `related`, and not in `contrasts_with`.
- Line height and Leading are the pair to copy, because they already work like that.
- A pointer is only for a second name when the one thing to say is how it differs from the main term. [Alphasyllabary](../language-terms/writing-systems-and-scripts/alphasyllabary.md) and [Logosyllabary](../language-terms/writing-systems-and-scripts/logosyllabary.md) stay as they are.

**What this replaces:** a proposal of 2026-12-26, that the term of the field has the main page and the other name gets a pointer.
It came from Sam's words of 2026-12-26: "letter spacing is only what its called in Figma, if its not an actual typography term and tracking is, then tracking should be the main page with letter spacing being the other name for it, or a new entry entirely because they aren't quite the same."
The sources then showed that letter spacing is a typography term too, and she said on 2026-12-29: "If its in the glossary we should be defining it, and letter spacing is a key part in legibility and readability."

### Why it matters:
Somebody who meets a name in a design tool or a token looks for that name.
When only a word they do not know has a page, they may not find it.

### Implementation notes:
Two full pages can say the same things twice.
So the shorter page (proposed) says what its word means and where somebody may meet it, and links to the detail ([0019](0019-a-fact-lives-on-one-page.md)).

### Documented in:
`maintainer-docs/entry-templates/short-pages.md` ("A second name for the same thing"); `CONTRIBUTING.md` ("Frontmatter"); `AGENTS.md`.
