---
term: Endangered language
slug: endangered-language
aliases: []
level: foundational
depth: deep
summary: "An endangered language is a language at risk of falling out of use, as its community uses it in fewer places or passes it on to fewer children."
related:
  - unesco-endangerment-scale
  - l1-speakers
  - unesco-atlas-of-the-worlds-languages-in-danger
  - dialect
  - language
  - silicon
status: voice-passed
updated: 2026-12-28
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

An endangered language is a language at risk of falling out of use, as its community uses it in fewer places or passes it on to fewer children.<sup>1</sup>

One example is a [language](language.md) that only grandparents now speak, and that is no longer used at school or at work. The cause may be pressure from outside, such as military, economic, religious, cultural or educational force. It may also come from inside the community, often as a result of that outside pressure.<sup>2</sup>

Endangered does not mean finished. Many communities are working to keep their languages in use, and it is the speakers who decide what happens to a language, not outsiders.<sup>3</sup> [UNESCO](https://www.unesco.org/en)'s [endangerment scale](unesco-endangerment-scale.md) gives names to the levels of risk.

### Why it matters in design systems

Many products ask people for their name, and a name can come from an endangered language, a language at risk of falling out of use. In a [design system](../../design-terms/design-system.md), such a language matters most to two parts: the form fields that have to accept its symbols, and the fonts that have to show them. Planning for one helps a team decide what a field accepts, and which font to use when the main one has no shape for a symbol.

Take the form field for a person's name. A form that rejects one symbol, or one [mark](../writing-systems-and-scripts/mark.md) that is added to a symbol, rejects the name. When a name has a mark that the field rejects, the team has to change the rules of the field, so that every form that uses this [component](../../design-terms/component.md) can accept the name. The systems that store the name have to hold the marks too. In 2021, a member of the [Heiltsuk (Haíɫzaqv) Nation](https://www.heiltsuk.ca/index.html) asked provincial and federal agencies in Canada to restore the correct spelling of their name on identity documents, and was told that the existing systems could not hold the marks.<sup>4</sup> Under the [United Nations Declaration on the Rights of Indigenous Peoples](https://social.desa.un.org/issues/indigenous-peoples/united-nations-declaration-on-the-rights-of-indigenous-peoples), Indigenous peoples have the right to use and pass on their own writing systems, and to keep their own names for communities, places and people.<sup>5</sup>

Then the product has to show the name. Software stores text as [characters](../../programming-terms/text-in-software/character.md). What a reader counts as one unit of writing can be stored as one character, or as several, such as a Latin letter followed by one or more marks. A [font](../../programming-terms/fonts/font.md) needs at least one shape for each character, and the characters it has shapes for are its [font coverage](../../programming-terms/fonts/font-coverage.md). When the main font has no shape for one, the software looks for another font that does, called a [fallback font](../../programming-terms/fonts/fallback-font.md). If it finds none, people often see an empty box, called [tofu](../../programming-terms/fonts/tofu.md). So the team checks its main font against every character the language needs, and names a fallback font for the ones that are missing.

Not everything is in the team's hands. Sending a message to your family in your own language takes more than knowing the language. The device has to hold its characters, show them and let you type them. Every symbol that the language uses in its [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing the language, has to be writable in [Unicode](../../programming-terms/text-in-software/unicode.md), the shared list of characters that software uses. If a symbol is missing from Unicode, people may need a special font, and a keyboard made for that font. On a device without the font, people can see an empty box or random characters in place of the symbol,<sup>6</sup> so a name that has the symbol may look wrong in a form.

Adding a [script](../writing-systems-and-scripts/script.md) or a character to Unicode is only the beginning of the work, because fonts and keyboards still have to follow.<sup>7</sup> To type the characters, people need a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) with the right keys, or an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md), software that turns what they type into the characters they mean.

