# What every page shares

The parts that are the same for every kind of entry.
The template for each kind says which sections it has and in what order; [the list is in the README](README.md).

## Headings

- `# Term` is the title of the page, and matches `term` in the frontmatter. GitBook takes the page title from it. There is only one.
- `## Definition`, `## References` and `## Cited sources` are the only `##` headings.
- Every other section is `###`.
- A line with `***` comes after the last teaching section, and nowhere else. It separates the teaching from the [References](#references).

[Topic pages](topic-page.md) and [landing pages](landing-page.md) are the exceptions, and say so in their own files.

## The sections, and the one job of each

Definition and everything from References down are on every entry.
Every other section is there only when it adds something, because "not every entry needs the full templates" (Sam, 2026-12-26).

| Section | Its job | Leave it out when |
| --- | --- | --- |
| Definition | What the term is, with an example close to the start | Never |
| Why it matters in design systems | When the term matters most, and how a change travels through it to other parts | The page is about one script or a family of scripts, where the rules table or the shared features table does this. A pointer page has none either |
| How teams do it | Published design systems side by side, each linked to the page where it was checked | Teams do not really differ |
| Example | One real case, or a few that build on each other | The Definition, or a table on the page, already shows it |
| Do and don't | What to do about it and what to avoid, as a table | It would add nothing |
| In practice | What to do about it, as bullets | It would add nothing |
| Common mistake | The one people really make | There is no real one. Never invent one |
| Future friendly approach to ... | Sam Gordashko's own way, as something to try | She has no way of her own to share |
| References, with Parent and Also called | The term above this one, and what tools, specs and other teams call it | Never. Each of the two lines is there only when it applies |
| Related terms and mentions | How this term is connected to others, with a reason for each | Never |
| Backlinks, inside Related terms and mentions | Every page that links here, in one closed block | No page links here |
| Further learning | Where to learn more | Never |
| Cited sources | The evidence for each numbered claim | Never |

"Do and don't" and "In practice" do the same job, so a page has one or the other.
Which one a kind of page uses is in its template.
Before you add a new kind of section, search the glossary for one that already does that job.

### Guidance

For "Do and don't" and "In practice". The table to copy is on [Autonym](../../language-terms/linguistics/autonym.md). These rules are Claude's, after Sam asked about its first version: "do we even use the word autonym again that table?" (2026-12-26)

- Say what to do first, and why second. What a tool cannot do is a reason, and never the advice itself.
- Name the term, and start with the advice a designer needs most.
- A row that belongs on another term's page goes there.
- In a "Don't", the reason usually needs a sentence of its own. "Use a flag, because ..." reads as a reason to do it.
- Try the first row's advice literally on an odd case. A draft for Autonym gave `English (English)`.
- "Do and don't" comes before Common mistake, also on a page where it replaces an In practice that came after.
- **No sentence says that something is advice,** here or anywhere else on a page. Sam: "We should never be stating something is advice." A real requirement is named in its own row or sentence, with the standard and the level, as on [Language](../../language-terms/linguistics/language.md): "The accessibility standard WCAG 2.2 requires this at Level A." Naming it that way is Claude's proposal; see [record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md).
- To test it, cover the page's title. Can a reader say which term it is about, and which row matters most?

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
The term is one part of a system, and this section shows how a change travels through that system.
Sam approved this approach on Autonym the same day. The wording of these rules is Claude's ([record 0038](../../adr-decisions/0038-why-it-matters-shows-how-a-change-travels.md)).

Somebody who reads only this section can:

- name the term
- retell how one change travels, in at least two steps: a product adds a language in another script, so the text may run the other way, so the layout of its components may have to change
- say when to pay attention to the term

Two kinds of page do this in their own way. A term that is mostly about words has something else to retell; see the table below. On design token, design system and systems thinking pages the same model applies, and [own-subject.md](own-subject.md) has the form, which is still an open question.

**Pages to copy.** Where one of them breaks a rule here, the page is right:

- [Script](../../language-terms/writing-systems-and-scripts/script.md), which Sam wrote "as something to benchmark against"
- [Autonym](../../language-terms/linguistics/autonym.md), for a different kind of term, a name
- [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md), for a short section. Sam wrote it: "This is a great example of how this section should work."
- [Line height](../../design-terms/typography/line-height.md), for a table

### Find the chain first

1. Look at what the page already has. The case to follow is often there.
2. Write down what changes what, with the page or source that says so beside each step. Start with what brings the term in or makes it change, such as a new language or a new font.
3. Two effects of the same cause are not a chain. If you have only one step, read the pages the term links to, and never invent one. If there is still only one, a few sentences are enough, as for many pages about a source or an organization. With several causes, finish one chain before you start the next.

| The term is | Show | Such as |
| --- | --- | --- |
| Part of a chain | What makes it matter, what changes next, and what changes after that | Script, Autonym |
| An outcome of many decisions | Which decisions change it, and at the end what a team then decides | Readability |
| Mostly about words | Who can misunderstand it, and what then goes wrong, in place of the two steps | Symbol |

### Choose the form

- **Running text** when one part leads to the next, usually with one step in each paragraph.
- **A table** when many parts sit side by side, or when the section gets long. A sentence above it says when to pay attention, and each row says what changes what. The table is enough: do not add a paragraph after it to make a chain. If a step is missing, put it in its row. See [Tables](#tables).
- **Not bullets with one effect in each,** because they lose the links between the parts.
- **`#### Examples`** at the end of the section, usually only when a second case changes the answer. On Script, Serbian keeps the layout and Punjabi changes it.

### Write it

- **Open in the page's own words.** Say when to pay attention to the term, and usually what it is, in a few words. Start from something that a person who is not a specialist knows or can see, or zoom out to the system. "When we zoom in and look at how a phoneme is connected ..." is Sam's sentence for Phoneme, so do not copy it. An opening that says how little a term matters is "easy to skip and ignore". Symbol, which Sam wrote, is the one exception.
- **Be specific.** Name the thing and the person: Sam changed "show the name" to "show the name of a language to a user". Use the words a team would search for, such as "a voice assistant" or "a form field".
- **Be honest.** Link each part of the chain to its page. Check each "decides", "changes" and "has to" against that page or the source, and write "may" where it says so.
- **Use a mistaken idea only when teams really have it,** and correcting it shows the chain. Say it as a teammate would, then what is true in it, and why it is not enough, as on Script and Autonym. What breaks, and how to fix it, goes under Common mistake. If it fits both, Common mistake wins. A term that is mostly about words is the exception: what goes wrong is part of this section.
- **End on what a team decides,** or on what a person can then do.
- **Move what is not part of the chain, and do not lose it.** Advice usually goes in the [section for guidance](#guidance). A fact goes in the section it fits, and comes out only when the page says it already or it has no source. An accessibility rule gets a place of its own, such as its row in the table on Line height. Check that no word loses its explanation in the move.
- **Do not group the points by project:** "thats not the point of the glossary" ([record 0034](../../adr-decisions/0034-entries-are-not-grouped-by-project.md)).

### Test it

Give a fresh reader this section alone, without the page's title. Ask which term it is about, when to pay attention to it, and to retell the longest "A, so B, so C" with the words it came from. For a term about words, ask who could misunderstand it and what then goes wrong.

## Example

An example is on almost every page, most often in the Definition.
A section of its own is for a few examples that build on each other, or for one that needs more room. Examples of how a change travels go [inside "Why it matters"](#choose-the-form).
Leave the section out when the points or a table already show the case.
In one small test on Phoneme (one AI reader for each version), taking out the Example lost little, and taking out the Do and don't table as well lost much more.

A page about something people can see in a script has to show it, not only describe it.
Copy the sample from a page that already has it, or from the source you cite. Never type it from memory.

## Common mistake

Keep one distinct mistake that is documented or that we have seen, in plain words: the mistake first, then the lesson.
It does not repeat "Why it matters" or the example.
It is worth keeping where there is a real one, because agents in earlier tests rated it highly.

## Tables

- A table of scripts or languages "that do X" opens with a line that says the glossary does not cover every one, and to select a linked term to read more. That line has no source number.
- Check each row against a source of its own, never by family.
- Add rows and links as pages are written.
- What a reader needs goes before the table. Text after it is only for something new, as on Line height, and never goes over the same ground again. Sam said this about two tables on Language, and using it on every page is Claude's proposal ([record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md)).

## Length

About 450 to 900 words above the `***` is normal for a page with several sections, and many pages need fewer. This is a guide and not a target.
Line height has about 670 words before its Future friendly approach, and about 1,000 with it. Its first draft had 2,035, and Sam said: "I don't even want to read it all."
Cut before you add, and never add words to reach a number.

## Depth

`depth` in the frontmatter says how much a page holds.
A page with a Common mistake is `deep`, and a page without one is `core`.
On 2026-12-26 this was true of all but one of the 233 entries that have a depth: [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) is `deep` with In practice and no Common mistake.
A `core` page is complete. Do not add sections only to make a page `deep`.

## References

Everything below the `***` is one part of the page ([record 0037](../../adr-decisions/0037-the-references-part-of-a-page.md)).
The page to copy is [Line height](../../design-terms/typography/line-height.md).
Sam, when she saw it on the site: "The bottom section in gitbook looks awesome!"

```markdown
***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `line-height`: the name in [CSS](https://...), the code that styles web pages
* Leading: an older word, from [metal type](https://...). It has a second meaning, so it has [its own page](leading.md)

### Related terms and mentions

<details>

<summary>To choose or change a font: will the old line height still fit? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): each file stores how much room it needs
* [Typeface](../../programming-terms/fonts/typeface.md): a new one may not fit the old line height

</details>

<details>

<summary>Backlinks: 1 page that links to Line height</summary>

**Typography (1):** [Ascender](ascender.md)

</details>

### Further learning

* Code & specs: [line-height (MDN)](https://...)

## Cited sources

1. "The quoted words" - the page they come from [https://...](https://...)
```

`python3 scripts/references.py PAGE` checks the layout, and says what to change.

### Parent

The term in `child_of`, linked, by the `term` in that page's frontmatter. Leave the line out when the page has no `child_of`.

### Also called

- One line for each other name, with a link to somebody who uses it: a specification, a tool, a team, or a book. A name with no such page stays in `aliases` and off this list.
- Say who uses the name, and explain a word the reader may not know, as "the code that styles web pages" does.
- When a name also means something else, say so. When it has a page of its own, link that page, and list the term in a group too.
- The link is the source, so a name needs a number only when its line claims something that the linked page does not show.
- Do not repeat the title. Leave the whole part out when the term has no other name.
- When another common name helps somebody understand the term, it can be in the Definition as well, as leading is on Line height (proposed).

The names a reader might search for are in `aliases`. GitBook's search does not read that field, so a script copies them to `keywords`: `python3 scripts/keywords.py PAGE`. Edit `aliases`, and never `keywords`. The script leaves out a name that has an entry of its own; see [record 0022](../../adr-decisions/0022-other-names-are-shown-on-the-page.md).

### Related terms and mentions

This is the full map of the term: every term the page links apart from the parent, and the ones a reader would go to next.
A term that a table on the page links is in a group too.

- **A group's label** is a goal, the question it answers, and a count: "To choose or change a font: will the old line height still fit? (3)". Use a goal the reader has, and not the name of a topic.
- **Two to eight terms in a group** is what Line height has, in six groups. A page with few terms needs only one or two groups. With many terms, add a group before one passes eight. Do not make a group for one leftover term if it fits another.
- **There is no limit on the number of groups,** and each one has to help a reader. This is Claude's reading of what Sam decided about the 13 on Language: "13 groups closed isn't too many if they are genuinely helpful. Thats why they are in collapsible." (2026-12-26)
- **A term that the page links only to explain a word** goes in a group too, with how it is connected as its reason.
- **The terms go A to Z** by the name shown, ignoring capitals (Sam, 2026-12-26). That name is the `term` in the other page's frontmatter, which can differ from its heading. The groups keep the order you give them: put what a reader needs first at the top.
- **A term is in one group,** the one it fits best.
- **Every term has a short reason,** after a colon: how it is connected to this page's term. A few words on what the term means can come first, and are never the whole reason.
- A term that the page names only to say that it means something else can stay out when it links here, as Script (typeface) does on Line height, and `references.py` prints a reminder about it. When it does not link here, put it in a group, with the difference as its reason.

**Writing a reason:**

A good reason helps somebody decide. It names what is easy to miss, or what changes because of it: "a new one may not fit the old line height", and not "related to fonts".
An agent that helps a team take a design into code uses these lines to remember, in Sam's words, "all the little gotchas along the way" ([how people and agents use it](../how-the-glossary-works.md#how-people-and-agents-use-it)).

1. Open the term's page. Read its Definition and every sentence that mentions your term. Write the reason from those, and never from memory. On the first try, four guessed reasons said something that the term's page does not say. Often that page says nothing about your term. Then write the reason from the text and sources of your own page.
2. Check it with the six questions in [How to convert a cluster, step 5](../convert-a-cluster.md#for-each-page), for a single new reason too.
3. When a reason matters for a decision and the term's own page does not say it, that is a gap on the other page ([record 0031](../../adr-decisions/0031-each-round-maps-relationships-at-both-ends.md)). Put it in the pull request. Do not fix it there.
4. Have a fresh reviewer compare every reason with the term's page. On Line height a reviewer had a better wording for 13 of 29.

### Backlinks

**A script writes this block,** and nothing else: `python3 scripts/backlinks.py PAGE`. Never type in it.
It lists every page that links here from its text, tables or groups, and never one that only has this page in its own Backlinks ([record 0036](../../adr-decisions/0036-groups-of-related-terms-and-a-backlinks-block.md)).
It is closed, and last in Related terms and mentions. A page that nothing links to has none.

### Further learning and Cited sources

[CONTRIBUTING.md](../../CONTRIBUTING.md) has the types of further reading and the rules for sources.

- `<sup>1</sup>` marks a claim. The numbers go up in reading order, tables and "Also called" included, and each has one line under Cited sources.
- When one page backs up two claims, it is listed twice, each time with the words that support that claim.
- When you move a section that has numbers, write the numbers and the list again. Then compare each claim with its source's words, not only the numbers.

### The older shape

A page that is not converted yet has one A to Z line with every term, joined by " · ", with the section's landing page last. Its headings are `### Also called`, `### Further reading` and `### Sources`.

[How to convert a cluster](../convert-a-cluster.md) has the steps. Pages are converted one cluster at a time, and both shapes pass the checks. Never mix them on one page, and never convert a page in passing.

The text on the pages in Writing systems & scripts is Sam's own writing. Agents add only the part below the `***`. They may correct a fact that a primary source shows to be wrong, with the source, and tell her afterwards. The full rule is in [How to convert a cluster, "Before you start"](../convert-a-cluster.md#before-you-start).

## State of the shared parts

| | |
| --- | --- |
| State | Settled. Pages are being converted to the References layout one cluster at a time |
| Last changed | 2026-12-26: no sentence says that something is advice, and text after a table does not repeat it, because both got in Sam's way on Language. Earlier the same day: "Why it matters" shows how a change travels, and guidance names its term, because separate bullets had lost the connections. Earlier the same day: the References layout, because a list of terms did not say how they are connected. Earlier the same day: groups with a goal and a question, and closed Backlinks. Those groups were always visible, and no page has them any more |
| Converted | To list the converted pages: `git grep -l "^## References" -- '*-terms/*.md' 'terms/*.md'` |
| "Why it matters" in this shape | The pages to copy have it. Each other page changes when its cluster is reviewed. Writing systems & scripts is Sam's own text, so those pages stay as they are |
| Open | Whether "Why it matters" on Sam's own subjects keeps its form, what goes wrong without the term and what a team can do with it; see [own-subject.md](own-subject.md). "Do and don't" or "In practice" on standard terms; see [standard-term.md](standard-term.md). Whether a page also links the landing page of its section: the References layout has the parent there, and no such link |
