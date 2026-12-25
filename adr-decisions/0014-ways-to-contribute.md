# 0014. People can contribute with GitHub, a form or an email, and all of it is tracked in GitHub

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
The people whose corrections matter most, such as those who read and write the languages covered here, may not use GitHub.
GitBook can show an "Edit on GitHub" link on each page, but it leads to GitHub, and its docs describe no form of its own (read 2026-12-25).
So there are three ways in: GitHub, from the site's edit link or the issue forms; a Google Form; and an email address.
Sam chose the edit link, the form and the email address; Claude proposed the issue forms and keeping one list of open contributions in GitHub.
The rejected alternative is GitHub only, which is simplest to run and leaves those people out.

### Why it matters:
Someone can point out a mistake without learning a new tool.
Keeping one list means that a message in a form or an inbox is not forgotten.

### Implementation notes:
The form asks the same questions as the issue forms, so an answer can be copied into an issue.
It needs no Google account and does not require an email address; a file upload would force people to sign in, so it has none.
The form and the email address did not exist when this was written; CONTRIBUTING.md says so until they do.

### Documented in:
`CONTRIBUTING.md`; `.github/ISSUE_TEMPLATE/`; `maintainer-docs/contribution-process.md`.
