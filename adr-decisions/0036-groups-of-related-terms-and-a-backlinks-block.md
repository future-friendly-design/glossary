# 0036. Related terms are in groups, and a script writes the Backlinks

**Status:** Accepted
**Last updated:** 2026-12-26

> Revision note (2026-12-26, later): [0037](0037-the-references-part-of-a-page.md) replaces the shape of the groups.
> They are closed, each term has a reason, and a term that a table links is in a group as well.
> The Backlinks block is as described here.
> Since later that day no page has the visible groups, and the checks no longer know that shape.

### What we learned:
"Related terms and mentions" held one long A to Z list, with the terms a page explains and every page that links to it mixed together.
On Language it had 137 terms, and Sam Gordashko said: "I'm not sure how the majority of them are connected."
The section now has two parts: a few groups of terms, always visible, and a closed Backlinks block.

Sam decided on the groups on 2026-12-26: "It then turns into something useful a person or agent could use to understand how something is related and go learn more."
Separate Backlinks, and closing long lists, were her ideas too.
Claude chose one block for all of them, and proposed a goal and a question as the label of each group.

What counts as a backlink is Claude's choice: a link from another page's text, tables or related terms, and never one from another page's Backlinks.
The alternative was to count every link, as before.
Then two pages could keep each other on the list when neither one mentions the other.

### Why it matters:
A reader can choose where to go next by what they want to do.
Nothing is lost for somebody who wants the full list, and nobody has to keep it up to date by hand.

### Implementation notes:
A person or an agent who has read the pages writes the groups, because a label is only honest if somebody read them.
`scripts/backlinks.py` writes the block, and only the block.
It takes the sections, with their names and their order, from `SUMMARY.md`, and puts the page's own section first.

`scripts/check_glossary.py` checks each page that has the block: it is whole, it lists every page that links here and nothing else, and its names and counts are right.
A term that the page's text links has to be in a group, a table or the Backlinks.
It does not compare the names of the sections with `SUMMARY.md`, so that a change in the sidebar never blocks somebody else's pull request. `python3 scripts/backlinks.py --check` prints a note about those.

Pages are changed one cluster at a time, and both shapes pass until then.
An older page's one list mixes both kinds of link, so all of it still counts.
The numbers in Backlinks go down as those pages are changed.
On 2026-12-26 Language was the only page with the newer shape.
A small test on that page is the reason for the labels: one AI reader for each version, so it is a hint.

### Documented in:
`scripts/backlinks.py`; `scripts/check_glossary.py`; `maintainer-docs/entry-templates/every-page.md`; `AGENTS.md`; [0018](0018-links-between-entries-go-both-ways.md).
