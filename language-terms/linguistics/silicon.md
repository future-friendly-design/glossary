---
term: SILICON
slug: silicon
aliases:
  - Stanford Initiative on Language Inclusion and Conservation in Old and New Media
  - Stanford SILICON
keywords:
  - Stanford Initiative on Language Inclusion and Conservation in Old and New Media
  - Stanford SILICON
level: intermediate
depth: core
summary: SILICON is an initiative at Stanford University that aims to make more languages fully usable by their communities on digital devices.
related:
  - endangered-language
  - unicode
  - keyboard-layout
  - font-coverage
  - cldr
  - sil
  - language
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: SILICON (Stanford University)
    url: https://silicon.stanford.edu/
    type: authority
  - title: Digitally-disadvantaged languages (Internet Policy Review)
    url: https://policyreview.info/glossary/digitally-disadvantaged-languages
    type: authority
child_of: language
license: CC-BY-4.0
tags:
  - language-linguistics
  - reference-sources
---

# SILICON

## Definition

SILICON is an initiative at Stanford University that aims to make more languages fully usable by their communities on digital devices.<sup>1</sup>

The name is short for the [Stanford Initiative on Language Inclusion and Conservation in Old and New Media](https://silicon.stanford.edu/). It aims to bring together the people who add [scripts](../writing-systems-and-scripts/script.md) to [Unicode](../../programming-terms/text-in-software/unicode.md) (the shared list of characters that software uses), the designers of [fonts](../../programming-terms/fonts/font.md) and keyboards, and language communities.<sup>2</sup> As of December 2026, it also supports projects on particular languages and scripts.<sup>3</sup>

SILICON's work is about digitally disadvantaged languages. A digitally disadvantaged [language](language.md) is one that common devices, operating systems, browsers and apps do not fully support. People at the Unicode Consortium, the organization that maintains Unicode, are credited with the term,<sup>4</sup> and researchers use it too. Some languages have a little support and others have almost none, so there is no exact line around the group.<sup>5</sup>

Many [endangered languages](endangered-language.md), which are at risk of falling out of use, are also digitally disadvantaged,<sup>6</sup> but the two are not the same. Taiwanese Hokkien has millions of speakers and little digital support, while Irish is endangered and has strong digital support.<sup>7</sup>

SILICON is not part of SIL Global, the organization that makes [SIL fonts](../../programming-terms/fonts/sil.md), although the names look alike.

### Why it matters in design systems

Sometimes a team is ready to add a language, and something its [design system](../../design-terms/design-system.md) needs does not exist yet, such as a good font, or the data that software uses to write a date. SILICON, an initiative at Stanford University, stands outside the design system and supports people who make these missing pieces. It matters when a product supports a language that common fonts, keyboards or platforms do not fully cover. Its project pages show who is working on which language or script, so a team can see whom to ask.

These are four of the projects announced for 2027.<sup>8</sup> They are plans, and not finished work.

| Project | The part it can reach | What could change |
| --- | --- | --- |
| A reviewed collection of Yi Ideographs (Classical Yi). Unlike the standard Yi syllabary, they are not yet in Unicode as a complete writing system. | Code, where text is stored as [characters](../../programming-terms/text-in-software/character.md) | If they are added to Unicode later, software can store text written in them. |
| A [typeface](../../programming-terms/fonts/typeface.md) for the [Wancho script](../writing-systems-and-scripts/wancho-script.md) | Typography | A team can choose a font with better shapes. |
| Data for 19 African languages in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data | Code, where software looks up names and formats | More platforms could let people choose these languages. Many ask for this data first, but having it does not guarantee support.<sup>9</sup> |
| Speech recognition and text to speech for Dagbani, a language of northern Ghana | Content that people speak or hear | A product could offer a voice feature in Dagbani. |

Wancho shows how one piece reaches a person. The script was added to Unicode in 2019, so software can store its text, but the project says that the existing fonts still have problems.<sup>10</sup> Once the new typeface is ready, a design system could use it, and people would read every label in Wancho in those shapes. Until then, the team can check the [font coverage](../../programming-terms/fonts/font-coverage.md) of the existing fonts against the [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing the language, and ask readers whether real words look right.

A font shows text, but it does not let anybody type it. Being able to type often comes many years after a script is added to Unicode,<sup>11</sup> so readers may have no [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) to search your product with. Ask how they type now, and test your text fields that way.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Stanford Initiative on Language Inclusion and Conservation in Old and New Media: the full name, in the [announcement by the Unicode Consortium](https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html)

### Related terms and mentions

<details>

<summary>To know which languages this is about: is the language at risk, or poorly supported on devices, or both? (2)</summary>

* [Endangered language](endangered-language.md): a language at risk of falling out of use. Many endangered languages have little digital support, and so do some languages with millions of speakers
* [Language](language.md): a system of words and grammar that a community uses. One that common devices do not fully support is called digitally disadvantaged, and those are the languages SILICON works on

</details>

<details>

<summary>To check what a language still needs: are the characters, the keyboard and the data ready? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. List every one the language uses, and check each of them in your font and in your text fields
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. Many platforms offer a language only when it has basic data here. Until then, your team may have to supply the date and number formats, with help from people who use the language
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Plan time for the font, the keyboard and the language data, because they often arrive after a script is added to Unicode
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when somebody presses a key. It often comes many years after a script is added to Unicode, so ask what people use now
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. A script that is not in it yet has no characters for software to store, and one that is may still need a good font and a keyboard

</details>

<details>

<summary>To choose a font: does it show the script well? (7)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. The first fonts for a new script can have problems, so ask readers whether real words look right
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it against the orthography of the language, and not only against the name of the script
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. It tells you which characters the font needs
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. One can be in Unicode for years and still have no good font
* [SIL fonts](../../programming-terms/fonts/sil.md): fonts from SIL Global, which is not SILICON, although the names look alike. Look there for free fonts
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. For some scripts a better one is still being designed, so ask the community what it uses, and look for current projects, including SILICON's
* [Wancho script](../writing-systems-and-scripts/wancho-script.md): used to write Wancho, a language of India. It has been in Unicode since 2019, and a project that SILICON supports says that the existing Wancho fonts still have problems, so test before you promise support

</details>

<details>

<summary>Backlinks: 7 pages that link to SILICON</summary>

**Language & linguistic terms (2):** [Endangered language](endangered-language.md) · [Language](language.md)

**Writing systems & script terms (3):** [Orthography](../writing-systems-and-scripts/orthography.md) · [Script](../writing-systems-and-scripts/script.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md)

**Font terms (1):** [SIL fonts](../../programming-terms/fonts/sil.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [SILICON (Stanford University)](https://silicon.stanford.edu/)
* Foundations: [Digitally-disadvantaged languages (Internet Policy Review)](https://policyreview.info/glossary/digitally-disadvantaged-languages)

## Cited sources

1. "SILICON is interested in accelerating the timeline for digitally disadvantaged languages to be fully usable by their communities" and "aiming to promote and sustain Digitally Disadvantaged Languages" - The Unicode Blog, May 2, 2024 [https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html](https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html)
2. "The Stanford Initiative on Language Inclusion & Conservation in Old & New Media (SILICON)" and "facilitating ongoing conversation between people involved in Unicode’s encoding work, designers of the fonts and keyboards, script and language communities, and technical experts, linguists, and technologists" - The Unicode Blog, May 2, 2024 [https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html](https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html)
3. "2027 Dr. Chan Yeh Practitioners, powered by SILICON @ Stanford University" - 2027 Dr. Chan Yeh Practitioners, SILICON [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
4. "of the Unicode Consortium are credited with coining the term" and, for the meaning, "remain unsupported across mainstream devices, operating systems, browsers, and applications" - How Can AI Support Language Digitization and Digital Inclusion?, Stanford HAI and SILICON white paper, February 26, 2026, note 8 and section 2.1 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
5. "There is no sharp line that delineates whether a language is digitally-disadvantaged. Rather, the term captures a relative degree of disadvantage" - Digitally-disadvantaged languages, Internet Policy Review, 2022 [https://policyreview.info/glossary/digitally-disadvantaged-languages](https://policyreview.info/glossary/digitally-disadvantaged-languages)
6. "includes many if not all minoritised languages, Indigenous languages, oral languages, signed languages, and endangered languages" - Digitally-disadvantaged languages, Internet Policy Review, 2022 [https://policyreview.info/glossary/digitally-disadvantaged-languages](https://policyreview.info/glossary/digitally-disadvantaged-languages)
7. "Languages like Taiwanese Hokkien are digitally unsupported but continue to have tens of millions of speakers" and "some endangered languages (e.g., Irish Gaelic) enjoy substantial digital infrastructure due to state investment" - How Can AI Support Language Digitization and Digital Inclusion?, Stanford HAI and SILICON white paper, February 26, 2026, section 2.1 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
8. "Unlike the Liangshan standard Yi syllabary, which is encoded in Unicode, Yi Ideographs have not yet been encoded as a complete writing system", "These outputs will provide a foundation for future Unicode encoding", "adding CLDR coverage for 19 linguistically and geographically diverse African languages" and "We will build an Automatic Speech Recognition (ASR) model and a Text-to-Speech (TTS) model" - 2027 Dr. Chan Yeh Practitioners, SILICON [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
9. "Having a CLDR locale at Basic Coverage is a necessary step for being selectable on many platforms" and "is no guarentee that it will be supported on any given application or platform" (the spelling is theirs) - DDL: Help Center, Unicode CLDR [https://cldr.unicode.org/translation/ddl](https://cldr.unicode.org/translation/ddl)
10. "Although Wancho was encoded in Unicode only in 2019, the script has continued to evolve since then, and existing fonts carry shortcomings that only direct collaboration with its inventor can correct" - 2027 Dr. Chan Yeh Practitioners, SILICON [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
11. "input support often lags many years behind when a script is added to Unicode" - CLDR Keyboard Working Group, Unicode CLDR [https://cldr.unicode.org/index/keyboard-workgroup](https://cldr.unicode.org/index/keyboard-workgroup)
