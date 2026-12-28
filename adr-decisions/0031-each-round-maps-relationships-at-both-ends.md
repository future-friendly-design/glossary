# 0031. Each round of work maps the relationships, at both ends

**Status:** Accepted
**Last updated:** 2026-12-28

### What we learned:
Before a term is added or reviewed, its relationships to the rest of the glossary are mapped, and each one is checked on both pages.
The glossary was built one cluster at a time, so an older page can state a fact that affects a newer page without saying so.
The Thai script page was one: Thai needs more space between lines, and the page linked to Line height only in the list at the bottom.
Sam Gordashko decided this on 2026-12-26: "each round of reviews, or adding a new part into the system, should be mapped out so we can understand the relationships and how this new part strengthens the whole, as well as influences other parts of the system that previously existed."
She also set its limit: "What I don't want is to bloat every term with all the information".
The alternative was a table of layers (script, font, tool, token, code) on every typography entry, which Claude proposed and then withdrew, because it would repeat much the same rows on every page.

### Why it matters:
Somebody who starts at a language or a script can follow the reasons to every decision it affects.
[0018](0018-links-between-entries-go-both-ways.md) makes sure that a link exists at both ends; this makes sure that the page says why.

### Implementation notes:
Sam asked for these to be looked at together: the term, its `child_of` term, its `contrasts_with` terms and any child terms.
How it is done is Claude's choice, as follows.
For each related page, ask whether the relationship is stated in the text at both ends, and not only in "Related terms and mentions".
The page that holds a fact says, in one or two sentences, which decision the fact affects, and links to the page about that decision.
That page explains the decision, so the full explanation is in one place; see [0019](0019-a-fact-lives-on-one-page.md). Each page may say the connection from its own side ([0040](0040-why-it-matters-starts-with-sams-template.md)).
Where the two pages only mention each other, the bottom list is enough.
Put the map in the pull request: each relationship, what each end said before, and what changed.
Ascender and Descender were the first round.

### Documented in:
AGENTS.md ("When you add an entry, update these too"); [0027](0027-fields-say-how-terms-connect.md) for the two fields; [0030](0030-older-entries-are-reread-when-new-ones-arrive.md) for rereading older entries.
