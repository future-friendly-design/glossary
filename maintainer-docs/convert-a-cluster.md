# How to convert a cluster to the References layout

For the person or agent who brings one section of the glossary up to date.
The layout, and what each part is for, is in [every-page.md, "References"](entry-templates/every-page.md#references). This page is only the order of the work.
The page to copy is [Line height](../design-terms/typography/line-height.md); read the part below its `***` first.

**Only the part below the `***` changes.** The text above it stays exactly as it is, to the character, source numbers included, apart from a [link that is allowed](#before-you-start). Step 12 proves it.
When you are also rewriting the text above it, finish and check that first, because the reasons come from the text.

## Before you start

- A cluster is one section of `SUMMARY.md`. Check that no open pull request edits the same pages.
- **The text on the Writing systems & scripts pages is Sam's own writing.** Agents add only the part below the `***`. They may also put a link on a word that already stands above it, with no word changed. Asked "Can we link Digit on your pages?", Sam said "of course! Always" (2027-01-01). Using it for other words is Claude's reading.
- **A fact above the `***` that a primary source shows to be wrong** may be corrected on any page, in a pull request of its own with the old words, the new words and the source. Look for the old words in the source too: when it also supports them, ask, and do not change them. Tell Sam afterwards.
- Work in your own worktree, on a new branch from the newest `origin/main`. Run every command from its root.
- The scripts need the packages in `scripts/requirements.txt`. [CONTRIBUTING.md, "Check your work"](../CONTRIBUTING.md#check-your-work) has the two lines to run.
- Run `python3 scripts/check_glossary.py`. It has to say 0 problems before you begin.

## For the whole cluster, first

1. **List the pages** under the section in `SUMMARY.md`, not from the folder. Leave out the landing page (`README.md`), topic pages (`entry_type: overview`) and placeholders (`summary: Entry in progress.`).
2. **Settle the parents.** Each page has at most one, in `child_of`. When a page has none and its own text says what it is a kind of or a part of, add the field, and the term to `related`. When it does not say, AGENTS.md gives the main term of the section as the parent, under "How terms connect". That main term, such as Language, gets no parent itself when it is the top of its section. Name each choice like that in the pull request.

Then run `python3 scripts/references.py --terms PAGE` on every page of the cluster and save the answers before you convert the first one, because each converted page changes the answers for the others.

## For each page

3. **Read the page in full,** then take its list of terms from `--terms`. It finds them in the text, the tables, the old list, and the `related` and `contrasts_with` fields, and says where each one goes. Use the answers you saved before the first page was converted.
4. **Decide what it leaves to you.** The rules behind it:

   | The term | Where it goes |
   | --- | --- |
   | It is the parent | The Parent line. Add it to a group as well only when there is a reason worth reading |
   | The text or a table links it, or it is in `contrasts_with` | A group |
   | It is only in the old list or `related`, and a reader would open it next to answer a real question about this term | A group |
   | The same, but no reader would open it next, and the other page links here in a way that lasts | Nowhere. The script puts it in the Backlinks |
   | The same, and the other page does not link here in a way that lasts | Drop it, and name it in the pull request |

   **A link lasts** when it is in the other page's text or tables, or in its groups once it has the References layout. A link in an old list goes when that page is converted, and a link in a Backlinks block goes when yours does. Two pages that have each other only in those places would both lose the connection, and no check would say so. That is why you decide it and name it.

   One exception to the second row: a term that the page names only to say that it means something else may stay out of the groups when it links here in a way that lasts.

5. **Write the groups and the reasons,** as [every-page.md](entry-templates/every-page.md#related-terms-and-mentions) says.
   A reason repeats what the page or the term's page already says, so it has no source number. A new fact belongs in the text above, with its source.
   - **Write them in plain files outside the repo,** one for each page, in any format your script reads, and let that small script build the pages. It starts from the page as it is now and writes only below the `***`, so the text above cannot be touched and no newer fix is lost.
   - **Settle a short meaning once.** When several pages open a reason with the same words about a term, write those words first, beside that term's Definition. If they say that the languages in a macrolanguage share one code, and not that each has its own code too, every page repeats the mistake.
   - **Check your own reasons before anybody else reads them,** as a separate pass. In pull request 103, 115 of 304 reasons were reworded after the review.

     First read each reason alone, out of order:
     - **Does it say how the term connects to this page's term?** As a reason for Line height on the Measure page, "the control that sets leading" is true, and says nothing about measure.
     - **Does every word point at something in the reason, or at its term?** If not, put the thing itself in place of "it", "its own", "here", "too", "that one" or "the two": not "give each name its own", but "give each name its own tag". A comparison needs both sides, and a word the reader may not know needs a few plain ones.
     - **What would a team do that followed the words exactly?** Naming a font for each language sounds right, but in one list the first font wins for all of them.

     Then read it beside its source, its label and its neighbours:
     - **Is the limit still there?** Copy the "some", "many", "usually" or "except" of the sentence it comes from.
     - **Does it answer its group's question?** A reason that is true and answers another one was the most common finding on Typography. If it does not, change the question or move the term.
     - **Does it make a point of its own?** When two terms on a page give the same reason or advice, keep it beside the one it fits best, and say something else beside the other.

     Read every reason you changed once more, alone, because new words bring new mistakes.
   - **Test two pages before you write the rest.** Build them, and do steps 6 to 9 for those two first. From step 9, run only the first command, with those two pages. Before you push them, run the second one too. Run both again for the whole cluster at the end. Then give a fresh agent the two tasks in step 16. When it needs a term that the page does not link, add that term to a group, with a reason.
   - **About tokens:** one token keeps its name, and a [theme](../design-terms/theme.md) for the language gives it another value. Never write that a script needs "its own token".
6. **Write "Also called"** from `aliases`, `tool_names`, and the old section when there is one. Each name needs a link to somebody who uses it, and you have to open that page and see the name there. A page that the entry already cites will do. A name with no such page stays in `aliases` only. A name that the Definition explains still gets its line. When two groups use one name in different ways, say so in that line and link both.
7. **Rename and move** from the older headings to the new ones. `### Further reading` becomes `### Further learning`, `### Sources` becomes `## Cited sources`, and the heading `### Also called` becomes the line. The order is `***`, then `## References`, Parent, Also called, `### Related terms and mentions`, `### Further learning`, `## Cited sources`. Take out the line that links the section's landing page.
8. **Check the source numbers** when a name under "Also called" had one, or gets one. They go up in reading order, and each claim still has its own source's words.

## Then the whole cluster again

9. **Write the Backlinks after every page is converted,** because an old list counts as links until it is gone. Run `python3 scripts/backlinks.py PAGE PAGE ...` with every page of the cluster, then `python3 scripts/backlinks.py --all`, which writes the block again on every page that already has one, because those pages may have gained or lost a link. It writes only Backlinks blocks. Counts often go down.
   **Do this before your first push,** because GitHub's check fails a converted page without them, and once more before the last review if `main` has moved.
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
    When a page outside the cluster fails because yours no longer links to it, add it to a group on your page, with a reason. Do not edit the other page.
    `check_glossary.py` may say how many links have no link back yet. Leave those, because converting the other page adds them.
12. **Prove that nothing else changed.** `python3 scripts/references.py --above origin/main PAGE PAGE ...` compares the text above the `***` with `main`, and has to say 0 problems. It also reports a link that you added there, and shows only the first change on each page. So if you rewrote that text or linked a word in it, do that in a commit of its own, read its diff, and compare with that commit. Then read the diff. On entries outside the cluster, only Backlinks blocks have changed. Inside it, only the part below the `***` and the fields named here have changed.
13. **Have the reasons checked** by a fresh reviewer who did not write them. It opens each term's page and says of every reason: is it true, and does the term's page support it? Then it asks the six questions in step 5 again, and reads each reason [literally](entry-templates/every-page.md#every-sentence). Do this for every page: on Thai script and Diacritic, six of 53 reasons had to be corrected.
    **Every reason that is reworded after this,** in any step, is read once by somebody new, beside the term's page. In the first cluster, the two most serious mistakes were late rewordings. The reviewer of the pull request can be that somebody for the last ones.
14. **Update the state tables** in the [templates](entry-templates/README.md) for your kind of page.
15. **Open the pull request.** Say in it: terms that were dropped, terms left out of a group, pages with no parent, and gaps, which are reasons that matter for a decision and that the term's own page does not say. End the description with the lines in [AGENTS.md](../AGENTS.md#decisions-follow-ups-and-reading-list-maintainers-and-their-agents) from the start: GitHub's check fails without "Decisions:" and "Follow-ups:", and the checks in step 11 do not read the description.
16. **Test the finished pages, last.** Nothing is called ready for Sam before this is done and written down.
    First read all the bottom parts of the cluster once, in order, and the text above too if you changed it. That found places where two pages disagreed, six on Typography and eight on Design tokens, after each page had passed its own review.
    Give a fresh agent only the glossary's files on your branch, and two tasks:
    - the section's test question in [how-the-glossary-works.md](how-the-glossary-works.md#a-test-question-for-each-section), starting from one of your pages, and not the most obvious one. It names every page it opens, and the group or reason that sent it there;
    - about twelve situations a reader could be in, with only the labels, terms and reasons of a few pages. It says which page it would open for each. A wrong choice shows a label or a reason that does not fit.

    Fix what it shows, have the new wording read as in step 13, and run steps 11 and 12 again. Do not repeat the whole test. Then put this in the pull request:

    | What the agent was asked | Where it got stuck | What changed |
    | --- | --- | --- |
    | The question, word for word | The page and the words, or "nowhere" | The change, or why there is none |

An independent reviewer reads the final commit, after the test, before it merges.

If `main` has moved, merge it into your branch and run step 9's second command and step 11 again, because another cluster can change your Backlinks.

## State

| | |
| --- | --- |
| State | Every written entry is converted, so nothing is waiting for these steps. "Before you start" and the questions in step 5 are still used, and the templates link to them. To look for pages without the layout: `git grep -L "^## References" -- '*-terms/*.md' 'terms/*.md'`. It also lists the landing pages, the two [topic pages](entry-templates/topic-page.md) and the placeholder, which do not use it |
| Tried on | 2026-12-26: two pages by two fresh agents, then Writing systems & scripts (60 pages), Language & linguistics (21), Typography (17, and the Typography page), Design tokens (32), Design systems (39), Systems thinking (6), Fonts (19), Internationalization & localization (13), Text shaping & layout (4) and Text encoding & characters (19). Vertical text, a page of Writing systems & scripts in another folder, came last. The CSS page was written in the layout. The steps include what their writers learned. The test in step 16 is a rule from Sam |
| Decided by | The steps are Claude's. The layout is Sam's; see [record 0037](../adr-decisions/0037-the-references-part-of-a-page.md) |
