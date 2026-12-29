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

The name is short for the [Stanford Initiative on Language Inclusion and Conservation in Old and New Media](https://silicon.stanford.edu/). SILICON aims to bring together the people who add [scripts](../writing-systems-and-scripts/script.md) to [Unicode](../../programming-terms/text-in-software/unicode.md) (the shared list of [characters](../../programming-terms/text-in-software/character.md) that software uses), the designers of [fonts](../../programming-terms/fonts/font.md) and [keyboards](../../programming-terms/internationalization-and-localization/keyboard-layout.md), and [language](language.md) communities.<sup>2</sup> As of December 2026, it also supports projects on particular languages and scripts.<sup>3</sup> The projects announced for 2027 include [typefaces](../../programming-terms/fonts/typeface.md) for two scripts, a collection of the [symbols](../writing-systems-and-scripts/symbol.md) of a third script, language data for software, and speech tools.<sup>4</sup>

SILICON's work is about digitally disadvantaged languages. A digitally disadvantaged language is one that common devices, operating systems, browsers and apps do not fully support. People at the Unicode Consortium, the organization that maintains Unicode, are credited with the term,<sup>5</sup> and researchers use it too. Some languages have a little support and others have almost none, so there is no exact line around the group.<sup>6</sup>

Many [endangered languages](endangered-language.md), which are at risk of falling out of use, are also digitally disadvantaged,<sup>7</sup> but the two are not the same. Taiwanese Hokkien has millions of speakers and little digital support, while Irish is endangered and has strong digital support.<sup>8</sup>

SILICON is not part of SIL Global, the organization that makes [SIL fonts](../../programming-terms/fonts/sil.md), although the names look alike.

{% hint style="info" %}
**Fun fact: this glossary has its roots here.** In 2026, Sam Gordashko taught at the [KBI UX Incubator](https://www.kbiux.org/about/), powered by SILICON. "It's going to be an open source project because y'all have inspired me," she told the students. [Read the origin story](../../origin-story.md).

**Want to join?** The next [KBI UX Incubator](https://www.kbiux.org/apply/) is free, online and open to adults worldwide. Applications for 2027 are not open yet, so sign up for the newsletter on that page to hear when they open. Stanford undergraduates can also look at [SILICON's internships](https://silicon.stanford.edu/silicon-internships/).
{% endhint %}

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), SILICON is part of the work behind language support (the work that lets people use a product in their own language), and is related to the [writing system](../writing-systems-and-scripts/writing-system.md), the [fonts](../../programming-terms/fonts/font.md) that show the text, and the [keyboard layouts](../../programming-terms/internationalization-and-localization/keyboard-layout.md) that people type with. It matters because your team may be ready to add a language, but a good font or a keyboard layout for it may not exist yet. Here is how each one connects to your design system:

* **Writing system:** the symbols and rules for writing the language. It tells you which shapes your font needs, and what people have to be able to type.
* **Font:** holds the shapes of those symbols, for every label, button and menu. If no font has a shape for a symbol, people may see an empty box instead.
* **Keyboard layout:** the setting on a phone or computer that decides what each key types. It is not part of your design system, but your text fields depend on it. Without a layout for their language, people may be able to read your product, but not search it or fill in a form in that language.

SILICON aims to bring together the people who add [scripts](../writing-systems-and-scripts/script.md) to Unicode, and the people who design fonts and keyboards. So when one of these pieces is missing, SILICON's [project pages](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/) can show you who is working on it.

These are four of the projects announced for 2027.<sup>9</sup> They are plans, and not finished work.

| Project | What it could mean for your product |
| --- | --- |
| A reviewed collection of Yi [Ideographs](../writing-systems-and-scripts/ideographic.md) (Classical Yi) | The Yi Ideographs are not yet in Unicode as a complete script. If they are added later, software will have a standard way to store text written in them. The modern Yi [syllabary](../writing-systems-and-scripts/syllabary.md) is already in Unicode. |
| A typeface for the [Wancho script](../writing-systems-and-scripts/wancho-script.md) | You could choose a font with better shapes. |
| Data for 19 African languages in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), where software looks up things such as date formats and the names of languages | More [platforms](../../design-terms/design-systems/platform.md) could let people choose these languages. Many platforms ask for this data first, but having it does not guarantee support.<sup>10</sup> |
| Speech recognition and text to speech for Dagbani, a language of northern Ghana | You could offer a voice feature in Dagbani. |

Say your team wants to add Wancho, a language of India. It is written in [Devanagari](../writing-systems-and-scripts/devanagari.md), in [Latin](../writing-systems-and-scripts/latin-script.md) and in its own Wancho script,<sup>11</sup> so first ask people which script they read. The Wancho script was added to Unicode in 2019, so software that accepts every Unicode character can store the text. Then you open SILICON's project page, and see that a team plans to make a new typeface for Wancho. That team says that the existing fonts still have problems.<sup>12</sup> Before you use one of them, check that it has a shape for every character the language needs, which is called checking its [font coverage](../../programming-terms/fonts/font-coverage.md). Then ask people who read Wancho whether real words look right. When the new typeface is ready, you could use it for every label in the Wancho script.

Then find out how people type the language. A keyboard layout often comes many years after a script is added to Unicode.<sup>13</sup> But the project page does not tell you everything that a language already has. The Wancho script, for example, already has a keyboard, made by the person who created the script.<sup>14</sup> Ask people how they type now, and which keyboard layout they use if they have one. Then test your text fields the same way. For the other things a new language needs, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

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

<summary>To check what a language still needs: are the characters, the keyboard and the data ready? (8)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. List every one the language uses, and check each of them in your font and in your text fields
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. Many platforms offer a language only when it has basic data here. Until then, your team may have to supply the date and number formats, with help from people who use the language
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Plan time for the font, the keyboard and the language data, because they often arrive after a script is added to Unicode
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when somebody presses a key. It often comes many years after a script is added to Unicode, so ask what people use now
* [Platform](../../design-terms/design-systems/platform.md): what an app is built for and runs on, such as Android, iOS or the web. Each one supports its own list of languages, so check every platform that you build for
* [Symbol](../writing-systems-and-scripts/symbol.md): one element of a script. Unicode can have some symbols of a script and not all of them, so ask the community for the full list
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. A script that is not in it yet has no characters for software to store, and one that is may still need a good font and a keyboard
* [Writing system](../writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Check that Unicode has the characters for every symbol before you promise support. The Yi Ideographs, for example, are not yet in it as a complete script

</details>

<details>

<summary>To know how the language is written: which script do people read? (4)</summary>

* [Devanagari script](../writing-systems-and-scripts/devanagari.md): used to write Hindi and many other languages of South Asia, and Wancho too. A font for the Wancho script may not cover Devanagari, so check both if people read both
* [Ideographic](../writing-systems-and-scripts/ideographic.md): describes a symbol that stands for an idea. "Ideographs" is part of a name here, and does not mean that every symbol stands for an idea
* [Latin script](../writing-systems-and-scripts/latin-script.md): used to write languages all over the world, and Wancho too. Check your font for the marks that the language adds to its letters
* [Syllabary](../writing-systems-and-scripts/syllabary.md): a script in which each symbol stands for a whole syllable, such as the modern Yi script. It needs a symbol for each syllable, so check that the font has all of them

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
4. "By creating an open-source typeface" (for one of the two scripts, Gondi), "Although Wancho was encoded in Unicode only in 2019, the script has continued to evolve since then, and existing fonts carry shortcomings" (for the other), "Unlike the Liangshan standard Yi syllabary, which is encoded in Unicode, Yi Ideographs have not yet been encoded as a complete writing system", "These outputs will provide a foundation for future Unicode encoding", "adding CLDR coverage for 19 linguistically and geographically diverse African languages" and "We will build an Automatic Speech Recognition (ASR) model and a Text-to-Speech (TTS) model" - 2027 Dr. Chan Yeh Practitioners, SILICON [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
5. "of the Unicode Consortium are credited with coining the term" and, for the meaning, "remain unsupported across mainstream devices, operating systems, browsers, and applications" - How Can AI Support Language Digitization and Digital Inclusion?, Stanford HAI and SILICON white paper, February 26, 2026, note 8 and section 2.1 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
6. "There is no sharp line that delineates whether a language is digitally-disadvantaged. Rather, the term captures a relative degree of disadvantage" - Digitally-disadvantaged languages, Internet Policy Review, 2022 [https://policyreview.info/glossary/digitally-disadvantaged-languages](https://policyreview.info/glossary/digitally-disadvantaged-languages)
7. "includes many if not all minoritised languages, Indigenous languages, oral languages, signed languages, and endangered languages" - Digitally-disadvantaged languages, Internet Policy Review, 2022 [https://policyreview.info/glossary/digitally-disadvantaged-languages](https://policyreview.info/glossary/digitally-disadvantaged-languages)
8. "Languages like Taiwanese Hokkien are digitally unsupported but continue to have tens of millions of speakers" and "some endangered languages (e.g., Irish Gaelic) enjoy substantial digital infrastructure due to state investment" - How Can AI Support Language Digitization and Digital Inclusion?, Stanford HAI and SILICON white paper, February 26, 2026, section 2.1 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
9. "Yi Ideographs have not yet been encoded as a complete writing system", "These outputs will provide a foundation for future Unicode encoding", "adding CLDR coverage for 19 linguistically and geographically diverse African languages" and "We will build an Automatic Speech Recognition (ASR) model and a Text-to-Speech (TTS) model" - 2027 Dr. Chan Yeh Practitioners, SILICON [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
10. "Having a CLDR locale at Basic Coverage is a necessary step for being selectable on many platforms" and "is no guarentee that it will be supported on any given application or platform" (the spelling is theirs) - DDL: Help Center, Unicode CLDR [https://cldr.unicode.org/translation/ddl](https://cldr.unicode.org/translation/ddl)
11. "The language is more commonly written using the Devanagari or Latin scripts" - Wancho orthography notes, Richard Ishida [https://r12a.github.io/scripts/wcho/nnp.html](https://r12a.github.io/scripts/wcho/nnp.html)
12. "Although Wancho was encoded in Unicode only in 2019, the script has continued to evolve since then, and existing fonts carry shortcomings that only direct collaboration with its inventor can correct" - 2027 Dr. Chan Yeh Practitioners, SILICON [https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/](https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/)
13. "input support often lags many years behind when a script is added to Unicode" - CLDR Keyboard Working Group, Unicode CLDR [https://cldr.unicode.org/index/keyboard-workgroup](https://cldr.unicode.org/index/keyboard-workgroup)
14. "This keyboard is designed for the Wancho language of India using the Wancho script created by Banwang Losu". The author of the keyboard is Banwang Losu - Wancho keyboard, Keyman [https://keyman.com/keyboards/wancho](https://keyman.com/keyboards/wancho)
