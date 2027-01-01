# 0042. Settings in tools and code have a section of their own

**Status:** Accepted, with the rules under "What Claude proposed" still proposed, apart from the name, the place and "only the pages with real tool settings"
**Last updated:** 2027-01-01

### What we learned:
Some Definitions held a list of where to find a setting: in a design tool, in CSS or in an operating system.
Such a list can now stand under `### In your tools and code`, straight after "Why it matters in design systems".
Where a setting is, is no fact about the term, so this goes with [0041](0041-facts-about-the-term-are-in-the-definition.md): the facts stay in the Definition.

**What Sam decided,** on 2027-01-01.
Asked "May tests and tool tables move out of the Definition, under two headings of their own?", she said: "Yes, try one page".
One heading was tried, on [OpenType features](../programming-terms/fonts/opentype-features.md).
Then she was asked "Should other pages get the heading 'In your tools and code' too?", for "only the pages with real tool settings", and with the Typography pages after she has read them.
She said: "Yes, where it helps".
With it, she relayed two checks from another agent, for after a move: every term is still explained where it first appears, and the source numbers are in order.

**What Claude proposed:**

- The name of the heading and its place, which she saw on that page before she said yes.
- The limits: only a real list of settings moves. A few words that the reader needs stay in the Definition, with a link down to the section. "Why it matters" still tells its whole story without it.
- What is no case for it: a table of what something looks like, the explanation of a picture, and a setting that is one step of a plan or of the guidance.
- Using it in Sam's own subjects, such as design tokens, when one of those pages has a list like this.

**Typography, 2027-01-01:** a page that was already there gets the section after Sam has read that page.
A new page does not wait (Claude's reading). Line length was written new that day, and had the section from the start.

**What was turned down:** keeping every list of settings in the Definition.
It stood between what the term is and why it matters, and somebody with the tool open had to look for it there.

### Why it matters:
A reader who wants to know what the term is does not have to read past the menus.
A reader who has the tool open finds the place by its heading.

### Implementation notes:
The heading is for finding things, and not for making pages shorter.
On OpenType features, the Definition went from 464 words to 403, and the whole page from 1,190 to 1,246.
Two AI readers got the same questions, one with the old page and one with the new, and both found every answer, so the trial does not show that the new page is faster.
It did show that the Definition has to say where the rest is, so it links to the section.

**Open:** "Check it yourself", a heading for tests, was proposed with this one and has not been tried.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("In your tools and code"); `maintainer-docs/entry-templates/standard-term.md`, `maintainer-docs/entry-templates/typography-term.md` and `maintainer-docs/entry-templates/own-subject.md`; `CONTRIBUTING.md` ("Entry format").
