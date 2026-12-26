# Entry templates

One file for each kind of page in the glossary.
Each one gives the headings in order, the job of each section, when to leave a section out, a real page to copy, and a state block.

This folder is the only place that holds a page's shape.
Every other document links here, except [CONTRIBUTING.md](../../CONTRIBUTING.md), which keeps the standard format because newcomers read it first; see [record 0035](../../adr-decisions/0035-one-folder-holds-the-entry-templates.md).

## Which file to open

Read [every-page.md](every-page.md) first, then the file for your kind of page.

| The page is about | Open | Page to copy | State |
| --- | --- | --- | --- |
| A term, and no row below fits it | [standard-term.md](standard-term.md) | [Code point](../../programming-terms/text-in-software/code-point.md) | Settled |
| One script, such as Thai | [one-script.md](one-script.md) | [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) | Settled |
| A family or group of scripts | [family-of-scripts.md](family-of-scripts.md) | [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) | Settled |
| Design tokens, design systems or systems thinking | [own-subject.md](own-subject.md) | [Naming convention](../../design-terms/design-tokens/naming-convention.md) | Settled |
| Typography | [typography-term.md](typography-term.md) | [Ascender](../../design-terms/typography/ascender.md) | Still changing |
| Language and linguistics | [linguistics-term.md](linguistics-term.md) | [Phoneme](../../language-terms/linguistics/phoneme.md) | Still changing |
| A whole topic, with `entry_type: overview` | [topic-page.md](topic-page.md) | [Characters, encoding & text model](../../terms/characters-encoding.md) | Kept for two pages |
| A section, in its folder's `README.md` | [landing-page.md](landing-page.md) | [Internationalization & localization](../../programming-terms/internationalization-and-localization/README.md) | Settled |
| Another name for a term, a word with several meanings, or a page still to be written | [short-pages.md](short-pages.md) | [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) | Settled, apart from one question |

The folder a page is in decides the kind, apart from three cases.
In Writing systems & scripts, only the pages about one script or a family of scripts have their own shape. The other pages there, such as Abjad, are standard terms.
A design token or design system page that is directly in `design-terms/` still counts as one of Sam's own subjects.
[Typography](../../terms/typography.md) and [Vertical text](../../terms/vertical-text.md), in `terms/`, are standard terms.

## When a template changes

Templates change as the sections shape each other.
Try a new shape on one or two real pages first, and settle it before you change the rest (proposed by Claude).

1. Change the template file, in the same pull request as the first page that uses the new shape.
2. Update its state block: what changed, why, and which pages still have the older shape.
3. Change the row above if the state or the page to copy is different.
4. If the standard format changed, change "Entry format" in [CONTRIBUTING.md](../../CONTRIBUTING.md) too.
5. When a real alternative was turned down, write a decision record.

When you write a brief for an agent, link the template and do not list its sections from memory.
On 2026-12-26 a brief written from memory left out "Future friendly approach", which 78 pages use.

"Proposed" marks an idea from Claude, the AI tool used on this project, that Sam Gordashko has not confirmed.
