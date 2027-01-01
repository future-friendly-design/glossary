# Contributing

Thank you for helping improve the Future Friendly Glossary. This is a v0.1 draft that has not been expert-reviewed yet, so corrections and fact-checks are especially valuable, above all from people who speak, write, and work with the languages and scripts covered here.

Pick the way in that suits you. You do not need to read this whole page to fix a fact or suggest a term.

| I want to | Do this |
| --- | --- |
| Point out something wrong or missing | [Report a correction](https://github.com/future-friendly-design/glossary/issues/new?template=correct-a-fact.yml). Name the term, say what is wrong, and tell us where the right answer can be checked. |
| Suggest a new term | [Suggest a term](https://github.com/future-friendly-design/glossary/issues/new?template=suggest-a-term.yml). Tell us what it means to you and why it belongs. |
| Edit an entry myself | Follow [Edit an entry](#edit-an-entry) below. |
| Write a new entry | Read [How terms are organized](#how-terms-are-organized) and [Entry format](#entry-format), copy a similar entry, and open a pull request, which is a proposed change that a maintainer reads. |

All of these need a [free GitHub account](https://github.com/signup). **If you do not use GitHub,** or would rather talk first, there will be three more ways to reach us. They are not ready yet:

* A short form: **[FORM LINK TO COME]**
* Email: **[EMAIL ADDRESS TO COME]**
* The contributions channel on our Discord server: **[DISCORD LINK TO COME]**

You do not have to write perfect English, know the format, or have a finished answer. "This is not how we write it" is useful on its own, especially from someone who uses the language. If you are a native speaker, we count you as an expert on your language, and you may be the source we are missing.

By taking part you agree to follow our [code of conduct](https://github.com/future-friendly-design/glossary/blob/main/CODE_OF_CONDUCT.md).

### Edit an entry

A **pull request** is a proposed change that a maintainer reads before it goes into the glossary. You can make one in your browser:

1. Open the term's file. Each term is one file, named after the term, and [`SUMMARY.md`](https://github.com/future-friendly-design/glossary/blob/main/SUMMARY.md) links to all of them.
2. Select the pencil button at the top right of the file. If GitHub asks, select **Fork this repository**, which makes your own copy to edit.
3. Make your change. Keep the small numbers, such as `<sup>1</sup>`: each one points to a source at the bottom of the page. If your change no longer matches that source, add the source you used.
4. If you changed the first sentence of the Definition, make the same change to `summary` at the top of the file. Leave the other lines between the two `---` marks alone.
5. Select **Commit changes**, then **Propose changes**, then **Create pull request**.
6. A short form opens. Say what you changed and where the fact can be checked. To tick a box, put an `x` between its brackets: `[x]`. Then select **Create pull request** again to send it.

### What happens next

1. An automatic check reads your pull request for broken links, missing parts and unsafe content. The first time you contribute, it may wait until a maintainer starts it. If it finds a problem, it says what to change.
2. A person reads the change. Nothing is published by the check alone.
3. They may accept it, ask you a question, or say why it does not fit.

We are still setting up the expert review of facts about each language and script, and cannot say yet how long a reply takes. We will say so here once that is settled.

### Getting credit

Contributors who agree to be named are listed in [`CONTRIBUTORS.md`](https://github.com/future-friendly-design/glossary/blob/main/CONTRIBUTORS.md) with the entries they worked on. Tell us in your issue or pull request how you want to be named, or add yourself to [`contributors.yml`](https://github.com/future-friendly-design/glossary/blob/main/contributors.yml). If you would rather not be named, you do not have to do anything.

## How terms are organized

Each term is its own markdown file under [`language-terms/`](https://github.com/future-friendly-design/glossary/tree/main/language-terms), [`design-terms/`](https://github.com/future-friendly-design/glossary/tree/main/design-terms), [`programming-terms/`](https://github.com/future-friendly-design/glossary/tree/main/programming-terms) or [`terms/`](https://github.com/future-friendly-design/glossary/tree/main/terms). Most sit in a topic subfolder, such as `design-terms/typography/`; put a new term in the subfolder for its topic (if two fit, choose the one with the most similar terms) and add a line for it in [`SUMMARY.md`](https://github.com/future-friendly-design/glossary/blob/main/SUMMARY.md), which is the site's navigation, and a link on the category's overview page. An entry you link to should also list yours at the bottom; if you get stuck on that part, say so in your pull request and a maintainer will do it. A check on your pull request tells you if one of these is missing. The filename is the term's **slug** (lowercase, hyphenated): `line-height.md`, `grapheme-cluster.md`. The slug is permanent, even if the file moves to another folder, so it can be linked to as a stable address. One concept, one file.

A term belongs to one or more categories. This release covers ten (writing systems & scripts; language & linguistics; typography; design tokens; design systems; systems thinking; fonts; internationalization & localization; text shaping & layout; text encoding & characters), and the set will expand as the glossary grows into a broader design-system reference. Each category also has an **overview** page, the `README.md` in its folder, that introduces the area and links its member terms.

## Entry format

An entry has two parts: machine-readable frontmatter at the top, then the human-readable body.

### Frontmatter

```yaml
---
term: Line height            # canonical display name; on a new entry, put the meaning beside an abbreviation (proposed)
slug: line-height            # equals the filename, lowercase and hyphenated
aliases: []                  # other names for the same thing; [] if none
                             # `python3 scripts/keywords.py` copies these and `tool_names` to `keywords`, which the site's search reads
tags: [typography]           # broader concepts this term is "about"
level: foundational          # foundational | intermediate | advanced
depth: deep                  # core | deep (see "Two depths" below)
# summary is one standalone sentence on one line; it is the first sentence of the Definition
# (put it in double quotes if it contains a colon)
summary: In typography, line height is how much space each line of text takes up, including the text itself.
tool_names:                  # what tools and specs call it; leave out if there is none
  figma: Line height
  css: line-height
related: [leading, vertical-trim, measure, typography] # connected terms, by slug
child_of: typography         # the one term it is nested under; leave out if you are not sure
contrasts_with: [leading]    # terms it is easily confused with; leave out if there is none
status: drafted              # always drafted for a new entry; a maintainer changes it
updated: 2026-06-18          # the date you wrote it
contributors: []             # your id from contributors.yml, if you want to be named
further_reading:             # typed list; see "Further reading" below
  - title: "line-height (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/line-height
    type: code
license: CC-BY-4.0
---
```

**Tags and related must be defined terms.** Both `tags` and `related` point to other entries by slug. If you want to tag or relate a term to a concept that does not yet have its own entry, note it in your pull request so it can be added rather than left dangling. Four topic tags already in use do not have their own entry yet (`writing-systems-scripts`, `shaping-layout`, `language-linguistics`, `i18n-engineering`); you can still tag a term with them. If you are not sure which tag to use, copy the tags of a similar entry in the same folder.

**Two fields say how terms connect.** `related` says that two terms are connected; these say in what way. Both are optional, and an entry can be published without them.

* `child_of` is the one term this one is nested under, because it is a kind of it, a part of it, or belongs under it. It is a single slug, not a list. The parent needs an entry of its own, so the four topic tags without one cannot be a parent yet. If two terms could be the parent, choose one and put the other in `related`.
* `contrasts_with` lists terms that people easily mix up with this one, but that mean something different, or can. Leading is an older word for line height, and it can also mean only the extra space between lines. It goes both ways: when Line height lists Leading, Leading lists Line height. A name that always means the same goes in `aliases`, or in `related` when it has a page of its own (proposed). When two entries have the same name, such as Script and Script (typeface), each has a box under its title that says which meaning it is about and links the other (proposed); see [the shared template](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/every-page.md#pages-with-the-same-name).

Put the parent and the contrasted terms in `related` as well.

### Body

Sections run in this fixed order. Definition and everything from References down are on every entry, and most also have "Why it matters in design systems". "Common mistake" and "In practice" are added only for **deep** entries that have real practitioner value to add. Only Definition, References and Cited sources are `##` headings; every other section is `###`.

```markdown
# Line height            (the term's display name)

## Definition
One or two sentences. Neutral, self-contained, and quotable. The first matches `summary`.
When the term has a parent, the second sentence names it. When the parent is Typography, the first sentence names it instead, except on Typeface.
Then, on most pages, a short example that shows it (proposed). Then place the term among its neighbours, with links. The facts about the term go here.

### Why it matters in design systems
If we zoom out to look at a design system, {topic} is part of {its larger system}, and is
related to {one to three others}. It matters because {what changes for a person,
and what your team decides}. {What the team does about each part you named, and what a
person can then do or notices}.
Then one real case, told plainly, in which somebody uses the term, and what to check,
if there is something. No new facts about the term here.

### In your tools and code   (only for a real list of settings)
Where the setting is in design tools, in CSS or in an operating system, and the lines to write.

### Example              (a single short example can go in the Definition instead)
Concrete and specific. Briefly gloss any jargon you name.

### Common mistake       (deep entries only)
The pitfall practitioners actually hit.

### In practice          (deep entries only)
What this means for the reader's work: connections to design tools, design tokens,
accessibility, and language or script support. Somebody could do each point tomorrow, from
its own words or a link in them (proposed). Link a source that shows it, not just tells it.

***

## References            (every entry)

**Parent:** [Typography](../../terms/typography.md)   (only when the entry has `child_of`)

**Also called:**         (only when the term has another name)

* `line-height`: the name in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height). Each name links to somebody who uses it.

### Related terms and mentions   (every entry)

<details>

<summary>To choose or change a font: will the old line height still fit? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): a short reason that says how the two are connected
* [Typeface](../../programming-terms/fonts/typeface.md): the terms go A to Z inside each group

</details>

### Further learning     (every entry)
The typed source links from frontmatter, rendered out.

## Cited sources         (every entry)
A numbered list: the quoted words, the page they come from, and its link. Each number
matches a raised number, `<sup>1</sup>`, on the claim it backs up in the text above.
```

**References**, **Related terms and mentions**, **Further learning** and **Cited sources** are mandatory on every entry. An entry without them is incomplete. Every glossary term that the entry links, apart from the parent, goes in one of the groups. A script adds one more closed block, called Backlinks, for the pages that link to yours; you do not have to write it. [Line height](https://github.com/future-friendly-design/glossary/blob/main/design-terms/typography/line-height.md) shows all of this on a real page, and [the shared template](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/every-page.md#references) explains each part.

Some kinds of entry have a shape of their own, and each has a template that lists its sections in order. Use the template in place of the order and the depths on this page:

* [One script](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/one-script.md), such as Armenian, and [a family of scripts](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/family-of-scripts.md)
* [Design tokens, design systems and systems thinking](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/own-subject.md)
* [Typography](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/typography-term.md)
* [Language & linguistics](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/linguistics-term.md)

The [list of templates](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/entry-templates/README.md) has the rest, and says which ones are still changing.

### Two depths

* **core** has Definition, with an example in it or in a section of its own, Why it matters in design systems, and Also called where it applies. This is enough: a core entry is complete and lookup-ready.
* **deep** adds Common mistake and In practice. Use it only when there is genuine practitioner value to add (a tool or token connection, an accessibility or language consideration, a real pitfall). Do not pad the deep sections with filler.

### Further reading

Keep it curated, not exhaustive: at most one link per type, and only types that genuinely apply. Not every term has a code or design-tool source, and that is fine. Never invent a link, and never add a generic hub as filler; an empty slot beats a forced one. The types:

| `type`        | Covers                         | Rendered label   |
| ------------- | ------------------------------ | ---------------- |
| `code`        | implementation and specs       | Code & specs     |
| `design-tool` | design-tool documentation      | Design tools     |
| `authority`   | the subject-matter side        | Foundations      |
| `resource`    | a curated guide, talk, or book | Resource library |

Cite verifiable primary sources (Unicode, W3C, MDN, type foundries, recognized typography references) over aggregators. Verify that every URL resolves before adding it. When you quote a source, copy its words exactly.

## Writing rules

* **Self-contained.** Every entry should answer the question read cold, with nothing around it. Do not assume the reader knows referenced jargon; gloss it in a few words or link it. "Helvetica, a sans-serif typeface" beats a bare "Helvetica."
* **Reader-value voice.** Frame guidance as "what this means for your work," not "what I do." Warm and plain, but not a personal diary.
* **Show, don't just tell.** When a section describes doing something in a tool, link a source that demonstrates it.
* **Concrete over vague.** "45 to 75 characters" beats "a comfortable line length."
* **Script-neutral.** Do not treat English, or the Latin script, as the normal case that others differ from. Say which script or language a statement is true for.
* **Symbol, not sign.** A script is made of symbols, marks and rules, so we do not call a symbol a "sign".
* **Canadian spelling** in sentences (colour, behaviour, centre). Code keeps its own spelling (`color`).
* **Inline code is only for code:** what somebody types or reads as code, such as `1.5rem`. A word or a letter that the reader is meant to see is plain text. In a sentence, put quotation marks around it when it is English: the "b" in "bold".
* **Link each glossary term** the first time you mention it.
* **No em dashes.** Use commas, semicolons, colons, or periods.
* **Flag what you are unsure of.** Say so in your pull request, not in the entry. This matters most for numbers of speakers, whether a language is endangered, and how a script is classified.
* **Using an AI tool is fine.** Open every source yourself and check that it says what the entry says. [`AGENTS.md`](https://github.com/future-friendly-design/glossary/blob/main/AGENTS.md) has the rules for the tool.

## What status means

The `status` field says how far an entry has been checked. New entries start at `drafted`, and only a maintainer changes it.

| `status` | What it tells you |
| --- | --- |
| `drafted` | Written, and still to be edited. It may be only a placeholder. |
| `voice-passed` | Edited so that it reads clearly. No subject-matter expert has checked the facts yet. |
| `expert-reviewed` | A subject-matter expert has checked the facts. |
| `published` | Safe to treat as final. |

## Check your work

GitHub runs these checks on every pull request, so this step is optional. To run them yourself you need Git, Python 3.10 or later, and a [clone of the project](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) on your computer. From the project's folder, install what the checks use into a folder of its own, called `.venv`, then run them:

```bash
python3 -m venv .venv && source .venv/bin/activate && python3 -m pip install -r scripts/requirements.txt
```

```bash
python3 scripts/check_glossary.py
```

```bash
python3 scripts/check_safety.py
```

`check_glossary.py` looks for missing sections and broken links. `check_safety.py` looks for hidden text, unsafe code and misleading links. Entries are plain text, with source numbers, tables and images; an image has to be added to the project, not loaded from another site.

## Why things are the way they are

The reasoning behind non-obvious project decisions (licensing, how the content is formatted for GitBook, how cross-references work) is recorded as short decision records in [`adr-decisions/`](https://github.com/future-friendly-design/glossary/blob/main/adr-decisions/README.md). If you are wondering why a convention exists before proposing a change to it, start there.

## License

By contributing, you agree that your contributions are licensed under [CC BY 4.0](https://github.com/future-friendly-design/glossary/blob/main/LICENSE), the same license as the rest of the project. Only send words and images that you made, or that you have permission to share under that license. Short quotes from a source are fine when you name the source.
