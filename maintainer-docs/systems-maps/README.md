# Systems maps

A systems map is made of a whole cluster of terms before its pages are written or revised, so that the pages fit together.
It may be brought up to date when all pages of the cluster are merged.
It names the parts, the lines between them, where each term stands, and which page has the detail about what.

These maps are working material.
They are in the repo and not on the site, so never list them in `SUMMARY.md`.
Each map shows the sources and test results as they were on its newest date, so a page may since say more, or say it differently.
Git keeps the older version.

AI drafted them from sources.
No linguist, type designer or reader of the languages has reviewed them.
Nothing in them is a decision, and a page still needs its own sources.

[Every page, "Why it matters in design systems"](../entry-templates/every-page.md#why-it-matters-in-design-systems) says how a map is used to check a page. The words of a map do not go on the page.

## How to read a diagram

The diagrams are written in [Mermaid](https://mermaid.js.org/syntax/flowchart.html), a way to draw a diagram in text, which GitHub shows as a picture.

- A **box** is a part, a thing or a person.
- An **arrow** is a line between two boxes, from the one that acts to the one that is affected.
- The **words on the arrow** are the verb. Read box, verb, box as one sentence, such as "Content fills Components".

In the text of a diagram, `A -->|fills| B` draws an arrow from box `A` to box `B` with the word "fills" on it.

## The maps

| Map | Date | What it covers |
| --- | --- | --- |
| [Language & linguistic terms](linguistics-systems-map.md) | 2026-12-28 | Seven parts of a design system and where 14 language terms stand among them |
| [Typography](typography-systems-map.md) | 2026-12-28, brought up to date 2027-01-02 | Typography and code, where the typography terms stand among them, and five chains to follow from page to page |
| [Fallback font](fallback-font-systems-map.md) | 2026-12-28 | One page and not a cluster: only a diagram of what brings a fallback font in, and what it changes |

## Which page has the detail

A map names one home page for each question. That page has the full explanation.
The other pages may still say the connection, each from the side of its own term, in a sentence or two with a link, also where a map says only "link" or "none of it".
[What may repeat, and what may not](../entry-templates/every-page.md#what-may-repeat-and-what-may-not) has the reason.

## How to add a map

Name the file `<cluster>-systems-map.md`, and add it to the table above with its date.
Give it the parts, the lines between them as a table and a diagram, where each term stands, a block for each term, which page has the detail about what, what no page may claim, what was not tested or not found, and the sources.

A term's block holds:

- **Kind, part:** what kind of thing the term is, and which part it stands in.
- **What it is**, where the map needs it.
- **Why people use it**, or why they pay attention.
- **When a team meets it.**
- **Lines:** what changes what, one step after another, with the source beside each step.
- **Matters when.**
- **Case:** one real example.
- **Readers:** what a designer, a developer, a linguist and an AI agent each get from it.
- **Not true for**, or limits: where the lines stop holding.

Say which names of parts are proposed names.
Say how a test was run, in words that let somebody repeat it, with the browser and the month.

This repo is public, so a map holds facts and sources only, and nothing from private notes.
