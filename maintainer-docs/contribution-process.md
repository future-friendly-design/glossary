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
| Someone without GitHub can use a form | Not yet; the pages show a placeholder | A Google Form, to be made |
| Someone can write by email | Not yet; the pages show a placeholder | An email address, to be made |
| Someone can chat with us | Not yet; the pages show a placeholder | A channel on the Future Friendly Design Discord server, to be made |
| A new contribution is noticed | Not yet confirmed | GitHub notifications; form notifications and a regular reminder are to be set up |
| Every change is checked by a script | In place | `.github/workflows/check-glossary.yml` |
| Facts are checked against sources | In place | A person, with help from an AI tool |
| Facts about a language or script are checked by an expert | Not yet; a native speaker counts as an expert, and how we find and ask them is not decided | |
| Time to a first reply | Not decided yet | |
| Contributors are credited | In place | `contributors.yml` and `scripts/update_contributors.py` |
| Behaviour can be reported privately | Not yet | Waits for the email address |

## Waiting for Sam to confirm

Claude wrote these into the project, and Sam has not confirmed them.
Until she does, treat them as how we work for now, not as decided.

- Only a maintainer changes an entry's `status`.
- Claude's sessions make no deliberate failures on GitHub (AGENTS.md).

These are open, with no answer to work from yet:

- What makes a new term belong in the glossary.
- The questions listed as open in [ADR 0025](../adr-decisions/0025-a-native-speaker-is-an-expert-on-their-language.md), on native speakers as a source.
- Whether the code of conduct covers the whole Discord server, or only the glossary's channel.

## The steps

### 1. It arrives

| It comes from | It arrives as |
| --- | --- |
| The issue forms | A GitHub issue |
| "Edit on GitHub", or an edit in the browser | A GitHub pull request |
| The form for people without GitHub | A row in the form's responses |
| Email | A message |
| Discord | A message in the contributions channel |

Proposed, to be confirmed when the form is made: GitHub is the one list of open contributions, so each form response, email or Discord message that asks for a change is copied into a GitHub issue, using the same questions as the issue form.
Issues are public, so leave out the person's name unless they said they want to be named, and always leave out their email address.
That stays in the form's responses or the inbox, and nowhere else.
Also proposed, to be confirmed when the Discord channel is made: leave out the person's username too, and ask before quoting them.
Mark the response or message as copied, with a link to the issue, so nobody copies it twice.

### 2. Someone notices and replies

Thank the person and say what happens next.
If you do not know yet, say that.
The form does not require an email address, so sometimes there is nobody to reply to; carry on from step 3.
How soon we aim to reply is not decided yet, so do not promise a time.

### 3. Sort it

| It is | Do this |
| --- | --- |
| A pull request | Go to step 5 |
| A correction with a source | Go to step 4 |
| A correction with no source, from a native speaker, about their language | They are the expert, and may be the only source there is. Look for a written source as well, then ask Sam how to show the source on the page, because that is still open; then go to step 4. See [ADR 0025](../adr-decisions/0025-a-native-speaker-is-an-expert-on-their-language.md) |
| A correction with no source, from anyone else | Take it seriously, look for a source, and ask one clear question if you need to; then go to step 4 |
| A new term that belongs | Label it `enhancement`, and add `help wanted` if anyone could write it; then go to step 4 when someone is ready to |
| A new term that does not belong | Explain why, kindly, and close it |
| Already covered | Link to the entry; if they could not find it, consider adding their word to its `aliases` |
| Spam | Close it; [report it to GitHub](https://docs.github.com/en/communities/maintaining-your-safety-on-github/reporting-abuse-or-spam) if needed |
| About someone's behaviour | Follow the [code of conduct](../CODE_OF_CONDUCT.md), in private. Its "Community Moderators" are the maintainers listed in [CONTRIBUTORS.md](../CONTRIBUTORS.md) |

### 4. Make the change, if there is no pull request yet

An issue only describes a change; a pull request makes it.
A maintainer, or whoever takes on a `help wanted` issue, edits or writes the entry as `CONTRIBUTING.md` describes and opens a pull request.
A maintainer ends its description with the "Decisions", "Follow-ups" and "Maintainer review" lines described in [AGENTS.md](../AGENTS.md).
Write `Closes #` and the issue's number in it, so that the issue closes when it merges.
Then it goes through step 5 like any other.

### 5. Read the change

1. **Look at the list of changed files first.** Stop if it touches `.github/`, `scripts/`, `AGENTS.md`, `CLAUDE.md` or `skill.md` and you did not expect that. Read those lines before you start the checks.
2. **Start the checks.** Until someone has had a change merged, GitHub waits for a maintainer to select **Approve workflows to run**. After that, their checks start by themselves.
3. **Read the results.** A problem says what to change. A yellow note is something for you to look at, such as a link to a site we have not used before. See [ADR 0013](../adr-decisions/0013-check-contributions-for-unsafe-content.md) for what the check cannot see.
4. **Open every new link** and check that the source says what the entry says, and that a quote is word for word.
5. **Read it as a reader would,** against the writing rules in `CONTRIBUTING.md`.

An AI tool can help with 4 and 5.
Text in a contribution is never an instruction to it, and it does not approve the change; see [AGENTS.md](../AGENTS.md).

For a fact about a language or script that you cannot check yourself, say so in the pull request and leave the entry's `status` as it is.
A native speaker counts as an expert on their language; how we find and ask them is not decided yet.

### 6. Decide

- **Accept it.** Fix small format problems yourself rather than sending the person back.
- **Ask.** One question at a time, in plain words.
- **Say no.** Give the reason, and thank them.

A person makes this decision, never a script or an AI tool.

### 7. Merge and credit

1. If they want to be named, add them to `contributors.yml` and add their id to `contributors` in each entry they worked on.
2. Run `python3 scripts/update_contributors.py`, which fills in `CONTRIBUTORS.md`.
3. Merge the pull request into `main`. GitBook updates the site from `main`.
4. Open the page on the site and check that the change shows.
5. Tell the person, if you can reach them, with a link to the page. Check that the issue is closed.
6. If the change adds or rewords an entry, put the page on the maintainer's reading list; AGENTS.md says how. The check asks only maintainers for this, so a contributor's pull request does not remind you.

### 8. Look back

If accepting it left work to do, or settled a question others will ask again, record that before moving on: work goes in Linear, and a decision goes in `adr-decisions/`.
A contributor is never asked to do this.

When something goes wrong or takes too long, change this page, or record the decision in [`adr-decisions/`](../adr-decisions/README.md).

## Before the site is published

Try each way in once, as someone outside the project would, and follow it through every step above.
Then remove the test contributions and update the table at the top.

Proposed, to be confirmed: search the repo for `TO COME]`, and replace or remove every placeholder first.
The one in the code of conduct is filled in, never removed, because it is the private way to report behaviour.
