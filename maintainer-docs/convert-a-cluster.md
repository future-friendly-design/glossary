# How to convert a cluster to the References layout

For the person or agent who brings one section of the glossary up to date.
The layout, and what each part is for, is in [every-page.md, "References"](entry-templates/every-page.md#references). This page is only the order of the work.
The page to copy is [Line height](../design-terms/typography/line-height.md); read the part below its `***` first.

**Only the part below the `***` changes.** The text above it stays exactly as it is, to the character, source numbers included. Step 12 proves it.
When you are also rewriting the text above it, finish and check that first, because the reasons come from the text.

## Before you start

- A cluster is one section of `SUMMARY.md`. Check that no open pull request edits the same pages.
- **Writing systems & script terms is Sam's own writing.** [Thai script](../language-terms/writing-systems-and-scripts/thai-script.md) and [Diacritic](../language-terms/writing-systems-and-scripts/diacritic.md) are examples for her. When she has approved them, copy their groups' goals and questions on similar pages. Until then, do not convert the others, and do not run a script that writes to them. This includes adding a link on one of them. Linking to them from your pages is fine.
- Work in your own worktree, on a new branch from the newest `origin/main`. Run every command from its root.
- The scripts need the packages in `scripts/requirements.txt`. [CONTRIBUTING.md, "Check your work"](../CONTRIBUTING.md#check-your-work) has the two lines to run.
- Run `python3 scripts/check_glossary.py`. It has to say 0 problems before you begin.

## For the whole cluster, first

1. **List the pages** under the section in `SUMMARY.md`, not from the folder. Leave out the landing page (`README.md`), topic pages (`entry_type: overview`) and placeholders (`summary: Entry in progress.`).
2. **Settle the parents.** Each page has at most one, in `child_of`. When a page has none and its own text says what it is a kind of or a part of, add the field, and the term to `related`. In Writing systems & script terms, suggest it in the pull request and add nothing, because Sam wrote those pages; without a parent, the page has no Parent line. When it does not say, leave it out and name the page in the pull request. AGENTS.md has the rules, under "How terms connect".

## For each page

3. **Read the page in full.** List the terms from four places: links above the `***`, links in tables, the old "Related terms and mentions" (its groups or its one line), and the `related` and `contrasts_with` fields.
4. **Sort the list.** Take the first row that fits:

   | The term | Where it goes |
   | --- | --- |
   | It is the parent | The Parent line. Add it to a group as well only when there is a reason worth reading |
   | The page names it only to say that it means something else | Nowhere, when it links here: the Backlinks have it. When it does not link here, a group, with that difference as the reason |
   | The text or a table links it | A group |
   | A reader would open it next, to answer a real question about this term | A group, even when the text does not link it |
   | It was only in the old list or `related`, and links here | Nowhere. The script puts it in the Backlinks |
   | It was only in the old list or `related`, and does not link here | Drop it, and name it in the pull request |

   "Links here" means a link in the other page's text, its tables or its list, an old list included. To see which pages do, run `git grep -l "/SLUG.md\|(SLUG.md" -- '*-terms/*.md' 'terms/*.md'` with the slug of your page.

5. **Write the groups and the reasons,** as [every-page.md](entry-templates/every-page.md#related-terms-and-mentions) says. Open every term's page for its reason. When it says nothing about your term, use your own page's text. Put the terms A to Z inside each group. An old group's goal and question can stay when they still fit. The line that introduced the old groups goes.
   A reason repeats what the page or the term's page already says, so it has no source number. A new fact belongs in the text above, with its source.
6. **Write "Also called"** from `aliases`, `tool_names`, and the old section when there is one. Each name needs a link to somebody who uses it, and you have to open that page and see the name there. A page that the entry already cites will do. A name with no such page stays in `aliases` only. A name that the Definition explains still gets its line. When two groups use one name in different ways, say so in that line and link both.
7. **Rename and move,** although CONTRIBUTING.md tells other people to leave the older headings. `### Further reading` becomes `### Further learning`, `### Sources` becomes `## Cited sources`, and the heading `### Also called` becomes the line. The order is `***`, then `## References`, Parent, Also called, `### Related terms and mentions`, `### Further learning`, `## Cited sources`. Take out the line that links the section's landing page. Take out the old Backlinks block too, if there is one; step 9 writes it again.
8. **Check the source numbers** when a name under "Also called" had one, or gets one. They go up in reading order, and each claim still has its own source's words.

## Then the whole cluster again

9. **Write the Backlinks after every page is converted,** because an old list counts as links until it is gone. Run `python3 scripts/backlinks.py PAGE PAGE ...` with every page of the cluster, then `python3 scripts/backlinks.py --all`, which writes the block again on every page that already has one, because those pages may have gained or lost a link. It writes only Backlinks blocks. Counts often go down.
10. **Update `keywords`** if you changed `aliases`: `python3 scripts/keywords.py PAGE ...`. Set `updated` to today on each page.
11. **Run the checks,** and do what each line says until there are 0 problems:

    ```bash
    python3 scripts/references.py PAGE PAGE ...
    ```

    ```bash
    python3 scripts/check_glossary.py
    ```

    ```bash
    python3 scripts/check_safety.py
    ```

    `references.py` also prints reminders: a term the text links that is in no group. Only a term that the page names to say that it means something else may stay out. Name those in the pull request.
    `check_glossary.py` may say how many links have no link back yet. Leave those, because converting the other page adds them.
12. **Prove that nothing else changed.** `python3 scripts/references.py --above origin/main PAGE PAGE ...` compares the text above the `***` with `main`, and has to say 0 problems. If you rewrote that text in an earlier step, compare with the commit that finished it. Then read the diff. Outside the cluster, only Backlinks blocks have changed. Inside it, only the part below the `***` and the fields named here have changed.
13. **Have the reasons checked** by a fresh reviewer who did not write them. It opens each term's page and says of every reason: is it true, does the term's page support it, and is it clear when read alone? It also says of each group: does the goal fit every term in it? Do this for every page: on Thai script and Diacritic, six of 53 reasons had to be corrected.
14. **Test the groups.** Give a fresh agent only the labels, terms and reasons of a few pages, with about twelve situations a reader could be in, and ask which page it would open. A wrong choice shows a label that does not fit.
15. **Update the state tables** in the [templates](entry-templates/README.md) for your kind of page.
16. **Open the pull request.** Say in it: terms that were dropped, terms left out of a group, pages with no parent, and gaps, which are reasons that matter for a decision and that the term's own page does not say. AGENTS.md has the lines a description ends with. An independent reviewer reads the final commit before it merges.

If `main` has moved, merge it into your branch and run step 9's second command and step 11 again, because another cluster can change your Backlinks.

## State

| | |
| --- | --- |
| State | New on 2026-12-26 |
| Tried on | [Measure](../design-terms/typography/measure.md), from the oldest shape, and then [Autonym](../language-terms/linguistics/autonym.md), from the groups. Two fresh agents did it on scratch copies on 2026-12-26, one page each, and both ended with 0 problems. Neither page is converted yet. The steps above are the version after their questions, and nobody has done steps 13 to 16 from this guide, or a whole cluster |
| Decided by | The steps are Claude's. The layout is Sam's; see [record 0037](../adr-decisions/0037-the-references-part-of-a-page.md) |
