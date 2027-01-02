# 0033. The record of what the maintainer has read is in each entry, and the to-do list is in Linear

**Status:** Accepted
**Last updated:** 2027-01-01

### What we learned:
When the Airtable tracker was parked ([0023](0023-the-airtable-tracker-is-frozen.md)), its tick for "I wrote or reviewed this page" went with it.
Sam Gordashko, 2026-12-26: "I have now lost the ability see which entries I have manually reviewed and edited."

Two different questions had been sharing one place, so each gets its own:

- **What does the maintainer still have to read?** That is a task, so it is a checklist in Linear, one per section.
  Sam: "I agree to keep linear as where I have tasks and action items so I know what is needed from me in 1 place across all my projects, thats separate from seeing on a part level whats been done."
- **Which pages has the maintainer read, and when?** That is a fact about the page, so it is recorded in the page's frontmatter.
  Sam: "it makes the most sense to have the record be a single source of truth."

Claude proposed keeping the record in each entry, and Sam decided it.
To see every page at once, Sam chose a view in Obsidian that reads the frontmatter ("I like the obsidian view options for now").

The alternatives were:

- a Google Sheet or going back to Airtable: a second copy to keep in step with every new page;
- only the checklists in Linear: no view across all the pages, and closed ones are archived;
- a table written by a script into this repo: right only when the script has just run, and it cannot be sorted or filtered on GitHub.

### Why it matters:
Entries are merged before the maintainer has read them, so it has to be clear which ones are still unread.
A date in the page can also show that the wording has changed since, which a tick in another tool cannot.

### Implementation notes:
**Not built yet, 2026-12-26:** the field and the view are added after the round of revisions now under way.
The field's name is proposed, not decided: `maintainer_reviewed`, holding a date.

**In place:** a pull request from a branch in this repo that adds or changes an entry says so in a third line of its description, "Maintainer review:".
A new entry has to be on the reading list in Linear, and the check prints a reminder if the line does not say it is.
**Changed 2026-12-26:** for its first hour the check failed instead. Sam approves every pull request by hand, and a failed one had to be approved twice, so it no longer blocks anything.
The line and the check are Claude's choice, after Sam asked how to be sure that agents working on new terms remember the list: the instruction to make one was already written down for agents, and seven new entries were still left off it.
The check cannot see Linear, so it cannot tell whether the entry really is on the list.

Only the maintainer ticks a page as read.
**Changed 2027-01-01:** the tick stays when the wording changes later, and the maintainer hears in one line what changed. Before, whoever changed the page cleared it. This is Claude's reading of Sam's words: "My sign off says that the content is good enough to ship, anything after that is making it even stronger. Its not frozen just because I checked it." A change that she has to see first is agreed before it goes in, so it clears no tick either.
Two ways in are not covered by the check: pages saved in GitBook go straight to `main`, and a contributor's pull request from a fork is not asked for the line.
For the second, whoever merges it adds the page to the list, as the contribution process says.

A maintainer's reading is not an expert review: that is `status`, and nothing here changes it.

### Documented in:
AGENTS.md ("Decisions, follow-ups and reading list"); `maintainer-docs/how-the-glossary-works.md`; `maintainer-docs/contribution-process.md`; `scripts/check_records.py`; `.github/workflows/check-glossary.yml`.
