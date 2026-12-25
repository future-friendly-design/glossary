# 0016. Decision records and maintainer documents are in the repo but not on the site

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
The project needs somewhere to keep its decisions and the way it handles contributions, and a glossary reader does not need either.
GitBook builds the site's navigation from `SUMMARY.md`, and its docs give "probably not listed in your SUMMARY.md file" as the usual reason a file does not show up on the site ([GitBook docs](https://gitbook.com/docs/help-center/integrations/integrations-troubleshooting/git-sync/nothing-happens-on-gitbook-after-adding-a-new-file-to-my-repository), read 2026-12-25).
So `adr-decisions/` and `maintainer-docs/` stay in the repo and out of `SUMMARY.md`.
Sam asked for this.
The rejected alternative is a separate private repo, which would hide the reasoning from contributors and drift from the files it describes.

### Why it matters:
The documents change in the same pull request as the thing they describe, and the site stays a glossary.

### Implementation notes:
Off the site does not mean private: the repo is public, so nothing confidential goes in either folder.
This differs from [0001](0001-internal-artifacts-stay-local.md), which keeps drafts and private notes out of the repo altogether; these documents are written to be read by anyone.
`scripts/check_glossary.py` fails if `SUMMARY.md` lists a page from either folder.
Pages on the site link to these files by their full GitHub address, because a relative link would lead to a page the site does not have.
Not yet seen on the published site, because it is not published.

### Documented in:
`SUMMARY.md`; `scripts/check_glossary.py`; `adr-decisions/README.md`; `maintainer-docs/`.
