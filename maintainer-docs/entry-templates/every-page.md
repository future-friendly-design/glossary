# What every page shares

The parts that are the same for every kind of entry.
The template for each kind says which sections it has and in what order; [the list is in the README](README.md).

## Headings

- `# Term` is the title of the page, and matches `term` in the frontmatter. GitBook takes the page title from it. There is only one.
- `## Definition` is the only `##` heading.
- Every other section is `###`.
- A line with `***` comes after the last teaching section, and nowhere else. It separates the teaching from the references: Also called, when the page has it, then Related terms and mentions, Further reading and Sources.

[Topic pages](topic-page.md) and [landing pages](landing-page.md) are the exceptions, and say so in their own files.

## The sections, and the one job of each

Definition and the closing sections (Related terms and mentions, Further reading, Sources) are on every entry.
Every other section is there only when it adds something, because "not every entry needs the full templates" (Sam, 2026-12-26).

| Section | Its job | Leave it out when |
| --- | --- | --- |
| Definition | What the term is, with an example close to the start | Never |
| Why it matters in design systems | When the term matters most, and what it changes | The page is about one script or a family of scripts, where the rules table or the shared features table does this. A pointer page has none either |
| How teams do it | Published design systems side by side, each linked to the page where it was checked | Teams do not really differ |
| Example | One real case, or a few that build on each other | The Definition, or a table on the page, already shows it |
| Do and don't | What to do about it and what to avoid, as a table | It would add nothing |
| In practice | What to do about it, as bullets | It would add nothing |
| Common mistake | The one people really make | There is no real one. Never invent one |
| Future friendly approach to ... | Sam Gordashko's own way, as something to try | She has no way of her own to share |
| Also called | What tools, specs and other teams call it | It has no other name |
| Related terms and mentions | Which terms to read next, and what each group helps with | Never |
| Backlinks, inside Related terms and mentions | Every page that links here, in one closed block | The page still has the older list |
| Further reading | Where to learn more | Never |
| Sources | The evidence for each numbered claim | Never |

"Do and don't" and "In practice" do the same job, so a page has one or the other.
Which one a kind of page uses is in its template.
Guidance in any of these sections says what to do first, and why second.
What a tool cannot do is a reason, and never the advice itself.
Before you add a new kind of section, search the glossary for one that already does that job.

## Definition

- The first sentence names the term, stands on its own and can be quoted. `summary` in the frontmatter is the same sentence, word for word.
- Settle first what kind of term it is, from sources in its own field: a typography term, a CSS property, a tool's setting? Line height opened as a property in CSS and design tools, and it is a typography term.
- It says what kind of thing the term is, not only what it looks like or does. A nukta is "a dot-shaped mark", not "a dot".
- When the term is a type of something, say "a type of". An abugida is "a type of script", so that it does not read as one example of a script. Categories of symbol keep their own kind: ideographic is "an ideographic symbol".
- The first sentence has no links, apart from the parts of a script's anatomy and the kinds of page whose template says otherwise.
- The next one to four sentences place the term among its neighbours, with links. When the term is a type, name the things of that type and show them.
- Lead into the example with "For example".
- **A parent and its children name each other.** A parent term with many children names them in its Definition, linked, as [Internationalization](../../programming-terms/internationalization-and-localization/internationalization.md) does. The second sentence of a child names the parent. When it is something a team uses, write "X is one of the tools of ...", as on [Locale](../../programming-terms/internationalization-and-localization/locale.md). When it is something a product has to be ready for, write "X is one of the things ... has to plan for". A typography term names its parent in the first sentence instead.
- It is neutral, and agrees with what the section's landing page says about the term.

## Why it matters in design systems

The mental model is the title itself: "the content needs to positively address that" (Sam, 2026-12-26).
Say why the term does matter, and what it affects in a design system, with a link to each of those terms.

The model is [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md), which Sam wrote: "This is a great example of how this section should work."
It names the goal, links to the design term it affects, and walks through one real case.

- Open by saying when to pay attention. The pattern is Sam's, as it reads on Phoneme: "When we zoom in and look at how a phoneme is connected to other parts of a design system, the relationships are strongest when ...". A page that opens by saying how little a term matters is "easy to skip and ignore".
- Start from something that a person who is not a specialist already knows or can see.
- Use the words a team would use, such as "a voice assistant" or "a form field", so that a person or an agent who searches for them finds the term.
- Do not group the points by project: "thats not the point of the glossary" ([record 0034](../../adr-decisions/0034-entries-are-not-grouped-by-project.md)).
- What to do and what to avoid go in the section for guidance, not here.
- Keep up to about four points as bullets. With more than that, or when the points have the same shape, use a table: what changes, an example, and the pages to read (proposed, and used on [Language](../../language-terms/linguistics/language.md)).

## Example

