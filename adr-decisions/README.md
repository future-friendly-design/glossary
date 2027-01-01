# Architecture Decisions

The reasoning behind non-obvious decisions in this project, so the "why" survives and settled choices are not relitigated.
Each decision is one numbered file.
A decision is superseded, never deleted; a later record links back to the one it replaces.

These records are for contributors and maintainers.
They are intentionally kept out of `SUMMARY.md`, so they live in the repo but not in the published glossary navigation.

## Template

```markdown
# NNNN. Decision name

**Status:** Accepted          (Proposed | Accepted | Superseded by [NNNN](NNNN-title.md))
**Last updated:** YYYY-MM-DD

### What we learned:
The pattern, principle, or choice, stated plainly. For a decision with a real
alternative, name what was rejected and why.

### Why it matters:
The impact on consistency, clarity, or implementation, and how it affects the team
or contributors.

### Implementation notes:
Specifics, edge cases, and examples. What this looks like in practice.

### Documented in:
Where the decision lives or is enforced: a file, a config, a tracker, a tool setting.
```

Prose in these records uses semantic line breaks (one sentence per line); see
[0006](0006-semantic-line-breaks-in-docs.md).

## Records

- [0001. Keep internal process artifacts out of the public repo](0001-internal-artifacts-stay-local.md)
- [0002. LICENSE holds the canonical CC BY 4.0 text; attribution lives in the README](0002-license-canonical-text-attribution-in-readme.md)
- [0003. GitBook Git Sync runs GitHub to GitBook](0003-gitbook-sync-direction.md)
- [0004. GitBook-safe markdown: strict-YAML frontmatter and relative links](0004-gitbook-safe-markdown.md)
- [0005. Agent contributor guidance: AGENTS.md canonical, CLAUDE.md pointer](0005-agents-md-canonical-claude-md-pointer.md)
- [0006. Prose in repo docs uses semantic line breaks](0006-semantic-line-breaks-in-docs.md)
- [0007. Credit contributors collectively, not with per-entry bylines](0007-collective-contributor-attribution.md)
- [0008. A-Z letter folders are the canonical navigation; topics are presentational views](0008-alphabetical-backbone-topics-as-views.md) (superseded by 0017)
- [0009. Disambiguation-hub entries may replace the middle beats with custom sections](0009-disambiguation-hub-entries-may-use-custom-sections.md)
- [0010. Term relationships: Parent/Child is the nesting hierarchy; Groupings are faceted views](0010-term-relationships-is-a-tree-vs-faceted-groupings.md)
- [0011. Linguistic clusters move into dedicated sub-sections; the main glossary stays design-systems-scoped](0011-linguistic-clusters-as-dedicated-sections.md)
- [0012. A GitHub Action checks that a new entry is joined up to the rest of the glossary](0012-check-new-entries-with-a-github-action.md)
- [0013. A second GitHub check looks for unsafe or hidden content in contributions](0013-check-contributions-for-unsafe-content.md)
- [0014. People can contribute with GitHub, a form, an email or Discord](0014-ways-to-contribute.md)
- [0015. The code of conduct is the Contributor Covenant, version 3.0](0015-code-of-conduct-contributor-covenant.md)
- [0016. Decision records and maintainer documents are in the repo but not on the site](0016-maintainer-docs-in-the-repo-not-on-the-site.md)
- [0017. The site is browsed by section, not from A to Z](0017-navigation-by-section-not-a-to-z.md)
- [0018. Every link between two entries goes both ways](0018-links-between-entries-go-both-ways.md)
- [0019. A fact is explained on one page, and other pages link to it](0019-a-fact-lives-on-one-page.md)
- [0020. Design token and design system entries start from Sam's own teaching](0020-design-system-terms-start-from-sams-teaching.md) (proposed for design system terms)
- [0021. A term that other pages need, but that has no page, gets a placeholder page](0021-a-term-with-no-page-gets-a-placeholder.md)
- [0022. Other names for a term are in the frontmatter and shown on the page](0022-other-names-are-shown-on-the-page.md)
- [0023. The Airtable tracker is parked, and the entries are the record](0023-the-airtable-tracker-is-frozen.md)
- [0024. A check asks each maintainer pull request for its decisions and follow-ups](0024-check-decision-records-and-follow-ups.md)
- [0025. A native speaker is an expert on their language, and can be the source](0025-a-native-speaker-is-an-expert-on-their-language.md)
- [0026. A brand is an optional theme that sits with the option tokens](0026-a-brand-sits-with-the-options.md)
- [0027. Two fields say how terms connect](0027-fields-say-how-terms-connect.md)
- [0028. Our own approach has its own section, apart from the definition](0028-our-own-approach-has-its-own-section.md)
- [0029. A naming convention is the full set of rules, and the words are the controlled vocabulary](0029-a-naming-convention-is-the-full-set-of-rules.md) (proposed)
- [0030. Older entries are reread when new ones arrive](0030-older-entries-are-reread-when-new-ones-arrive.md)
- [0031. Each round of work maps the relationships, at both ends](0031-each-round-maps-relationships-at-both-ends.md)
- [0032. One page says why the glossary exists and how it works, for people and agents](0032-one-page-says-how-the-glossary-works.md)
- [0033. The record of what the maintainer has read is in each entry, and the to-do list is in Linear](0033-the-record-of-what-the-maintainer-has-read-is-in-each-entry.md)
- [0034. Entries say what a term affects, and are not grouped by project](0034-entries-are-not-grouped-by-project.md)
- [0035. One folder holds the entry templates](0035-one-folder-holds-the-entry-templates.md)
- [0036. Related terms are in groups, and a script writes the Backlinks](0036-groups-of-related-terms-and-a-backlinks-block.md) (groups replaced by 0037)
- [0037. Everything below the line is one part of the page, called References](0037-the-references-part-of-a-page.md)
- [0038. "Why it matters" shows how a change travels](0038-why-it-matters-shows-how-a-change-travels.md) (opening, form and test replaced by 0040)
- [0039. A page does not say that something is advice](0039-a-page-does-not-say-that-something-is-advice.md)
- [0040. "Why it matters" starts with Sam's template, in her words](0040-why-it-matters-starts-with-sams-template.md)
- [0041. Facts about the term are in the Definition, and "Why it matters" only connects](0041-facts-about-the-term-are-in-the-definition.md)
- [0042. Settings in tools and code have a section of their own](0042-settings-in-tools-and-code-have-their-own-section.md)
- [0043. Inline code is for code, and samples are plain text](0043-inline-code-is-for-code-and-samples-are-plain-text.md)
- [0044. Pages with the same name say which one they are](0044-pages-with-the-same-name-say-which-one-they-are.md)
- [0045. The word that people look up counts](0045-the-word-that-people-look-up-counts.md)
- [0046. Advice can be carried out from its own row](0046-advice-can-be-carried-out-from-its-own-row.md) (proposed)