Some endangered languages are [signed](sign-language.md), and some are not written.<sup>8</sup> Video matters for signed languages, and audio or video for languages that are not written. Other endangered languages already have strong digital support, such as Irish.<sup>9</sup> Languages that common devices and apps do not fully support are called digitally disadvantaged.<sup>10</sup> [SILICON](silicon.md), an initiative at [Stanford University](https://www.stanford.edu/), works on support for them.<sup>11</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Ask the community of an endangered language, or the organization it has chosen, about spelling, names and which characters are needed. | Decide the spelling, or simplify it so that it fits the font you have. |
| Test with the keyboard the community uses. Type the text, save it, search for it and read it on another device. | Say that a language is supported because Unicode has its characters, or because they look right in a design file. |
| Agree with the community on how you may use its words, stories and recordings. The United Nations declaration says that Indigenous peoples have the right to control their cultural heritage.<sup>12</sup> | Copy a word list or a recording into a product without asking. |
| In a language picker, show two names for an endangered language: its [autonym](autonym.md), which is the name its own community uses, and its name in the language of the page. | Show only a name that outsiders gave it. |

### Common mistake

Deciding from the number of speakers that a language is not worth supporting. UNESCO's expert group wrote in 2003 that no number can be read on its own, although a small community is always at risk.<sup>13</sup> Look also at whether people use the language and pass it on. Ask what the community wants to do in its language, and whether your product stops them.

### Example

Haíɫzaqvḷa is the language of the Heiltsuk (Haíɫzaqv) Nation, whose territory is on the Central Coast of British Columbia, with Wáglísla (Bella Bella) at its heart.<sup>14</sup> It has had its own orthography since the 1970s.<sup>15</sup> But until September 2024, two capital letters that the language needs were missing from Unicode.<sup>16</sup>

[Heiltsuk Revitalization](https://heiltsukrevitalization.com/), the [University of British Columbia](https://www.ubc.ca/) and the type design company [Typotheque](https://www.typotheque.com/) worked together to add them.<sup>17</sup> Software that follows Unicode can now store and exchange the two letters. To type and see them, people also need an updated keyboard and font.<sup>18</sup>

So when people cannot see or type a symbol or a mark, check Unicode first, then the font, then the keyboard.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To understand the level of risk: are children still learning the language? (3)</summary>

* [L1 speakers](l1-speakers.md): the people who learned a language first, as children. When there are no new ones, the language is no longer passed on at home
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work from 2010 that gives about 2,500 languages a level of risk. Look for a newer source as well, because a language can have changed since then
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels, from safe to extinct. A level says how far a language is still passed on, and not whether it deserves support

</details>

<details>

<summary>To get the language onto a device: can people write it, or record it? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. What a reader counts as one unit of writing can be stored as one character, or as several, such as a Latin letter followed by marks, so check that a form accepts both
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a name field. If it rejects a mark, every form that uses it rejects the name, so change the rules in the component
* [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean. Ask whether people use one, and test your text fields with it
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when somebody presses a key. Test with the one the community uses, because a symbol that shows well may still be impossible to type
* [Mark](../writing-systems-and-scripts/mark.md): a symbol that is added to another symbol. A form that rejects marks rejects people's names
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. Some endangered languages are signed, so plan for video and not only for text
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. Adding the characters of a language to it is only the start, because fonts and keyboards still have to follow

</details>

<details>

<summary>To show the language on screen: does the font have a shape for every symbol and mark, and is the spelling right? (7)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. If its name field rejects a symbol or a mark, or its font has no shape for it, every product that uses the system has the same fault, so test both with the characters the community needs
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when the main one has no shape for a character. Name one that has the symbols and marks the language needs, or each device looks for a font of its own
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. When people cannot see or type a symbol or a mark, check Unicode first, then the font, then the keyboard
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Get the list of characters from the community, and check every one
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. Never simplify the spelling so that it fits the font you have
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. It can be in Unicode for years before good fonts and keyboards exist
* [Tofu](../../programming-terms/fonts/tofu.md): the empty box people see when no font has the shape. The text itself is not damaged, so look for a font and do not ask people to type it again

</details>

<details>

<summary>To work with the community: what does it call its language, and who can help? (2)</summary>

* [Autonym](autonym.md): the name people use for their own language. Show it in a language picker, together with the name in the language of the page
* [SILICON](silicon.md): an initiative at Stanford University for languages that devices do not fully support. Look at its projects when a language has no good font or keyboard. Not every endangered language needs that: Irish has strong digital support

</details>

<details>

<summary>Backlinks: 11 pages that link to Endangered language</summary>

**Language & linguistic terms (5):** [L1 speakers](l1-speakers.md) · [Language](language.md) · [SILICON](silicon.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Writing systems & script terms (6):** [Canadian Aboriginal Syllabics script](../writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Mark](../writing-systems-and-scripts/mark.md) · [Script](../writing-systems-and-scripts/script.md) · [Syloti Nagri script](../writing-systems-and-scripts/syloti-nagri.md) · [Wancho script](../writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../writing-systems-and-scripts/warang-citi.md)

</details>

### Further learning

* Foundations: [UNESCO International Decade of Indigenous Languages](https://www.unesco.org/en/decades/indigenous-languages)
* Foundations: [First Peoples' Cultural Council: Report on the Status of B.C. First Nations Languages](https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf)
* Foundations: [SILICON: Stanford Initiative on Language Inclusion and Conservation in Old and New Media](https://silicon.stanford.edu/)
* Resource library: [Why is it so hard to type in Indigenous languages? (UBC Magazine)](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)

## Cited sources

1. "A language is in danger when its speakers cease to use it, use it in an increasingly reduced number of communicative domains, and cease to pass it on from one generation to the next" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
2. "Language endangerment may be the result of external forces such as military, economic, religious, cultural, or educational subjugation, or it may be caused by internal forces, such as a community’s negative attitude towards its own language" and "Internal pressures often have their source in external ones" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
3. "In the end, it is the speakers, not outsiders, who maintain or abandon languages" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
4. "reclaim the correct spelling of their name" and "the existing backend systems were unable to accommodate the representation of diacritic marks" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
5. "to revitalize, use, develop and transmit to future generations their histories, languages, oral traditions, philosophies, writing systems and literatures, and to designate and retain their own names for communities, places and persons" - United Nations Declaration on the Rights of Indigenous Peoples, Article 13 [https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf](https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf)
6. "both the creator and the recipient needed to have the same font installed on their device", "they would need a keyboard input system that paired with that same custom font" and "Without these elements in place, the missing characters would be shown as “tofu,” or worse yet, rendered as a random string of meaningless characters" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
7. "While the script’s inclusion in Unicode is a significant step, it is only the beginning of a longer journey" - Script Encoding and Cultural Identity: Navigating Digital Exclusion, Maroua Bezzaoui, The Unicode Blog, October 29, 2024 [https://blog.unicode.org/2024/10/script-encoding-and-cultural-identity.html](https://blog.unicode.org/2024/10/script-encoding-and-cultural-identity.html)
8. "speech or endangered-language communities also refer also to sign language communities" and "No orthography available to the community" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
9. "Languages like Taiwanese Hokkien are digitally unsupported" and "some endangered languages (e.g., Irish Gaelic) enjoy substantial digital infrastructure due to state investment" - How Can AI Support Language Digitization and Digital Inclusion?, white paper, Stanford Institute for Human-Centered AI (HAI) and SILICON, February 26, 2026 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
10. "unsupported across mainstream devices, operating systems, browsers, and applications" - How Can AI Support Language Digitization and Digital Inclusion?, white paper, Stanford Institute for Human-Centered AI (HAI) and SILICON, February 26, 2026 [https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf](https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf)
11. "aiming to promote and sustain Digitally Disadvantaged Languages" - SILICON Joins as Supporting Member of the Unicode Consortium, The Unicode Blog, May 2, 2024 [https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html](https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html)
12. "Indigenous peoples have the right to maintain, control, protect and develop their cultural heritage, traditional knowledge and traditional cultural expressions" - United Nations Declaration on the Rights of Indigenous Peoples, Article 31 [https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf](https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf)
13. "It is impossible to provide a valid interpretation of absolute numbers, but a small speech community is always at risk" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
14. "Bella Bella, located on Campbell Island, remains the heart of our territory on the Central Coast of British Columbia" - Heiltsuk Nation [https://www.heiltsuk.ca/index.html](https://www.heiltsuk.ca/index.html). The Nation's site also writes the village's name as "Wáglísla (Bella Bella)"
15. "The language has had its own orthography" and "since the 1970s" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
16. "until version 16.0 of the standard, released in September 2024, two capital letters needed to write Haíɫzaqvḷa remained absent" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
17. "Through a partnership between Heiltsuk Revitalization, the University of British Columbia, and international type design company, Typotheque" - Why is it so hard to type in Indigenous languages?, Mark Turin and N̓a̓ṇ̓gáinúx̌v - Robyn Humchitt, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages)
18. "the language can now be successfully input into any Unicode compliant system" - Why is it so hard to type in Indigenous languages?, UBC Magazine, January 3, 2025 [https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages](https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages). "It is also essential to have a keyboard that supports the new code points to align with the new codes in the font" - Haíɫzaqv Unicode 16.0, Heiltsuk Revitalization [https://heiltsukrevitalization.com/unicode/](https://heiltsukrevitalization.com/unicode/)
