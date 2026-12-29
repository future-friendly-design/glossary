# Systems map: Language & linguistic terms, 2026-12-28

AI drafted this map from sources.
No linguist, and nobody who uses these languages, has reviewed it.
It is working material for the pages of the [Language & linguistics cluster](../../language-terms/linguistics/README.md), and nothing in it is a decision.
Later the same day the openings of ten pages changed, and the lines here were checked against them.

Quotes from outside sources were matched by script against the raw page, except those listed in [part 4](#4-limits), which were read by hand or not reopened.
Short names in square brackets, such as [SIL-rel], are in the [source list](#sources).
"Definition" means that the step follows from the definition of the term.
"Run" means tested on 2026-12-28: Node with CLDR 48, Chrome 159 and Firefox 162, on one Mac.

## 1. The whole system

### The seven parts

The names of the parts are proposed names.
"Typography" is a word the [Baseline](../../design-terms/typography/baseline.md) page uses for a part of the system.

| Part | What it is |
| --- | --- |
| **Language** | The languages the design system supports, and the people who use them |
| **Writing** | How a language is written: its script and its orthography. Some languages have no written form in general use |
| **Typography** | The typeface, the fonts, the line height: what shows the writing |
| **Code** | What software reads: characters, the language tag, the locale, the fallback language |
| **Content** | The words, audio and video in a product |
| **Components** | The reusable pieces that hold content and accept what people type or choose, such as a form field, a language picker or a video player |
| **Language data** | Facts about languages that other organizations keep: codes, CLDR, catalogues. It stands outside the design system. People and software read it |

### The lines between the parts

| From | Verb | To |
| --- | --- | --- |
| Language data | helps a person choose | language |
| Language data | supplies codes, names and formats to | code |
| Language | may be written with | writing |
| Language | is spoken, signed or written in | content |
| Writing | decides which symbols and marks are needed from | typography |
| Writing | is stored as characters in | code |
| Code | tells the browser which theme, letter shapes and hyphenation to use in | typography |
| Code | selects which version to show of | content |
| Typography | sets the look and height of text in | components |
| Content | fills | components |
| Components | show, play or accept something for | a person |

```mermaid
flowchart TD
  D[Language data<br/>kept by others] -->|helps choose| L[Language]
  D -->|codes, names, formats| C[Code]
  L -->|may be written with| W[Writing]
  L -->|spoken, signed, written in| N[Content]
  W -->|needs symbols and marks from| T[Typography]
  W -->|stored as characters in| C
  C -->|theme, shapes, hyphenation| T
  C -->|selects version of| N
  T -->|look and height of text| P[Components]
  N -->|fills| P
  P -->|show, play, accept| H((A person))
```

### Where each term stands, and the one line only it has

| Term | Part | Its own line, in short |
| --- | --- | --- |
| [Endangered language](../../language-terms/linguistics/endangered-language.md) | Language | Few examples or templates to copy > the team researches the language, starting with its community > a font and text fields that work for it |
| [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) | Language | Learned it first, and also read it > see what others may miss > test the font, the components and the words with them |
| [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md) | Language | Learned later > one unclear word > a wrong answer > clear words, real text and readable type |
| [UNESCO endangerment scale](../../language-terms/linguistics/unesco-endangerment-scale.md) | Language data | Which generations use the language > level > whom the team can ask, and which word a label shows |
| [Creole](../../language-terms/linguistics/creole.md) | Language | Looks like its lexifier, and is a language of its own > own entry, tag, text |
| [Pidgin](../../language-terms/linguistics/pidgin.md) | Language | May have no agreed spelling > the team chooses one > all labels and the font follow it |
| [Lexifier](../../language-terms/linguistics/lexifier.md) | Language | Gave the words > is offered as fallback > a reader may not understand it > the team chooses the fallback |
| [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) | Language | Grammar sits at the end of one long word > a narrow component cuts it off > the meaning changes > the component grows, or the word wraps |
| [Sign language](../../language-terms/linguistics/sign-language.md) | Language | Usually no written form in use > content is video > people have to find it, and nothing may cover the signer |
| [ISO 639](../../language-terms/linguistics/iso-639.md) | Language data | The code > tag > theme and letter shapes |
| [Ethnologue](../../language-terms/linguistics/ethnologue.md) | Language data | Number of users > which language is chosen > which text people get |
| [Glottolog](../../language-terms/linguistics/glottolog.md) | Language data | IDs for dialects, and lists of grammars > what a two- or three-letter code cannot say |
| [UNESCO Atlas](../../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md) | Language data | A level from 2010 > copied into a newer catalogue > shown today |
| [SILICON](../../language-terms/linguistics/silicon.md) | An organization outside the system | A good font or a keyboard layout may not exist yet > its project pages can show who is working on it |

---

## 2. The terms

### Endangered language

- **Kind, part:** a kind of language, named by its situation and not by its form. Language.
- **What it is:** "A language is in danger when its speakers cease to use it, use it in an increasingly reduced number of communicative domains, and cease to pass it on" [LVE, not reopened].
- **Why people pay attention:** loss to the community and to human knowledge ("Language loss entails an impoverishment of humanity in countless ways" [Atlas]); rights to one's own language, writing and names ([UNDRIP], article 13). None is called primary.
- **When a team meets it:** a name, a place name or a message in the language arrives in a field, or a community asks for its language.
- **Lines**
  1. Few examples or templates of how to work with the language > the team researches its characteristics, starting with the community > a font with every symbol and mark, and text fields that accept them > people can read it, and write their own name. This is the reason on the page, and it is Sam's (2026-12-28): "there may not be easy to find examples or templates about how to work with engandered languages". No outside source is cited for the first step, so it "may" be hard to find examples.
  2. Language: endangered = used in fewer places (Definition) > texting, email, commerce and official business are among those places: "Loss of function performed digitally increasingly touches every functional area from day to day communication (texting, email) to commerce, official business, and so on" [Kornai] > if a product's fields refuse the characters, or its fonts have no shapes for them, the language cannot be used properly in writing there (Definition) > the person writes in another language, or spells the name wrongly. [White paper]: "Languages that cannot be written digitally are less likely to be written at all, further driving multilingual communities toward preferring dominant or colonial languages".
  3. Writing > code > typography > component: a needed character or mark is refused by the field, or has no shape in the font > the name is refused, or shown with a box. This is true of any language with uncommon characters, so lines 1 and 2 come first and say why it weighs more here.
- **Matters when:** the team has to support the language, and text in it has to be typed or shown.
- **Case, all parts:** Haíɫzaqvḷa (language) > its orthography (writing) > "two capital letters needed to write Haíɫzaqvḷa remained absent" from Unicode until version 16.0, September 2024 (code) > font and keyboard have to be updated (typography, code) > in 2021 a person was told that ID systems "were unable to accommodate the representation of diacritic marks" (component, stored data) > the ID shows the anglicized name [UBC].
  The 2021 refusal was about marks, in the agencies' systems, and the 2024 change was two capital letters, so no line joins the two.
  Not found: that the ID was corrected.
- **Readers:** designer: which characters to ask for, before the font is chosen. Developer: do not strip or refuse marks. Linguist: the page follows use and transmission, not numbers. AI agent: endangered does not mean unsupported (Irish), nor the reverse.

### L1 speakers (first language)

- **Kind, part:** a group of people, defined by when they learned a language. Language.
- **What it is:** people who learned it first. "A person has two or more mother tongues only if those languages were learned at the same time at home before the person started school, and are still understood" [StatCan]. Statistics Canada adds "still understands"; the UN definition does not.
- **Why people use it:** to count languages (censuses); to see whether children still learn one (the UNESCO scale); ISO 639-3 lists a language as living "when there are people still living who learned it as a first language" [SIL-types]. None is called primary.
- **When a team meets it:** text, audio or signing in the language has to be tested; a form asks for a first language; a report counts it.
- **Lines**
  1. L1 speakers who also read the language > can see what somebody who does not read it may miss: a mark in the wrong place, a line that breaks where it should not, a label that nobody would say > the team decides who tests each language on the finished screen > a fault in a shared component is fixed there, and one in the font may need another font > every product can get the fix. The page cites no source that compares L1 speakers with other good readers. When no L1 speaker can be found, other people who read the language well can test.
  2. Signed or spoken content: "it is important for sign language work to be done with leadership of deaf native sign language users" [WFD] > deaf people who grew up with the language work on the video and check the signing. For audio, L1 speakers listen to it.
  3. A person can have more than one L1 [StatCan] > a field that takes one answer makes them leave one out (Definition) > the component accepts several, and the data holds a list > both languages are recorded. Statistics Canada's own standard does this: several answers allowed, and a "multiple responses" category in the data [StatCan]. It is true of L1 and of no neighbouring term.
  4. L1 is not the reading language: "the speakers may possess literacy, but not in their own tongue" [Atlas] > setting the interface from "mother tongue" can give a page the person reads badly > ask separately.
  5. Last, and small: a number that counts only L1 leaves out L2 (Definition) > the product team, which chooses the languages, plans with the wrong number. Shared with L2 speakers and Ethnologue.
- **Matters when:** a language is tested on the finished screen, or a form asks people about their languages.
- **Case:** Thai, written without spaces between words. Software can find the end of a word by "using dictionaries of words for languages that do not use spaces, such as Thai" [UAX-14] > a line may still break inside a word > an L1 speaker who reads Thai can show which word was cut. An example, and not a test that was run.
- **Readers:** designer: who tests, and what to ask them. Developer: in a form, a list and not one value. Linguist: which definition was used. AI agent: never infer the reading language from the L1.

### L2 speakers (second language)

- **Kind, part:** a group of people, defined by when they learned a language. Language.
- **What it is:** people who use a language learned after their first. It does not say how well.
- **Why people use it:** to write and test services for them [Home Office]; to teach; to follow a language that is being brought back, where the L2 share can grow (Indigenous languages in Canada: 25.7% of speakers in 2016, 29.5% in 2021 [StatCan-daily]; a dated share).
- **When a team meets it:** user research, support questions, voice features, also when the product has only one language.
- **Lines**
  1. Content: a word in a label has two meanings ("maintenance": money, or upkeep [Home Office]) > an L2 reader may know one of them > may take the wrong one (inference, so "may") > or copies the question into a translator, "problematic when there aren't direct translations" [Home Office] > a clearer word "will translate more accurately" > the person can answer the question that was asked.
     Code: copying needs real text, and "Translation tools can use the language attributes to recognize pages or sections of text in a particular language" [W3C-lang], so the page needs the right language tag. Component: when the same wording sits in a shared component, one change reaches every place that uses it (Definition of component).
  2. Typography: "long sentences and paragraphs can be even more confusing" [Home Office] > keep them short, and set longer text so that it is comfortable to read: size, line length, spacing. The source is about the sentences. The step to the type is the page's own.
  3. Spoken content: in a study of three speech recognizers for Swedish, "Word Error Rates increase (to almost the double rate) with L2 speakers for read sentences". In spontaneous speech two of the three did about equally badly for both groups [Swedish]. > the words on screen are wrong > the person has to correct them. Both halves of the result belong together.
- **Matters when:** people read or say something in an L2 and act on it.
- **Case:** a UK passport service: "wear and tear" > "users thought the phrase didn’t apply to their passports as they weren’t torn" [Home Office]. Label, reader, wrong conclusion. The same source gives times of 4 and 15 minutes, and the team says "We can’t prove this".
- **Limits:** WCAG 2.2, 3.1.5 (Level AAA, a requirement at that level) "helps people with reading disabilities" [WCAG-3.1.5]. It may help L2 readers too, and it is not a rule about them.
- **Readers:** designer and writer: which words to use and test, and how to set longer text. Developer: real text, page language set. Linguist: L2 is about order of learning. AI agent: do not simplify in place of translating.

### UNESCO endangerment scale

- **Kind, part:** a scale of six levels. Language data.
- **What it is:** levels by which generation still uses the language, not by number of speakers [Atlas, LVE].
- **Why people use it:** to compare languages in one set of words, for policy and for deciding on measures; and in the Atlas to plot languages in colours [Atlas]. None is called primary.
- **When a team meets it:** it researches a language, or a map, list or filter shows a status.
- **Lines**
  1. A level says that a language is endangered > there may be few examples to copy, so the team researches what it needs. The level also says which generations still speak it (Definition) > whom the team can ask > when only grandparents speak it, few people may be able to check the text. The level does not say what the language needs.
  2. Language data: a level > stored in a field > content: becomes the word on a label > a community may use another word > the label has to be able to differ from the stored level. "our team has met with objections to the term 'extinct'" [Atlas].
  3. Level > colour on a map ("colour-coded" [Atlas]) > a reader who cannot tell two colours apart loses the level > words beside the colour. WCAG 2.2, 1.4.1, Level A: a requirement.
  4. Only this term: at "definitely endangered", children no longer learn the language at home as their mother tongue [Atlas] > children who use a product in that language are likely to be learning it as an L2 (Definition, with "likely") > the content may need words and audio for learners. No source joins this to design, so it is advice at most.
- **Matters when:** a team researches an endangered language, or a product shows or filters by a status.
- **Case:** pentl’ach: a label that copies the Atlas would still say "extinct" (see [UNESCO Atlas](#unesco-atlas-of-the-worlds-languages-in-danger)). And Wancho in Glottolog: label "threatened", from a source that says "Vulnerable (20 percent certain, based on the evidence available)" [Glottolog-wancho]. Two scales, one language; the label does not show the doubt. That source is another scale, ELCat's index, and not UNESCO's.
- **Readers:** designer: whom to ask, and the word and colour. Developer: store level, scale, source, year. Linguist: one factor of nine. AI agent: never work out a level.

### Creole

- **Kind, part:** a kind of language, named by how it formed. Language.
- **What it is:** a full language that formed in contact and is a community's native language. Linguists disagree about the line to pidgin.
- **Why people use the word:** linguists study how new languages form [Mufwene]; in localization, "creoles may be characterized as mere dialects of their European counterparts", which hides the need for translation [Eakins].
- **When a team meets it:** a list of languages has "French" and somebody asks if that covers Haiti.
- **Lines**
  1. Most words come from a language the product may already have > the creole can be taken for a version of it [Eakins] > but it is another language, with its own grammar and spelling > so it needs its own entry in the picker, its own text and its own tag (`ht`, not `fr`) > people can choose it, and a screen reader is told which language it is.
  2. Writing: official orthography since 1979 [APiCS-ht] > main letters include `è` and `ò` [CLDR-ht] > check them in the font, in every weight. Many Latin fonts have both, so this is a check and not a certain gap.
  3. Code: `ht` has a name and letters in CLDR 48 and 49.1, and **no month names or date formats**. Run: asked for a date in `ht`, Node, Chrome and Firefox all gave an English one, the default there. `fr`, as a control, worked. > the team has to supply the dates.
- **Matters when:** the product must reach people in the language they grew up with.
- **Case:** the United Nations in Haiti: the switcher shows `Français English Kreyòl`, and the Kreyòl page is marked `lang="ht"` [UN-Haiti]. Entry, name, tag, text.
- **Readers:** designer: own entry, own name. Developer: `ht` and its missing dates. Linguist: the origin debate is stated. AI agent: do not map `ht` to `fr`.

### Pidgin

- **Kind, part:** a kind of language, named by how it formed. Language.
- **What it is:** starts between groups who share no language, as nobody's L1. Expanded pidgins are used in almost all of daily life and have L1 speakers.
- **Why people use the word:** linguists, for how languages form. In West Africa it is also a name for the language itself, as in BBC News Pidgin.
- **When a team meets it:** a product for Nigeria, Ghana, Cameroon or Papua New Guinea.
- **Lines**
  1. Writing: no spelling that everybody accepts ("no widely accepted orthography" [APiCS-pcm]; the BBC in 2017: "does not currently have a standardised written form" [BBC]) > the team picks a spelling and records it > content: all labels use it > the same word looks the same everywhere. Search has to accept other spellings (Definition: people spell in several ways; [arXiv-pcm] says that spelling varies in the texts it studied).
  2. Writing > typography: only if the chosen spelling uses ẹ́ and ọ́ [CLDR-pcm] does the font need the dot and the accent. The BBC News Pidgin home page had none of these letters (checked 2026-12-28).
  3. Code: `pcm`. Run: Node and Firefox gave `28 Disẹ́mba 2026`; Chrome gave the English date, and `pcm` in place of the name.
- **Limits:** spelling that is not settled is true of some other languages too. It is typical here, because a pidgin starts as speech between groups, so "often" and not "always". Tok Pisin has a widely used spelling, and competing ones [APiCS-tpi].
- **Matters when:** the pidgin is used every day in the place the product is for.
- **Case:** BBC News Pidgin: a language service in West Africa > a spelling had to be chosen > text > page marked `lang="pcm"` [BBC-pcm]. How the BBC chose its spelling: not found in its own words.
- **Note:** Glottolog files Nigerian Pidgin and Tok Pisin as "Spoken L1 Language", not in its own group "Pidgin" [Glottolog-pcm].
- **Readers:** designer and writer: a list of spellings. Developer: `pcm`, and test each browser. Linguist: names and debate. AI agent: it is not "broken English"; do not correct the spelling to English.

### Lexifier

- **Kind, part:** a role one language has towards another. Language. It is a relationship, so the page is about a line and not about a box.
- **What it is:** the language most words of a pidgin or creole come from.
- **Why people use it:** linguists sort and compare pidgins and creoles by it, as in APiCS ("Major lexifier: French").
- **When a team meets it:** it reads "French-based creole" and has to choose what to show when a translation is missing.
- **Lines**
  1. The lexifier gave the words > it looks like the language to fall back to > code: CLDR's matching list gives French for `ht` and English for `pcm` [CLDR-match] > software that uses the list and has no Haitian Creole text can show French > "only a minority" in Haiti speak French [APiCS-ht] > many readers may not understand the page. The team can set another fallback > the text shown changes.
  2. The same in the data: CLDR 48 names French in Haiti (`fr_HT`) as the parent of `ht`, where missing data is looked up [CLDR-supp]. **What appears depends on the software:** in the run for Creole above, `ht` dates came out in English, not French.
- **Matters when:** a translation is missing.
- **Case:** Haitian Creole beside Mauritian Creole. Both have French as lexifier; CLDR gives French for one and English for the other. Shared words do not decide it.
- **Limits:** browsers' `Intl` does not show that it uses CLDR's matching list.
- **Readers:** designer: what a person sees when text is missing. Developer: the fallback list is a choice. Linguist: lexifier is not a claim about understanding. AI agent: do not use the lexifier as a substitute text.

### Agglutinative language

- **Kind, part:** a kind of language, named by how it builds words. Language. It is a rough type: WALS says that the scale "conflates many different typological variables" [WALS].
- **Why people use it:** linguists compare how words are built. Search researchers use it because it changes how text is found [Turkish-IR].
- **When a team meets it:** Turkish or Finnish is added, and short labels, search and messages with gaps are tested.
- **Lines**
  1. Grammar is added to the end of the word (Turkish `ev` > `evlerim`) > content: a word cut at the end loses its grammar > "my houses" is read as "house". This is its own line.
  2. Same cause > search for whole words finds `ev` and not `evlerim` > reducing words to their base helps: in Turkish tests "up to %20 performance improvements" [Turkish-IR]. That is the study's own measure, and not a count of more results.
  3. Same cause > a name dropped into a sentence needs an ending: `Helsinki` > `Helsinkiin` [Laurmaa] > the message has to be written so that the gap works. **Shared** with other languages that mark case, agglutinative or not, such as Finnish.
  4. What another language says in several words is one word > there is no space to break at > the component grows, or code breaks the word: `hyphens: auto` needs the language tag and rules for that language [CSS-text]. **Shared** with German, whose long words are joined nouns; the W3C page is about those, not about endings.
     Run, 70 px box, `hyphens: auto`: Finnish broke in both browsers when tagged, and in neither without the tag. A Turkish word (`kitaplarımızdan`) broke in Firefox and **ran out of the box in Chrome, with the tag**. This is one word on one Mac, so it says "test it" and not that Chrome does not support Turkish.
- **Matters when:** text sits in a small space, is searched, or has a gap.
- **Case:** the Finnish travel message: language > word ending > content template > message > what the traveller reads [Laurmaa].
- **Readers:** designer: grow, do not cut. Developer: tag, hyphenation, search, templates. Linguist: rough type. AI agent: do not fill a gap with a base form.

### Sign language

- **Kind, part:** a kind of language, named by how it is expressed. Language.
- **What it is:** a full natural language in hands, face and body. It is not universal.
- **Why people pay attention:** it is "the native language of many people who are Deaf" [WAI-sign]; it carries tone and emotion that captions do not [WCAG-1.2.6]; it is the language of a community. None is called primary.
- **When a team meets it:** video, live calls, or a request from deaf users.
- **Lines**
  1. Most sign languages are not usually written > the path does not go through writing and fonts > content is video > the player component needs a way to turn signing on, a choice of sign language, and room for the signer [MAUR, WAI-sign] > a person can watch in their language. This is the one term in the cluster whose path to the person usually passes no font.
  2. A new country can share the written language and not the sign language (ASL, BSL) > code: another tag, `ase` or `bfi` > content: another film. `en-GB` does not say which sign language a person uses.
  3. Captions are in a written language, "often a second language" for signers [WCAG-1.2.6] > captions and signing are separate content > both need space.
- **Matters when:** a product has video or live conversation.
- **Case:** the NHS design system has a page for this: a BSL icon that "helps BSL users recognise that information is available in BSL", for use beside content and "in video thumbnails", never alone, with "British Sign Language" spelled out [NHS]. A real design system, a component and its wording. W3C adds where the control can go: "directly underneath the media player" [WAI-sign].
- **Limits:** fonts still matter for captions and labels. WCAG 2.2, a requirement at each level: 1.2.2 captions, Level A; 1.2.4 live captions, Level AA; 1.2.6 sign language, Level AAA. [MAUR] is a W3C note, so it is guidance.
- **Readers:** designer: space and control. Developer: tracks, tags. Linguist: its own grammar, not mime. AI agent: do not offer text or an avatar as the same thing.

### Ethnologue

- **Kind, part:** a catalogue of living languages, by SIL Global. Language data.
- **What it is:** "to provide a comprehensive listing of the known living languages of the world" [Ethn-method]. Numbers of users, places, status, use in education. It uses ISO 639-3 codes.
- **Why people use it:** to look up speaker numbers and places ("contains speaker numbers, detailed locations, and other metadata" [Hammarström]); to check that a code is the right language (CLDR's steps go through it [CLDR-pick]; W3C points to it too [W3C-choose]). None is called primary.
- **When a team meets it:** choosing which languages to support, or checking a code.
- **Lines**
  1. Number of people who use a language in a country > a team compares languages > chooses one > content is made in it and code tags it > people get text in that language. If the number is read alone, the chosen language may be one people speak and do not read.
     The same catalogue corrects it: Egyptian Arabic "is not known to be taught in schools"; Standard Arabic "is used as a language of instruction in education" [Ethn-pages]. CLDR: `ar` is the one "used for document and UI translation" [CLDR-pick].
  2. Two languages share a name > the Ethnologue entry shows which one a code means > right tag. Half shared with Glottolog.
- **Matters when:** a team is choosing a language to add. CLDR and W3C support the use.
- **Case:** Egypt, as in line 1. The choice changes text and tag. **It does not change the script:** both are written in Arabic script. For a voice product, Egyptian Arabic may be the right choice.
- **Limits:** its method gives first and second language users where there is data [Ethn-method]. CLDR says that the language with the largest population in Egypt is Egyptian Arabic; the free pages show the same range for both. "Use" covers sign languages, which "speak" does not ("159 living sign languages" in this edition). On 2026-12-28 the numbers on free pages were ranges.
- **Readers:** designer: speaking is not reading. Developer: `ar`, not `arb` or `arz`, for that text. Linguist: L1 and L2 numbers "when the data are available". AI agent: cite edition and year; free pages give ranges only.

### Glottolog

- **Kind, part:** a catalogue of languages, dialects and families, and of works about them. Language data.
- **Why people use it:** an ID for "all families, languages, and dialects"; a family tree; "471,399 references of descriptive works such as grammars, dictionaries, word lists, texts" [Glottolog-home, version 5.4]; free, CC BY 4.0. IDs are never retired [Glottolog-info]. "Especially the lesser known languages" is its own stated focus.
- **When a team meets it:** nobody on the team knows the language, or data has to name a dialect.
- **Lines**
  1. A recording is in a dialect > ISO 639-3 has no separate code for a dialect > a glottocode names it (Canadian English, `cana1268`) > it goes in its own field in the data, beside the language tag > a filter component can use it > a person finds recordings in that dialect. No other source in the cluster has these IDs. No real product that does this was found, so it "can".
  2. It lists grammars and dictionaries > these may show the orthography > the letters needed > font coverage is checked > fewer missing shapes. **Limit:** a grammar can use a linguist's own symbols. The Nigerian Pidgin chapter in APiCS says that its symbols come from one proposed spelling and match phonetic ones [APiCS-pcm]. So confirm the letters with people who read the language.
  3. Its status labels partly come from the UNESCO Atlas, which has its own block below.
- **Matters when:** a language or dialect is little documented in design sources.
- **Case:** Guató, a language of Brazil: Hyperglot, a database that type designers use to check which languages a font supports, lists Glottolog among its four sources for Guató, beside the letters a font needs [Hyperglot-gta]. Catalogue > letters > font check. The entry is marked "preliminary", and it does not say that Glottolog gave the letters.
- **Limits:** ISO 639-3 still has an active code for Yarsun, `yrs` [SIL-yrs], although Glottolog's editors find too little evidence that it was a separate language [Glottolog-info], so a code does not prove that a language exists.
- **Readers:** designer: where to find how a language is written. Developer: never in `lang`. Linguist: the classification is "the best guess by the Glottolog editors". AI agent: a glottocode is an ID, not a language tag.

### ISO 639

- **Kind, part:** a standard: sets of codes. Language data, and its codes go straight into code.
- **Why people use it:** 639-1 for "terminology, lexicography and linguistics", 639-2 for "terminology and bibliography", 639-3 for "a wide range of applications, including linguistics, lexicography and internationalization of information systems" [SIL-rel]. Different sets, different reasons.
- **When a team meets it:** a language is added; old data is cleaned.
- **Lines**
  1. A code (`bg`) > the IANA registry lists it > language tag in the page > `:lang(bg)` turns on a theme > typeface > what the reader sees.
  2. The same tag > the browser chooses letter shapes inside one font (Commissioner) > Bulgarian shapes or Russian ones.
  3. The code is the shared key: SIL's page for a code links to Ethnologue and Glottolog, both use the code, and the online Atlas gave it too > facts from different sources can be joined by code and not by name. This is its own line among the four sources.
- **Matters when:** a language is added.
- **Case:** Bulgarian, run in two browsers, as on the ISO 639 page.
- **Limits:** a new code reaches the registry after a person has reviewed it, not at once [RFC 5646, not reopened]. Letter shapes change only in fonts that hold them.
- **Readers:** designer: the code comes before the theme. Developer: the two-letter code if there is one. Linguist: scope, and no dialect codes. AI agent: look the code up in the registry; never build one.

### UNESCO Atlas of the World's Languages in Danger

- **Kind, part:** a reference work from 2010: maps, levels, regional chapters. Language data.
- **Why people use it:** its own reasons: "raising awareness among policy makers, the media, the general public and especially the speakers of languages in danger", and "monitoring the situation of the world’s endangered languages" [Atlas].
- **When a team meets it:** research about a language, or a status it finds in a newer catalogue.
- **Lines**
  1. A level given in 2010 > Glottolog copied it as the source of its own status > a product that takes its status from Glottolog would show it as today's > a person can read that their language is extinct, after it was announced as living. An old level goes on inside newer data. No such product was found, so it "would" or "can".
  2. Names differ > match by code, not by name (see ISO 639).
- **Matters when:** a level or name from it is shown to people.
- **Case:** pentl’ach. Atlas 2010: "Pentlatch (1940)", extinct > Glottolog 5.4, read 2026-12-28: "AES status: extinct Source: Moseley, Christopher 2010", with the Atlas's entry [Glottolog-pent] > November 17, 2023: "officially announced as a living language in B.C." and "The community never accepted the language was gone" [FPCC]. Christopher Moseley is the Atlas's editor.
- **Limits:** the World Atlas of Languages is another work. The 2010 Atlas leaves out "safe" languages. For Canada it lists all Aboriginal languages, because even the largest "can be considered potentially vulnerable", so being listed there is not by itself a sign of high risk. That the online Atlas is no longer at its old address was checked by hand on 2026-12-27.
- **Readers:** designer: the year beside any level. Developer: store source and year with the value. Linguist: regional chapters. AI agent: never give an Atlas level as current.

### SILICON

- **Kind, part:** an initiative at Stanford University. Outside the system, beside language data. It makes nothing a team installs under its own name; it supports people who do.
- **Why people pay attention:** it aims "to promote and sustain Digitally Disadvantaged Languages" [Unicode-blog]; it funds and trains practitioners and joined the Unicode Consortium as a supporting member in 2024.
- **When a team meets it:** a language it needs has no good font, no keyboard or no data, and it asks who is working on that.
- **Lines:** the writing system says which shapes the font needs and what people have to type > the font shows them in every label > the keyboard layout is outside the design system, and its text fields depend on it > without one, people may read a product and not be able to fill in a form.
  Each project of 2027 works on one part [SILICON-2027]:

  | Project | Part it works on | What could change next |
  | --- | --- | --- |
  | Yi Ideographs: "a foundation for future Unicode encoding" | Writing > code | Characters can be stored, if they are encoded later |
  | Wancho typeface | Typography | A font with better shapes |
  | CLDR data for 19 African languages | Language data > code | A CLDR locale is "a necessary step for being selectable on many platforms", and "no guarentee" [CLDR-ddl; their spelling] |
  | Dagbani speech recognition and text to speech | Content, spoken | A voice feature in Dagbani can be built |

  Then: the piece exists > a team can use it > a person can read, choose or speak their language there. **All four are plans.** Not found: a finished SILICON project in a browser, a phone or a design system.
- **Matters when:** a team supports a language with a missing piece.
- **Case:** Wancho: in Unicode since 2019 > "existing fonts carry shortcomings" > typeface planned > a design system for Wancho would use that font. CLDR 49.1 has no Wancho locale.
- **Readers:** designer: who to ask about a font. Developer: which data is missing. Linguist: projects and people. AI agent: SILICON is not SIL.

---

## 3. Easy to mix up: which page has the detail

The other pages may still say the connection from their own side; see [the README](README.md#which-page-has-the-detail).

| Question | Home | The others |
| --- | --- | --- |
| How a contact language forms; the pidgin and creole debate | [Creole](../../language-terms/linguistics/creole.md) and [Pidgin](../../language-terms/linguistics/pidgin.md) definitions, each from its own side | Lexifier: none of it |
| Haitian Creole: own entry, tag, spelling, dates | [Creole](../../language-terms/linguistics/creole.md) | Lexifier: uses it only for the fallback |
| What shows when a translation is missing | [Lexifier](../../language-terms/linguistics/lexifier.md) | Creole and Pidgin: link |
| Choosing a spelling; Nigerian Pidgin | [Pidgin](../../language-terms/linguistics/pidgin.md) | Creole says that Haitian Creole has an official one |
| Who tests a language on the finished screen, and what to ask them | [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) | Others: "ask people who read the language", with a link where it helps |
| More than one first language; the form field | [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) | L2: link |
| Wording of labels; text that people can copy into a translator; speech recognition for learners | [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md) | L1: link. [Dialect](../../language-terms/linguistics/dialect.md) has its own speech study, which is separate |
| Who a number counts | L1 (definition), Ethnologue (numbers in use) | L2: Swahili, one line |
| Speaking one language and reading another | [Ethnologue](../../language-terms/linguistics/ethnologue.md) (Egypt), L1 (one person) | [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) has the `arz` and `ar` codes: the pages agree with it |
| Captions are not signing | [Sign language](../../language-terms/linguistics/sign-language.md) | L2: one line |
| The code, the tag, the theme, letter shapes | [ISO 639](../../language-terms/linguistics/iso-639.md) | Others: link |
| Users and places | [Ethnologue](../../language-terms/linguistics/ethnologue.md) | ISO 639: one line |
| Dialect IDs, grammars and dictionaries, family tree | [Glottolog](../../language-terms/linguistics/glottolog.md) | ISO 639, Dialect: one line |
| What the levels mean; label, colour, filter | [UNESCO endangerment scale](../../language-terms/linguistics/unesco-endangerment-scale.md) | Atlas, Endangered language: link |
| An old level that lives on; pentl’ach | [UNESCO Atlas](../../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md) | Scale: its own side, which word a label shows |
| Characters, font, keyboard for a name | [Endangered language](../../language-terms/linguistics/endangered-language.md) | SILICON: who makes them |

**In one line each**

- Creole, pidgin, lexifier: two kinds of language and one role. A creole is somebody's first language. A pidgin starts as nobody's. A lexifier gave either of them its words.
- L1, L2: when a person learned it. Neither says how well, or which one they read.
- ISO 639, Ethnologue, Glottolog: the code, the users, the dialects and books. SIL looks after ISO 639-3 and publishes Ethnologue. Glottolog is separate.
- Endangered language, scale, Atlas: the situation, the measure, the 2010 record.

## 4. Limits

### No page may claim

- A speaker number, or that a small number means less support.
- That a product, font or code saves a language. The sources describe a link between digital use and use, not a cure.
- That a community should do anything.
- "Most" without a source. For all 14 terms, "it matters when" is what the sources carry.
- That dates come out in Haitian Creole, or that every browser knows Nigerian Pidgin.
- That CLDR's fallback list is what every browser or app uses.
- That Glottolog's status and the Atlas's are two separate proofs.
- That a grammar in Glottolog shows the community's own spelling.
- That a SILICON project of 2027 is finished.
- That captions, text or an avatar equals signing.
- That most design systems never show a language status. No source says how often they do.
- That a text for L1 readers can use everyday expressions because they have known the language since childhood. No source was found.

### Not reopened, not found, not tested

- [LVE], the UNESCO paper of 2003: the address now shows a check for human visitors. Its quotes are taken from the glossary's pages, which had them checked earlier.
- [Ethn-method] and [Ethn-pages] were read by hand in a browser on 2026-12-28, because automated reading is refused.
- [Eakins], on multilingual.com: matched against one copy that was downloaded on 2026-12-28. The site refuses automated reading, so the quote was not checked a second time.
- RFC 5646: not reopened, and not quoted.
- iso.org: not opened. ISO facts come from SIL.
- Not tested: Safari, Windows, phones, screen readers, design tools.
- No linguist, and nobody who uses these languages, has read this map.

## Sources

| Name | Address |
| --- | --- |
| APiCS-ht, -pcm, -tpi | https://apics-online.info/surveys/49, https://apics-online.info/surveys/17, https://apics-online.info/surveys/22 |
| arXiv-pcm | https://arxiv.org/html/2404.18264v1 |
| Atlas | [the third edition, 2010 (PDF)](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf) |
| BBC | https://www.bbc.com/news/world-africa-40975399 |
| BBC-pcm | https://www.bbc.com/pidgin |
| CLDR-ddl | https://cldr.unicode.org/translation/ddl |
| CLDR-ht, -pcm | https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml, https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml |
| CLDR-match | https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html |
| CLDR-pick | https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code |
| CLDR-supp | https://github.com/unicode-org/cldr/blob/release-48/common/supplemental/supplementalData.xml, `<parentLocale parent="fr_HT" locales="ht"/>`; what a parent is: https://www.unicode.org/reports/tr35/tr35.html, Parent Locales |
| CSS-text | https://www.w3.org/TR/css-text-3/ |
| Eakins | https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/ |
| Ethn-method, Ethn-pages | https://www.ethnologue.com/methodology/, https://www.ethnologue.com/language/arz/, https://www.ethnologue.com/language/arb/ |
| FPCC | https://fpcc.ca/stories/pentlach-language/ |
| Glottolog-home, -info | https://glottolog.org/, https://glottolog.org/glottolog/glottologinformation |
| Glottolog-pcm, -pent, -wancho | https://glottolog.org/resource/languoid/id/nige1257, https://glottolog.org/resource/languoid/id/pent1242, https://glottolog.org/resource/languoid/id/wanc1238 |
| Hammarström | https://pure.mpg.de/rest/items/item_2237428_5/component/file_2259449/content (2016; a Glottolog editor) |
| Home Office | https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/ |
| Hyperglot-gta | https://github.com/rosettatype/hyperglot/blob/master/lib/hyperglot/data/gta.yaml |
| Kornai | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0077056 (2013) |
| Laurmaa | https://aclanthology.org/2026.sigtyp-main.1.pdf |
| LVE | https://ich.unesco.org/doc/src/00120-EN.pdf |
| MAUR | https://www.w3.org/TR/media-accessibility-reqs/ (SL-1 to SL-5) |
| Mufwene | [Creoles and pidgins, 2015 (PDF)](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf) |
| NHS | https://service-manual.nhs.uk/design-system/patterns/find-bsl-content |
| RFC 5646 | https://www.rfc-editor.org/rfc/rfc5646 |
| SIL-rel, -types, -yrs | https://iso639-3.sil.org/about/relationships, https://iso639-3.sil.org/about/types, https://iso639-3.sil.org/code/yrs |
| SILICON-2027 | https://silicon.stanford.edu/2027-dr-chan-yeh-practitioners/ |
| StatCan | https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023 |
| StatCan-daily | https://www150.statcan.gc.ca/n1/daily-quotidien/250331/dq250331a-eng.htm |
| Swedish | https://arxiv.org/html/2405.13379v1 (2024) |
| Turkish-IR | https://arxiv.org/pdf/1405.1740 |
| UBC | https://magazine.alumni.ubc.ca/2025/arts-humanities/why-it-so-hard-type-indigenous-languages |
| UAX-14 | https://www.unicode.org/reports/tr14/ |
| UN-Haiti | https://haiti.un.org/ht |
| UNDRIP | https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf |
| Unicode-blog | https://blog.unicode.org/2024/05/silicon-joins-as-supporting-member-of.html |
| W3C-choose | https://www.w3.org/International/questions/qa-choosing-language-tags |
| W3C-lang | https://www.w3.org/International/questions/qa-lang-why |
| WAI-sign | https://www.w3.org/WAI/media/av/sign-languages/ |
| WALS | https://wals.info/chapter/20 |
| WCAG-1.2.6, -3.1.5 | https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html, https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html |
| WFD | [WFD and WASLI statement on avatars, 2018 (PDF)](https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf) |
| White paper | https://hai.stanford.edu/assets/files/hai-silicon-white-paper-how-can-ai-support-language-digitization.pdf |

## The runs

- Dates: ask `new Intl.DateTimeFormat(code, {dateStyle: "long"})` for `fr` first (it must give French), then `ht` and `pcm`.
- Hyphens: a 70 px box with `hyphens: auto`, the same word with and without `lang`; a German word first, as the control.
