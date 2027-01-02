---
term: Grapheme cluster
slug: grapheme-cluster
aliases:
  - user-perceived character
keywords:
  - user-perceived character
level: intermediate
depth: deep
summary: >-
  A grapheme cluster is roughly what a reader thinks of as one character, even
  if it is made of several code points.
related:
  - character
  - code-point
  - combining-mark
  - normalization
child_of: character
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Intl.Segmenter (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter
    type: code
  - title: 'UAX #29: Unicode Text Segmentation'
    url: https://unicode.org/reports/tr29/
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Grapheme cluster

## Definition

A grapheme cluster is roughly what a reader thinks of as one [character](character.md), even if it is made of several [code points](code-point.md).

For example, a reader sees one family in the emoji 👨‍👩‍👧. Software stores five characters for it: three people, and two invisible characters that join them. Each has its own number, a code point. All five belong to one grapheme cluster.

Software finds the clusters with a set of rules, which say where one cluster ends and the next one begins. They are published by [Unicode](unicode.md), the standard that aims to give every character a number. The rules come close to what a reader counts, and they are not always right.<sup>1</sup>

This is what we got for six texts in Chrome 159 and Firefox 162 (December 2026):<sup>2</sup>

| Text | Grapheme clusters | Characters that are stored | `length` in JavaScript |
| --- | --- | --- | --- |
| é, stored as "e" and a separate [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) | 1 | 2 | 2 |
| दीपिका (Deepika), a Hindi name | 3 | 6 | 6 |
| กัญญา (Kanya), a Thai name | 4 | 5 | 5 |
| 김민지 (Kim Min-ji), a Korean name | 3 | 3 | 3 |
| 👍🏽 | 1 | 2 | 4 |
| 👨‍👩‍👧 | 1 | 5 | 8 |

The last column is the number that JavaScript, the programming language of web pages, gives for the size of a text. It counts [code units](code-unit.md), small pieces of storage.

In [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), a [mark](../../language-terms/writing-systems-and-scripts/mark.md) above or below a consonant is in the same cluster as the consonant. A vowel beside the consonant usually is a cluster of its own: after it, such as า, or before it, such as ไ. A Korean syllable counts as one, also when it is stored as separate letters.

The count can differ by [script](../../language-terms/writing-systems-and-scripts/script.md), and by the age of the software. So test with real words in each script that you support. For example, क्ष and க்ஷ are built in the same way, from two consonants with no vowel between them (a [conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md)):

* क्ष is [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the script that Hindi is written in. It normally appears as one shape,<sup>3</sup> and counts as one cluster. Software with rules from before 2023 can count two.<sup>4</sup>
* க்ஷ is [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md). It is traditionally one shape too, and today people also write it as two consonants, with a dot over the first.<sup>5</sup> Written in either way, it counts as two clusters, because the rule from 2023 does not cover Tamil.<sup>6</sup>

A grapheme cluster is easy to mix up with a [grapheme](grapheme.md). A grapheme is a unit that the people who write a language treat as different from any other. Unicode says "cluster" to show that its unit is not the same thing.<sup>7</sup> In Slovak, "ch" can count as one letter, and the rules find two clusters. The step in which software finds the clusters is called [segmentation](segmentation.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a grapheme cluster is part of content, the text that people read and type in your product, and is related to the [components](../../design-terms/component.md) that cut or count text, such as an avatar (a small picture for a person) or a text field, and to segmentation. It matters because a cut in the wrong place can take the accent off a name, or break an emoji. So your team has to decide where a component may cut a text: between two grapheme clusters, and never inside one. Then people see the start of their own name, with its marks. A counter that counts grapheme clusters comes close to what people count.

Say your avatar is a circle, and it shows the start of the person's name when there is no photo. A developer built it to show the first character. Then three people sign up:

| Name | The first character | The first grapheme cluster |
| --- | --- | --- |
| Émile, with the accent stored separately | E | É |
| दीपिका | द, without its vowel mark | दी |
| ไพลิน (Phailin), a Thai name | ไ, a vowel | ไ, a vowel |

For ไพลิน, the avatar still shows a vowel without its consonant. In printed Thai, a large first letter can be such a vowel alone.<sup>8</sup> But somebody who reads Thai may not want that in an avatar.

So the team takes these steps:

1. **Ask a reader for each script that your product supports.** Show a few names with their first cluster, and ask if it can stand for the name. For Thai, the reader chooses ไ or a picture of a person.
2. **Write the answers in the specification.** For example: "Latin and Devanagari: the first grapheme cluster of the name. Every other name: a picture of a person." Thai comes into the list when a reader has answered.
3. **Build it once, in the component.** A developer looks up the script of the first character in Unicode's data,<sup>9</sup> and not in a list such as A to Z, which leaves out Č. In JavaScript, `/^\p{Script=Latin}/u.test(name)` says whether a name starts in Latin. A bracket, a digit from 0 to 9 or an emoji belongs to no script, so such a name gets the picture. The avatar keeps the letter as it was typed, because [capitals](../internationalization-and-localization/case-mapping.md) differ by language.
4. **Test it with these names.** In this example, readers have checked only Latin and Devanagari, as in step 2. Émile with a separate accent has to show É, and émile has to show é. Čapek, typed in the ordinary way, has to show Č. Ọlá, which is part of many Yoruba names, has to show Ọ, because a short list of Latin letters can leave it out. श्रेया (Shreya) has to show श्रे. Three names have to show the picture: Адам, 👍🏽, and Anna typed in brackets, as (Anna).<sup>2</sup> When a reader has answered for Thai, ไพลิน has to show that choice. This shows whether the component follows the specification. To store the accent separately, a developer writes `"Émile".normalize("NFD")`. NFD is the form of [normalization](normalization.md) that takes accents apart.
5. **Ask the same readers to look at the finished avatars.** A mark can make a cluster taller, as in श्रे, or wider, as in दी, so it also has to fit in the circle.

A script is not a language, so one thing stays open. Chovanec, the Slovak name, gets a C, because nothing in the name tells the software that it is Slovak.

### Common mistake

Taking the `length` that a programming language gives for the number of characters that people see. In our test, a text field with a `maxlength` of 20, a limit that a web page can set, had room for two of the emoji 👨‍👩‍👧, and cut the third one to 👨.<sup>2</sup> When you show people a count, it should match the number of grapheme clusters.<sup>10</sup>

### In practice

* **Write the unit beside each limit.** A designer writes "20 grapheme clusters" in the specification, and not "20 characters". Then the counter on the screen and every check behind it count the same thing. If they do not, one part can accept a name that another part refuses. A rule for cutting text short ([truncation](../internationalization-and-localization/truncation.md)) needs the same unit.
* **Ask a developer to count and cut by grapheme cluster,** and to take away any `maxlength`, because it can stop people before your own limit does. Then people can type past the limit, and the form says that the text is too long. On the web, `Intl.Segmenter` finds the clusters.<sup>11</sup> For another programming language, the developer looks for code that follows [Unicode Standard](unicode-standard.md) Annex #29, the document with the rules. Ask for "extended grapheme clusters, Annex #29, version 15.1 or later". The other kind in this document, called "legacy", can separate a Hindi consonant from its vowel mark,<sup>12</sup> and rules from before 15.1 can count क्ष as two.
* **Ask what happens when a text is too long to save.** The database, the place where a product keeps its saved data, can have a limit in another unit. One is bytes, the small numbers that a computer stores. दीपिका has fewer clusters than Deepika, and needs more bytes: 18, and not 7.<sup>2</sup> So ask a developer to set that limit well above the one on the screen, as the page on [UTF-8](utf-8.md) shows, and to save the longest names you test with in each language. A longer text is always possible, because a grapheme cluster has no greatest size.<sup>13</sup>
* **Test the counter first.** Paste दीपिका, กัญญา and the two emoji into the field, and compare the counter with the second column of the first table. Then paste श्रेया: the counter has to show 2. For Émile with a separate accent, which a developer makes as in step 4 above, it has to show 5.<sup>2</sup> If a number is higher, ask a developer what the software counts, or how old its rules are. This shows which unit the counter counts.
* **Then test the limit.** For a limit of 20, paste दी 20 times and save. Open the text again: all 20 have to be there, and no message may come. With 21, the form has to say that the text is too long. Then save 👨‍👩‍👧 20 times: all 20 are there again, or a message says why the text cannot be saved. This shows whether anything is cut without a message.

***

## References

**Parent:** [Character](character.md)

**Also called:**

* User-perceived character: the name in [Unicode's rules for dividing text](https://unicode.org/reports/tr29/), for the unit that a grapheme cluster comes close to

### Related terms and mentions

<details>

<summary>To set a limit or cut text: which unit does the code use? (8)</summary>

* [Code point](code-point.md): the number Unicode gives a character. A flag emoji has more than one, so a counter that counts numbers goes up by two or more for one flag
* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. The length that code reports is usually a count of these, so ask a developer which unit your limit uses
* [Component](../../design-terms/component.md): a reusable piece of an interface. An avatar that shows the start of a name needs a second choice, such as a picture of a person, for a script that no reader has checked
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there which scripts a reader has checked, so that a team that adds a language knows what is still open
* [Normalization](normalization.md): rewriting text into one consistent form. It can change how many characters é has, and a reader still counts one, so count clusters in both cases
* [Segmentation](segmentation.md): dividing text into characters, words or sentences. This is the step in which software finds the clusters, so a developer can use a tool that exists
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. Cut only between clusters, so that a name does not lose its accent and an emoji does not fall apart
* [UTF-16](utf-16.md): an encoding that JavaScript uses inside. One emoji can have a length of two or more there, and is still one cluster

</details>

<details>

<summary>To test it with real writing: which text is hard to count? (8)</summary>

* [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md): consonants that join into one shape. In Devanagari, क्ष is one cluster under the current rules, so a cut between clusters keeps the shape whole
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi and other languages. A vowel mark stands beside, above or below its consonant and is in the same cluster, so a name can have half as many clusters as characters
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. It can be stored as a character of its own, and it still belongs to the same cluster as its letter
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. A symbol can carry several, and nearly all of them stay in its cluster, so count the cluster and not each mark
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Plain English text hides a wrong count, so test a limit in each script you support
* [Spacing combining mark](spacing-combining-mark.md): a mark with a width of its own. The version of the rules called "legacy" can split it from its consonant, so ask for "extended" clusters
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): used to write Tamil and Badaga. The shape க்ஷ is counted as two clusters, so a limit can still cut it in half
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. Some vowels are written and stored before their consonant, so the first cluster of a name such as ไพลิน is only a vowel

</details>

<details>

<summary>To write it in a specification: which word is exact? (8)</summary>

* [Case mapping](../internationalization-and-localization/case-mapping.md): changing small letters into capitals. The capital of ß is two letters by the usual rules, so an avatar that makes capitals can show two clusters
* [Grapheme](grapheme.md): the unit that a writing system treats as different from any other. A cluster is what software can find, so write "grapheme cluster" for a limit in code
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. The script it is written in can change how much room a limit gives: counted in UTF-16 code units, Fulani in the Adlam script gets half as many letters as English
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. One with a mark, such as का, is one cluster and two characters, so a counter that shows two is not counting clusters
* [Unicode](unicode.md): the standard that gives every character a number. It publishes the rules and changes them, so two devices with different versions can give two counts for one Hindi name
* [Unicode Standard](unicode-standard.md): the published specification. The rules are in Annex #29, in two versions, so say that you mean the extended one
* [UTF-8](utf-8.md): the encoding for files and the web. One cluster can take many bytes, so when a limit counts bytes, write that word beside the number
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. It decides what counts as one unit for its readers, and the clusters only come close to that

</details>

<details>

<summary>Backlinks: 21 pages that link to Grapheme cluster</summary>

**Text encoding & character terms (16):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Normalization](normalization.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (1):** [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (2):** [Reordering](../text-shaping-and-layout/reordering.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Intl.Segmenter (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
* Foundations: [UAX #29: Unicode Text Segmentation](https://unicode.org/reports/tr29/)

## Cited sources

1. "it can be useful to speak of a user-perceived character" ... "They are a best-effort approximation that can be determined programmatically and unambiguously" ... "it may not cover all potential types of user-perceived characters" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
2. Our own test, December 2026, in Chrome 159 and Firefox 162, on a Mac. Clusters: `Intl.Segmenter` with `granularity: "grapheme"`. Both browsers gave the same numbers. The bytes are those of the text in UTF-8. Émile in NFD: 5 clusters. The family emoji 20 times: 20 clusters. The avatar: our own code, with the first cluster and `\p{Script=...}`, gave the results in the text for the eight names that do not wait for an answer about Thai (Ọlá in January 2027). Ọlá is "one of the most common roots in Yorùbá names" - YorubaNames [https://www.yorubaname.com/entries/Ola](https://www.yorubaname.com/entries/Ola). श्रेया: 2 clusters, and 3 with the rules from before 2023. दी 20 times: 20 clusters, 40 code units. A `maxlength` of 20 let in 19 code units of the family emoji, so two of them and 👨
3. "would normally produce the full conjunct form क्ष" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
4. "Reissued for Unicode 15.1.0", dated 2023-08-16, is the first version with rule GB9c: "Do not break within certain combinations with Indic\_Conjunct\_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 43 [https://www.unicode.org/reports/tr29/tr29-43.html](https://www.unicode.org/reports/tr29/tr29-43.html). Revision 41, for Unicode 15.0, does not have it [https://www.unicode.org/reports/tr29/tr29-41.html](https://www.unicode.org/reports/tr29/tr29-41.html)
5. "The conjuncts kssa and shrii are traditionally displayed by conjunct ligatures, as illustrated for kssa in Figure 12-15, but nowadays tend to be displayed using an explicit puḷḷi as well" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
6. "Do not break within certain combinations with Indic_Conjunct_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 49, rule GB9c [https://www.unicode.org/reports/tr29/tr29-49.html](https://www.unicode.org/reports/tr29/tr29-49.html). The list is in the Unicode data, where a script is covered if its vowel-cancelling mark is marked Linker: "094D ; InCB; Linker # Mn DEVANAGARI SIGN VIRAMA" but "0BCD ; InCB; Extend # Mn TAMIL SIGN VIRAMA" - DerivedCoreProperties, Version 18.0.0 [https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt](https://www.unicode.org/Public/18.0.0/ucd/DerivedCoreProperties.txt)
7. "The term cluster is used to emphasize that the term grapheme is used differently in linguistics" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
8. "the selection picks out only แ from the syllable แฉ", about a printed paragraph with a large first letter - Thai Orthography Notes, Richard Ishida [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
9. "The Script property itself assigns single script values to all Unicode code points" - Unicode Standard Annex #24: Unicode Script Property [https://www.unicode.org/reports/tr24/](https://www.unicode.org/reports/tr24/). Brackets, the digits 0 to 9 and most emoji have the value Common
10. "In those relatively rare circumstances where programmers need to supply end users with user-perceived character counts, the counts should correspond to the number of segments delimited by grapheme cluster boundaries" - Unicode Standard Annex #29 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
11. ""grapheme" (default) Split the input into segments at grapheme cluster (user-perceived character) boundaries, as determined by the locale" - Intl.Segmenter() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Segmenter/Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/Segmenter)
12. "The extended grapheme clusters should be used in implementations in preference to legacy grapheme clusters, because they provide better results for Indic scripts such as Tamil or Devanagari". Its table of examples shows षि as one extended cluster, and as two legacy ones - Unicode Standard Annex #29, section 3 [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
13. "There is no limit on the size of a grapheme cluster as defined in this section. When limits on data size are desirable, they should be used together with word or character count limits" - Unicode Standard Annex #29, section 3 [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
