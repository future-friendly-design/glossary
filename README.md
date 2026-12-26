# Introduction

A free, open source glossary that teaches what the key terms in design systems are, why they matter and how they connect, from language and typography to tokens, components and code. Written for beginners, and for AI agents that help teams turn designs into code.

The goal of this open source project is to teach people what the key terms in design systems are, why they matter, and how they may be related to other parts in design systems. The aim is that you can start with a real problem, such as designing for a language you have not worked with before, and follow the links to what you need to consider. [How the glossary works](https://github.com/future-friendly-design/glossary/blob/main/maintainer-docs/how-the-glossary-works.md) explains more.

This first release covers typography and the multilingual text, script, and language terminology behind it, plus design tokens, design systems and systems thinking (the categories below). The glossary is built to grow into a broader design-system reference over time.

Licensed under [CC BY 4.0](https://github.com/future-friendly-design/glossary/blob/main/LICENSE). You are free to share and adapt the material, including commercially, as long as you give appropriate credit.

> ## Status: v0.1 draft, not yet expert-reviewed
>
> Definitions are complete, apart from any page that says it is still being written, but **not yet verified by subject-matter experts**. Treat specifics (speaker data, script and language details, sources) as **provisional** until they are marked reviewed. Corrections are welcome; see [CONTRIBUTING](CONTRIBUTING.md).

## What this is

* **Term entries** grouped into the categories below, plus **category overviews** that double as landing pages and guided tours of each area.
* **One markdown file per term**, living under [`language-terms/`](https://github.com/future-friendly-design/glossary/tree/main/language-terms), [`design-terms/`](https://github.com/future-friendly-design/glossary/tree/main/design-terms), [`programming-terms/`](https://github.com/future-friendly-design/glossary/tree/main/programming-terms) or [`terms/`](https://github.com/future-friendly-design/glossary/tree/main/terms). The filename is the term's stable slug (`kerning.md`), and it stays the same if the file moves to another folder.
* **Reader-first writing.** Each entry stands on its own: a clear definition, why it matters, a concrete example, and where relevant the common mistakes and practical connections to design tools, tokens, accessibility, and language or script support.

## Structure

Each entry carries machine-readable frontmatter (term, slug, tags, related terms, further reading, status) followed by a body with a fixed set of sections. Terms are linked to one another through `related`, which names other terms by slug, and through links in the body, while `tags` name the topics a term belongs to, so the glossary forms a connected graph rather than a flat list.

The categories in this release:

1. Writing systems & script terms
2. Language & linguistic terms
3. Typography
4. Design tokens
5. Design systems
6. Systems thinking
7. Font terms
8. Internationalization & localization terms
9. Text shaping & layout terms
10. Text encoding & character terms

[`SUMMARY.md`](https://github.com/future-friendly-design/glossary/blob/main/SUMMARY.md) groups every entry under its category for navigation, with a few topic overviews listed under "Browse by topic".

If you are an AI agent, or using one, [`AGENTS.md`](https://github.com/future-friendly-design/glossary/blob/main/AGENTS.md) explains how to look up a term.

## Contributing

Proposals and corrections are welcome, especially fact-checks from people who speak, write, and work with these languages and scripts. See [CONTRIBUTING.md](CONTRIBUTING.md) for the entry format and how to propose or edit a term.

## License

© 2026 Future Friendly Designs Inc. This work is licensed under [Creative Commons Attribution 4.0 International](https://github.com/future-friendly-design/glossary/blob/main/LICENSE) (CC BY 4.0). To view a copy of this license, visit https://creativecommons.org/licenses/by/4.0/

You are free to share and adapt the material, including commercially, as long as you give appropriate credit.
