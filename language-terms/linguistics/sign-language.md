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

A sign language is a natural language that uses the hands, arms, face and body instead of the voice.<sup>1</sup> It grew among the people who use it, which is what "natural" means here. Many deaf people have a sign language as their [first language](l1-speakers.md).<sup>2</sup> Most sign languages are not usually [written](../writing-systems-and-scripts/writing-system.md).<sup>3</sup>

There is no universal sign language. The [World Federation of the Deaf](https://wfdeaf.org/) says that there are more than 200 national sign languages.<sup>4</sup> American Sign Language (ASL) and British Sign Language (BSL) are two different [languages](language.md), and somebody who knows ASL may not understand BSL.<sup>5</sup> When deaf people from different countries meet, they may use International Sign, which some researchers call a [pidgin](pidgin.md).<sup>6</sup> The World Federation of the Deaf says that deaf people have the right to choose it for interpreting, but that national sign languages stay the most important ones in their lives.<sup>7</sup>

A sign language has its own grammar, and it is not a spoken language turned into signs.<sup>8</sup> It is not mime either. Someone who does not know the language usually cannot guess what is being signed, and sentences follow rules.<sup>9</sup> Some linguists compare the parts of a sign, such as the handshape and the movement, to [phonemes](phoneme.md), the smallest sounds that separate one spoken word from another.<sup>10</sup>

You will see both "deaf" and "Deaf". Where people use both, the capital D stands for a shared language and culture, and the small d for hearing loss.<sup>11</sup> The World Federation of the Deaf writes "deaf people",<sup>12</sup> as this page does, and the [National Association of the Deaf](https://nad.org/) in the United States lists "Deaf" among the most accepted terms.<sup>13</sup> Ask people how they describe themselves.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a sign language is part of language support (the work that lets people use a product in their own language), and is related to the content, the [components](../../design-terms/component.md) and [accessibility](../../design-terms/design-systems/accessibility.md). It matters because you can translate every word on your site and still leave out people who need a video of somebody signing. So your team has to decide how people find that video, for example with an icon, and where the signer appears on the screen, so that nothing covers the signer.

People have to find the video before they can watch it. The NHS, the health service in England, has [an icon for this](https://service-manual.nhs.uk/design-system/patterns/find-bsl-content) in its design system. The icon shows when information is available in British Sign Language (BSL), for example on a video.<sup>14</sup>

To add the signing, you can make the signer part of the picture of the video.<sup>15</sup> Or you can add a second video that plays in time with the first, and then people may be able to make the signer larger.<sup>16</sup> Either way, the signer takes up room on the screen, and some people want captions at the same time.<sup>17</sup> So the signer needs a place that captions and buttons do not cover. When the signer is part of the picture, the person who edits the video chooses that place,<sup>18</sup> and the video player, the component that plays the video, has to show its captions and buttons somewhere else. When the signing is a second video, the player needs a place for the second video. Then people can see the signer and the captions together, with nothing on top of the movements and facial expressions that they need to see clearly.<sup>19</sup>

Then check two more things, in the video player and, if your product has video calls, in the tool for them:

* **Give people control:** Let them turn the signing on and off, and choose a sign language when there is more than one. The [W3C](https://www.w3.org/) develops web standards, and it asks for both in its [guidance from 2015](https://www.w3.org/TR/media-accessibility-reqs/).<sup>20</sup>
* **Show two people in a video call:** A deaf person may need to see the interpreter and the speaker together. They may also need to make the interpreter larger.<sup>21</sup>

One signed video may not be enough. The same English captions can work in the US and the UK, but American Sign Language (ASL) and BSL are two languages. So if you serve both countries, plan a video for each as part of your [localization](../../programming-terms/internationalization-and-localization/localization.md). In the code, label each video with the [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) of its sign language, which is `ase` for ASL and `bfi` for BSL.<sup>22</sup> Do not use the tag for English. The codes `ase` and `bfi` come from the standard [ISO 639-3](iso-639.md).<sup>23</sup>

If you are adding a written language too, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements). Those steps start from the [script](../writing-systems-and-scripts/script.md), so they do not fit a sign language that is not written.

### Do and don't

| Do | Don't |
| --- | --- |
| Plan sign language for the videos that matter most, such as health and safety. WCAG 2.2, the W3C standard for web accessibility, requires it only at Level AAA, the strictest, for recorded video with sound.<sup>24</sup> | Use a policy that does not ask for it as a reason to skip it. Most web accessibility policies do not require it.<sup>25</sup> |
| Add captions as well as sign language. WCAG 2.2 requires captions at Level A for recorded video with sound, unless the video only repeats text and a label says so,<sup>26</sup> and at Level AA for live video.<sup>27</sup> | Publish the video first and leave the captions for later. |
| Say in words which sign language a video is in, even when you show an icon too, as in "Watch in British Sign Language (BSL)".<sup>28</sup> | Offer "sign language" as if there were only one. |
| Keep the signer large, well lit and in clear contrast with the background. | Put captions, buttons or a logo on top of the signer. |
| Work with deaf people<sup>29</sup> and qualified sign language interpreters on the video. Decide which sign language it uses,<sup>30</sup> and check that people can clearly see all movements and facial expressions.<sup>31</sup> | Replace the person who signs with a signing avatar, a computer-made figure. In 2018, the World Federation of the Deaf and the interpreters' association [WASLI](https://wasli.org/) warned against this. They accept avatars only for recorded customer information that does not change, such as check-in instructions, and only if deaf people have helped to check the signing.<sup>32</sup> |

### Common mistake

Treating captions as sign language access. Captions are in a written language, which is often a [second language](l2-speakers.md) for people who sign.<sup>33</sup> Some deaf people who sign do not read a written language well, especially at the speed of captions.<sup>34</sup> Signing does not replace captions either, because not everyone who is deaf knows a sign language.<sup>35</sup> Plan them as two separate pieces of work.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To plan for people who sign: is text enough? (5)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, requires captions at Level A for recorded video with sound, and signing only at Level AAA, so signing is often your own decision
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a video player. Keep captions, buttons and logos off the signer
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Plan the signer and the captions in its video player from the start, because some people want both together
* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first. For many deaf people that language is a sign language, so do not assume that the written language of the country is their first language
* [L2 speakers (second language)](l2-speakers.md): the people who learned a language after their first. A written language is often the second one for people who sign, so captions do not replace signing

</details>

<details>

<summary>To label and list a sign language: which code and which name does it have? (2)</summary>

* [ISO 639](iso-639.md): the standard for language codes. Its three-letter set, ISO 639-3, has codes for sign languages too, such as `ase` for American Sign Language
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language some content is in. It works for signed video as well as text, so label a video in British Sign Language with `bfi`, and not with the tag for English

</details>

<details>

<summary>To adapt a video for other places: does each sign language need its own video? (2)</summary>

* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that names a language and often a place, so that software can use the right dates and numbers. `en-GB` does not say which sign language a person uses, so let people choose the video
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. Budget a video for each sign language you support: American and British Sign Language are two languages, so one video cannot serve both

</details>

<details>

<summary>To understand how signing works: what are signs made of, can they be written, and how do sign languages meet? (5)</summary>

* [Phoneme](phoneme.md): the smallest sound that tells one word from another. Some linguists compare the parts of a sign, such as the handshape, to phonemes, so keep the signer large and clear enough to see them
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. Some researchers use the word for International Sign, which deaf people from different countries may use when they meet. The World Federation of the Deaf says that national sign languages stay the most important ones in the lives of deaf people
* [Script](../writing-systems-and-scripts/script.md): a set of symbols and marks for writing. The steps for adding a written language start by finding its script, so they do not fit a sign language that is not written
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that aims to give every character a number. It has symbols for writing signs, called SignWriting, but most sign languages are not usually written, so do not count on written signs
* [Writing system](../writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. Most sign languages are not usually written, so plan for video, and not only for text

</details>

<details>

<summary>Backlinks: 12 pages that link to Sign language</summary>

**Language & linguistic terms (10):** [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [ISO 639](iso-639.md) · [L1 speakers (first language)](l1-speakers.md) · [L2 speakers (second language)](l2-speakers.md) · [Language](language.md) · [Phoneme](phoneme.md) · [Pidgin](pidgin.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Design systems (1):** [Accessibility](../../design-terms/design-systems/accessibility.md)

**Internationalization & localization terms (1):** [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md)

</details>

### Further learning

* Foundations: [Sign Languages (W3C Web Accessibility Initiative)](https://www.w3.org/WAI/media/av/sign-languages/)
* Foundations: [World Federation of the Deaf](https://wfdeaf.org/)

## Cited sources

1. "Sign languages use hand and arm movements, facial expressions, and body positions to convey meaning." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
2. "Sign language is the native language of many people who are Deaf." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
3. "around the world have tended to maintain an “oral,” unwritten status" - Writing Signed Languages: What For? What Form?, Donald A. Grushkin, American Annals of the Deaf, 2017 [https://slla.lab.uconn.edu/wp-content/uploads/sites/1793/2017/06/Grushkin_2017.pdf](https://slla.lab.uconn.edu/wp-content/uploads/sites/1793/2017/06/Grushkin_2017.pdf)
4. "There are 200+ national sign languages all over the world" - Frequently asked questions, World Federation of the Deaf [https://wfdeaf.org/contact/faqs/](https://wfdeaf.org/contact/faqs/)
5. "British Sign Language (BSL) is a different language from ASL, and Americans who know ASL may not understand BSL." and "There is no universal sign language." - What Is American Sign Language (ASL)?, NIDCD [https://www.nidcd.nih.gov/health/american-sign-language](https://www.nidcd.nih.gov/health/american-sign-language)
6. "The small number of empirical studies published to date variously call IS a pidgin" - Introduction: To International Sign or not to International Sign?, Rachel Rosenstock and Jemina Napier, International Sign: Linguistic, Usage, and Status Issues, Gallaudet University Press [https://ssl.gallaudet.edu/gupress/excerpts/ISIGN.pdf](https://ssl.gallaudet.edu/gupress/excerpts/ISIGN.pdf)
7. "The right of deaf people to use IS interpreting services must be considered on an individual basis according to the preferences of the deaf person" and "it cannot replace the primacy of the national sign languages in the lives of deaf people" - Position Paper on the right of deaf people to choose and access International Sign interpretation services, World Federation of the Deaf, 24 March 2025 [https://wfdeaf.org/wp-content/uploads/Position-Paper-on-the-right-of-deaf-people-to-choose-and-access-International-Sign-interpretation-services.pdf](https://wfdeaf.org/wp-content/uploads/Position-Paper-on-the-right-of-deaf-people-to-choose-and-access-International-Sign-interpretation-services.pdf)
8. "sign languages are full-fledged natural languages, structurally independent from the spoken languages with which they co-exist" - WFD Statement on Standardized Sign Language, World Federation of the Deaf, 2014 [https://wfdeaf.org/wp-content/uploads/WFD-Statement-on-Standardization-of-Sign-Languages-FINAL-20-MAY-2014.pdf](https://wfdeaf.org/wp-content/uploads/WFD-Statement-on-Standardization-of-Sign-Languages-FINAL-20-MAY-2014.pdf)
9. "one very important feature of a pantomime is transparency. We are usually able to guess what is going on without anyone translating it for us. Sign languages are not so generous" and "unlike pantomime improvised on the spot, sign languages have quite complex rules for forming sentences" - Sign language mythbusters, Surrey Morphology Group, University of Surrey, 2021 [https://morph.surrey.ac.uk/index.php/2021/05/12/sign-language-mythbusters/](https://morph.surrey.ac.uk/index.php/2021/05/12/sign-language-mythbusters/)
10. "Stokoe’s suggestion was that the major units of signs are comparable to phonemes" - Sign language phonology: theoretical perspectives, Harry van der Hulst and Els van der Kooij [https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf](https://harry-van-der-hulst.uconn.edu/wp-content/uploads/sites/1733/2021/04/169-Sign-language-phonology.pdf)
11. "Use of a lowercase d in “deaf” refers to audiological disability" and "“Deaf” is built more on a linguistic and cultural identity" - Fast Facts About Deaf Culture, Wesleyan University [https://www.wesleyan.edu/about/news/2023/06/fast-facts-about-deaf-culture.html](https://www.wesleyan.edu/about/news/2023/06/fast-facts-about-deaf-culture.html)
12. "The preferred term is “deaf” or “deaf people”." - Frequently asked questions, World Federation of the Deaf [https://wfdeaf.org/contact/faqs/](https://wfdeaf.org/contact/faqs/)
13. "the most commonly accepted terms have come to be Deaf, DeafBlind, DeafDisabled, Hard of Hearing, and Late-Deafened" and "How people identify themselves is personal" - Community and Culture: Frequently Asked Questions, National Association of the Deaf [https://nad.org/?p=4373](https://nad.org/?p=4373)
14. "helps BSL users recognise that information is available in BSL" and "in video thumbnails" - Find British Sign Language content, NHS digital service manual, updated September 2025 [https://service-manual.nhs.uk/design-system/patterns/find-bsl-content](https://service-manual.nhs.uk/design-system/patterns/find-bsl-content)
15. "embed a video of the sign language interpreter in the video stream" - Technique G54: Including a sign language interpreter in the video stream, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/general/G54](https://www.w3.org/WAI/WCAG22/Techniques/general/G54)
16. "a separate video stream that is synchronized with the original video stream" and "It may also be possible to enlarge the sign language interpreter separately from the original video" - Technique G81: Providing a synchronized video of the sign language interpreter, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/general/G81](https://www.w3.org/WAI/WCAG22/Techniques/general/G81)
17. "Some people will want to have sign language and captions at the same time." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
18. "Position the signer to avoid obscuring important information in the video." (a step of post-production) - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
19. "Viewers need to be able to clearly see all movements and facial expressions" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
20. "Support multiple sign-language tracks in several sign languages." and "Support the interactive activation/deactivation of a sign-language track by the user." - Media Accessibility User Requirements, W3C [https://www.w3.org/TR/media-accessibility-reqs/](https://www.w3.org/TR/media-accessibility-reqs/)
21. "both a sign language interpreter and the person speaking (whose speech is being interpreted) are simultaneously visible" and "A user should have the ability to change the size of the window especially for sign language interpreters, certified deaf interpreters, and signing people." - RTC Accessibility User Requirements, W3C [https://www.w3.org/TR/raur/](https://www.w3.org/TR/raur/)
22. "Subtag: ase Description: American Sign Language" and "Subtag: bfi Description: British Sign Language" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
23. "American Sign Language [ase]" - 639 Identifier Documentation: ase, SIL Global [https://iso639-3.sil.org/code/ase](https://iso639-3.sil.org/code/ase) and "British Sign Language [bfi]" - 639 Identifier Documentation: bfi, SIL Global [https://iso639-3.sil.org/code/bfi](https://iso639-3.sil.org/code/bfi)
24. "Sign language interpretation is provided for all prerecorded audio content in synchronized media" - Success Criterion 1.2.6 Sign Language (Prerecorded) (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#sign-language-prerecorded](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#sign-language-prerecorded)
25. "Sign language is not required in most web accessibility policies." - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
26. "Captions are provided for all prerecorded audio content in synchronized media" and "except when the media is a media alternative for text and is clearly labeled as such" - Success Criterion 1.2.2 Captions (Prerecorded) (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-prerecorded](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-prerecorded)
27. "Captions are provided for all live audio content in synchronized media" - Success Criterion 1.2.4 Captions (Live) (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-live](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#captions-live)
28. "Do not use the icon on its own without content to explain what it is." and "without spelling out the abbreviation" - Find British Sign Language content, NHS digital service manual, updated September 2025 [https://service-manual.nhs.uk/design-system/patterns/find-bsl-content](https://service-manual.nhs.uk/design-system/patterns/find-bsl-content)
29. "it is important for sign language work to be done with leadership of deaf native sign language users" and "appropriately trained and qualified interpreters and translators" - WFD and WASLI Statement on Use of Signing Avatars, 2018 [https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf](https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf)
30. "the author has to decide which sign language to include. Usually the sign language of the primary audience would be used." - Technique G54: Including a sign language interpreter in the video stream, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/general/G54](https://www.w3.org/WAI/WCAG22/Techniques/general/G54)
31. "Viewers need to be able to clearly see all movements and facial expressions" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
32. "cautions against the use of signing avatars as a replacement for human signers", "avatars might be used for pre-recorded static customer information, for example, in hotels or train stations where instructions might be given about where to check in or queue up" and "This is acceptable as long as deaf people have been involved in advising on the appropriateness of the signed sentences" - WFD and WASLI Statement on Use of Signing Avatars, 2018 [https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf](https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf)
33. "Written text, such as that found in captions, is often a second language" - Understanding SC 1.2.6: Sign Language (Prerecorded), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html](https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html)
34. "Some do not read or understand written language well" and "especially at the speed of most captions" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
35. "Not everyone who is Deaf knows sign language" - Sign Languages, W3C Web Accessibility Initiative [https://www.w3.org/WAI/media/av/sign-languages/](https://www.w3.org/WAI/media/av/sign-languages/)
