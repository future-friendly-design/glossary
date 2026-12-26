---
term: Ideographic
slug: ideographic
aliases:
  - ideogram
keywords:
  - ideogram
level: intermediate
depth: core
summary: >-
  An ideographic symbol stands for an idea or concept directly, rather than for
  the sounds of a word.
related:
  - logographic
  - pictographic
  - logosyllabary
  - han-characters
  - script
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: The Ideographic Myth (John DeFrancis)
    url: https://www.pinyin.info/readings/texts/ideographic_myth.html
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Ideographic

## Definition

An ideographic symbol stands for an idea or concept directly, rather than for the sounds of a word. [Unicode](../../programming-terms/text-in-software/unicode.md)'s example is `♻`, which denotes the concept of recycling.<sup>1</sup> As a [script](script.md) classification it would sit alongside [logographic](logographic.md), [alphabet](alphabet.md), and the other type categories, with one crucial difference: no complete [writing system](writing-system.md) is actually ideographic.

### Why it matters in design systems

Because no full writing system is ideographic, this is one of the most misused terms in the vocabulary, and the misuse has a specific home. People routinely call [Han characters](han-characters.md) "ideographic", meaning each character is a little picture of an idea understood independently of any [language](../linguistics/language.md). That is mostly wrong: Han characters are tied to specific words and morphemes and represent them phonetically for the most part,<sup>2</sup> so the accurate term is [logographic](logographic.md), or more precisely [logosyllabary](logosyllabary.md). Even Unicode, whose "CJK Unified Ideographs" block keeps the older word, notes that "the term 'Han ideographs' remains in English usage as a conventional cover term for the script as a whole",<sup>3</sup> not a claim that the characters denote ideas.

Getting this right is both an accuracy and a respect issue when you write documentation, specs, or UI copy about East Asian text: reach for logographic when you mean "characters stand for words". Reserve ideographic for genuinely language-independent symbols, the kind Unicode illustrates with the recycling mark, such as some mathematical, cartographic, or safety symbols, where the concept reads the same whatever language you speak.

***

## References

**Parent:** [Script](script.md)

**Also called:**

* Ideogram: the word for one ideographic symbol. The [Unicode glossary](https://www.unicode.org/glossary/#ideograph) gives it as another word for "ideograph", and says both are also used for Han characters

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (9)</summary>

* [Alphabet](alphabet.md): a type of script whose letters stand for sounds. An ideographic symbol stands for an idea, not for the sounds of a word
* [Han characters script](han-characters.md): often called ideographic, but each one stands for a word. Do not write in your documentation that they are pictures of ideas
* [Language](../linguistics/language.md): a system of words and grammar. An ideographic symbol such as `♻` is not tied to one language, but a Han character stands for a word in a particular language
* [Logographic](logographic.md): the type of script whose symbols stand for words or units of meaning. Use this word when you write about Chinese characters, not "ideographic"
* [Logosyllabary](logosyllabary.md): a more exact name for a script like Chinese, where a character stands for a word or unit of meaning and also for a syllable. An ideographic symbol stands for an idea
* [Pictographic](pictographic.md): describes a symbol that looks like the thing it stands for, such as `✈`. An ideographic symbol is more abstract, so do not use the two names as if they were the same
* [Script](script.md): a set of symbols, marks and rules for writing. Types of script are named for what each symbol stands for: here, an idea and not a sound or a word
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It still uses the older word "ideographs" for Han characters, which does not mean that they stand for ideas
* [Writing system](writing-system.md): the symbols and rules for writing one language. No complete writing system is ideographic, so symbols such as `♻` cannot replace written text

</details>

<details>

<summary>Backlinks: 8 pages that link to Ideographic</summary>

**Writing systems & script terms (5):** [Han characters script](han-characters.md) · [Logographic](logographic.md) · [Logosyllabary](logosyllabary.md) · [Pictographic](pictographic.md) · [Script](script.md)

**Text encoding & character terms (3):** [Character](../../programming-terms/text-in-software/character.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md)

</details>

### Further learning

* Foundations: [The Ideographic Myth (John DeFrancis)](https://www.pinyin.info/readings/texts/ideographic_myth.html)

## Cited sources

1. "Any symbol that primarily denotes an idea or concept in contrast to a sound or pronunciation" (the entry's example is ♻, the recycling concept) - Unicode Glossary: Ideograph [https://www.unicode.org/glossary/#ideograph](https://www.unicode.org/glossary/#ideograph)
2. "Chinese characters represent words (or better, morphemes), not ideas, and they represent them phonetically, for the most part, as do all real writing systems…" - John DeFrancis, The Ideographic Myth [https://www.pinyin.info/readings/texts/ideographic\_myth.html](https://www.pinyin.info/readings/texts/ideographic_myth.html)
3. "Taken literally, the word 'ideograph' applies only to some of the ancient original character forms... The vast majority of Han characters were developed later via composition, borrowing, and other non-ideographic principles, but the term 'Han ideographs' remains in English usage as a conventional cover term for the script as a whole." - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
