# 0037. Everything below the line is one part of the page, called References

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
The part of a page below the `***` had grown one section at a time: Also called, Related terms and mentions, Further reading, Sources.
Sam Gordashko designed one layout for all of it, and it was tried on [Line height](../design-terms/typography/line-height.md).
She decided on 2026-12-26, first "agree on the layout", and after seeing it on the site: "The bottom section in gitbook looks awesome!"

The layout, in order:

1. `## References`
2. **Parent:** the term this one is nested under, from `child_of`. It is left out when there is none.
3. **Also called:** one line for each other name, with a link to somebody who uses it.
4. `### Related terms and mentions`: closed groups. The label of a group is a goal, its question and a count, and each term has a short reason.
5. The Backlinks block, last in that section.
6. `### Further learning`
7. `## Cited sources`

**Who decided what.**
Sam proposed the References heading, the parent, the names with their sources, the closed groups, and the names "Further learning" and "Cited sources".
Claude proposed a reason beside each term, and keeping the words "Also called". She approved the layout with both in it.
Sam decided the order inside a group the same day: "the words in each section appear in english alphabetical order. Right now it looks to be random."

**What was turned down.**
Keeping the page as it was, and the same layout with no reasons.
In a small test, two AI readers for each version, readers of the old page found a reason for 13 and 18 terms, and readers of the layout with reasons found one for 30 and 30.
It is one page and a few readers, so it is a hint. AI readers also see the text in closed groups, so it says nothing about how closed groups feel to a person.

### Why it matters:
A page is read as a lesson first and as a map second, and one heading now separates the two.
A list of terms does not say how they are connected, and a reason does.

### Implementation notes:
The groups are the full map, so a term that a table on the page already links is in a group too. The parent has its own line, and needs no group.
This replaces the rule in [0036](0036-groups-of-related-terms-and-a-backlinks-block.md) that a group leaves those out, and its groups that are always visible.

These details are Claude's choices:

- A to Z goes by the name shown and ignores capitals. The groups keep the order that their writer gave them, with the ones a reader needs first at the top.
- A term is in one group, the one it fits best.
- A term that the page names only to say that it means something else, such as Script (typeface) on Line height, can stay out of the groups when it links back, because the Backlinks have it. When it does not link back, it goes in a group, with the difference as its reason.
- A name that has a full entry of its own is not a search keyword on this page, so that a search finds that entry ([0022](0022-other-names-are-shown-on-the-page.md)).
- While pages are converted, a link from a converted page to a page with the older list does not have to be linked back at once ([0018](0018-links-between-entries-go-both-ways.md)).

`scripts/references.py` checks the layout, and `scripts/check_glossary.py` runs it on every page that has any of the layout's headings.
It cannot see whether a reason is true, or whether a goal fits its terms, so a person or an agent who has read the pages checks those.

Pages are converted one cluster at a time, and every shape passes until then.
On 2026-12-26 Line height has this layout, and so do Thai script and Diacritic, as examples for Sam. The pages in Language & linguistics have the groups of 0036, and all others have one A to Z list.

**Added 2026-12-26:** all 60 pages of Writing systems & scripts were converted later the same day.

**Added 2026-12-26, later:** all 21 pages of Language & linguistics were converted too.
No page has the always visible groups of 0036 any more, so the templates and the checks no longer know that shape.
A page with a closed block and none of the layout's headings is a problem now, because it is a mix of two shapes.
The one A to Z list still passes.

**Added 2026-12-26, one page left:** the other sections are converted too, so 232 pages have the layout.
Only [Vertical text](../terms/vertical-text.md) still has the A to Z list. It is in `terms/`, and not in the folder of its section, Writing systems & scripts.

**Added 2026-12-26, every page:** Vertical text was converted later the same day, so all 233 written entries have the layout, and the guides no longer describe the older one.
`scripts/check_glossary.py` still accepts the older headings, so that a page brought back from an older branch does not fail the check on `main` (Claude's choice).

**Added 2026-12-26, the number of groups:** asked whether the 13 groups on [Language](../language-terms/linguistics/language.md) are too many, Sam decided: "13 groups closed isn't too many if they are genuinely helpful. Thats why they are in collapsible."
Claude reads this as a rule for every page: there is no fixed limit, and each group has to help a reader.

**Open:** a page with a parent no longer links the landing page of its section. Whether it should is not decided.

### Documented in:
`maintainer-docs/entry-templates/every-page.md`; `scripts/references.py`; `scripts/check_glossary.py`; `scripts/backlinks.py`; `scripts/keywords.py`; `AGENTS.md`; `CONTRIBUTING.md` ("Entry format").
