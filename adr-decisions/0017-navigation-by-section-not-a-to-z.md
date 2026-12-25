# 0017. The site is browsed by section, not from A to Z

**Status:** Accepted; supersedes [0008](0008-alphabetical-backbone-topics-as-views.md)
**Last updated:** 2026-12-25

### What we learned:
Every entry is listed once in `SUMMARY.md`, nearly all under the section for their subject, such as Typography or Font terms.
Three topic overviews are listed under "Browse by topic".
Inside a section the sidebar is one flat list, and the headings that group the terms are on the section's landing page.
Claude proposed the flat list for Typography and Sam decided it on 2026-12-24; the sections drawn since follow it.
The A to Z list in 0008 was taken out earlier, step by step, as Sam reorganized the site in GitBook between June and August 2026.
That part is written down afterwards, from the history of `SUMMARY.md`.
The letter folders held terms that did not have a section yet; Sam said on 2026-07-03 that "Everyterm will have a home eventually."
[0011](0011-linguistic-clusters-as-dedicated-sections.md) gives another reason, that one long list hid what the glossary is for.
The rejected alternative for a section is a second level of folders in the sidebar.

Subjects that belong to design systems get sections too: Design tokens and Design systems were added on 2026-12-24.
Their entries are tagged with the section's parent term, `design-token` or `design-system`, which has its own page.
Claude proposed both sections and Sam decided to keep them.

### Why it matters:
A reader who opens a section sees related terms together, and the landing page explains how they relate.
Someone who knows the term they want can still use GitBook's search.

### Implementation notes:
A new section needs a landing page, its lines in `SUMMARY.md` and its name in the README's list; `scripts/check_glossary.py` checks all three.
Some pages keep an older address outside their section's folder, because other pages already link there.
Moving pages between sections is Sam's call.

### Documented in:
`SUMMARY.md`; each section's `README.md`; [0012](0012-check-new-entries-with-a-github-action.md).
