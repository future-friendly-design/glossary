# 0040. "Why it matters" starts with Sam's template, in her words

**Status:** Accepted, with the parts under "What Claude proposed" and "Added 2026-12-28", and the two rules for the list under "Added 2027-01-01", still proposed
**Last updated:** 2027-01-01

> Revision note (2026-12-28): the end of the template below has changed, and Sam's own words in it have not.
> The opening now says what the team decides; the current words are in `every-page.md`, and the reason is in "Added 2026-12-28" under Implementation notes.

### What we learned:
"Why it matters in design systems" starts with a template, and a writer fills in the blanks:

> If we zoom out to look at a design system, {topic} is part of {its larger system}, and is related to {one to three others}. It matters because {what changes for a person or a team}.

Then come one real case, told plainly, and what to check, if there is something.

**What Sam decided.**
On 2026-12-27 she wrote the first sentence of this section for Baseline, which begins "If we zoom out to look at the entire design system".
On 2026-12-28 she gave it again, as a template to fill in from the research:

> If we zoom out to look at a design system, the {topic} is part of the {system-of-systems} and related to {system-of-systems}
>
> and then describe why it matters in design systems?

She asked for a text that is "technically accurate down to specific details, but written in a way that is thoughtful, catered to the audience, and simple to understand (grade 7 reading level perhaps) why it matters in design systems."
The same day she said about Ethnologue: "the language is pretty cryptic ... What even are we trying to say here?"
And about all of it: "The glossary should be simple to read and understand."

Then she gave the reason, and a second point:

> We are building teaching resources, its ok if the templates read as copies, that consistenty and repetition is what helps people learn. It also allows us to teach the same concept from multiple perspectives (systems thinking again here), you learn how working on multi-language designs systems need to consider so many different parts, like line height, which may have different requirements depending on the languages you support, and then you realize you may need different token values, or to look at a different font, and then you learn yu need to think about dialects, blah blah blah

So every page uses the words of the template.
And the same connection may be on several pages, each time from the side of that page's term.

**What Claude proposed:**

- The words "It matters because", and one to three related parts in the opening.
- One real case, and then what to check.
- The test: a new reader says in their own words why the term matters, and then draws the map.
- The map of the section is for checking the connections, and its words do not go on the page.
- How a connection is repeated: a sentence or two, with a link to the page that has the detail.
- The list of pages that keep their own openings, because Sam wrote or approved them.

**What is still cut.**
The same point twice on one page: "We already talk about multi-language before the table, why also below the table?" (Sam, about Language, 2026-12-26).
And all the detail on every page: she does not want to "bloat every term with all the information" ([0031](0031-each-round-maps-relationships-at-both-ends.md)).

**What this replaces in [0038](0038-why-it-matters-shows-how-a-change-travels.md):**

- "A page takes the move and not the words, because the same first words on every page would read as copies."
- The kinds of term, each with a form of its own. One of them followed what fails, and Sam had said that a failure "isn't why it matters in design systems, its a common mistake".
- The test that asked a reader to retell a change in at least two steps.
- The open question about design token, design system and systems thinking pages. Sam had answered it: the mental model applies "across all the clusters of docs we have in the system so far".

### Why it matters:
The rule about the move and not the words was Claude's, and not Sam's.
The template quoted her sentence, and then told every writer not to use it.
So writers wrote around it, and the pages came out hard to understand, although their facts had been checked.
She had to give the same sentence twice.

The worry behind the rule was that pages would read as copies.
In a teaching resource that is fine, because repetition helps people learn.
Other rules had the same worry, and could make a writer cut a connection because another page already had it.
A reader who meets language, line height, tokens and fonts from several sides learns how they belong together.

### Implementation notes:
The blanks can hold more than one larger system, because Sam said on 2026-12-27 that a term can belong to two parts of a system map.
Each blank is a claim, and is checked like any other.
Grade 7 is a guide. The text on Ethnologue that Sam called cryptic measured 7.8, so a low grade alone does not make a text clear.
A page gets the template when its section is next written or reviewed.
When Sam gives the words for a template, they go in as she gave them, and a limit that Claude would add is a question for her (Claude's proposal, in the README of the templates).

**Added 2026-12-28, what the team decides (Claude's proposal):** the opening says what the team decides or does about each related part it names, and what a person can then do or notices.
A part that the opening names and never uses goes out, or gets its few words.
The name of a larger system that a beginner may not know is explained in a few words.
The test: after the opening, a new reader can finish "So my team has to decide ...".

Pages had filled in the blanks, and listed the related parts without saying what those parts do.
Sam said about "related to ... the code", on SILICON: "Thats a bit of a stretch."
About "and the keyboards", offered instead, she said: "the keyboards? What does that mean? WE will need to connect the dots there in a bit more detail. As someone new I have no idea what the connections are."
And about Endangered language: "I still don't know why it matters to a design system from this paragraph ... What are we trying to say here?"
She then read a new opening for each of the two pages, and was asked if they now say why each page matters.
She answered: "yes this explaination is much better".
So she approved those two openings, which go onto the pages in a separate change. The general rule and its test are Claude's, drawn from them.

**Added 2026-12-28, whose decision the reason is about:** the reason is something that a design system team decides or does.
A draft of the page on L1 speakers said that a team needs them to choose a language.
Sam asked: "but why is it about what language to add in the DS? I'm confused. What other terms are linked to these entries? That may tell us why they are in the DS glossary to begin with so we can get a better answer."
The linked pages were mostly about who the readers are.
So Claude proposed that both terms are about who reads what the design system makes, and who to test with.
Sam was asked if "who is reading, and who to test with" is the right reason for these two pages: "Yes, that's it".
Claude also proposes that the product team chooses the languages, and the design system makes them work.
Asking the same of every page, and reading the links in both directions before writing the reason, is Claude's proposal, drawn from her words.
A few older pages still give choosing a language as a reason, such as Ethnologue. Whether they change is for Sam to decide.

2026-12-28: [0041](0041-facts-about-the-term-are-in-the-definition.md) adds what this section leaves to the Definition.

**Added 2027-01-01, which pages keep their own openings:** Line height comes off the list.
Sam asked: "RE Lineheight in gitbook, the why it matters in design systems section lost its systems thinking approach and is not written the same way as the other entries in typography. How come?"
Agents had written that opening on 2026-12-26, before her template. She had approved the layout of the part below the `***`, and the list took that as a yes to the wording.
Claude proposes that a page gets on the list only with her own words about that opening, quoted, with the date, and that an approved layout is not an approved wording.
Autonym and Phoneme came off the list earlier. They have started with the template since 2026-12-30, when she said "Yes, all seven" about seven Linguistics pages.

**Open:** on design token, design system and systems thinking pages, whether the case keeps showing what goes wrong without the term.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Why it matters in design systems", "What may repeat, and what may not", and, for grade 7, "Two principles for the whole page"), and the other templates in that folder; `maintainer-docs/how-the-glossary-works.md`; `maintainer-docs/systems-maps/README.md`; [0019](0019-a-fact-lives-on-one-page.md); `CONTRIBUTING.md` ("Entry format"); `AGENTS.md`.
