# 0027. Two fields say how terms connect

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
`related` says that two entries are connected, but not in what way.
Two optional frontmatter fields now say it: `child_of`, the one term an entry is nested under, and `contrasts_with`, the terms people easily mix it up with.
Claude proposed the fields and Sam approved the names on 2026-12-25: "yes the 4 field names are good to go."
The other two names are `content_type` and `covers`, which matter when pages from several repos are read together.
The alternative was keeping only `related`; a map made from that shows that terms connect and never why.

### Why it matters:
A reader often arrives with two words they cannot tell apart, and `contrasts_with` records exactly that.
With a parent on each entry, a person or a tool can read the glossary as a map, and not only as a list.

### Implementation notes:
Sam decided to add the fields one group of related pages at a time, because working through every page at once is too much.
An entry can be published without them.
The choices below are Claude's.
`child_of` holds one slug and keeps the meaning of "nested under" from [0010](0010-term-relationships-is-a-tree-vs-faceted-groupings.md).
When two terms could be the parent, one is chosen and the other goes in `related`.
`child_of` sets the hierarchy and `tags` only filter, even when both name the same entry.
A contrast is written on both entries, so that either page can be read alone, and the check fails when one side is missing.
`content_type` is not typed here, because every entry would say the same thing and a script can add it.
`covers` is for guides and articles, which say which terms they teach.
The check cannot tell whether a parent or a contrast is true; someone has to read the pages for that.

### Documented in:
`scripts/check_glossary.py`; `CONTRIBUTING.md` ("Frontmatter"); AGENTS.md ("How terms connect").
