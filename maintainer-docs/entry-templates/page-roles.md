# Page roles

**Proposed by Claude on 2026-12-26, and waiting for Sam.** Only the rule for parents and children is decided; see below.

A template belongs to a topic, such as typography.
A role adds a part to it, and a page can have more than one role.
Depth says how much the page explains; see [every-page.md](every-page.md).
So there is one list of roles, and no template for each combination.

| Role | What it adds | How to tell |
| --- | --- | --- |
| Parent | Its Definition names its children, linked, and says how they connect | Other entries name it in `child_of` |
| Child | Its Definition names its parent, and so does the Parent line under References | It has `child_of` |
| Half of a pair that people mix up | Both pages say how the two differ, above the `***`; see [every-page.md, "Definition"](every-page.md#definition) | It has `contrasts_with` |
| One of several pages with the same name | A box under the title; see [every-page.md](every-page.md#pages-with-the-same-name) | Another title is the same, apart from the brackets, such as Script and Script (typeface) |
| Landing page | It lists the terms of its section; see [landing-page.md](landing-page.md) | It is the `README.md` of a topic folder |

For example, Line height is a typography page, a child of Typography, and half of a pair with Leading.

## What is decided

Decided on 2026-10-14: a parent names its pieces in its Definition, a child's second sentence names its parent, and the landing page lists every term.
[every-page.md, "Definition"](every-page.md#definition) has the wording.

The pages differ from this in one place, which is not part of that decision: when the parent is Typography, the child's first sentence names it instead, except on Typeface.

## State

| | |
| --- | --- |
| State | Proposed |
| Counted on 2026-12-26 | `child_of` is on 224 of the 236 entries. The 12 without it are nine written terms, such as Language and Typography, the two topic pages and the placeholder |
| Before you edit | In Writing systems & scripts, the Definition is Sam's own writing, so suggest a change to her when it does not name its parent |
