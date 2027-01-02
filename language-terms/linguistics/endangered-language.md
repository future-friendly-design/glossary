---
term: Endangered language
slug: endangered-language
aliases: []
level: foundational
depth: deep
summary: "An endangered language is a language at risk of falling out of use, as its community uses it in fewer parts of daily life or passes it on to fewer children."
related:
  - unesco-endangerment-scale
  - l1-speakers
  - unesco-atlas-of-the-worlds-languages-in-danger
  - dialect
  - language
  - silicon
status: voice-passed
updated: 2026-12-30
contributors:
  - sam-gordashko
further_reading:
  - title: "UNESCO International Decade of Indigenous Languages"
    url: https://www.unesco.org/en/decades/indigenous-languages
    type: authority
  - title: "First Peoples' Cultural Council: Report on the Status of B.C. First Nations Languages"
    url: https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf
    type: authority
  - title: "Why is it so hard to type in Indigenous languages? (UBC Magazine)"
    url: https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages
    type: resource
  - title: "SILICON: Stanford Initiative on Language Inclusion and Conservation in Old and New Media"
    url: https://silicon.stanford.edu/
    type: authority
child_of: language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Endangered language

## Definition

An endangered language is a language at risk of falling out of use, as its community uses it in fewer parts of daily life or passes it on to fewer children.<sup>1</sup>

One example is a [language](language.md) that only grandparents now use, and that is no longer used at school or at work. A language can also fall out of use in texting, email, shopping and official business.<sup>2</sup> A language that cannot be written digitally is less likely to be written at all.<sup>3</sup> Some endangered languages are not written, and some are [signed](sign-language.md).<sup>4</sup>

The cause may be pressure from outside, such as military, economic, religious, cultural or educational force. The cause may also come from inside the community, such as when people come to believe that their language is not worth keeping. That belief often has its source in the outside pressure.<sup>5</sup>

Endangered does not mean finished. Many communities are working to keep their languages in use. It is the community, and not outsiders, that keeps a language going, but outsiders can help when the community asks.<sup>6</sup> [UNESCO](https://www.unesco.org/en)'s [endangerment scale](unesco-endangerment-scale.md) gives names to the levels of risk.

Being endangered and having little digital support are two different problems. Irish is endangered and has strong digital support. Taiwanese Hokkien has millions of speakers and little digital support.<sup>7</sup>

Some endangered languages are the languages of Indigenous peoples. The [United Nations Declaration on the Rights of Indigenous Peoples](https://social.desa.un.org/issues/indigenous-peoples/united-nations-declaration-on-the-rights-of-indigenous-peoples) says that Indigenous peoples have the right to use their own [writing systems](../writing-systems-and-scripts/writing-system.md) and to keep their own names.<sup>8</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), an endangered language is part of language support (the work that lets people use a product in their own language), and is related to the [writing system](../writing-systems-and-scripts/writing-system.md), the [fonts](../../programming-terms/fonts/font.md) and the [components](../../design-terms/component.md) that people type in, such as text fields. It matters because it may not be easy to find examples or templates of how to work with endangered languages in the tools, products and websites that a design system supports. That means the team needs to research the characteristics of the language carefully, and make the right design decisions to support the language, such as making sure that it is readable.

Start that research with the community. If the language is written, also follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements). Choose a font that has every [symbol](../writing-systems-and-scripts/symbol.md) the language is written with, such as letters, and [marks](../writing-systems-and-scripts/mark.md) such as accents, so that people can read it on the screen. When the text fields accept those symbols and marks too, people who have a keyboard for the language can write in it, starting with their own name.

Even a name in an endangered language can be hard to get right. Haíɫzaqvḷa, the language of the [Heiltsuk (Haíɫzaqv) Nation](https://www.heiltsuk.ca/index.html), is endangered. In 2021, a member of the Nation asked government agencies in Canada to correct the spelling of their own name on their identity documents. Government agents had changed the name to look or sound English. The person was told that the software behind the documents could not handle the marks in the correct spelling.<sup>9</sup>

For a name like this to work, each step in the table has to work. Your design system looks after some of them, such as the font and the form field. Check the steps in this order:

| Step | What people need | What happens without it |
| --- | --- | --- |
| Spelling | The [orthography](../writing-systems-and-scripts/orthography.md), which is the rules for writing the language. Ask the community which [script](../writing-systems-and-scripts/script.md) and spelling it uses, and for the full list of symbols and marks. | You do not know what to check in the other steps. |
| Characters | A way to write each symbol with the [characters](../../programming-terms/text-in-software/character.md) in [Unicode](../../programming-terms/text-in-software/unicode.md), the shared list that software uses. | People need a special font made for their language, and a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) made for that font. On a device without the font, the text can show as empty boxes, called [tofu](../../programming-terms/fonts/tofu.md), or as random characters.<sup>10</sup> |
| Font | A font with a shape for every character, and with the instructions for putting each mark in the right place. The characters that a font has shapes for are its [font coverage](../../programming-terms/fonts/font-coverage.md). If yours has no shape for a mark, choose a [fallback font](../../programming-terms/fonts/fallback-font.md) that has the mark and the symbol it is added to.<sup>11</sup> Last, ask people who read the language whether real words look right. | The device looks for another font. If it finds no font with the shape, people see empty boxes. Or a mark is [placed wrongly](../../programming-terms/text-shaping-and-layout/text-shaping.md), because of the font or the software. |
| Keyboard | A [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) that lets people type every symbol and mark, or an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md), which turns what people type into the characters they mean. | People may be able to read the language, but not type it. |
| Form field | A component that accepts every symbol and mark, and software behind the form that can store a name and find that name again. A computer can store the same name in two ways, and people see no difference. So ask a developer about [normalization](../../programming-terms/text-in-software/normalization.md), which makes the two match when software compares them. | People have to spell their own name wrongly, or a search does not find it. |

