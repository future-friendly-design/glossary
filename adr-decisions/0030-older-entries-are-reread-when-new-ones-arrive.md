# 0030. Older entries are reread when new ones arrive

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
After a group of related entries is added, the older entries they relate to are read again beside them, and improved.
Sam decided this on 2026-12-25: "as we add more docs, we need to go back through them and make they help strengthen the other concepts they are related to."
The alternative was to add only the links both ways, as [0018](0018-links-between-entries-go-both-ways.md) asks.
Links show that two entries are connected, but not how.

### Why it matters:
An older entry was written before its neighbours existed, so it can be vaguer than it needs to be, or disagree with them.
On the first pass, over 77 entries, four readers found about 55 places to improve.
In one of them, the same brand had two names.

### Implementation notes:
How it is done is Claude's choice.
Do it once per group of entries, not once per entry.
Look for four things: two pages that disagree, a page that a newer one could make clearer, the same long explanation on two pages, and two terms that a beginner would mix up with nothing to say how they differ.
A new sentence has to teach something, such as how two ideas differ. A sentence that only mentions the other page is not worth adding.
A short meaning of a word may repeat from page to page, because a reader may see only one section.
Do not change a first sentence, a `summary` or a "Common mistake" on this pass. Suggest it to Sam.
Check a finding against its source before using it: on the first pass, one suggested fix was the wrong way round.

### Documented in:
AGENTS.md ("When you add an entry, update these too"); [0018](0018-links-between-entries-go-both-ways.md).
