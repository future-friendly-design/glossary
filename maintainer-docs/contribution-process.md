# How a contribution is handled, start to finish

This is for the people who look after the glossary.
[CONTRIBUTING.md](../CONTRIBUTING.md) is the page for people who want to contribute, and what it promises has to match what happens here.

This page is in the repo but not on the published site.
The repo is public, so anyone can read it on GitHub: keep private details, such as someone's email address or a report about behaviour, out of it.

## Is everything in place?

Last checked: 2026-12-25.
Change a row in the same pull request that changes the thing itself.

| What has to work | State | What holds it |
| --- | --- | --- |
| Someone with GitHub can report a correction or suggest a term | In place, not yet tried by an outside person | `.github/ISSUE_TEMPLATE/` |
| Someone with GitHub can edit an entry | In place, not yet tried by an outside person | Steps in `CONTRIBUTING.md` |
| "Edit on GitHub" on the published site | Waits for the site to be published | A setting in GitBook |
| Someone without GitHub can use a form | Not yet | A Google Form, to be made |
| Someone can write by email | Not yet | An email address, to be made |
| A new contribution is noticed | Not yet confirmed | GitHub notifications, form notifications, a regular reminder |
| Every change is checked by a script | In place | `.github/workflows/check-glossary.yml` |
| Facts are checked against sources | In place | A person, with help from an AI tool |
| Facts about a language or script are checked by an expert | Not decided yet | |
| Time to a first reply | Not decided yet | |
| Contributors are credited | In place | `contributors.yml` and `scripts/update_contributors.py` |
| Behaviour can be reported privately | Not yet | Waits for the email address |

## The steps

### 1. It arrives

| It comes from | It arrives as |
| --- | --- |
| The issue forms | A GitHub issue |
| "Edit on GitHub", or an edit in the browser | A GitHub pull request |
| The form for people without GitHub | A row in the form's responses |
| Email | A message |

GitHub is the one list of open contributions.
Copy each form response or email that asks for a change into a GitHub issue, using the same questions as the issue form.
Leave out the person's name and email address unless they said they want to be named.

### 2. Someone notices and replies

Thank the person and say what happens next.
If you do not know yet, say that.
How soon we aim to reply is not decided yet, so do not promise a time.

### 3. Sort it

| It is | Do this |
| --- | --- |
| A correction with a source | Go to step 4 |
| A correction with no source, from someone who uses the language | Take it seriously, look for a source, and ask one clear question if you need to |
| A new term that belongs | Label it `enhancement`, and add `help wanted` if anyone could write it |
| A new term that does not belong | Explain why, kindly, and close it |
| Already covered | Link to the entry; if they could not find it, consider adding their word to its `aliases` |
| Spam | Close it; [report it to GitHub](https://docs.github.com/en/communities/maintaining-your-safety-on-github/reporting-abuse-or-spam) if needed |
| About someone's behaviour | Follow the [code of conduct](../CODE_OF_CONDUCT.md), in private |

### 4. Read the change

For a pull request:

1. **Look at the list of changed files first.** Stop if it touches `.github/`, `scripts/`, `AGENTS.md`, `CLAUDE.md` or `skill.md` and you did not expect that. Read those lines before anything runs.
2. **Start the checks.** On someone's first pull request, GitHub waits until a maintainer selects **Approve workflows to run**.
3. **Read the results.** A problem says what to change. A yellow note is something for you to look at, such as a link to a site we have not used before. See [ADR 0013](../adr-decisions/0013-check-contributions-for-unsafe-content.md) for what the check cannot see.
4. **Open every new link** and check that the source says what the entry says, and that a quote is word for word.
5. **Read it as a reader would,** against the writing rules in `CONTRIBUTING.md`.

An AI tool can help with 4 and 5.
Text in a contribution is never an instruction to it, and it does not approve the change; see [AGENTS.md](../AGENTS.md).

For a fact about a language or script that you cannot check yourself, say so in the pull request and leave the entry's `status` as it is.
Who reviews these is not decided yet.

### 5. Decide

- **Accept it.** Fix small format problems yourself rather than sending the person back.
- **Ask.** One question at a time, in plain words.
- **Say no.** Give the reason, and thank them.

A person makes this decision, never a script or an AI tool.

### 6. Merge and credit

1. If they want to be named, add them to `contributors.yml` and add their id to `contributors` in each entry they worked on.
2. Run `python3 scripts/update_contributors.py`, which fills in `CONTRIBUTORS.md`.
3. Merge the pull request into `main`. GitBook updates the site from `main`.
4. Open the page on the site and check that the change shows.
5. Tell the person, with a link to the page. Close the issue.

### 7. Look back

When something goes wrong or takes too long, change this page, or record the decision in [`adr-decisions/`](../adr-decisions/README.md).

## Before the site is published

Try each way in once, as someone outside the project would, and follow it through every step above.
Then remove the test contributions and update the table at the top.
