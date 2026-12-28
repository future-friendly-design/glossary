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

## How people and agents use it

A person browses the site, or lands on one page from a search.
An AI agent can read the same pages while it helps somebody, through a connection called MCP, which lets an AI tool look things up.

> "if someone says "you need to design for X language" you could use the MCP connection for the glossary and consider all the things required to ensure the written text works properly."

**An agent that helps a team take a design into code uses the pages to remember what is easy to miss,** what that breaks, and which page to open next.
Sam calls these "all the little gotchas along the way".
For example, a team adds Thai. Thai marks reach further than Latin letters, so the line height goes up, so a button may have to grow, and the token needs a value for that language.
Each page has to hand over the next step in a chain like that.

So a page has to say why a link is worth following.
This is what small tests with AI agents showed on 2026-12-26, mostly one run each, so read them as hints:

- **Links with a reason get followed.** A table that gives an example and a page to read led an agent to the next page. A long list of names was hard to use without already knowing what to look for.
- **A label that asks a question works better than a topic name.** "To label it in code (which code is the right one?)" helped more than "Names, regions and formats".
- **People search with their own words.** An agent with a question about a voice app found the page about sounds only through the word "speech". The page now says "voice assistant" and "speech-to-text" too.
- **An agent stops early.** In the last tests that started from the Language page, it opened five to seven pages. What it must not miss has to be on the way.
- **Both need to know what is missing.** Say what the glossary does not hold, and who to ask.

An agent that connects to the site does not see this page or `AGENTS.md`, because they are only in the repo ([record 0016](../adr-decisions/0016-maintainer-docs-in-the-repo-not-on-the-site.md)). What it needs has to be on the pages.
Nobody has tested that connection yet, because the site is not public.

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
4. **Check both ends.** Does the text on each related page say what the relationship is? Where two pages only mention each other, the References at the bottom are enough. Put the map in the pull request.
5. **Ask again.** Run the same question, compare, and update the results on this page.
6. **Feed back.** If the round changed a page shape, update its [template](entry-templates/README.md) in the same pull request. If it taught us something about another section, update this page.
7. **Hand over.** Put every new or reworded page on the maintainer's reading list; AGENTS.md says how, under "Decisions, follow-ups and reading list".

**The limit:** do not "bloat every term with all the information".
Point to the path; do not copy the page.
A page may still say a connection that another page also has, from the side of its own term, in a sentence or two with a link.
"It also allows us to teach the same concept from multiple perspectives".
[What may repeat, and what may not](entry-templates/every-page.md#what-may-repeat-and-what-may-not) has the difference.

## Page shapes

Each kind of page has a template of its own, in [entry-templates/](entry-templates/README.md).
A template has the sections in order, the job of each one, when to leave it out, a page to copy, and whether the shape is settled.
Open the template before you write a page, or a brief for somebody else, and copy the section names from it.

Templates change as the sections shape each other, so expect it.
Add a middle section only when it adds something, because "not every entry needs the full templates" (Sam, 2026-12-26).
[every-page.md](entry-templates/every-page.md) has what all pages share, such as the words that "Why it matters in design systems" starts with, and what the References below the line hold.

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
| Design tokens | "We are adding a second brand. Which tokens change, and which stay the same?" | In use |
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

A fourth run, after Line height was rewritten the same day, opened 21 pages.
It found a likely cause, and a value to start from for both languages, with the unit for the token, Figma and CSS.
Still missing: a page that starts from "my text is cut off", an example of a line height that changes with the language in code, and a page about Vietnamese.

## Always true

- **Keep it simple.** "The glossary should be simple to read and understand." A page can be right in every fact and still not be clear.
- **Teach a beginner.** Explain each new word when it appears.
- **No language is the default.** Say which script or direction a claim is true for.
- **Name the level:** script, font, design tool or code.
- **Say what is not known.** Many scripts are not well documented, and "sometimes the reader is the missing source needed to validate or correct something."
- **Keep the definition apart from one team's way of working.**
- **People approve.** AI drafts from sources, and a person decides what belongs and how it teaches.
