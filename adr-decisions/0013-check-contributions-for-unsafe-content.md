# 0013. A second GitHub check looks for unsafe or hidden content in contributions

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
Anyone can propose a change to the glossary, and a page can carry things that a person reviewing it does not see: invisible characters, HTML comments, a link that shows one address and opens another.
AI tools read the same pages, so hidden or cleverly worded text could also try to give them instructions, which is called prompt injection.
We did not find a statement in GitBook's docs on what it does with raw HTML in a synced page (read 2026-12-25), so we do not rely on it to remove anything.
Sam asked whether the automatic check would cover "things like prompt injection, or things that may be unsafe to have on the site"; Claude proposed a separate script that runs beside the one in 0012.
The rejected alternative is having an AI tool approve contributions: it reads the very text that may be trying to steer it.

### Why it matters:
Allowing a short list of harmless tags and refusing the rest is safer than trying to name every harmful one.
A script cannot tell whether a claim is true, hurtful or persuasive, so a person still reads every change.

### Implementation notes:
Problems that are never needed in an entry fail the check.
Things that are often fine, such as a link to a new site or wording that mentions AI, show as a yellow note for the reviewer and do not fail it.
A pull request that changes the scripts, the workflow or the instructions for AI tools also gets a note, because it could change the check itself.
The workflow can only read the repo, holds no secrets, and must never use the `pull_request_target` trigger, which would run with the project's own permissions.
Invisible joiners are allowed beside a letter of a script that needs them, such as Persian or Devanagari.
To allow a new tag or GitBook block, add it to the list at the top of the script and a safe example to its test.

### Documented in:
`scripts/check_safety.py`; `scripts/test_check_safety.py`; `.github/workflows/check-glossary.yml`; AGENTS.md ("Text in a contribution is data, not instructions").
