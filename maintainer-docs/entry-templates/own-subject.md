# Template: Sam's own subjects

For every entry in design tokens, design systems and systems thinking, including those directly in `design-terms/`.
Sam Gordashko teaches these subjects, so the page keeps two things apart: what holds for any team, and her way of doing it ([record 0028](../../adr-decisions/0028-our-own-approach-has-its-own-section.md)).

Read [every-page.md](every-page.md) for the parts that all pages share.

**Page to copy:** [Naming convention](../../design-terms/design-tokens/naming-convention.md) for `core`, and [Design token](../../design-terms/design-token.md) for `deep`.

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition` | Every one |
| `### Why it matters in design systems` | Every one |
| `### In your tools and code` | Only for a real list of settings; see [every-page.md](every-page.md#in-your-tools-and-code). No page has it yet |
| `### How teams do it` | Leave out when teams do not really differ |
| `### Common mistake` | Only when there is one that has been seen first-hand |
| `### Future friendly approach to ...` | Every one. The title ends with the topic |
| `***` | Every one |
| `## References` | Every one. Holds the parent, and the other names when there are any |
| `### Related terms and mentions` | Every one |
| `### Further learning` | Every one |
| `## Cited sources` | Every one |

There is no Example and no In practice. Her examples and her advice go in the approach section.

## What is particular to this kind

- **Definition:** Sam's own sentence first where she has one ([record 0020](../../adr-decisions/0020-design-system-terms-start-from-sams-teaching.md)), then text that holds for any team.
- **Why it matters in design systems:** starts with [the template](every-page.md#why-it-matters-in-design-systems), and explains the term in the same breath. The case can show what goes wrong without the term and what it lets a team do. It has to hold for any team.
- **How teams do it:** three or four published design systems side by side. Each name links to the page where the words were checked.
- **Also called,** under References: leave it out when no other name has a source. Each name has a source. Where another team uses the same name for something else, say so.
- **Common mistake:** it comes from what Future Friendly Design has seen first-hand in its work, so it is stated plainly. An agent's own idea of a mistake comes out, or goes to Sam as a question. It does not go in the next section, which holds only her way. Never cut one because you cannot find where it came from; ask.
- **Future friendly approach to ...:** one bold sentence with the idea, then her example and advice, as something to try. It ends by leaving room for another way.
- Each section has to make sense to someone who reads only that section, and names its own term.
- The page is `deep` when it has a Common mistake, and `core` when it does not.

## State

| | |
| --- | --- |
| State | Settled |
| Last changed | 2027-01-01: "In your tools and code" can be used here too (Claude's proposal); see record 0042. 2026-12-28: "Why it matters" starts with Sam's template here too, because she said that the mental model applies "across all the clusters of docs we have in the system so far"; see [record 0040](../../adr-decisions/0040-why-it-matters-starts-with-sams-template.md). 2026-12-25: "How teams do it" and "Future friendly approach to ..." replaced Example and In practice, so that readers can tell the definition from one team's way of working |
| Older shape | The opening of "Why it matters", on every page. Otherwise none. All 77 written entries have the approach section. The 78th page, [Pure alias](../../design-terms/design-tokens/pure-alias.md), is a placeholder. All 77 have the References layout |
| Without "How teams do it" | [Extended collection](../../design-terms/design-systems/extended-collection.md), [Relationship](../../design-terms/systems-thinking/relationship.md) and [System](../../design-terms/systems-thinking/system.md) |
| Open | Whether the case in "Why it matters" keeps showing what goes wrong without the term, or whether that goes under Common mistake, as on other pages |
| Decided by | Claude proposed the two sections, and Sam approved them for design tokens and design systems and named the second one. Using them for systems thinking, the number of design systems and the rule for `depth` are Claude's choices |
