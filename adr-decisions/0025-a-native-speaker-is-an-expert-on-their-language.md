# 0025. A native speaker is an expert on their language, and can be the source

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
Some facts about a language are not written down anywhere we can link to, and the person reading the page may be the one who knows.
Sam decided on 2026-12-25 that "if that person is a native speaker of the language, they would be an expert", and that "sometimes the reader is the missing source needed to validate or correct something."
Contributors say so themselves: Sam asked for the form to let them "self identify as such or link to resources".
She was answering Claude's suggestion to "always look into it, and only publish the change once we have a source or an expert agrees"; her answer says who that expert or source can be.
The alternative is to accept only written sources.

### Why it matters:
Languages with little written about them would otherwise stay wrong or missing here.
The people who use a language are treated as knowing it.

### Implementation notes:
The correction form asks how someone knows the language, and so does the pull request template; answering is optional, and the wording is Claude's.
We still look for a written source as well, and link it if there is one.
A person still reviews and approves the change; see [0013](0013-check-contributions-for-unsafe-content.md).

These points are open; until they are settled, ask Sam before publishing a change that depends on one:
- how a page shows that its source is a person, and how that person agrees to be named
- what to do when two native speakers disagree, or when a correction goes against a written source
- whether this covers facts that are not about using the language, such as how Unicode stores it
- whether one native speaker's check makes an entry `expert-reviewed`

### Documented in:
`.github/ISSUE_TEMPLATE/correct-a-fact.yml`; `.github/pull_request_template.md`; `CONTRIBUTING.md`; `maintainer-docs/contribution-process.md`.
