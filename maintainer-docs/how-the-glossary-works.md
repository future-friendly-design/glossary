# How the glossary works

Read this before you add, change or review anything.
It says why the glossary exists, how its parts fit together, and how we find out whether it works.
It is one page for people and for AI agents; see [record 0032](../adr-decisions/0032-one-page-says-how-the-glossary-works.md).

The quotes are from Sam Gordashko, who started the glossary, except in the table of test questions.
"Proposed" marks an idea from Claude, the AI tool used on this project, that Sam has not confirmed.

## Why it exists

> "The goal of this open source project is to teach people what the key terms in design systems are, why they matter, and how they may be related to other parts in design systems."

One of the problems that started it was written text that was cut off on screen.
The likely cause was a line height that left too little room, but the reason was in the script, where symbols can stack above and below each other.

> "why did it take me two hours to figure it out? ... That's the problem I'm trying to solve."

The answer was spread over linguistics, typography, programming and design, which use the same words for different things.
No single place joined them up.

## What it should let someone do

A person, or an AI agent connected to the glossary, starts with a real problem, such as "you need to design for X language".
They can follow the reasons from page to page until they know what to decide, so that the written text works properly.

It is written for beginners.
The glossary is built to grow beyond language and writing, and the same aim holds for every section.

## It is a system, not a list

> "look at a language as a system that has a writing system, which has a script as a system within it."

Each entry is a part, and each link is a relationship.
A relationship only helps when the page says what it is.

- **Weak:** a script page lists Line height at the bottom, with no reason.
- **Strong:** the script page says its marks need more space between lines, and links to Line height.

For text, the parts affect each other in roughly this order (proposed):

language > writing system > script > font > typography > design tools and tokens > components > code

> "Adding a piece that isn't properly connected into the graph isn't doing us much good."

The glossary was built one group of topics at a time, "learning as we go", so an older page may not know about a newer one.
That is why each round looks back as well as forward.

## The loop for every round of work

Record [0031](../adr-decisions/0031-each-round-maps-relationships-at-both-ends.md) has Sam's decision behind steps 2 to 4, including which related terms to look at; the rest of how they are done is Claude's choice.
Running a test question before and after is proposed.

1. **Ask.** Give the section's test question to a fresh agent that may use only the glossary. Note where it gets stuck.
2. **Map.** List how the term relates to the rest: its parent, its children, the terms it contrasts with, and the older pages it affects.
3. **Improve.** Where a fact on one page affects a decision on another, say so in one or two sentences on the page with the fact. Link to the page that holds the details.
4. **Check both ends.** Does the text on each related page say what the relationship is? Where two pages only mention each other, the list at the bottom is enough. Put the map in the pull request.
5. **Ask again.** Run the same question, compare, and update the results on this page.
6. **Feed back.** If the round changed a page shape, or taught us something about another section, update this page in the same pull request.
7. **Hand over.** Put every new or reworded page on the maintainer's reading list; AGENTS.md says how, under "Decisions, follow-ups and reading list".

**The limit:** do not "bloat every term with all the information".
Point to the path; do not copy the page.

## Page shapes

Each topic can have its own template, and some topics have more than one kind of page.
Templates change as the sections shape each other, so expect it.
Proposed: try a new shape on one or two real pages first, and settle it before changing the rest.
Add a middle section only when it adds something, because "not every entry needs the full templates" (Sam, 2026-12-26).
Definition and the three closing sections are on every entry, and so is Why it matters, except on the pages about one script.
Common mistake is worth keeping where there is a real one, because agents in earlier tests rated it highly.
Leave Example out when the points and the Do and don't table already show the case (proposed).
In one small test on Phoneme (one AI reader for each version), taking out the Example lost little, and taking out the table as well lost much more.
[CONTRIBUTING.md](../CONTRIBUTING.md) has the standard format in full, and every entry ends with Related terms and mentions, Further reading and Sources.

| Kind of page | Shape | Example | State |
| -- | -- | -- | -- |
| Standard term | Definition, Why it matters in design systems, then Example, Also called, Common mistake and In practice where they add something | [code-point](../programming-terms/text-in-software/code-point.md) | Settled |
| One script | Definition, profile table, rules table, In practice. A guide to setting the script up in a design system | [armenian-script](../language-terms/writing-systems-and-scripts/armenian-script.md) | Settled |
| A family of scripts | Definition, what the members share, a table of members, In practice | [brahmic-scripts](../language-terms/writing-systems-and-scripts/brahmic-scripts.md) | Settled |
| Sam's own subjects: design tokens, design systems, systems thinking | Definition and Why it matters in design systems hold for any team. Then "How teams do it" where teams differ, Also called, Common mistake if there is one, and "Future friendly approach to ..." | [naming-convention](../design-terms/design-tokens/naming-convention.md) | Settled, [record 0028](../adr-decisions/0028-our-own-approach-has-its-own-section.md) |
| Typography term | "In typography, ...", the clearest example straight after, then short bullets on why it matters. Other sections only when they add something new | [ascender](../design-terms/typography/ascender.md) | Settled on 2026-12-26; the older entries are still being changed to match |
| Language & linguistics term | Definition with its example, then Why it matters: when the relationships are strongest, then what the term affects in a design system. Do and don't, Common mistake and Example only where they add something. Future friendly approach to ..., where Sam has her own way to share, as on [dialect](../language-terms/linguistics/dialect.md) | [phoneme](../language-terms/linguistics/phoneme.md) | Being settled; the bullets, table and Common mistake are proposed |

