# 0032. One page says why the glossary exists and how it works, for people and agents

**Status:** Accepted
**Last updated:** 2026-12-26

### What we learned:
The goal of the glossary, how its parts fit together and how each section is tested were explained again to each new AI agent, because no document in the repo said them.
Sam Gordashko, 2026-12-26: "I have to keep reminding each agent what the goal of this project is, why we are building it, and how we might test it for each cluster."
They are now on one page, `maintainer-docs/how-the-glossary-works.md`, that people and agents both read.
Claude proposed one page, and Sam approved adding it ("Yes, add it").
The alternative was one version for people and another for agents, which would drift apart.

### Why it matters:
Someone new, or an agent with no memory of earlier work, starts from the same goal as everyone else.

### Implementation notes:
Other files point to the page and do not repeat it, apart from the goal in the README, which readers of the site see.
The test questions change as sections are worked on, so a round that changes one updates the page in the same pull request.
The page shapes were on it too until later on 2026-12-26, when they moved to a folder of their own; see [0035](0035-one-folder-holds-the-entry-templates.md).
Most of the test questions are Claude's proposals, and the page marks them.

### Documented in:
`maintainer-docs/how-the-glossary-works.md`; `AGENTS.md`; `README.md`.