The table follows one name. Dates, and the names of languages in a menu, need one more thing: data. Software usually takes them from a shared collection, [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), and a language can be missing there. In our test, Chrome 159 and Firefox 162 wrote a date for Haíɫzaqvḷa in the language of the browser, here English, and showed its code, `hei`, in place of its name.<sup>12</sup> The page on CLDR says what a product can show then, and how people can add their language.

The table is for languages that are written. For a signed language, plan for videos in which somebody signs the information. For a language that is not written, plan for audio or video.

### Do and don't

| Do | Don't |
| --- | --- |
| Ask the community of an endangered language, or the organization it has chosen, about spelling, names and which characters are needed. | Decide the spelling, or simplify it so that it fits the font you have. |
| Ask which keyboard layout the community uses, and test with that one. Type the text, save it, search for it and read it on another device. | Say that a language is supported because Unicode has its characters, or because they look right in a design file. |
| Agree with the community on how you may use its words, stories and recordings. The United Nations declaration says that Indigenous peoples have the right to control their cultural heritage.<sup>13</sup> | Copy a word list or a recording into a product without asking. |

### Common mistake

Deciding from the number of speakers that a language is not worth supporting. UNESCO's expert group wrote in 2003 that a small community is always at risk, but that the number of speakers does not tell you enough on its own.<sup>14</sup> Look also at whether people use the language and pass it on. Ask what the community wants to do in its language, and whether your product stops them.

### Example

The territory of the Heiltsuk (Haíɫzaqv) Nation is on the Central Coast of British Columbia, with Wáglísla (Bella Bella) at its heart.<sup>15</sup> Haíɫzaqvḷa has had its own orthography since the 1970s.<sup>16</sup> But until September 2024, two capital letters that the language needs were missing from Unicode.<sup>17</sup> Unicode calls them Latin capital letter lambda (`U+A7DA`) and Latin capital letter lambda with stroke (`U+A7DC`). The second one is the capital of ƛ.<sup>18</sup>

