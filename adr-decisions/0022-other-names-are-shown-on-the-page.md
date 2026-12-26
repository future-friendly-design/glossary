# 0022. Other names for a term are in the frontmatter and shown on the page

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
An entry lists the other common names for its term, when there are any.
Sam decided this on 2026-12-24, while working on design tokens: "we also need to have common alias for each glossary entry so they can be found when people search for the wrong term."

GitBook's search does not read `aliases`.
It reads a field called `keywords`, up to 20 for each page, of up to 100 characters each ([GitBook docs](https://gitbook.com/docs/docs-as-code/git-sync/frontmatter), read 2026-12-26).
Claude proposed to copy the names there, and Sam decided on 2026-12-26: "Agree on 1 - adding keywords".

Claude had asked whether to keep an "Also called" section on the page.
Sam decided where it goes the same day: "instead of removing, could it be a part of the bottom references section? related, backlinks, etc?"
It is now after the `***`, first, before "Related terms and mentions".
The alternatives were to keep the names only in the frontmatter, where a reader does not see them, and to leave the section between the teaching sections, where it interrupted them.

### Why it matters:
Teams and languages use different words for the same thing, and someone may arrive with a name we do not use.
The search finds the page, and seeing the name on it tells them they are in the right place.

### Implementation notes:
People edit `aliases`, and `scripts/keywords.py` writes `keywords` from it. The check says when the two differ.
Claude proposed that the names in `tool_names` are keywords too, when they are another word than the term.
On `main` a difference is only a reminder, because pages saved in GitBook arrive there directly.
A keyword that somebody adds in GitBook has to go in `aliases` as well, or the next run takes it out.

These parts are still Claude's proposals:

- An alias means the same thing as the term. A broader, narrower or related word gets a link or its own entry.
- Where another team uses the name for something else, the page says so.
- Each name has a source.
- A name that has a full entry of its own is not a keyword here, so that a search finds that entry. `scripts/keywords.py` leaves it out. A short page that only points here does not count.
- A common other name can also be in the Definition, when it helps somebody understand the term.

The section moved on 85 pages in one pull request, and its wording did not change. Its source numbers did, so that they still go up in reading order.
Line height was rewritten the same day, and its section moved then.
Most older entries that have aliases do not have the section yet.

On a page with the References layout ([0037](0037-the-references-part-of-a-page.md)), "Also called" is a line and a list under `## References`, and no longer a heading. Each name links somebody who uses it.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Also called"); `scripts/keywords.py`; `CONTRIBUTING.md` ("Entry format"); `AGENTS.md`.
