# 0022. Other names for a term are in the frontmatter and shown on the page

**Status:** Proposed; showing the names on the page waits for Sam
**Last updated:** 2026-12-25

### What we learned:
An entry lists the other common names for its term, when there are any.
Sam decided this on 2026-12-24, while working on design tokens: "we also need to have common alias for each glossary entry so they can be found when people search for the wrong term."
Claude proposes that each name goes in two places: in `aliases`, and in an "Also called" section that a reader can see.
The newer design token entries are written that way.
The alternative is keeping them only in the frontmatter, where a reader does not see them.

### Why it matters:
Teams and languages use different words for the same thing, and someone may arrive with a name we do not use.
Seeing it on the page tells them they are in the right place.

### Implementation notes:
How close in meaning a word has to be is open.
Claude proposes that an alias means the same thing as the term, and that a broader, narrower or related word gets a link or its own entry.
Where another team uses the name for something else, the page says so.
Claude also proposes that each name has a source.
CONTRIBUTING.md already asks for an "Also called" section when a term has another name, so if Sam decides against it, that line changes too.
CONTRIBUTING.md and AGENTS.md also describe aliases as other names for the same thing, and would change if she decides on something wider.

Most older entries do not show their other names yet.
On 2026-12-25, 137 entries had aliases, and only 31 of those had an "Also called" section.

### Documented in:
CONTRIBUTING.md ("Entry format"); the `aliases` field and "Also called" section of each entry.
