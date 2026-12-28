---
term: Sign language
slug: sign-language
aliases:
  - signed language
keywords:
  - signed language
level: foundational
depth: deep
summary: A sign language is a natural language that uses the hands, arms, face and body instead of the voice.
related:
  - language
  - iso-639
  - endangered-language
  - localization
  - locale
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: Sign Languages (W3C Web Accessibility Initiative)
    url: https://www.w3.org/WAI/media/av/sign-languages/
    type: authority
  - title: World Federation of the Deaf
    url: https://wfdeaf.org/
    type: authority
child_of: language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Sign language

## Definition

A sign language is a natural language that uses the hands, arms, face and body instead of the voice.<sup>1</sup> It grew among the people who use it, which is what "natural" means here.

There is no universal sign language. American Sign Language (ASL) and British Sign Language (BSL) are two different [languages](language.md), and somebody who knows ASL may not understand BSL.<sup>2</sup> When deaf people from different countries meet, they may use International Sign, which some researchers call a [pidgin](pidgin.md).<sup>3</sup> The [World Federation of the Deaf](https://wfdeaf.org/) says that deaf people have the right to choose it for interpreting, but that national sign languages still come first.<sup>4</sup>

A sign language has its own grammar, and it is not a spoken language turned into signs.<sup>5</sup> It is not mime either. Someone who does not know the language usually cannot guess what is being signed, and sentences follow rules.<sup>6</sup> Some linguists compare the parts of a sign, such as the handshape and the movement, to [phonemes](phoneme.md), the smallest sounds that separate one spoken word from another.<sup>7</sup>

You will see both "deaf" and "Deaf". Where people use both, the capital D stands for a shared language and culture, and the small d for hearing loss.<sup>8</sup> The World Federation of the Deaf writes "deaf people",<sup>9</sup> as this page does, and the [National Association of the Deaf](https://nad.org/) in the United States lists "Deaf" among the most accepted terms.<sup>10</sup> Ask people how they describe themselves.

### Why it matters in design systems

If we zoom out to look at the entire [design system](../../design-terms/design-system.md), a language often reaches people as written text, shown with a font. A sign language usually takes another path. Most sign languages are not usually written,<sup>11</sup> although there are ways to do it, such as the SignWriting symbols in [Unicode](../../programming-terms/text-in-software/unicode.md), the shared standard for text on computers.<sup>12</sup> So the content is a film, and the [component](../../design-terms/component.md) that changes is the video player. Fonts still matter for the captions and labels around the film. This helps a team decide which films to make and what the player has to offer, when a product has video or live conversation.

People first have to find the film. The design system of the NHS, the health service in England, has an icon that helps people who use British Sign Language (BSL) recognise that information is available in it, for example on the small preview picture of a video.<sup>13</sup> The icon comes with words, and "British Sign Language" is spelled out.<sup>14</sup>

Then the player has to show it. Guidance from the [W3C](https://www.w3.org/), the organization that develops web standards, [asks for a control](https://www.w3.org/TR/media-accessibility-reqs/) to turn the signing on and off, and a way to choose when a video is signed in more than one sign language.<sup>15</sup> The layout needs room for the signer. Some people want signing and captions together,<sup>16</sup> so neither can cover the other. The captions cannot replace the signer, because captions are in a written language, which is often a [second language](l2-speakers.md) for people who sign.<sup>17</sup> In a video call, a deaf person may need to see the interpreter and the speaker at the same time, and to make the signer's window larger.<sup>18</sup>

In a new country, the sign language can change even when the written language stays the same. English captions can serve both the United States and the United Kingdom, but American Sign Language (ASL) and BSL are two languages. [Localization](../../programming-terms/internationalization-and-localization/localization.md), adapting a product to a language and a place, then needs a film for each one. In the code, each film gets its own [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), a short code that says which language it is in: `ase` for ASL and `bfi` for BSL,<sup>19</sup> both from the standard [ISO 639-3](iso-639.md). The code `en-GB`, for English in the United Kingdom, does not say which sign language a person uses.

### Do and don't

| Do | Don't |
| --- | --- |
| Plan sign language for the videos that matter most, such as health and safety. WCAG 2.2, the W3C standard for web [accessibility](../../design-terms/design-systems/accessibility.md), requires it only at Level AAA, the strictest, for recorded video with sound.<sup>20</sup> | Use a policy that does not ask for it as a reason to skip it. Most policies do not ask for it.<sup>21</sup> |
| Add captions as well as sign language. WCAG 2.2 requires captions at Level A for recorded video with sound, unless it only repeats text on the page and says so,<sup>22</sup> and at Level AA for live video.<sup>23</sup> | Publish the video first and leave the captions for later. |
| Say which sign language a film is in, as in "Watch in British Sign Language (BSL)". | Offer "sign language" as if there were only one. |
| Keep the signer large, well lit and in clear contrast with the background. | Put captions, buttons or a logo on top of the signer. |
| Work with deaf people and qualified sign language interpreters on the film: which sign language it uses,<sup>24</sup> how the message is signed,<sup>25</sup> and whether people can follow the signer in the video player.<sup>26</sup> | Replace the person who signs with a signing avatar, a computer-made figure. One narrow case may be acceptable. In 2018, the World Federation of the Deaf and the interpreters' association [WASLI](https://wasli.org/) said avatars might be used for recorded customer information that does not change, such as check-in instructions, if deaf people help to check the signing.<sup>27</sup> |

### Common mistake

Treating captions as sign language access. Some deaf people who sign do not read a written language well, especially at the speed of captions.<sup>28</sup> Signing does not replace captions either, because not everyone who is deaf knows a sign language.<sup>29</sup> Plan them as two separate pieces of work.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To plan for people who sign: is text enough? (4)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, requires captions at Level A for recorded video with sound, and signing only at Level AAA, so signing has to be your own decision
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a video player. Leave a place for the signer that captions, buttons and logos do not cover
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Plan the signer and the captions in its video player from the start, because some people want both together
* [L2 speakers](l2-speakers.md): the people who learned a language after their first. A written language is often the second one for people who sign, so captions do not replace signing

</details>

<details>

<summary>To label and list a sign language: which code and which name does it have? (2)</summary>

* [ISO 639](iso-639.md): the standard for language codes. Its three-letter set, ISO 639-3, has codes for sign languages too, such as `ase` for American Sign Language
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language some content is in. It works for signed video as well as text, so label a film in British Sign Language with `bfi`

</details>

<details>

<summary>To adapt a video for other places: does each sign language need its own film? (2)</summary>

* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place. `en-GB` says that a text is in English as used in the United Kingdom. It does not say which sign language a person uses, so let people choose the film
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. Budget a film for each sign language you support: American and British Sign Language are two languages, so one film cannot serve both

</details>

<details>

<summary>To understand how signing works: what are signs made of, can they be written, and how do sign languages meet? (3)</summary>

* [Phoneme](phoneme.md): the smallest sound that tells one word from another. Some linguists compare the parts of a sign, such as the handshape, to phonemes, so keep the signer large and clear enough to see them
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. Some researchers use the word for International Sign, which deaf people from different countries may use when they meet. The World Federation of the Deaf says that national sign languages still come before International Sign
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It has symbols for writing signs, called SignWriting, but most sign languages are not usually written, so do not count on written signs

</details>

<details>

<summary>Backlinks: 7 pages that link to Sign language</summary>

**Language & linguistic terms (5):** [Endangered language](endangered-language.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language](language.md) · [Phoneme](phoneme.md)

**Design systems (1):** [Accessibility](../../design-terms/design-systems/accessibility.md)

**Internationalization & localization terms (1):** [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md)

</details>

### Further learning

* Foundations: [Sign Languages (W3C Web Accessibility Initiative)](https://www.w3.org/WAI/media/av/sign-languages/)
* Foundations: [World Federation of the Deaf](https://wfdeaf.org/)

## Cited sources

1. "Sign languages use hand and arm movements, facial expressions, and body positions to convey meaning." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
2. "British Sign Language (BSL) is a different language from ASL, and Americans who know ASL may not understand BSL." and "There is no universal sign language." - What Is American Sign Language (ASL)?, NIDCD [https://www.nidcd.nih.gov/health/american-sign-language](https://www.nidcd.nih.gov/health/american-sign-language)
3. "The small number of empirical studies published to date variously call IS a pidgin" - Introduction: To International Sign or not to International Sign?, Rachel Rosenstock and Jemina Napier, International Sign: Linguistic, Usage, and Status Issues, Gallaudet University Press [https://ssl.gallaudet.edu/gupress/excerpts/ISIGN.pdf](https://ssl.gallaudet.edu/gupress/excerpts/ISIGN.pdf)
4. "The right of deaf people to use IS interpreting services must be considered on an individual basis according to the preferences of the deaf person" and "it cannot replace the primacy of the national sign languages in the lives of deaf people" - Position Paper on the right of deaf people to choose and access International Sign interpretation services, World Federation of the Deaf, 24 March 2025 [https://wfdeaf.org/wp-content/uploads/Position-Paper-on-the-right-of-deaf-people-to-choose-and-access-International-Sign-interpretation-services.pdf](https://wfdeaf.org/wp-content/uploads/Position-Paper-on-the-right-of-deaf-people-to-choose-and-access-International-Sign-interpretation-services.pdf)
5. "sign languages are full-fledged natural languages, structurally independent from the spoken languages with which they co-exist" - WFD Statement on Standardized Sign Language, World Federation of the Deaf, 2014 [https://wfdeaf.org/wp-content/uploads/WFD-Statement-on-Standardization-of-Sign-Languages-FINAL-20-MAY-2014.pdf](https://wfdeaf.org/wp-content/uploads/WFD-Statement-on-Standardization-of-Sign-Languages-FINAL-20-MAY-2014.pdf)
6. "one very important feature of a pantomime is transparency. We are usually able to guess what is going on without anyone translating it for us. Sign languages are not so generous" and "unlike pantomime improvised on the spot, sign languages have quite complex rules for forming sentences" - Sign language mythbusters, Surrey Morphology Group, University of Surrey, 2021 [https://morph.surrey.ac.uk/index.php/2021/05/12/sign-language-mythbusters/](https://morph.surrey.ac.uk/index.php/2021/05/12/sign-language-mythbusters/)
7. "Stokoe’s suggestion was that the major units of signs are comparable to phonemes" - Sign language phonology: theoretical perspectives, Harry van der Hulst and Els van der Kooij [https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf](https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf)
8. "Use of a lowercase d in “deaf” refers to audiological disability" and "“Deaf” is built more on a linguistic and cultural identity" - Fast Facts About Deaf Culture, Wesleyan University [https://www.wesleyan.edu/about/news/2023/06/fast-facts-about-deaf-culture.html](https://www.wesleyan.edu/about/news/2023/06/fast-facts-about-deaf-culture.html)
9. "The preferred term is “deaf” or “deaf people”." - Frequently asked questions, World Federation of the Deaf [https://wfdeaf.org/contact/faqs/](https://wfdeaf.org/contact/faqs/)
10. "the most commonly accepted terms have come to be Deaf, DeafBlind, DeafDisabled, Hard of Hearing, and Late-Deafened" and "How people identify themselves is personal" - Community and Culture: Frequently Asked Questions, National Association of the Deaf [https://nad.org/?p=4373](https://nad.org/?p=4373)
11. "around the world have tended to maintain an “oral,” unwritten status" - Writing Signed Languages: What For? What Form?, Donald A. Grushkin, American Annals of the Deaf, 2017 [https://slla.lab.uconn.edu/wp-content/uploads/sites/1793/2017/06/Grushkin_2017.pdf](https://slla.lab.uconn.edu/wp-content/uploads/sites/1793/2017/06/Grushkin_2017.pdf)
12. "a notational system developed in 1974 by Valerie Sutton and used for the transcription of many sign languages" - The Unicode Standard, Version 18.0, Chapter 21: Notational Systems [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-21/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-21/)
13. "helps BSL users recognise that information is available in BSL" and "in video thumbnails" - Find British Sign Language content, NHS digital service manual, updated September 2025 [https://service-manual.nhs.uk/design-system/patterns/find-bsl-content](https://service-manual.nhs.uk/design-system/patterns/find-bsl-content)
14. "Do not use the icon on its own without content to explain what it is." and "without spelling out the abbreviation" - Find British Sign Language content, NHS digital service manual, updated September 2025 [https://service-manual.nhs.uk/design-system/patterns/find-bsl-content](https://service-manual.nhs.uk/design-system/patterns/find-bsl-content)
15. "Support multiple sign-language tracks in several sign languages." and "Support the interactive activation/deactivation of a sign-language track by the user." - Media Accessibility User Requirements, W3C [https://www.w3.org/TR/media-accessibility-reqs/](https://www.w3.org/TR/media-accessibility-reqs/)
16. "Some people will want to have sign language and captions at the same time." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
17. "Written text, such as that found in captions, is often a second language" - Understanding SC 1.2.6: Sign Language (Prerecorded), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html](https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html)
18. "both a sign language interpreter and the person speaking (whose speech is being interpreted) are simultaneously visible" and "A user should have the ability to change the size of the window especially for sign language interpreters, certified deaf interpreters, and signing people." - RTC Accessibility User Requirements, W3C [https://www.w3.org/TR/raur/](https://www.w3.org/TR/raur/)
19. "Subtag: ase Description: American Sign Language" and "Subtag: bfi Description: British Sign Language" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
20. "Sign language interpretation is provided for all prerecorded audio content in synchronized media" - Success Criterion 1.2.6 Sign Language (Prerecorded) (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#sign-language-prerecorded](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#sign-language-prerecorded)
21. "Sign language is not required in most web accessibility policies." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
22. "Captions are provided for all prerecorded audio content in synchronized media" and "except when the media is a media alternative for text and is clearly labeled as such" - Success Criterion 1.2.2 Captions (Prerecorded) (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-prerecorded](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-prerecorded)
23. "Captions are provided for all live audio content in synchronized media" - Success Criterion 1.2.4 Captions (Live) (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-live](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-live)
24. "the author has to decide which sign language to include. Usually the sign language of the primary audience would be used." - Technique G54: Including a sign language interpreter in the video stream, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/general/G54](https://www.w3.org/WAI/WCAG22/Techniques/general/G54)
25. "it is important for sign language work to be done with leadership of deaf native sign language users" - WFD and WASLI Statement on Use of Signing Avatars, 2018 [https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf](https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf)
26. "Viewers need to be able to clearly see all movements and facial expressions" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
27. "avatars might be used for pre-recorded static customer information, for example, in hotels or train stations where instructions might be given about where to check in or queue up" and "This is acceptable as long as deaf people have been involved in advising on the appropriateness of the signed sentences" - WFD and WASLI Statement on Use of Signing Avatars, 2018 [https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf](https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf)
28. "Some do not read or understand written language well" and "especially at the speed of most captions" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
29. "Not everyone who is Deaf knows sign language" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
