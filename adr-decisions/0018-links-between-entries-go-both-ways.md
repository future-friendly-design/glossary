# 0018. Every link between two entries goes both ways

**Status:** Accepted
**Last updated:** 2026-12-26

> Revision note (2026-12-26): on a page with the newer shape, the link back is in its Backlinks block, which a script writes.
> A link inside a Backlinks block is not itself a link that needs one back; see [0036](0036-groups-of-related-terms-and-a-backlinks-block.md).

> Revision note (2026-12-26, later): the rule is the same, and one case can wait.
> When a page with the References layout ([0037](0037-the-references-part-of-a-page.md)) links a page that still has the older list, the check counts the missing link back in a reminder and does not fail.
> Converting that other page adds it, because a script writes the Backlinks.
> This is Claude's choice. It lets one writer convert a cluster without editing pages that belong to another writer, or to Sam.

### What we learned:
When one entry links to another, the second lists the first under "Related terms and mentions".
A passing mention counts, not only a close relationship.
Sam decided this on 2026-12-24: "When it glosses a word in the doc or is related conceptully, we should be linking it, thats why the bottom of each doc has a section for these links. Otherwise agents and humans will miss the connections."
Two alternatives were rejected: linking back only when the other page states a fact about the term, which Claude had proposed, and the earlier habit of linking from a narrow term up to its parent but not back down.

### Why it matters:
The glossary works as a graph, and a page nothing links to is hard to find, however good it is.
When the Typography section was first merged its own links were complete, but about 260 links back to it were missing on other pages.

### Implementation notes:
A new entry is not finished until pages that already mention its term link to it.
Pages for broad terms, such as Language and Script, now have very long lists, which Sam accepted.
The details from here on are Claude's choices.
Add the link on words that are already there; do not write a sentence only to carry it.
When a new entry makes an older one clearer, improving the older page is a separate step, in [0030](0030-older-entries-are-reread-when-new-ones-arrive.md).
Leave a word alone when it is used in another sense, such as "the leading edge".
Landing pages are left out, because they list their section by design, and a topic overview does not have to list the pages that link to it.

### Documented in:
`scripts/check_glossary.py`, which fails a pull request with a missing link back; `scripts/backlinks.py`; AGENTS.md ("When you add an entry, update these too"); [0012](0012-check-new-entries-with-a-github-action.md).