**The model for "Why it matters in design systems"** is [writing-system](../language-terms/writing-systems-and-scripts/writing-system.md), which Sam wrote: "This is a great example of how this section should work."
The mental model is the title itself: "the content needs to positively address that".
Say why the term does matter, and what it affects in a design system, with a link to each of those terms.
Use the words a team would use, such as "a voice assistant" or "a form field", so that a person or an agent who searches for them finds the term.
The glossary is not grouped by project: "thats not the point of the glossary" ([record 0034](../adr-decisions/0034-entries-are-not-grouped-by-project.md)).
What to do and what to avoid go in a section of their own, "Do and don't", because guidance needs both.
It names the goal, links to the design term it affects, and walks through one real case.
Its opening says when to pay attention, through systems thinking: "When we zoom in and look at how a phoneme is connected to other parts of a design system, the relationships are strongest when ...".
Sam wrote that pattern for Phoneme, because a page that opens by saying how little a term matters is "easy to skip and ignore".

A page about one script has no "Why it matters in design systems" section, so its rules table is where a script fact points to a design decision (proposed).

## A test question for each section

A test question is a problem someone really has, in the words they would use.

| Section | Question | State |
| -- | -- | -- |
| Typography, with Writing systems & scripts | "We need to add Thai and Vietnamese to our product. It is designed in Figma, uses design tokens, and ships on the web. Right now some text in those languages has its tops and bottoms cut off. What do we need to consider so the written text works properly, and what do we change?" | In use |
| Writing systems & scripts | "What is the difference between a language, a writing system and a script?" | Proposed |
| Language & linguistics | "How should we list languages in our language picker?" | Proposed |
| Font terms | "How do we choose a font that works for all of our languages?" | Proposed |
| Text shaping & layout | "The letters are all there, but the word looks broken. Why?" | Proposed |
| Text encoding & characters | "People's names show up as question marks. Why?" | Proposed |
| Internationalization & localization | "We are launching in a second country. What needs to be ready before translation starts?" | Proposed |
| Design tokens | "We are adding a second brand. Which tokens change, and which stay the same?" | Proposed |
| Design systems | "Should this be a new component or a variant?" | Proposed |
| Systems thinking | "We changed one component and something else broke. How do we see that coming?" | Proposed |

**To run one:**

- Use a fresh agent that has not seen the work.
- It may use only the glossary (the files in this repo, until the site is published), lists every page it opens, and cites a page for each point.
- It lists anything it knew from elsewhere separately.
- Compare the answer and whether the pages led there. If you compare page counts, count pages read in full and in part the same way each time.

One run shows where things break. It is not a score.

**What the first question has shown so far (2026-12-26, one run each):**

| | Before | After the first change to the Thai page | After Line height rows on both pages |
| -- | -- | -- | -- |
| Does the Thai page lead to Line height? | No | Yes | Yes |
| Does the Latin script page lead there, for Vietnamese? | No | No | Yes |

Each run still opened more than 20 pages.
The runs did not count pages read in part the same way, so compare whether the pages lead there, not the page counts.

Still missing after the third run: a page that starts from "my text is cut off", a page of its own for the height measurements stored in a font, a line height for one language followed from token to design tool to code, a way to choose a starting value, and a page about Vietnamese.

A fourth run, after Line height was rewritten the same day, opened 18 pages.
It found the line height for Thai followed from token to Figma to CSS, with units, and published values to start from.
Still missing: a page that starts from "my text is cut off", and a page about Vietnamese.

## Always true

- **Teach a beginner.** Explain each new word when it appears.
- **No language is the default.** Say which script or direction a claim is true for.
- **Name the level:** script, font, design tool or code.
- **Say what is not known.** Many scripts are not well documented, and "sometimes the reader is the missing source needed to validate or correct something."
- **Keep the definition apart from one team's way of working.**
- **People approve.** AI drafts from sources, and a person decides what belongs and how it teaches.
