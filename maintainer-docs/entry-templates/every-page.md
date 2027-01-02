# What every page shares

The parts that are the same for every kind of entry.
The template for each kind says which sections it has and in what order; [the list is in the README](README.md).

On the pages in Writing systems & scripts, the text above the `***` is Sam's own writing, and agents add only the part below it. They may also link a word that already stands there (Claude's reading). The full rule is in [How to convert a cluster, "Before you start"](../convert-a-cluster.md#before-you-start).

## Two principles for the whole page

Sam asked on 2026-12-29 for both to be in the project guide. The words in quotation marks are hers, and the rest is Claude's proposal.

- **Put the key information first:** "front loading the key information is actually a super helpful writing principle for technical documents I apply myself when I write manually."
  - The page, each section and each paragraph start with what the reader needs most. "Why it matters in design systems" keeps [Sam's opening](#why-it-matters-in-design-systems), which places the term first.
- **Write for grade 7 or lower,** as a guide: "simple to understand (grade 7 reading level perhaps)" (Sam). A text that Sam called "pretty cryptic" measured 7.8, so a low grade is not enough.

## Headings

- `# Term` is the title of the page, and matches `term` in the frontmatter. GitBook takes the page title from it. There is only one.
- **A title explains itself.** An abbreviation has its meaning beside it, in `term`, the heading and `SUMMARY.md`: "L1 speakers (first language)". The `slug` stays short (`l1-speakers`), and "L1 speakers" goes in `aliases`. Sam decided the two titles ("yes, change both titles"). The rest, and using it on other pages, is Claude's proposal.
- `## Definition`, `## References` and `## Cited sources` are the only `##` headings.
- Every other section is `###`.
- A line with `***` comes after the last teaching section, and nowhere else. It separates the teaching from the [References](#references).

[Topic pages](topic-page.md) and [landing pages](landing-page.md) are the exceptions, and say so in their own files.

## The sections, and the one job of each

Definition and everything from References down are on every entry.
Every other section is there only when it adds something, because "not every entry needs the full templates" (Sam, 2026-12-26).

| Section | Its job | Leave it out when |
| --- | --- | --- |
| Definition | What the term is, with the facts about it and an example close to the start | Never |
| Why it matters in design systems | Where the term belongs in a design system, what it is related to, and why that matters. It brings no new fact about the term | The page is about one script or a family of scripts, where the rules table or the shared features table does this. A pointer page has none either |
| In your tools and code | Where a setting is in design tools, CSS or an operating system, and the lines to write | There is no real list of settings; see [below](#in-your-tools-and-code) |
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
- Write each row from the side of this page's term. Advice that is only about another term goes on that term's page.
- In a "Don't", the reason usually needs a sentence of its own. "Use a flag, because ..." reads as a reason to do it.
- Try the advice literally, on an odd case and in the tool it is about. A draft for Autonym gave "English (English)".
- "Do and don't" comes before Common mistake, also on a page where it replaces an In practice that came after.
- To test it, cover the page's title. Which term is it about, and which row matters most?

#### Could somebody do it tomorrow?

Sam, 2027-01-01, about the table on Readability: "what size are we choosing? Be specific. What is success criterion? "real" paragraph at "real" width? Compared to a fake paragraph and a fake width?"
The whole rule is Claude's proposal ([record 0046](../../adr-decisions/0046-advice-can-be-carried-out-from-its-own-row.md)). It is for every step and piece of advice on a page:

- **It says what to do, how much, with which tool or setting, on which text, and how you see that it is done.** Or it links to the place that says so, which can be a section of the same page. Text higher up counts only with that link.
- **Leave one of these out only when the row makes it plain.** "Align left" needs no tool, no amount and no sign that it is done. Any other row that tells somebody to choose, set or change a value or a setting gives the amount, or links to it. Only "until" and a visible sign can replace it: "raise the line height until no mark is cut off".
- **Explain a special term in the row,** in a few words: "success criterion 1.4.12, a Level AA rule in the accessibility standard WCAG 2.2". A link alone is not an explanation.
- **Name the thing in place of "real":** "a paragraph from your own help page", "the width of the card". It can stay when the row shows what it means: "real words that have marks above or below, such as MẪU".
- **Advice can stay general** when it says when to decide, what not to rely on or whom to ask, and why. Once somebody has to choose or set a value, or run a test, it needs the points above.
- **A Don't** names what to avoid, and what goes wrong when that is not plain.

## Every sentence

In the text, the tables and the reasons beside related terms. Where Script or Autonym breaks a rule here, the page is right. Sam gave the first rule, the example in the second and the last rule; the rest is Claude's wording.

- **It is simple.** Sam, 2026-12-28: "The glossary should be simple to read and understand."
- **It is literally true:** the right one acts, on the right thing. Sam found "Another language in the same script often needs little work on the fonts" on a page that had passed its reviews, and asked: "why is a language working on a font file?" (2026-12-26). The page now says "you can often keep the same font". A figure of speech that nobody can misread is fine, such as "the script rules will help you decide" on Script. So is a mistaken idea in quotation marks.
- **Name the exact thing when a reader could take one for another:** the language, its script, its text or its speakers; a typeface, a font or a font file; a component, a token or the team.
- **Name who does it only when a reader could picture the wrong one,** or miss that somebody has to do it.
- **It never says that something is advice.** Sam: "We should never be stating something is advice." A requirement from a standard is named in its own row or sentence, with the standard and the level, as on [Language](../../language-terms/linguistics/language.md): "The accessibility standard WCAG 2.2 requires this at Level A." Naming it that way is Claude's proposal; see [record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md).

A writer reads what they meant, so give the changed sentences to a fresh reader, who writes down for each one who does what to which exact thing. An AI reader has to be Opus. Have the fixes read too, because new words bring new mistakes.

## Inline code

Sam decided these three on 2027-01-01 ([record 0043](../../adr-decisions/0043-inline-code-is-for-code-and-samples-are-plain-text.md)):

- **Inline code is for what somebody types or reads as code:** a value (`1.5rem`), a CSS property (`line-height`), a token or layer name (`button-neutral`), a language tag (`fr-CA`), a code point (`U+00E9`), a file name (`OFL.txt`).
- **A word or a letter that the reader is meant to see is plain text.** A Canadian reads "colour", and the CSS property is `color`.
- **An English sample word, or a single letter of one, has quotation marks in a sentence:** the "b" in "bold". A word in another script has none (नमस्ते).

The rest is Claude's proposal:

- Also plain: a number, a mark, text that is wrong on screen (Ã©), and ordinary text that somebody types into a field or a test. A word on a button too: "Save".
- Also without quotation marks: a table cell that holds only the sample, a letter with a mark (é), a name (José), words in capitals, and numbers.
- The name of a unit is code too: `px`, `pt`, `rem`. A measurement in a sentence stays plain, such as 16px. (Sam asked on 2027-01-02: "why is `rem` in the inline code block, but `px` and `pt` are not?")
- A meaning goes in brackets after the word, "evlerim" ("my houses"), and a punctuation mark has its name first, a question mark (?). Not on pages that Sam wrote, because these add words.

GitBook's highlight is allowed where it helps (Sam), and is no rule. Today `check_safety.py` refuses its tag, `<mark>`.

## Definition

- The first sentence names the term, stands on its own and can be quoted. `summary` in the frontmatter is the same sentence, word for word.
- Settle first what kind of term it is, from sources in its own field: a typography term, a CSS property, a tool's setting?
- It says what kind of thing the term is, not only what it looks like or does. A nukta is "a dot-shaped mark", not "a dot".
- When the term is a type of something, say "a type of". An abugida is "a type of script", so that it does not read as one example of a script. Categories of symbol keep their own kind: ideographic is "an ideographic symbol".
- The first sentence has no links, apart from the parts of a script's anatomy and the kinds of page whose template says otherwise.
- **A page about a resource, a standard or an organization** says early who runs it, and links to the resource itself, as [ISO 639](../../language-terms/linguistics/iso-639.md) does. Here the first sentence can link who runs it. Two such pages were "missing the governing agency and a link to the actual resource" (Sam, 2026-12-28).
- **The usual order** is what the thing is, an example, then the details (Claude's proposal, from Sam's principle above, and after she said of one on Ascender that "it jumps around"):
  1. **What it is:** the first sentence, and straight after it only what the other points in this section ask for, such as the parent or who runs it, and a few words on a term that the reader has just met.
  2. **An example that shows it,** led in with "For example" where that fits. Leave it out where the template for the kind of page keeps examples elsewhere, as [own-subject.md](own-subject.md) does. When the term is a type, name the things of that type and show them.
  3. **The details:** in one to four sentences, the term among its neighbours, with links. Then the facts that a reader needs later, such as other scripts and exceptions, with a second meaning of the word last.
- **A parent and its children name each other.** A parent term with many children names them in its Definition, linked, as [Internationalization](../../programming-terms/internationalization-and-localization/internationalization.md) does. The second sentence of a child names the parent. When it is something a team uses, write "X is one of the tools of ...", as on [Locale](../../programming-terms/internationalization-and-localization/locale.md). When it is something a product has to be ready for, write "X is one of the things ... has to plan for". When the parent is Typography, the first sentence names it instead, except on Typeface, which names it in the second.
- **Two terms that people mix up: both pages say how they differ,** each from its own side, above the `***`. A reason under Related terms alone comes too late. Copy [Ascender](../../design-terms/typography/ascender.md) and [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md). These are the terms in `contrasts_with`. Sam, about those pages: "we mention ascender and decender on the ascent and decent page but not the other way around" (2026-12-29). Using it for every such pair is Claude's proposal.
- It is neutral, and agrees with what the section's landing page says about the term.

### Pages with the same name

Sam, 2027-01-01, about script in typography, in writing and in programming: "When we have the same term with different entires based on the part of the system its used in we should call that out across all touchpoints and be sure we are linking to the right term always."
How we do it is Claude's proposal ([record 0044](../../adr-decisions/0044-pages-with-the-same-name-say-which-one-they-are.md)):

- **Each page has a box,** straight under the title: what the word means here, then one sentence for each other page.

  ```markdown
  {% hint style="info" %}
  This page is about "script" in typography: a typeface drawn to look like handwriting. For a set of symbols used to write one or more languages, see [Script](path.md).
  {% endhint %}
  ```

  A meaning has the same few words in every box, and they need no source number, because its page has the source. A box that Sam wrote keeps her words, apart from two things: a new page gets its sentence there, and a sentence that the new page makes false is corrected. She sees the words first.
- **The page is clear without the box.** Search shows only the title and the summary, and an AI agent may read one section. So the title has the field in brackets, "Script (typeface)", and the first sentence says which meaning it is. Only the page with the meaning used most in the glossary can have the bare word as its title.
- **Everywhere else, the words say which one.** In the sidebar, a card and a group, the link text is the full title. In a sentence, write "script typeface". Read the sentence around each link, because no check sees that it leads to the wrong meaning.
- **The pages name each other in `contrasts_with`.** The box is where they say how they differ, so the Definition does not say it again.

**When the other meaning has no page with the same name,** say it at the end of the Definition, with a source, and only when somebody could do the wrong thing. [Character](../../programming-terms/text-in-software/character.md) uses a box there, because it has more to explain.

## Why it matters in design systems

Start with these words, and fill in the blanks:

> If we zoom out to look at a design system, {topic} is part of {its larger system}, and is related to {one to three others}. It matters because {what changes for a person, and what your team decides}. {What the team does about each part you named, and what a person can then do or notices}.

Sam gave this template on 2026-12-28, and every page uses its words ([record 0040](../../adr-decisions/0040-why-it-matters-starts-with-sams-template.md)).
From "It matters because" on, the wording is Claude's, for her "and then describe why it matters in design systems".
Her reason: "We are building teaching resources, its ok if the templates read as copies, that consistenty and repetition is what helps people learn."

Then write:

1. **One real case, told plainly:** who does what, what changes, and what changes next. Somebody in the case uses this page's term, and each paragraph says what the term does there.
2. **What to check,** if there is something, so that [somebody could do it tomorrow](#could-somebody-do-it-tomorrow). What the team decides can stay general.

**No new fact about the term comes in here.** The section connects the term to the rest of the system, also to parts that have no page yet.
A fact about the term itself, such as that a resource has a free and a paid version, goes in the Definition. This section can then use it ([record 0041](../../adr-decisions/0041-facts-about-the-term-are-in-the-definition.md)).

For one that is filled in, read the first paragraph of this section on [Tracking](../../design-terms/typography/tracking.md).

**These pages keep their own openings:** every page in Writing systems & scripts, because they are Sam's own writing (not Digit, a new page that starts with the template), and Baseline, because she said yes to its words ("Yes, use it", 2026-12-27).
A page gets on this list only with Sam's own words about that opening, quoted, with the date. An approved layout is not an approved wording. Both rules are proposed ([record 0040](../../adr-decisions/0040-why-it-matters-starts-with-sams-template.md)).

### Fill in the blanks

- **{topic}** is the term. Add "the" or "a" where English needs it, and explain the term in a few words if the reader may not know it.
- **{its larger system}** is a part of a design system that a designer knows, such as typography, components, content, tokens or code. Name two when both are true, as on Baseline: "typography and text rendering ad two parts of a system map" (Sam). When the term is outside the design system, as a catalogue of languages is, say so in this blank. Explain a name that a beginner may not know: "language support (the work that lets people use a product in their own language)".
- **{one to three others}** are the closest connections, each with a link. Name only parts that the opening then uses. The rest go in the case, in a table or in the related terms.
- **The last two blanks** say why the term matters. A list of related parts does not. Give something that a design system team decides or does, and not which language to add, which is the product team's choice (proposed). To find the reason, first read the pages linked in and out of this one, and ask what they say together. Say it positively: "the content needs to positively address that" (Sam). What breaks, and how to fix it, goes under Common mistake.

### Keep it true and simple

- **Each blank is a claim.** Check it against a page or a source.
- **Check every "so" by itself,** and every "because", "decides" and "has to". Two facts can each have a source while the link between them has none.
  - A step that follows from the definition or from arithmetic needs no source: taller lines, so the button may need to grow.
  - If nothing supports a link, find another, and never invent one. Write "may" or "often" where the source does.
- **Be specific,** with the words a team would search for. Sam changed "show the name" to "show the name of a language to a user".
- **Keep the map off the page.** A [systems map](../systems-maps/README.md) is for checking the connections afterwards. Its words are not for readers.
- **Use a table when the section gets long,** after the opening, when a reader sees at once what it is for, as on [Font size](../../design-terms/typography/font-size.md). Sam asked about the older one on Line height, "also connected to": "Is the table adding value or only adding length" (2027-01-02). What to do goes under "Do and don't", and what to check when something looks wrong goes near it (proposed).
- **Add `#### Examples` at the end only where they help.** Sam: "some entries they will be helpful, in others they will end up being overkill."
- **Do not group the points by project:** "thats not the point of the glossary" ([record 0034](../../adr-decisions/0034-entries-are-not-grouped-by-project.md)).
- **Move what does not fit, and do not lose it.** Advice that the opening does not need goes in the [section for guidance](#guidance), a fact about the term in the Definition, and any other fact in the section it fits. A fact with no source comes out, and the pull request says so.

### Test it

Give a new reader this section alone, without the page's title. The reader:

1. says in their own words why the term matters, and, given only the opening first, can finish "So my team has to decide ..."
2. then draws the map: the term, its larger system, what it is related to, and what changes what

If the first answer is wrong or vague, write the section again, even when every fact in it is right.
Then compare the drawing with the sources, or with the systems map if there is one.

## In your tools and code

For somebody who has the tool open: where the setting is, and the lines to write. It comes straight after "Why it matters in design systems". The page to copy is [OpenType features](../../programming-terms/fonts/opentype-features.md#in-your-tools-and-code).
Sam decided that other pages can have it too, "where it helps" (2027-01-01). Which parts below are proposed is in [record 0042](../../adr-decisions/0042-settings-in-tools-and-code-have-their-own-section.md).

- **Only for a real list of settings.** A table of what something looks like, or the explanation of a picture, stays where it is. So does a setting that is one step of a plan or of the guidance.
- **The Definition keeps the few words that a reader needs there,** with a link down to this section.
- **"Why it matters" still tells its whole story without it.**
- **After you move text here,** check that every term is still explained where it first appears, and that the source numbers are in order.

## What may repeat, and what may not

**The same connection may be on several pages,** each time from the side of that page's term, in a sentence or two, with a link to the page that has the detail.
Line height says what a language does to it, Font says it from the font, and Dialect from the dialect.
That is teaching, and not repetition to cut. Sam, 2026-12-28: "It also allows us to teach the same concept from multiple perspectives" ([record 0040](../../adr-decisions/0040-why-it-matters-starts-with-sams-template.md) has the rest).

**Two things are still cut:**

- **The same point twice on one page.**
- **All the detail on every page.** Sam does not want to "bloat every term with all the information". The full explanation is on one page, and the others link to it ([record 0019](../../adr-decisions/0019-a-fact-lives-on-one-page.md)).

## Example

An example is on almost every page, most often in the Definition.
A section of its own is for a few examples that build on each other, or for one that needs more room. Examples of why the term matters go [inside "Why it matters"](#keep-it-true-and-simple).

A page about something people can see in a script has to show it, not only describe it.
Copy the sample from a page that already has it, or from the source you cite. Never type it from memory.

## Common mistake

Keep one distinct mistake that is documented or that we have seen, in plain words: the mistake first, then the lesson.
It does not repeat "Why it matters" or the example.

## Tables

- A table of scripts or languages "that do X" opens with a line that says the glossary does not cover every one, and to select a linked term to read more. That line has no source number.
- Check each row against a source of its own, never by family.
- What a reader needs goes before the table. Text after it is only for something new, and never goes over the same ground again (proposed for every page; [record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md)).

## Right in the file, wrong on the page

- **A source number after Arabic or Hebrew letters** is drawn in front of them, also with a full stop in between. Put an English word between them: "appear as كتب in a word", and then the number. `check_glossary.py` finds it.
- **A table cell that starts with Arabic or Hebrew and also holds English** is drawn from right to left. Start it with an English word, unless the whole cell is a sample in that language.
- **Arabic or Hebrew items with only a comma, an arrow or another mark between them** are drawn in the opposite order. Put an English word between them: "ك, then ت, then ب".
- **A numbered step** needs an empty line before it when it follows a paragraph. Without one, any number but 1 is drawn as part of the paragraph.

`check_templates.py` prints a reminder for the last three.

## Length

About 450 to 900 words above the `***` is normal for a page with several sections, and many pages need fewer. This is a guide and not a target.
Cut before you add, and never add words to reach a number. Sam, about a draft of 2,035 words: "I don't even want to read it all."

## Depth

`depth` in the frontmatter says how much a page holds.
A page with a Common mistake is `deep`, and a page without one is `core`, apart from [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md).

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

The term in `child_of`, linked, by the `term` in that page's frontmatter.

### Also called

- One line for each other name, with a link to somebody who uses it: a specification, a tool, a team, or a book. A name with no such page stays in `aliases` and off this list.
- Say who uses the name, and explain a word the reader may not know, as "the code that styles web pages" does.
- When a name also means something else, say so. When it has a page of its own, link that page, and list the term in a group too.
- The link is the source, so a name needs a number only when its line claims something that the linked page does not show.
- Do not repeat the title.
- When another common name helps somebody understand the term, it can be in the Definition as well, as leading is on Line height (proposed).

Names to search for go in `aliases`, and a script copies them to `keywords`; see [record 0022](../../adr-decisions/0022-other-names-are-shown-on-the-page.md).

### Related terms and mentions

This is the full map of the term: every term the page links, tables included, apart from the parent, and the ones a reader would go to next.

- **A group's label** is a goal, the question it answers, and a count: "To choose or change a font: will the old line height still fit? (3)". Use a goal the reader has, and not the name of a topic.
- **Two to eight terms in a group** is what Line height has, in six groups. A page with few terms needs only one or two groups. With many terms, add a group before one passes eight. Do not make a group for one leftover term if it fits another.
- **There is no limit on the number of groups,** and each one has to help a reader ([record 0037](../../adr-decisions/0037-the-references-part-of-a-page.md)).
- **A term that the page links only to explain a word** goes in a group too, with how it is connected as its reason.
- **The terms go A to Z** by the name shown, ignoring capitals (Sam, 2026-12-26). That name is the `term` in the other page's frontmatter, which can differ from its heading. The groups keep the order you give them: put what a reader needs first at the top.
- **A term is in one group,** the one it fits best.
- **Every term has a short reason,** after a colon: how it is connected to this page's term. A few words on what the term means can come first, and are never the whole reason.
- A term that the page names only to say that it means something else can stay out when it links here, and `references.py` prints a reminder about it. When it does not link here, put it in a group, with the difference as its reason.

**Writing a reason:**

A good reason helps somebody decide. It names what is easy to miss, or what changes because of it: "a new one may not fit the old line height", and not "related to fonts".
For agents these lines are, in Sam's words, "all the little gotchas along the way" ([how they use them](../how-the-glossary-works.md#how-people-and-agents-use-it)).

1. Open the term's page. Read its Definition and every sentence that mentions your term. Write the reason from those, and never from memory. When that page says nothing about your term, use the text and sources of your own page.
2. Check it with the six questions in [How to convert a cluster, step 5](../convert-a-cluster.md#for-each-page), for a single new reason too.
3. When a reason matters for a decision and the term's own page does not say it, that is a gap on the other page ([record 0031](../../adr-decisions/0031-each-round-maps-relationships-at-both-ends.md)). Put it in the pull request. Do not fix it there.

### Backlinks

**A script writes this block,** and nothing else: `python3 scripts/backlinks.py PAGE`. Never type in it.
It lists every page that links here from its text, tables or groups, and never one that only has this page in its own Backlinks ([record 0036](../../adr-decisions/0036-groups-of-related-terms-and-a-backlinks-block.md)).
It is closed, and last in Related terms and mentions.

### Further learning and Cited sources

[CONTRIBUTING.md](../../CONTRIBUTING.md) has the types of further reading and the rules for sources.

- `<sup>1</sup>` marks a claim. The numbers go up by first appearance, tables and "Also called" included, and each has one line under Cited sources.
- Two numbers side by side need a space between them, `<sup>8</sup> <sup>9</sup>`, because without it GitBook shows them as "89".
- When one page backs up two claims, it is listed twice, each time with the words that support that claim. When the same words back up two sentences, one line is enough, and its number stands at both, as on [Leading](../../design-terms/typography/leading.md). Sam asked there: "could it not share the same citation number?" (2027-01-01). Using it on every page is Claude's reading.
- When you move a section that has numbers, write the numbers and the list again. Then compare each claim with its source's words.

## State of the shared parts

| | |
| --- | --- |
| State | Settled |
| Last changed | 2027-01-01: advice that somebody could carry out tomorrow, pages with the same name, what is drawn wrongly, inline code, "In your tools and code", which pages keep their own openings, and one source number at two sentences. The reasons are in records 0036 to 0046 |
| Older shape | None. All 236 written entries have the References layout. The two [topic pages](topic-page.md) have their own |
| "Why it matters" from the template | On 2027-01-01, 97 of the 209 written entries that have this section start with it. Without it, apart from the pages that keep their own opening: Sam's own subjects and Vertical text. They get it when the section is next written or reviewed |
| To check on older pages, when next reviewed | Whether somebody could do each piece of advice tomorrow. "Why it matters" has no new facts, and its opening says what the team decides. The order of the Definition, and how the term differs from the ones in `contrasts_with`; on a page that Sam wrote, only as a suggestion to her |
| Open | Whether older titles that are only an abbreviation, such as CJK, get their meaning too. "Do and don't" or "In practice" on standard terms; see [standard-term.md](standard-term.md) |