An example is on almost every page, most often in the Definition.
A section of its own is for a few examples that build on each other, or for one that needs more room.
Leave the section out when the points or a table already show the case.
In one small test on Phoneme (one AI reader for each version), taking out the Example lost little, and taking out the Do and don't table as well lost much more.

A page about something people can see in a script has to show it, not only describe it.
Copy the sample from a page that already has it, or from the source you cite. Never type it from memory.

## Common mistake

Keep one distinct mistake that is documented or that we have seen, in plain words: the mistake first, then the lesson.
It does not repeat "Why it matters" or the example.
It is worth keeping where there is a real one, because agents in earlier tests rated it highly.

## Also called

It comes first in the reference part of the page, after the `***`.
When another common name helps somebody understand the term, it can be in the Definition as well, as leading is on [Line height](../../design-terms/typography/line-height.md) (proposed).

The names a reader might search for are in `aliases`. GitBook's search does not read that field, so a script copies them to `keywords`: `python3 scripts/keywords.py PAGE`. Edit `aliases`, and never `keywords`; see [record 0022](../../adr-decisions/0022-other-names-are-shown-on-the-page.md).

## Tables

- A table of scripts or languages "that do X" opens with a line that says the glossary does not cover every one, and to select a linked term to read more. That line has no source number.
- Check each row against a source of its own, never by family.
- Add rows and links as pages are written.

## Depth

`depth` in the frontmatter says how much a page holds.
A page with a Common mistake is `deep`, and a page without one is `core`.
On 2026-12-26 this was true of all but one of the 233 entries that have a depth: [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) is `deep` with In practice and no Common mistake.
A `core` page is complete. Do not add sections only to make a page `deep`.

## Related terms and mentions

There are two shapes while the pages are being changed, one cluster at a time.
Both pass the checks. Do not mix them on one page.

**The newer shape,** on [Language](../../language-terms/linguistics/language.md):

```markdown
### Related terms and mentions

One line that says what the groups are for.

* **To label it in code** (which code is the right one?): [Language tag](language-tag.md) · [ISO 639-3](iso-639-3.md)
* **To see how it is written** (which parts are shared?): [Script](script.md) · [Orthography](orthography.md)

This page is part of [Name of the section](./).

<details>

<summary>Backlinks: 3 pages that link to Language</summary>

**Name of a section (2):** [Term](term.md) · [Term](term.md)

**Name of another section (1):** [Term](term.md)

</details>
```

- **The groups are always visible.** Each label is a goal and the question it answers. In two small tests, a goal with a question helped an agent choose its next page more than plain topic names did.
- Leave out a term that a table on the page already links, unless readers look for it in both places, as with Autonym on Language.
- A person or an agent who has read the pages writes the groups. A term with no honest group is either missing from the page's text, or does not belong in the list.
- Then comes the line that links the section's landing page.
- **A script writes the Backlinks,** and nothing else: `python3 scripts/backlinks.py PAGE`. Never type them. They count links from other pages' text, tables and related terms, and never from another page's Backlinks ([record 0036](../../adr-decisions/0036-groups-of-related-terms-and-a-backlinks-block.md)).
- A term that the page's text links has to be in a group, in a table or in the Backlinks. The check says which one is missing.
- **Backlinks are closed.** One `<details>` block holds the count and one paragraph for each section of the site. GitBook does not list another expandable block among what can go inside one ([GitBook docs](https://gitbook.com/docs/create-content/blocks/expandable.md), read 2026-12-26).

**The older shape,** on every page outside Language & linguistics, apart from Line height: one line with every term the page mentions, its related terms and every page that links to it, in A to Z order, joined by " · ", with the section's landing page last.

Sam chose the groups on 2026-12-26: "It then turns into something useful a person or agent could use to understand how something is related and go learn more."
A separate list of Backlinks, and closing long lists, were her ideas too.
One block for all of them, and the wording of the labels, are Claude's choices.
On the pages in Writing systems & scripts, which Sam wrote, only this section may change, and she sees the group labels first.

## Further reading and Sources

[CONTRIBUTING.md](../../CONTRIBUTING.md) has the types of further reading and the rules for sources.

- `<sup>1</sup>` marks a claim. The numbers go up in reading order, tables included, and each has one line under Sources.
- When one page backs up two claims, it is listed twice, each time with the words that support that claim.

## State of the shared parts

| | |
| --- | --- |
| State | Settled, apart from Related terms and mentions, which is being changed one cluster at a time |
| Last changed | 2026-12-26: groups with a goal and a question, and closed Backlinks, because a long A to Z list did not say how terms are connected |
| Pages with the older list | All of them except the pages in Language & linguistics, and Line height. To list them: `git grep -L "<summary>Backlinks" -- '*-terms/*.md' 'terms/*.md'` (landing pages, topic pages and the placeholder come up too, and do not count) |
| Open | "Do and don't" or "In practice" on standard terms; see [standard-term.md](standard-term.md). Typography uses "Do and don't" |
