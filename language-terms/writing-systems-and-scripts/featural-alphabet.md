---
term: Featural script
slug: featural-alphabet
aliases:
  - featural alphabet
keywords:
  - featural alphabet
level: advanced
depth: core
summary: >-
  A featural script is a type of script whose symbol shapes are built to reflect
  the physical features of the sounds they represent, so related sounds get
  visually related symbols.
related:
  - alphabet
  - syllabary
  - script
  - hangul
  - canadian-aboriginal-syllabics
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Featural writing system (Wikipedia)
    url: https://en.wikipedia.org/wiki/Featural_writing_system
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Featural script

## Definition

A featural script is a type of [script](script.md) whose symbol shapes are built to reflect the physical features of the sounds they represent, so related sounds get visually related symbols. [Hangul](hangul.md), the Korean script, is the most cited example; the [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md) says it may be considered a featural syllabic script.<sup>1</sup> That sets it apart from an ordinary [alphabet](alphabet.md), where the link between a letter's shape and its sound is arbitrary.

For example, in Hangul the basic consonant ㄴ (n) gains a stroke to become ㄷ (d) and another to become ㅌ (t), each a stronger sound, so related sounds take related shapes.<sup>2</sup>

The scripts described as featural that the glossary has an entry for are listed below; the list grows as new scripts are added. Select a linked term to navigate to its glossary page.

| Script                                                            | Languages               | Example                         |
| ----------------------------------------------------------------- | ----------------------- | ------------------------------- |
| [Canadian Aboriginal Syllabics](canadian-aboriginal-syllabics.md) | Cree, Ojibwe, Inuktitut | ᑖᓂᓯ (tânisi): "hello" (Cree)    |
| [Hangul](hangul.md)                                               | Korean                  | 안녕하세요 (annyeonghaseyo): "hello" |

### Why it matters in design systems

Featural design shows that a script's shapes can carry linguistic structure directly, rather than assigning arbitrary [symbols](symbol.md) to sounds. Hangul, developed under King Sejong and promulgated in 1446,<sup>3</sup> was designed so its five basic consonants are shaped after the human speech organs used to make each sound, so related sounds look related;<sup>4</sup> the letters are then grouped into square syllable blocks built from a set of alphabetic components, rather than written in a simple line.<sup>5</sup> [Canadian Aboriginal Syllabics](canadian-aboriginal-syllabics.md) is also often described as featural, because rotating a consonant's symbol systematically encodes the following vowel (which is why it is sometimes called a featural [abugida](abugida.md)).

The practical consequence is the unit of layout. Because Hangul builds syllable blocks out of letter components, [font](../../programming-terms/fonts/font.md) design and rendering treat the block, not the single letter, as the shape that has to sit consistently in a square. That is a different problem from placing alphabetic letters one after another, so featural does not mean "just an alphabet" when you scope [typeface](../../programming-terms/fonts/typeface.md) and layout work.

***

## References

**Parent:** [Script](script.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (8)</summary>

* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel. Canadian Aboriginal Syllabics is sometimes called a featural abugida, but this glossary lists it as a syllabary
* [Alphabet](alphabet.md): a type of script with separate letters for consonants and vowels. In an ordinary alphabet, the shape of a letter is not based on its sound
* [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md): a syllabary that is often described as featural. Turning a symbol changes its vowel, so a symbol shown the wrong way round is a different syllable
* [Hangul script](hangul.md): the Korean script, and the best-known example. Its letters are grouped into square blocks, so do not plan for a simple row of letters
* [Script](script.md): a set of symbols, marks and rules for writing. "Featural" describes how the shapes were designed, and does not tell you how the text is laid out
* [Syllabary](syllabary.md): a type of script with one symbol for a whole syllable. Most give each syllable its own unrelated symbol, but in a featural script related sounds look related
* [Symbol](symbol.md): one visual element of a script. In Hangul, ㄴ (n) gains a stroke to become ㄷ (d), so one small stroke changes the sound
* [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md): the published document that defines Unicode. It says that Hangul "may be considered a featural syllabic script", so you can meet more than one name for its type

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. A font for Hangul has to fit the letters of each syllable into an even square, so judge whole blocks and not single letters
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. It is drawn for particular scripts, so a typeface chosen for Latin text may have no Hangul at all

</details>

<details>

<summary>Backlinks: 8 pages that link to Featural script</summary>

**Writing systems & script terms (5):** [Alphabet](alphabet.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [CJK](cjk.md) · [Hangul script](hangul.md) · [Script](script.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text encoding & character terms (1):** [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md)

</details>

### Further learning

* Foundations: [Featural writing system (Wikipedia)](https://en.wikipedia.org/wiki/Featural_writing_system)

## Cited sources

1. "Korean Hangul may be considered a featural syllabic script." - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. "By adding strokes to these 5 basic consonant characters depending on the intensity of the sound, a total of 17 consonant characters were created. For example, from the basic consonant ㄴ[n], a stronger sound is represented by ㄷ[d], and an even stronger sound by ㅌ[t]." - The spirit and principles behind Hangeul's creation (Korean Cultural Center) [https://www.koreanculture.org/gallery-korea/2024/04/07/hangeul](https://www.koreanculture.org/gallery-korea/2024/04/07/hangeul)
3. "The manuscript published in the ninth lunar month of 1446, contains the promulgation by Sejong the Great ... of the Korean alphabet of the same name, now called han-gul, the development of which he completed in 1443." - UNESCO Memory of the World: Hunminjeongum Manuscript [https://www.unesco.org/en/memory-world/hunminjeongum-manuscript](https://www.unesco.org/en/memory-world/hunminjeongum-manuscript)
4. "The 5 basic consonants were designed based on the shape of the human vocal organs." - The spirit and principles behind Hangeul's creation (Korean Cultural Center) [https://www.koreanculture.org/gallery-korea/2024/04/07/hangeul](https://www.koreanculture.org/gallery-korea/2024/04/07/hangeul)
5. "As opposed to many other syllabic scripts, the syllables are formed from a set of alphabetic components in a regular fashion." ... "the characters (Chinese ideographs, Japanese kana, Korean Hangul syllables, and Yi syllables) are written within uniformly sized rectangles, usually squares." - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
