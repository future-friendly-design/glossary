# 0026. A brand is an optional theme that sits with the option tokens

**Status:** Accepted
**Last updated:** 2026-12-25

### What we learned:
The Brand entry says that a brand is optional, and that when a token structure has one, it sits in the first tier, with the option tokens.
Light and dark mode are themes too, but they sit in the decision tier.
Sam decided this on 2026-12-25: "brand is an optional theme that some token architecture projects require in the options level, a split from primitives or it is the primitives depending on the tokens. In the same way the mode-colors or light-mode is a theme, but that would sit inside the decision layer."
The alternative was putting a brand's choices in the middle tier, as the first of the decisions, which some of her earlier teaching did.

### Why it matters:
Readers use the tiers to work out where a token belongs, so two pages that place a brand differently would confuse them.
It also means that a theme can switch in more than one tier, so no page should say that themes switch only in the decision tier.

### Implementation notes:
Claude's reading of the two forms is this.
"A split from primitives" means that the brand has its own tokens, which reference the primitives.
"It is the primitives" means that the brand's tokens hold the values themselves, as in a system with one brand.
Claude also reads "depending on the tokens" as meaning that one system can use both forms, token by token.
Three older pages were changed to match: Option token, Decision token and Token structure.
Two more, Breaking change and Component-specific token, now say "a brand or another theme".

### Documented in:
`design-terms/design-tokens/brand.md`; [0020](0020-design-system-terms-start-from-sams-teaching.md) for why her newest teaching is the reference.
