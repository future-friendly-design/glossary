# 0046. Advice can be carried out from its own row

**Status:** Proposed
**Last updated:** 2027-01-01

### What we learned:
A row of advice can be true, have a source and agree with every other page, and still leave a reader with nothing to do.
"Do and don't" on Readability had passed several reviews when Sam read it on 2027-01-01:

> what size are we choosing? Be specific. What is success criterion? "real" paragraph at "real" width? Compared to a fake paragraph and a fake width?

**What Claude proposed,** from those words: somebody could do each piece of advice tomorrow, from the row alone or from a link in it.
It says what to do, how much, with which tool, on which text, and how you see that it is done.
A special term is explained in the row, and the thing has a name in place of "real".
What the row makes plain can stay out, and some advice can stay general; the template says when.

**What was turned down, by Claude:**

- Only a link for a special term. The reader has to leave the table to learn what the row is about.
- Counting an explanation higher up on the page. Somebody may start at the table, so the row links to it.
- All five parts in every row. "Align left" would get longer, and no clearer.
- A check that fails on words such as "real". The word is right in "real words that have marks above or below, such as MẪU", and a script cannot see that.

### Why it matters:
People and AI agents come to a page to do something.
Advice that they cannot carry out costs them a second search, or they guess.

### Implementation notes:
The rule is for "Do and don't", "In practice", numbered steps, and advice in any other section.
Older pages get it when they are next reviewed.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Could somebody do it tomorrow?"); `maintainer-docs/entry-templates/README.md` ("Before you show a page to Sam"); `CONTRIBUTING.md` ("Entry format").
