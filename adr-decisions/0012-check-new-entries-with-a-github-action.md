# 0012. A GitHub Action checks that a new entry is joined up to the rest of the glossary

**Status:** Accepted
**Last updated:** 2027-01-01

### What we learned:
Adding an entry means updating other files too: `SUMMARY.md`, the section's landing page, the entries it links to, and the root `README.md` when a section is new.
Nothing checked this, so the files drifted: the README still counted 115 entries in seven categories when there were 181 in nine, and Code unit was missing from its landing page.
Sam asked for a hook, a test or a GitHub Action that catches it; Claude proposed one script, run by a GitHub Action on every pull request and on every change to `main`.
The rejected alternative is a hook on a contributor's own computer: it does not run for other contributors or for pages edited in GitBook.

### Why it matters:
An entry that is not in the navigation, not on its landing page or not linked back is hard for a reader or an agent to find, however good it is.
The check names the file to change, so a contributor does not need to know the whole list.

### Implementation notes:
The choices below are Claude's.
The script checks, it never edits; its opening comment lists every rule.
The README names its categories and gives no count of entries, so there is no number to keep up to date.
On `main`, a missing link-back is printed as a reminder and does not fail, because pages edited in GitBook arrive there directly.
A failing check does not block a merge by itself.
We did not make it a required check in GitHub's branch settings, because GitBook writes straight to `main` and a required check could stop those writes; this was not tested.
Two lists in the script hold known gaps: topic tags and one `related` slug with no entry yet.
Remove an item when its entry is written.
On 2026-12-25 the script also began to check the `child_of` and `contrasts_with` fields; see [0027](0027-fields-say-how-terms-connect.md).

**Added 2027-01-01 (Claude's choice):** the script fails a pull request when a source number comes right after Arabic or Hebrew letters, because a browser draws it in front of them in ordinary text. A `<bdi>` tag around the letters prevents that in a browser. We have not tested if GitBook keeps the tag, so the check does not allow for it. On `main` it is a reminder, like a missing link-back.
Two more display mistakes are reminders in `scripts/check_templates.py`, because they can be right: a table cell that starts with a right-to-left letter and also holds English can be a sample, and a number that starts a line can be part of the sentence.

### Documented in:
`scripts/check_glossary.py`; `scripts/display.py`; `.github/workflows/check-glossary.yml`; AGENTS.md ("When you add an entry, update these too").
