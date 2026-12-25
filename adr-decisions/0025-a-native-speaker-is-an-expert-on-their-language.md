# 0025. A native speaker is an expert on their language, and can be the source

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
Some facts about a language are not written down anywhere we can link to, and the person reading the page may be the one who knows.
Sam decided on 2026-12-25 that "if that person is a native speaker of the language, they would be an expert", and that "sometimes the reader is the missing source needed to validate or correct something."
Contributors say so themselves: Sam asked for the form to let them "self identify as such or link to resources".
The rejected alternative, which Claude had proposed, is to publish such a correction only once a written source or another expert agrees.

### Why it matters:
Languages with little written about them would otherwise stay wrong or missing here.
The people who use a language are treated as knowing it.

### Implementation notes:
The correction form asks how someone knows the language; answering is optional, and the wording of the choices is Claude's.
A person still reviews and approves the change; see [0013](0013-check-contributions-for-unsafe-content.md).

These points are open:
- how a page shows that its source is a person, and how that person agrees to be named
- what to do when two native speakers disagree, or when a correction goes against a written source
- whether this covers facts that are not about using the language, such as how Unicode stores it
- whether one native speaker's check makes an entry `expert-reviewed`

### Documented in:
`.github/ISSUE_TEMPLATE/correct-a-fact.yml`; `CONTRIBUTING.md`; `maintainer-docs/contribution-process.md`.
