# Systems map: Fallback font, 2026-12-28

This diagram was drawn by AI from one section only, the "Why it matters in design systems" text proposed for the [Fallback font](../../programming-terms/fonts/fallback-font.md) page in [pull request 178](https://github.com/future-friendly-design/glossary/pull/178).
It was drawn to show which links that text states by itself, and no link had to be guessed.
No linguist, type designer or reader of the languages has reviewed it.
[How to read a diagram](README.md#how-to-read-a-diagram).

```mermaid
flowchart TD
  language["Language"] -->|"is written in"| script["Script"]
  script -->|"decides the shapes needed from"| main["Main font"]
  main -->|"has no shape for a character, so software uses"| fallback["Fallback font"]
  device["Reader's device or connection"] -->|"does not have the main font, or loads it late, so software uses"| fallback
  team["Team"] -->|"writes"| list["Font list in the code"]
  list -->|"decides which"| fallback
  fallback -->|"needs different room above and below"| line["Line"]
  line -->|"can get taller, and so can"| button["Button"]
  main -->|"arrives late and replaces"| fallback
  fallback -->|"is replaced, so the page moves in"| layout["Layout"]
```
