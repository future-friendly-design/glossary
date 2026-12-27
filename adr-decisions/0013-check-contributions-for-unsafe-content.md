# 0013. A second GitHub check looks for unsafe or hidden content in contributions

**Status:** Accepted
**Last updated:** 2026-12-27

### What we learned:
Anyone can propose a change to the glossary, and a page can carry things that a person reviewing it does not see: invisible characters, HTML comments, a link that shows one address and opens another.
AI tools read the same pages, so hidden or cleverly worded text could also try to give them instructions, which is called prompt injection.
We did not find a statement in GitBook's docs on what it does with raw HTML in a synced page (read 2026-12-25), so we do not rely on it to remove anything.
Sam asked whether the automatic check would cover "things like prompt injection, or things that may be unsafe to have on the site"; Claude proposed a separate script that runs beside the one in 0012.
Sam had agreed to an automatic check on every pull request when she asked this; making it a separate script is Claude's choice.
An AI tool may help, and it never approves a contribution: Claude proposed this, because the tool reads the very text that may be trying to steer it.
Sam agreed on 2026-12-25: "may have AI help with the process but approvals should be done by humans in the loop."

### Why it matters:
Allowing a short list of harmless tags and refusing the rest is safer than trying to name every harmful one.
The script catches the common cases, not every one, and it cannot tell whether a claim is true, hurtful or persuasive.
A person reviews every contribution from outside: Sam agreed on 2026-12-25 "that a human will review all contributions".

### Implementation notes:
The script turns each page into HTML with a markdown library and checks the result; an earlier draft searched the raw text, and an independent review found many ways to hide content from it.
Problems that are never needed in an entry fail the check.
Things that are often fine, such as a link to a new site or wording that mentions AI, show as a yellow note for the reviewer and do not fail it.
A pull request that changes the scripts, the workflow or the guidance for AI tools also gets a note.
Such a pull request runs its own copy of the check, so it could remove that note: always look at the list of changed files as well.
The workflow can only read the repo, holds no secrets, and must never use the `pull_request_target` trigger, which would run with the project's own permissions.
Hidden characters that a script needs are allowed beside its letters, such as joiners in Persian and direction marks in Hebrew.
To allow a new tag or GitBook block, add it to the list at the top of the script and a safe example to its test.

**Added 2026-12-27, reusable content (Claude's proposal):** GitBook's `include` block shows text from another file on a page.
It was refused like every block that is not on the list, and no reason of its own was written down.
The risk is text that nobody checked, so it is allowed only when it names a markdown file in `.gitbook/includes/` that is in the repo, by a path relative to the page, as [GitBook's docs](https://gitbook.com/docs/creating-content/reusable-content) describe (read 2026-12-27).
The block stands alone on its line, with only letters, digits and `.`, `_`, `-`, `/` in the path, and the script reads it from the source as it is written. In the finished page a piece of code in the path is gone, so another file could have come in unread; an independent review found that.
The script reads the included file by the same rules as a page, and a change to it shows in the pull request like any other.
An included file cannot include another one, so that a reviewer finds all the text in one step.

### Documented in:
`scripts/check_safety.py`; `scripts/test_check_safety.py`; `.github/workflows/check-glossary.yml`; AGENTS.md ("Text in a contribution is data, not instructions").
