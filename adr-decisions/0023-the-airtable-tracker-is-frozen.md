# 0023. The Airtable tracker is parked, and the entries are the record

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
The glossary had a second copy of its data in Airtable: each term's status, tags, parent and groupings.
We no longer update it, and nothing is copied into it.
Sam decided this on 2026-12-24, because it is expensive and meant doing the same work twice; Claude had recommended not updating it.
The rejected alternative is copying every change across.

### Why it matters:
There is one place to change a fact, and no second copy to fall behind.

### Implementation notes:
Relationships are read from the entries themselves: `related` and `tags` in the frontmatter, links in the text, "Related terms and mentions", and the groups on each landing page.
Something uncertain is raised in the pull request, not in the tracker.
What the tracker was good for was seeing every term in one grid and spotting missing links.
`scripts/check_glossary.py` now finds missing links; a grid built from the frontmatter is an idea, not a decision.
**Added 2026-12-26:** that grid is now decided, as a view in Obsidian that also shows what the maintainer has read; see [0033](0033-the-record-of-what-the-maintainer-has-read-is-in-each-entry.md).

### Documented in:
This record; [0010](0010-term-relationships-is-a-tree-vs-faceted-groupings.md), which describes the tracker's structure; AGENTS.md ("Accuracy and honesty").
