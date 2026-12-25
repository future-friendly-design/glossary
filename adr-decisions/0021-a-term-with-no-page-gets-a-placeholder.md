# 0021. A term that other pages need, but that has no page, gets a placeholder page

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
When a new entry relies on a term with no page yet, we make a short placeholder page for it and link to that.
Sam suggested this on 2026-12-24, when she questioned the rule that a tag has to be a term with a page: "You can always create the stub pages which ends up being a to-do list of whats next."
She then said that every mention could be linked at once, which is better than leaving it and forgetting.

### Why it matters:
Links to the term are made while the pages are being written, so nobody has to come back and find every mention later.
The placeholders are also the list of what to write next.

### Implementation notes:
A placeholder has `status: drafted`, the summary "Entry in progress." and a note that the entry is being written.
Add its path to `UNFINISHED` in `scripts/check_glossary.py`, or the check fails on the missing sections; take it out when the entry is written.
It is listed in `SUMMARY.md` and on its section's landing page like any other entry, and has a "Related terms and mentions" section as soon as a page links to it.
Claude proposes that someone contributing from outside does not have to make one; naming the missing term in the pull request is enough.
A placeholder says nothing about the term's meaning, so nobody can mistake it for a definition.
On 2026-12-25 one was left, Pure alias.
The choice was made while the site was unpublished, so Claude proposes looking at any placeholders again before it is published.

### Documented in:
`design-terms/design-tokens/pure-alias.md`; AGENTS.md ("How to look something up").