[Heiltsuk Revitalization](https://heiltsukrevitalization.com/), the [University of British Columbia](https://www.ubc.ca/) and the type design company [Typotheque](https://www.typotheque.com/) worked together to add them.<sup>19</sup> Now that the two letters are in Unicode, everybody can store and exchange them in the same way. To type and see them, people also need an updated keyboard and font.<sup>20</sup> In our test in Chrome 159 on a Mac (December 2026), both letters still showed as boxes, because the fonts on that Mac had no shapes for them.

So when the spelling is right and people still cannot see, type or save a symbol or a mark, check Unicode first, then the font, then the keyboard, and then the form field and the software behind the form.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To understand the level of risk: are children still learning the language? (3)</summary>

* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first, as children. When there are no new ones, the language is no longer passed on at home
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work whose third edition, from 2010, gives about 2,500 languages a level of risk. Look for a newer source as well, because a language can have changed since then
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels, from safe to extinct. A level says how far a language is still passed on, and not whether it deserves support

</details>

<details>

<summary>To save a name and find it again: does every symbol and mark get through? (6)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. What a reader counts as one unit of writing can be stored as one character, or as several, such as a Latin letter followed by marks, so check that a form accepts both, and that a search finds the name in both
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a name field. If it rejects a mark, every form that uses it rejects names with that mark, so change the rules in the component
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. If its name field rejects a symbol or a mark, or its font has no shape for it, every product that uses the design system has the same fault, so test both with the characters the community needs
* [Mark](../writing-systems-and-scripts/mark.md): a symbol that is added to another symbol. A form that rejects marks rejects people's names
* [Normalization](../../programming-terms/text-in-software/normalization.md): rewriting text into one form, so that the same name matches when it was stored in two ways. Ask for it wherever people search for names
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that aims to give every character a number. Adding the characters of a language to it is only the start, because fonts and keyboards still have to follow

</details>

<details>

<summary>To let people use the language on a device: can they type it, or record it? (4)</summary>

* [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean. Ask whether people use one, and test your text fields with it
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when somebody presses a key. Test with the one the community uses, because a symbol that shows well may still be impossible to type
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. Some endangered languages are signed, so plan for video and not only for text
* [Writing system](../writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Indigenous peoples have the right to use their own, so do not ask people to write in another one

</details>

<details>

<summary>To show the language on screen: does the font have a shape for every symbol and mark, are the marks in the right place, and is the spelling right? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when the main one has no shape for a character. Name one that has the symbols and marks the language needs, or each device looks for a font of its own
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. A new character in Unicode does not show until a font has a shape for it, so check your font again when Unicode adds one that the language needs
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Get the list of characters from the community, and check every one
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. Never simplify the spelling so that it fits the font you have
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. It can be in Unicode for years before good fonts and keyboards exist
* [Symbol](../writing-systems-and-scripts/symbol.md): one visual element of a script, such as a letter. Get the full list from the community, and any capitals too, because two capital letters of Haíɫzaqvḷa were missing from Unicode until 2024
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. When a mark sits in the wrong place, find out whether the font or the software is the cause
* [Tofu](../../programming-terms/fonts/tofu.md): the empty box people see when no font on the device or in the product has the shape. The text itself is not damaged, so look for a font and do not ask people to type it again

</details>

<details>

<summary>To work with the community: what does it call its language, and who can help? (3)</summary>

* [Autonym](autonym.md): the name people use for their own language. In a language picker, the menu that changes the language of the page, show it together with the name in the language of the page. A form that asks which languages people know is different: show the name in the language of the page, and ask the community which name that should be
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of data that software reads for dates and the names of languages. People who use a language can supply its data, so tell the community about it, and let them decide
* [SILICON](silicon.md): an initiative at Stanford University for languages that devices do not fully support. Look at its projects when a language has no good font or keyboard. Not every endangered language needs that: Irish has strong digital support

</details>

<details>

<summary>Backlinks: 18 pages that link to Endangered language</summary>

**Language & linguistic terms (7):** [Ethnologue](ethnologue.md) · [Glottolog](glottolog.md) · [L1 speakers (first language)](l1-speakers.md) · [Language](language.md) · [SILICON](silicon.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Writing systems & script terms (6):** [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Mark](../writing-systems-and-scripts/mark.md) · [Script](../writing-systems-and-scripts/script.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md)

**Font terms (1):** [Tofu](../../programming-terms/fonts/tofu.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

**Text encoding & character terms (1):** [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Foundations: [UNESCO International Decade of Indigenous Languages](https://www.unesco.org/en/decades/indigenous-languages)
* Foundations: [First Peoples' Cultural Council: Report on the Status of B.C. First Nations Languages](https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf)
* Foundations: [SILICON: Stanford Initiative on Language Inclusion and Conservation in Old and New Media](https://silicon.stanford.edu/)
* Resource library: [Why is it so hard to type in Indigenous languages? (UBC Magazine)](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)

## Cited sources

1. "A language is in danger when its speakers cease to use it, use it in an increasingly reduced number of communicative domains, and cease to pass it on from one generation to the next" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
2. "Loss of function performed digitally increasingly touches every functional area from day to day communication (texting, email) to commerce, official business, and so on" - Digital Language Death, András Kornai, PLOS ONE, 2013 [https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0077056](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0077056)
3. "Languages that cannot be written digitally are less likely to be written at all" - How Can AI Support Language Digitization and Digital Inclusion?, Stanford HAI and SILICON white paper, February 26, 2026 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
4. "speech or endangered-language communities also refer also to sign language communities" and "No orthography available to the community" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
5. "Language endangerment may be the result of external forces such as military, economic, religious, cultural, or educational subjugation, or it may be caused by internal forces, such as a community’s negative attitude towards its own language" and "Internal pressures often have their source in external ones" and "Many indigenous peoples, associating their disadvantaged social position with their culture, have come to believe that their languages are not worth retaining" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
6. "In the end, it is the speakers, not outsiders, who maintain or abandon languages" and "Still, if communities ask for support to reinforce their threatened languages, language specialists should make their skills available to and work with these ethnolinguistic minorities" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
7. "Languages like Taiwanese Hokkien are digitally unsupported but continue to have tens of millions of speakers" and "some endangered languages (e.g., Irish Gaelic) enjoy substantial digital infrastructure due to state investment" - How Can AI Support Language Digitization and Digital Inclusion?, Stanford HAI and SILICON white paper, February 26, 2026, section 2.1 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
8. "to revitalize, use, develop and transmit to future generations their histories, languages, oral traditions, philosophies, writing systems and literatures, and to designate and retain their own names for communities, places and persons" - United Nations Declaration on the Rights of Indigenous Peoples, Article 13 [https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf](https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf)
9. "to remove colonial anglicizations and reclaim the correct spelling of their name" and "the existing backend systems were unable to accommodate the representation of diacritic marks" and "it was anglicized by Indian agents" and "their increasingly endangered language" and "honour my ancestors and my language by spelling and pronouncing it correctly" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages). Indian agents worked for the government: "The federal government slowly began to change its approach and scale back its paternalistic presence in the lives of First Nation, for example, by withdrawing all Indian agents from reserves" - First Nations in Canada, Government of Canada [https://www.rcaanc-cirnac.gc.ca/eng/1307460755710/1536862806124](https://www.rcaanc-cirnac.gc.ca/eng/1307460755710/1536862806124)
10. "both the creator and the recipient needed to have the same font installed on their device", "they would need a keyboard input system that paired with that same custom font" and "Without these elements in place, the missing characters would be shown as “tofu,” or worse yet, rendered as a random string of meaningless characters" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
11. "ideally the base character should be rendered using the same font as the mark" and "For a given cluster containing a base character, b and a sequence of combining characters c1, c2…, the entire cluster is matched using these steps" and "If all characters in the sequence b + c1 + c2 … are completely supported by the font, select this font for the sequence" - CSS Fonts Module Level 4, W3C, section 5.3 [https://www.w3.org/TR/css-fonts-4/#cluster-matching](https://www.w3.org/TR/css-fonts-4/#cluster-matching)
12. Our own test, 30 December 2026, on a Mac set to English, with `Intl.DateTimeFormat` and `Intl.DisplayNames`. The code: "Description: Heiltsuk" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry). CLDR 49.1 has no file for `hei` [https://github.com/unicode-org/cldr/tree/release-49-1/common/main](https://github.com/unicode-org/cldr/tree/release-49-1/common/main)
13. "Indigenous peoples have the right to maintain, control, protect and develop their cultural heritage, traditional knowledge and traditional cultural expressions" - United Nations Declaration on the Rights of Indigenous Peoples, Article 31 [https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf](https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf)
14. "It is impossible to provide a valid interpretation of absolute numbers, but a small speech community is always at risk" and "none of these factors should be used alone" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
15. "Bella Bella, located on Campbell Island, remains the heart of our territory on the Central Coast of British Columbia" - Heiltsuk Nation [https://www.heiltsuk.ca/index.html](https://www.heiltsuk.ca/index.html). The Nation's site also writes the village's name as "Wáglísla (Bella Bella)"
16. "The language has had its own orthography" and "since the 1970s" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
17. "until version 16.0 of the standard, released in September 2024, two capital letters needed to write Haíɫzaqvḷa remained absent" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
18. "LATIN CAPITAL LETTER LAMBDA", "LATIN CAPITAL LETTER LAMBDA WITH STROKE" and "Latin capital form of 019B (ƛ)" - Proposed Additional Latin Characters for Wakashan and Salishan Languages, Robyn Humchitt, Denis Moyogo Jacquerye and Kevin King, Unicode document L2/23-191, 2023 [https://www.unicode.org/L2/L2023/23191-three-latin-additions.pdf](https://www.unicode.org/L2/L2023/23191-three-latin-additions.pdf)
19. "Through a partnership between Heiltsuk Revitalization, the University of British Columbia, and international type design company, Typotheque" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
20. "the language can now be successfully input into any Unicode compliant system" - Why is it so hard to type in Indigenous languages?, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages). "It is also essential to have a keyboard that supports the new code points to align with the new codes in the font" - Haíɫzaqv Unicode 16.0, Heiltsuk Revitalization [https://heiltsukrevitalization.com/unicode/](https://heiltsukrevitalization.com/unicode/)
