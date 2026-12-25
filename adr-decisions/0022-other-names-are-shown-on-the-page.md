# 0022. Other names for a term are in the frontmatter and shown on the page

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
An entry lists the other names people use for its term twice: in `aliases`, and in an "Also called" section that a reader can see.
Sam decided this on 2026-12-24, while working on design tokens: "we also need to have common alias for each glossary entry so they can be found when people search for the wrong term."
The rejected alternative is keeping them only in the frontmatter, where a reader does not see them.

### Why it matters:
Teams and languages use different words for the same thing, and someone may arrive with a name we do not use.
Seeing it on the page tells them they are in the right place.

### Implementation notes:
An alias means the same thing as the term.
A broader, narrower or merely related word is not an alias; it gets a link or its own entry.
Where another team uses the name for something else, the page says so.
Each name needs a source.

Older entries do not all follow this yet.
On 2026-12-25, 137 entries had aliases, and 84 of those had at least one that did not appear on the page.

### Documented in:
CONTRIBUTING.md ("Entry format"); the `aliases` field and "Also called" section of each entry.
