# 0024. A check asks each maintainer pull request for its decisions and follow-ups

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
Decisions and leftover work get lost when writing them down depends on someone remembering.
In one week, seven decisions were made with no record, and older records named files that had moved.
Sam asked for project-specific hooks or checks "to ensure the ADR's are always up to date, and any follow up tasks are added to the linear project".
Claude chose this form: a script that GitHub runs on every pull request, with two lines that a maintainer adds to the description.
The alternative is a hook on a maintainer's own computer, which would not run for another maintainer or on another machine.

### Why it matters:
The question comes up at the moment the change is made, while the answer is still known.
Writing "none" is fine; it shows that someone thought about it.

### Implementation notes:
The script checks that the records are numbered, listed, dated and linked, and that the files they name exist.
It adds a note when a file that a record names has changed and the record has not, apart from `SUMMARY.md` and the README, which change all the time.
It cannot tell whether a record is still true, whether "none" is honest, or whether a task really is in Linear, because it has no access to Linear.
Someone still has to look at those from time to time.
Contributors are not asked for the two lines: the check looks at whether the branch is in this repo, which only people and apps we have given access can push to.
Pages saved in GitBook go straight to `main`, so nobody is asked about those either.
**Added 2026-12-26:** a pull request that adds or changes an entry has a third line, "Maintainer review:"; see [0033](0033-the-record-of-what-the-maintainer-has-read-is-in-each-entry.md).

### Documented in:
`scripts/check_records.py`; `scripts/test_check_records.py`; `.github/workflows/check-glossary.yml`; AGENTS.md ("Decisions, follow-ups and reading list").
