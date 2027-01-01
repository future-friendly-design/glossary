# 0035. One folder holds the entry templates

**Status:** Accepted
**Last updated:** 2027-01-01

### What we learned:
The shape of each kind of page was written down in several places, and they did not agree.
On 2026-12-26 an agent left out an agreed section, "Future friendly approach to ...", because its brief listed the sections from memory.
Each kind of page now has one template file in `maintainer-docs/entry-templates/`, and every other document links there.
Claude proposed the folder, and Sam Gordashko decided on 2026-12-26: "I agree to the template folder".
What goes in each file is Claude's choice.
Sam decides what a template is, and whoever changes a page's shape updates the template in the same pull request.
Claude proposed those steps too, and Sam decided the same day: "Ok, that sounds good".

The alternative was to keep all the shapes on `maintainer-docs/how-the-glossary-works.md`, one row each.
A row was too short to work from, so the full text was still kept somewhere else.

### Why it matters:
The templates keep changing as the sections shape each other.
With one file for each kind, a change is made once, and the file says which pages have not caught up.

### Implementation notes:
Each file has the headings in order, the job of each section, when to leave it out, a real page to copy, and a state block.
`CONTRIBUTING.md` keeps the standard format in full, because newcomers read it first.
The table of sections in `AGENTS.md` stays, because it helps somebody who reads the glossary, not only somebody who writes it.

`scripts/check_templates.py` compares each changed page with its template and prints a reminder when they differ.
Sam agreed that it is a reminder and never a failure.

The shapes moved as they were. Where the documents disagreed, this is what settled it:

- **What makes a page `deep`:** the pages. A page with a Common mistake is `deep` and one without is `core`, on 232 of the 233 entries that have a depth.
- **Where Example goes:** the pages, and `CONTRIBUTING.md`, which already said that linguistics has an order of its own. It comes before Common mistake on a standard term, and after it on a linguistics term.
- **Whether every page needs an Example section:** Sam, 2026-12-26: "not every entry needs the full templates". Only 22 pages have the section, and `CONTRIBUTING.md` already let a short example go in the Definition.
- **What Related terms and mentions holds:** Sam chose groups of terms on 2026-12-26, and Backlinks in a closed block were her idea. One block for all of them is Claude's choice. The whole part below the `***` got its own layout later that day; see [0037](0037-the-references-part-of-a-page.md).
- **Which pages to copy:** a page that has the current shape today. Letter spacing is no longer one of them, because it does not have the current typography shape yet.
- **"Do and don't" or "In practice":** settled for linguistics and typography, which use "Do and don't". Sam, 2026-12-26: "I'm fine with do and don't if they performed better on agent tests." It is still open for standard terms.

**Added 2027-01-01:** Letter spacing has had the typography shape since 2026-12-29, so the reason under "Which pages to copy" no longer holds. The typography template names it again, for a term that is also the name of a setting.

### Documented in:
`maintainer-docs/entry-templates/`; `scripts/check_templates.py`; `CONTRIBUTING.md` ("Entry format"); `AGENTS.md`; `maintainer-docs/how-the-glossary-works.md` ("Page shapes").
