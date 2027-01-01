# 0019. A fact is explained on one page, and other pages link to it

**Status:** Accepted
**Last updated:** 2027-01-01

> Revision note (2026-12-28): the full explanation is still on one page. Other pages may say the same connection from the side of their own term, in a sentence or two with a link, because Sam wants "to teach the same concept from multiple perspectives"; see [0040](0040-why-it-matters-starts-with-sams-template.md).

### What we learned:
When a reader or an agent cannot find something the glossary already says, we add a link to the page that says it, not a second copy.
The path starts at the language or script and leads outward: in 2026 that was from the Japanese scripts to Measure, which held the facts about line length in Japanese. Since 2027-01-01, [Line length](../design-terms/typography/line-length.md) holds them, and Measure leads there ([0045](0045-the-word-that-people-look-up-counts.md)).
Sam decided this on 2026-12-24, after a test in which an agent missed facts that were there: "If the agents don't know how to find the information or that it exists, more words isn't going to help".
She was talking about facts on languages and scripts; applying it to every kind of fact is Claude's reading.
The rejected alternative is a table on the Typography page that sums up each script's needs.

### Why it matters:
Two copies of a fact drift apart when only one is corrected.
A link keeps one place to check and one place to fix.

### Implementation notes:
This is about facts, not short explanations.
A page still explains an unfamiliar word in a few words where it appears, even if another page defines it, because each entry has to make sense on its own.
Gaps in what the glossary covers are expected.

### Documented in:
This record; [0018](0018-links-between-entries-go-both-ways.md) for how links work.
