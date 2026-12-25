# 0029. A naming convention is the full set of rules, and the words are the controlled vocabulary

**Status:** Proposed
**Last updated:** 2026-12-25

### What we learned:
Sam Gordashko's notes describe three sets of rules for names: the naming convention for the words, the naming pattern for their order, and the syntax for the formatting.
Several other sources use "naming convention" for all of it, including an international standard for naming data (ISO/IEC 11179-5), and the design systems GitLab and Primer.
Sam said on 2026-12-25: "What is the accurate term? Lets just decide, and also be sure that our glossary agent knows".
Claude then proposed the wide meaning for "naming convention", with "controlled vocabulary" for the words, and wrote the entries that way so she can see it.
Sam has not confirmed the new wording.
The alternative is keeping her narrower meaning and explaining the wide one under "Also called", which is how the entries were first written.

### Why it matters:
A reader who arrives from another design system, or from data work, already uses the wide meaning.
With a name of its own, the list of words is easier to talk about, because it is often the part that teams disagree on.

### Implementation notes:
The three ideas are the same as before.
One word changed meaning, "naming convention", and "taxonomy" gained a second one.
Sam's sentence for the words is now the Definition of Controlled vocabulary, with only its subject changed, and her common mistake moved there with it.
The first sentence of Naming convention was built by Claude.
Naming pattern and Syntax keep her sentences, and sit under Naming convention.
Sam's teaching uses "taxonomy" for all the guidelines, patterns and decisions about names.
The entry keeps that meaning and adds the narrower one in ANSI/NISO Z39.19, a controlled vocabulary arranged as a hierarchy.
Claude proposed adding it, and Sam has not confirmed it.
To undo this, revert the pull request that added this record.

### Documented in:
`design-terms/design-tokens/naming-convention.md` and `design-terms/design-tokens/controlled-vocabulary.md`; [0020](0020-design-system-terms-start-from-sams-teaching.md) for why her teaching normally comes first.
