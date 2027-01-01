# Entry templates

One file for each kind of page in the glossary.
Each one gives the headings in order, the job of each section, when to leave a section out, a real page to copy, and a state block.

This folder is the only place that holds a page's shape.
Every other document links here, except [CONTRIBUTING.md](../../CONTRIBUTING.md), which keeps the standard format because newcomers read it first; see [record 0035](../../adr-decisions/0035-one-folder-holds-the-entry-templates.md).

## Which file to open

Read [every-page.md](every-page.md) first, then the file for your kind of page.
The page to copy for everything below the `***` is always [Line height](../../design-terms/typography/line-height.md). The other pages below show what goes above it.

| The page is about | Open | Page to copy | State |
| --- | --- | --- | --- |
| A term, and no row below fits it | [standard-term.md](standard-term.md) | [Code point](../../programming-terms/text-in-software/code-point.md) | Settled |
| One script, such as Thai | [one-script.md](one-script.md) | [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) | Settled |
| A family or group of scripts | [family-of-scripts.md](family-of-scripts.md) | [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) | Settled |
| Design tokens, design systems or systems thinking | [own-subject.md](own-subject.md) | [Naming convention](../../design-terms/design-tokens/naming-convention.md) | Settled |
| Typography | [typography-term.md](typography-term.md) | [Tracking](../../design-terms/typography/tracking.md) for the opening of "Why it matters". The template names a page for each other part | Still changing |
| Language and linguistics | [linguistics-term.md](linguistics-term.md) | [Autonym](../../language-terms/linguistics/autonym.md) | Still changing |
| A whole topic, with `entry_type: overview` | [topic-page.md](topic-page.md) | [Characters, encoding & text model](../../terms/characters-encoding.md) | Kept for two pages |
| A section, in its folder's `README.md` | [landing-page.md](landing-page.md) | [Internationalization & localization](../../programming-terms/internationalization-and-localization/README.md) | Settled |
| A parent, a child, or half of a pair that people mix up | Its topic's template, then [page-roles.md](page-roles.md) | | Proposed |
| Another name for a term, a word with several meanings, or a page still to be written | [short-pages.md](short-pages.md) | [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) | Settled, apart from one question |

The folder a page is in decides the kind, apart from three cases.
In Writing systems & scripts, only the pages about one script or a family of scripts have their own shape. The other pages there, such as Abjad, are standard terms.
A design token or design system page that is directly in `design-terms/` still counts as one of Sam's own subjects.
[Typography](../../terms/typography.md) and [Vertical text](../../terms/vertical-text.md), in `terms/`, are standard terms.

## How a template changes

Sam decides what a template is: adding, removing or renaming a section, and what each one is for.
Whoever makes the change keeps the file up to date, in the same pull request.
Claude proposed these steps, and Sam decided on 2026-12-26 ("Ok, that sounds good").

1. Something does not work on a real page. Usually Sam finds it while reading, or a test does.
2. Whoever is working on that topic tries the new idea on one page.
3. Sam approves it, changes it or drops it. When she gives the words, they go in the template as she gave them. A limit that Claude would add to them is a question for her, and not a rule (Claude's proposal, after [record 0040](../../adr-decisions/0040-why-it-matters-starts-with-sams-template.md)).
4. The same pull request updates the template file and its state block, with the reason. If the change affects other topics, note it on their templates too. If the standard format changed, change "Entry format" in [CONTRIBUTING.md](../../CONTRIBUTING.md) as well.
5. An independent reviewer checks that the page and its template match.
6. The older pages are listed in the state block, and are changed when their topic is next reviewed.

When a real alternative was turned down, write a decision record too.

A check on GitHub reminds us when a changed page has a section its template does not list, or lacks one that every page needs.
It also points out wording on the list in `scripts/words-to-avoid.txt`, such as "where it bites".
It lists words in inline code that a reader is meant to see, in another script or with a marked letter, such as é ([the rule](every-page.md#inline-code)).
It also points out [two things that are drawn wrongly](every-page.md#right-in-the-file-wrong-on-the-page), on landing pages too.
It never fails. It reads the table under "Headings, in order" in each file, so keep that table's form: each heading in backticks, and "Every one" for a section that every page needs.
To see the reminders for every page, run `python3 scripts/check_templates.py`.

## Before you show a page to Sam

Proposed by Claude, after a draft that was too long and repeated itself. Sam approved the check of the advice on 2026-12-26; the others wait for her. Sam, 2026-12-26: "this page is super long. Why?"

- [ ] The page matches its template, the [References](every-page.md#references) included, and `python3 scripts/references.py PAGE` finds no problem, and you have decided each reminder it prints. A fresh reviewer has compared the reason beside each term with that term's page.
- [ ] Every piece of advice has been compared with Sam's own decision records, newest first, apart from the check of the facts. If one disagrees, the page does not go to her yet. A recording of a workshop shows how she explains something, and does not say what her method is.
- [ ] No point appears twice on the page. The same connection may be on other pages too, from the side of their terms ([what may repeat](every-page.md#what-may-repeat-and-what-may-not)).
- [ ] A fresh reader gets the opening of "Why it matters" first, and can finish "So my team has to decide ...". Then they get the whole section, say in their own words why the term matters, and draw the map ([the test](every-page.md#test-it)).
- [ ] "Why it matters" starts with [the template](every-page.md#why-it-matters-in-design-systems), or the page is one that keeps its own opening. Each blank is true. The section brings no new fact about the term, and somebody in its case uses the term.
- [ ] A fresh reader has read every changed sentence [literally](every-page.md#every-sentence).
- [ ] Somebody who did not write the page has answered ["Could somebody do it tomorrow?"](every-page.md#could-somebody-do-it-tomorrow) for each row, step and piece of advice.
- [ ] It is no longer than the page it replaces, unless she asked for more.
- [ ] No section is there only because the template has it. Leave a section out when it would only repeat something.
- [ ] The pull request lists everything that came off the page, each with one of three outcomes:
  - **Cut:** it was more than a reader needs, the page said it twice, or it was detail that another page has. Name that page. That another page has the same connection is not a reason to cut it.
  - **Moved:** name the page it is on now.
  - **Waiting:** the follow-up for the page that will hold it has a row for it, with where to find the text and its sources. A file in somebody's working folder is not enough.

The reason for the two rules about repeating and about what came off the page, in Sam's words the same day: "I suspect its also about cutting information that is overkill and making sure we don't repeat just to fill in a template."

## Writing a brief

Start each new cluster from the current templates, and check that they have not changed since your last one.
When you write a brief for an agent, link the template and do not list its sections from memory.
On 2026-12-26 a brief written from memory left out "Future friendly approach", which 78 pages use.

"Proposed" marks an idea from Claude, the AI tool used on this project, that Sam Gordashko has not confirmed.
