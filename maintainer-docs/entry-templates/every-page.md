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

For "Do and don't" and "In practice". The table to copy is on [Autonym](../../language-terms/linguistics/autonym.md). These rules are Claude's, after Sam asked: "do we even use the word autonym again that table?"

- Say what to do first, and why second. What a tool cannot do is a reason, and never the advice itself.
- Name the term, and start with the advice a designer needs most.
- A row that belongs on another term's page goes there.
- In a "Don't", the reason usually needs a sentence of its own. "Use a flag, because ..." reads as a reason to do it.
- Try the advice literally, on an odd case and in the tool it is about. A draft for Autonym gave `English (English)`. A draft about tracking said to save a share of the font size, but Figma reads a number variable for letter spacing as pixels.
- "Do and don't" comes before Common mistake, also on a page where it replaces an In practice that came after.
- To test it, cover the page's title. Which term is it about, and which row matters most?

## Every sentence

In the text, the tables and the reasons beside related terms. Where Script, Autonym or Line height breaks a rule here, the page is right. Sam gave the first example and the last rule; the rest is Claude's wording.

- **It is literally true:** the right one acts, on the right thing. Sam found "Another language in the same script often needs little work on the fonts" on a page that had passed its reviews, and asked: "why is a language working on a font file?" (2026-12-26). The page now says "you can often keep the same font". A figure of speech that nobody can misread is fine, such as "the script rules will help you decide" on Script. So is a mistaken idea in quotation marks.
- **Name the exact thing when a reader could take one for another:** the language, its script, its text or its speakers; a typeface, a font or a font file; a component, a token or the team.
- **Name who does it only when a reader could picture the wrong one,** or miss that somebody has to do it.
- **It never says that something is advice.** Sam: "We should never be stating something is advice." A requirement from a standard is named in its own row or sentence, with the standard and the level, as on [Language](../../language-terms/linguistics/language.md): "The accessibility standard WCAG 2.2 requires this at Level A." Naming it that way is Claude's proposal; see [record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md).

A writer reads what they meant, so give the changed sentences to a fresh reader, who writes down for each one who does what to which exact thing. An AI reader has to be Opus: in a small trial it caught Sam's sentence 2 of 2 times, and Sonnet 0 of 4. Have the fixes read too, because new words bring new mistakes.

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
Sam approved it on Autonym, and the wording of these rules is Claude's ([record 0038](../../adr-decisions/0038-why-it-matters-shows-how-a-change-travels.md)).

Somebody who reads only this section can:

- name the term
- retell how one change travels, in at least two steps: a product adds a language in another script, so the text may run the other way, so the layout of its components may have to change
- say when to pay attention to the term

On design token, design system and systems thinking pages the same model applies, and [own-subject.md](own-subject.md) has the form, which is still an open question.

**Pages to copy.** Where one of them breaks a rule here, the page is right:

- [Script](../../language-terms/writing-systems-and-scripts/script.md), which Sam wrote
- [Autonym](../../language-terms/linguistics/autonym.md), for a different kind of term, a name
- [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md), also by Sam, for a short section
- [Line height](../../design-terms/typography/line-height.md), for a table

### Find the chain first

1. Look at what the page already has.
2. Write down what changes what, with the page or source that says so beside each step. Start with what brings the term in or makes it change, such as a new language or a new font.
3. Two effects of the same cause are not a chain. If you have only one step, read the pages the term links to, and never invent one. If there is still only one, a few sentences are enough. For a source, such as [Ethnologue](../../language-terms/linguistics/ethnologue.md), the chain starts when a team copies a fact out of it. With several causes, finish one chain before you start the next.

| The term is | Show | Such as |
| --- | --- | --- |
| Part of a chain | What makes it matter, what changes next, and what changes after that | Script, Autonym |
| Made of requirements, such as a font, a keyboard and data | Take one part away at a time, in the order they are needed, and follow what fails | Endangered language, SILICON |
| An outcome of many decisions | Which decisions change it, and at the end what a team then decides | Readability |
| Mostly about words | Who can misunderstand it, and what then goes wrong, in place of the two steps | Symbol |

### Choose the form

- **Running text** when one part leads to the next, usually with one step in each paragraph.
- **A table** when many parts sit side by side, or when the section gets long. A sentence above it says when to pay attention, and each row says what changes what. The table is enough: do not add a paragraph after it to make a chain. If a step is missing, put it in its row. See [Tables](#tables).
- **Not bullets with one effect in each,** because they lose the links between the parts.
- **`#### Examples`** at the end of the section, usually only when a second case changes the answer. On Script, Serbian keeps the layout and Punjabi changes it.

### Write it

- **Open in the page's own words.** Say when to pay attention to the term, and usually what it is, in a few words. Start from something that a person who is not a specialist knows or can see, or zoom out to the system. Read the openings of several pages side by side, so that they do not all say "X connects A to B". In small tests, "it matters most when" was clearer to readers than "the relationships are strongest when"; Phoneme keeps Sam's sentence. An opening that says how little a term matters is "easy to skip and ignore"; Symbol, which Sam wrote, is the one exception.
- **Be specific:** Sam changed "show the name" to "show the name of a language to a user". Use the words a team would search for, such as "a voice assistant" or "a form field".
- **Check every "so" by itself,** and every "because", "decides" and "has to". Two facts can each have a source while the link between them has none.
  - Does a page or a source say that the first leads to the second? A step that follows from the definition or from arithmetic needs no source: taller lines, so the button may need to grow.
  - If nothing supports it, look for a link that something does support. Only then state the two facts without the "so". Never take out a true link to be safe.
  - Does somebody have to do something in between that a reader could miss? "The token changes, so the button turns blue" leaves out the person who runs the tool and publishes the site.
  - Write "may" or "often" where the source does, and link each part of the chain to its page.
- **Use a mistaken idea only when teams really have it,** and correcting it shows the chain. Say it as a teammate would, then what is true in it, and why it is not enough, as on Script and Autonym. What breaks, and how to fix it, goes under Common mistake. If it fits both, Common mistake wins. Two kinds of term do show it here: one that is mostly about words, and one made of requirements.
- **End running text on the last true step,** such as what a team decides. End on what a person can then do only when the steps above show it, as on Autonym. A bigger closing sentence about people is where drafts claimed too much.
- **Move what is not part of the chain, and do not lose it.** Advice usually goes in the [section for guidance](#guidance), and a fact in the section it fits. An accessibility rule gets a sentence or a row of its own, as on Line height. A fact with no source comes out, and the pull request says so. A table of facts that the next step needs can stay, as on [Tracking](../../design-terms/typography/tracking.md). Check that no word loses its explanation, and no claim its source.
- **Do not group the points by project:** "thats not the point of the glossary" ([record 0034](../../adr-decisions/0034-entries-are-not-grouped-by-project.md)).

### Test it

Give a fresh reader this section alone, without the page's title, and ask for the three things in the list at the top, with the words each came from. For a term about words, ask who could misunderstand it and what then goes wrong.

## Example

An example is on almost every page, most often in the Definition.
A section of its own is for a few examples that build on each other, or for one that needs more room. Examples of how a change travels go [inside "Why it matters"](#choose-the-form).
Leave the section out when the points or a table already show the case.

A page about something people can see in a script has to show it, not only describe it.
Copy the sample from a page that already has it, or from the source you cite. Never type it from memory.

## Common mistake

Keep one distinct mistake that is documented or that we have seen, in plain words: the mistake first, then the lesson.
It does not repeat "Why it matters" or the example.

## Tables

- A table of scripts or languages "that do X" opens with a line that says the glossary does not cover every one, and to select a linked term to read more. That line has no source number.
- Check each row against a source of its own, never by family.
- What a reader needs goes before the table. Text after it is only for something new, as on Line height, and never goes over the same ground again. Sam said this about two tables on Language, and using it on every page is Claude's proposal ([record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md)).

## Length

About 450 to 900 words above the `***` is normal for a page with several sections, and many pages need fewer. This is a guide and not a target.
Cut before you add, and never add words to reach a number. Sam, about a draft of 2,035 words: "I don't even want to read it all."

## Depth

`depth` in the frontmatter says how much a page holds.
A page with a Common mistake is `deep`, and a page without one is `core`, apart from [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md).
A `core` page is complete. Do not add sections only to make a page `deep`.

## References

Everything below the `***` is one part of the page ([record 0037](../../adr-decisions/0037-the-references-part-of-a-page.md)).
The page to copy is [Line height](../../design-terms/typography/line-height.md).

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

This is the full map of the term: every term the page links, tables included, apart from the parent, and the ones a reader would go to next.

- **A group's label** is a goal, the question it answers, and a count: "To choose or change a font: will the old line height still fit? (3)". Use a goal the reader has, and not the name of a topic.
- **Two to eight terms in a group** is what Line height has, in six groups. A page with few terms needs only one or two groups. With many terms, add a group before one passes eight. Do not make a group for one leftover term if it fits another.
- **There is no limit on the number of groups,** and each one has to help a reader. This is Claude's reading of Sam's words about the 13 on Language: "13 groups closed isn't too many if they are genuinely helpful." (2026-12-26)
- **A term that the page links only to explain a word** goes in a group too, with how it is connected as its reason.
- **The terms go A to Z** by the name shown, ignoring capitals (Sam, 2026-12-26). That name is the `term` in the other page's frontmatter, which can differ from its heading. The groups keep the order you give them: put what a reader needs first at the top.
- **A term is in one group,** the one it fits best.
- **Every term has a short reason,** after a colon: how it is connected to this page's term. A few words on what the term means can come first, and are never the whole reason.
- A term that the page names only to say that it means something else can stay out when it links here, as Script (typeface) does on Line height, and `references.py` prints a reminder about it. When it does not link here, put it in a group, with the difference as its reason.

**Writing a reason:**

A good reason helps somebody decide. It names what is easy to miss, or what changes because of it: "a new one may not fit the old line height", and not "related to fonts".
For agents these lines are, in Sam's words, "all the little gotchas along the way" ([how they use them](../how-the-glossary-works.md#how-people-and-agents-use-it)).

1. Open the term's page. Read its Definition and every sentence that mentions your term. Write the reason from those, and never from memory. When that page says nothing about your term, use the text and sources of your own page.
2. Check it with the six questions in [How to convert a cluster, step 5](../convert-a-cluster.md#for-each-page), for a single new reason too.
3. When a reason matters for a decision and the term's own page does not say it, that is a gap on the other page ([record 0031](../../adr-decisions/0031-each-round-maps-relationships-at-both-ends.md)). Put it in the pull request. Do not fix it there.
4. Have a fresh reviewer compare every reason with the term's page.

### Backlinks

**A script writes this block,** and nothing else: `python3 scripts/backlinks.py PAGE`. Never type in it.
It lists every page that links here from its text, tables or groups, and never one that only has this page in its own Backlinks ([record 0036](../../adr-decisions/0036-groups-of-related-terms-and-a-backlinks-block.md)).
It is closed, and last in Related terms and mentions.

### Further learning and Cited sources

[CONTRIBUTING.md](../../CONTRIBUTING.md) has the types of further reading and the rules for sources.

- `<sup>1</sup>` marks a claim. The numbers go up in reading order, tables and "Also called" included, and each has one line under Cited sources.
- When one page backs up two claims, it is listed twice, each time with the words that support that claim.
- When you move a section that has numbers, write the numbers and the list again. Then compare each claim with its source's words, not only the numbers.

### The older shape

A page that is not converted yet has one A to Z line with every term, joined by " · ", with the section's landing page last. Its headings are `### Also called`, `### Further reading` and `### Sources`.

[How to convert a cluster](../convert-a-cluster.md) has the steps. Pages are converted one cluster at a time, and both shapes pass the checks. Never mix them on one page, and never convert a page in passing.

The text on the pages in Writing systems & scripts is Sam's own writing, and agents add only the part below the `***`. The full rule is in [How to convert a cluster, "Before you start"](../convert-a-cluster.md#before-you-start).

## State of the shared parts

| | |
| --- | --- |
| State | Settled. Pages are being converted to the References layout one cluster at a time |
| Last changed | 2026-12-26: "Every sentence" is new, because fact checks had passed sentences that were not literally true. Every "so" is checked by itself, because reviewers found more wrong links than wrong facts. Older changes are in records 0036 to 0039 |
| Converted | To list the converted pages: `git grep -l "^## References" -- '*-terms/*.md' 'terms/*.md'` |
| Open | Whether "Why it matters" on Sam's own subjects keeps its form, what goes wrong without the term and what a team can do with it; see [own-subject.md](own-subject.md). "Do and don't" or "In practice" on standard terms; see [standard-term.md](standard-term.md). Whether a page also links the landing page of its section: the References layout has the parent there, and no such link |
