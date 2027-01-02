---
term: Input method editor (IME)
slug: input-method-editor
aliases:
  - IME
keywords:
  - IME
level: intermediate
depth: deep
summary: An input method editor (IME) is software that turns what a person types into the characters they mean, usually by offering a list of choices to pick from.
related:
  - keyboard-layout
  - internationalization
  - segmentation
child_of: internationalization
contrasts_with:
  - keyboard-layout
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Input method editor (MDN)
    url: https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor
    type: code
  - title: UI Events (W3C)
    url: https://www.w3.org/TR/uievents/
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Input method editor (IME)

## Definition

An input method editor (IME) is software that turns what a person types into the characters they mean, usually by offering a list of choices to pick from.<sup>1</sup>

For example, somebody types the Japanese word for city, which is said "shi", on a keyboard with Latin letters:

| What the person does | What the text field shows |
| --- | --- |
| Presses "s" | s |
| Presses "i" | し, the [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) for the sound "shi" |
| Presses the space bar | 詩, a character that means poem and is also said "shi" |
| Presses the space bar again | 市, the character that means city |
| Presses Enter, until the underline is gone | 市, now part of the text |

All these keys made one [character](../text-in-software/character.md), and the field showed four different things on the way.<sup>2</sup> Typing "shi" gives the same し as "si".<sup>3</sup> The time from the first key to the last one is called a composition. It ends when the person accepts the text, or cancels it.<sup>4</sup>

<figure><img src="../../.gitbook/assets/ime-search-field.png" alt="A search field with the character 市, underlined. Below it is a large list with the rows of the product. A small list with 詩 and 市 covers the left part of the first two rows, and 市 is selected."><figcaption><p>A drawing of a search field during a composition. The small list comes from the IME, and it covers the list of the product.</p></figcaption></figure>

**An IME is easy to mix up with a [keyboard layout](keyboard-layout.md).** A layout is a fixed rule: with the French layout, one key gives é, every time. An IME makes other characters from what the layout gives. In Korean, ㄱ and ㅏ become 가.<sup>5</sup> In Japanese, "shi" becomes し, and the person can choose 詩 or 市.

People use an IME to type Chinese, Japanese and Korean,<sup>6</sup> and some use one for other languages, such as Hindi and Amharic.<sup>7</sup> Other people can have text in a field that is not finished yet too:

* Somebody writes by hand on a touch screen.<sup>8</sup>
* An Android phone suggests the rest of an English word, and often keeps the word unfinished until the space.<sup>9</sup>
* On some keyboard layouts, people press ^ and then "e" to write ê, a letter with an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md). This needs no IME, but browsers have to report a composition here too.<sup>10</sup>

Input method editors are one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>11</sup> That is the design and development work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), an input method editor is part of how people type into your [components](../../design-terms/component.md), and is related to the text field and to everything that is built with it, such as a search or a chat. It matters because the text in the field is not finished while the person is still putting it together, and the IME needs some of the same keys as your component. In a chat, Enter can then send half a message. So your team has to decide what a text field may do with unfinished text, and what waits until the person has confirmed it. Then people can finish a word before the product acts on it.

Say your product has a search field with a list of suggestions, and it opens in Japan. There, people say that the list closes while they are typing, or opens the wrong page. The IME and your component react to the same keys:

| Key | What the person wants from the IME<sup>12</sup> | What your component can do with it |
| --- | --- | --- |
| A letter | し in the field | It shows suggestions for "s", and then for し. The list changes, and nothing is lost |
| Arrow down | The next character in the small list | It moves down in its own list too |
| Escape | Back to the symbols that they typed | It closes the list |
| Enter | "Use this one" | It opens the row that is selected, or sends the message |

In 2026, people reported a chat that sent the message at this Enter, and a list that took the wrong row.<sup>13</sup>

The team takes these steps:

1. **The designer writes in the specification of each text field what waits.** A specification is the page that says how a component looks and behaves. This table can go into it:

   | May follow unfinished text | Waits for confirmed text |
   | --- | --- |
   | What people only look at: suggestions, a counter, a field that grows | What takes a key from the IME, or cannot be taken back: Enter, the arrows, Tab, Escape, sending, an error, cutting the text at a limit |

   Do not let the suggestions wait too. On an Android phone, people would see none while they type "recipe".<sup>14</sup> In Japanese too, they can help: Microsoft describes a search where people find a result by its sound.<sup>15</sup> A tap on a row or on the send button is not a key of the IME, so it works at any time.

2. **Build it.** The browser tells the code when a composition starts (`compositionstart`) and ends (`compositionend`).<sup>16</sup> While it runs, the component ignores the arrows, Tab, Escape and Enter. For the Enter that accepts the text, see "[Common mistake](#common-mistake)".
3. **Draw the field with text that is not finished.** The underline and the small list come from the IME, and the small list can cover your suggestions or an error message. The designer draws it on top, as in the picture. If it hides something that people need then, move your own list or message. Microsoft asks for this check too.<sup>17</sup>
4. **Test it, also when nobody on the team reads Japanese.** On a Mac, open System Settings, Keyboard. Under Text Input, choose Edit, add "Japanese - Romaji", and choose it in the Input menu.<sup>18</sup> For Windows, Microsoft has [a page](https://support.microsoft.com/en-us/windows/microsoft-japanese-ime-da40471d-6b91-4042-ae8b-713a96476916). For rounds 1 and 2, the developer makes the list show the same three rows for every text:

   | Round | Do this | What has to happen |
   | --- | --- | --- |
   | 1 | Type "shi". Press the space bar twice and the arrow down once. Press Enter until the underline is gone, which can take two presses | Your list stays open. The marked row does not change, and no row opens. In a chat, nothing is sent |
   | | Press Enter once more | The component does what your specification says for Enter |
   | 2 | Type "shi", and press the space bar and Escape. If your component uses Tab, press Tab before Escape | Your list stays open, and Tab takes no row |
   | 3 | On an Android phone, with the real search, type "recipe" without a space | Suggestions appear while you type |
   | | Press Enter, and in a chat try the send button too | The search or the message goes out |

   In Chinese and Korean, the browser reports a composition with the same two events, so this test is a start for them too. The keys can do other things there, so leave those to the people in step 5.

   Do rounds 1 and 2 in Chrome, Firefox and Safari, and in every kind of field. The rounds cannot find an error message that comes too early, or text that is cut at a limit. Afterwards, remove the IME, and Japanese from the Mac's list of languages. We have not tried this with a real IME or phone. In Chrome 159 and Firefox 162, key presses sent by code gave these results.<sup>19</sup>

5. **Then ask people who type with an IME every day** to use the fields, on a computer and on a phone. Some also type [full-width](../text-in-software/full-width.md) digits like ０.

### Common mistake

**Checking only `isComposing`.** This value says whether a composition is running. The composition can end just before the last Enter arrives. Then `isComposing` is false, and that Enter opens a row or sends the message.<sup>20</sup> The developer also checks whether `keyCode` is 229, a number for keys that the IME has used. In our test, a field with only the first check reacted to such an Enter.<sup>21</sup>

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To design a text field: when is the text finished? (6)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. The field can show several that the person does not want before the right one, so a limit on the length should wait until they confirm
* [Component](../../design-terms/component.md): a reusable piece of an interface. A text field is one, and a search or a chat is often built with it, so say in its specification what it does until the person confirms the text
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write the rule for text that is not finished once, for the text field, so that each search and each chat does not need its own
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. On some keyboards people press ^ and then "e" to write ê, so text that is not finished yet can happen in French too
* [Full-width](../text-in-software/full-width.md): a wide form of a digit or a letter. Turn wide digits into ordinary ones when the person sends the form, and not while they are still typing
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. The ones in the field may still be replaced. Do not send a message on an Enter pressed while the person is choosing, because that Enter can mean "use this one"

</details>

<details>

<summary>To know who types this way: which languages, and on which keyboards? (4)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. It has far more characters than a keyboard has keys, so people often type a sound and then choose
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): one of the scripts used to write Japanese. Its symbols can appear in the field first and then be replaced, so wait with an error until the person confirms. Suggestions can follow at once
* [Keyboard layout](keyboard-layout.md): the setting that decides which character each key gives. An input method editor makes other characters from what the keys give, so test with both
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Chinese, Japanese and Korean are the best-known cases, and word suggestions on a phone can work the same way in others

</details>

<details>

<summary>Backlinks: 11 pages that link to Input method editor (IME)</summary>

**Internationalization & localization terms (3):** [Internationalization (i18n)](internationalization.md) · [Keyboard layout](keyboard-layout.md) · [Localization (l10n)](localization.md)

**Writing systems & script terms (6):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Syllabary](../../language-terms/writing-systems-and-scripts/syllabary.md)

**Language & linguistic terms (1):** [Endangered language](../../language-terms/linguistics/endangered-language.md)

**Text encoding & character terms (1):** [Full-width](../text-in-software/full-width.md)

</details>

### Further learning

* Code & specs: [Input method editor (MDN)](https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor)
* Foundations: [UI Events (W3C)](https://www.w3.org/TR/uievents/)

## Cited sources

1. "An input method editor (IME), also known as a front end processor, is an application that performs the conversion between keystrokes and ideographs or other characters, usually by user-guided dictionary lookup" - UI Events, W3C Working Draft, Glossary [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
2. "The following example describes a possible sequence of keys to generate the Unicode character "市" (Kanji character, part of CJK Unified Ideographs) using Japanese input methods", followed by a table of the key presses and of the text shown after each. The two last keys are called Convert and Accept there, and "it can be respectively U+0020 (Space key) and Enter" - UI Events, W3C Working Draft, section 4.3.3 Input Method Editors [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
3. The row for し has "si, shi" - Roman characters and corresponding kana, Apple Support [https://support.apple.com/guide/japanese-input-method/roman-characters-and-corresponding-kana-jpim10277/mac](https://support.apple.com/guide/japanese-input-method/roman-characters-and-corresponding-kana-jpim10277/mac)
4. "The compositionend event is fired when a text composition system such as an input method editor completes or cancels the current composition session" - MDN Web Docs, Element: compositionend event [https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event)
5. "typing ‘ㄱ’ (r) and ‘ㅏ’ (k) produces ‘가’ on a Korean keyboard" - Input Method Editor API, W3C Working Group Note, May 2016, section 2.1.2 Radical Composer [https://www.w3.org/TR/ime-api/](https://www.w3.org/TR/ime-api/). "To delete text letter by letter while composing a syllable, choose Jaso" - Korean (Hangul) Input Method User Guide, Apple Support, for macOS 27 [https://support.apple.com/guide/korean-input-method/welcome/mac](https://support.apple.com/guide/korean-input-method/welcome/mac)
6. "Input method editors are used in many situations: To enter Chinese, Japanese, or Korean text using a Latin keyboard" - MDN Web Docs Glossary: Input method editor [https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor](https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor)
7. "Amharic (Ethiopia)" and "Hindi (India)", both in the list under "Input method editors" - Keyboard identifiers and input method editors for Windows, Microsoft Learn [https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-language-pack-default-values](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-language-pack-default-values)
8. "To enter text on a touch screen using handwriting recognition" - MDN Web Docs Glossary: Input method editor [https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor](https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor)
9. "An IME MAY also be used for dictionary-based word completion, such as on mobile devices" - UI Events, W3C Working Draft, Glossary [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/). "it shows a number of suggestions while you are half way through typing a word. This is marked by an underline under the current word that is being typed. It is considered incomplete until you either hit space (indicating ending the word) or explicitly selecting a suggestion" - a maintainer of Vue, about Gboard and some other Android keyboards, v-model on text input on chrome android not updating, 2 April 2019 [https://github.com/vuejs/vue/issues/9777](https://github.com/vuejs/vue/issues/9777)
10. "In response to any dead key press, composition events must be dispatched by the user agent" - UI Events, W3C Working Draft, section 4.3.2 Dead keys [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
11. "Many writing systems have far too many characters to fit on a keyboard and must rely on more complex input methods, which transform keystroke sequences into character sequences" - Internationalization Best Practices for Spec Developers, W3C Group Note, Text input [https://www.w3.org/TR/international-specs/#char_keystroke](https://www.w3.org/TR/international-specs/#char_keystroke)
12. "Use the Down and Up Arrow keys, or the Space bar and Shift-Space bar to move to the next or previous candidate" - Use the candidate window with a Japanese input source on Mac, Apple Support [https://support.apple.com/guide/japanese-input-method/use-the-candidate-window-jpim10262/mac](https://support.apple.com/guide/japanese-input-method/use-the-candidate-window-jpim10262/mac). "To confirm the candidate, press the Return key" and "Press the Escape key to recover the hiragana characters you typed" - Enter Japanese text using a Japanese input source on Mac, Apple Support [https://support.apple.com/guide/japanese-input-method/enter-japanese-text-jpim10265/mac](https://support.apple.com/guide/japanese-input-method/enter-japanese-text-jpim10265/mac)
13. "pressing `Enter` to confirm an IME composition sends the chat message immediately" - Chat input sends message when confirming Japanese IME composition with Enter, a report on GitHub, June 2026 [https://github.com/omnigent-ai/omnigent/issues/433](https://github.com/omnigent-ai/omnigent/issues/433). "the open dropdown selects its active option on that same Enter" - Combobox: the Enter that commits an IME composition selects the active option, a report on GitHub, November 2026, found by reading the code [https://github.com/ng-primitives/ng-primitives/issues/1117](https://github.com/ng-primitives/ng-primitives/issues/1117)
14. People reported a field in Vue that "is not being detected until I insert a number or a space" - v-model on text input on chrome android not updating, 2019 [https://github.com/vuejs/vue/issues/9777](https://github.com/vuejs/vue/issues/9777). Vue still waits, and says what to do: "If you want to respond to these updates as well, use your own input event listener and value binding instead of using v-model" - Form Input Bindings, Vue.js [https://vuejs.org/guide/essentials/forms.html](https://vuejs.org/guide/essentials/forms.html)
15. "Users find and select the result they want without converting, just by typing in phonetic" - Input Method Editor (IME) requirements, Microsoft Learn [https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editor-requirements](https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editor-requirements)
16. "a composition session consists of one compositionstart event, one or more compositionupdate events, and one compositionend event" - UI Events, W3C Working Draft, section 3.6 Composition Events [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
17. "adjusting your UI so it isn't occluded by the touch keyboard or IME candidate window" - Input Method Editor (IME), Microsoft Learn [https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editors](https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editors)
18. "Go to Text Input, then click Edit" - Set up a Japanese input source on Mac, Apple Support, for macOS 27, read 30 December 2026 [https://support.apple.com/guide/japanese-input-method/set-up-the-japanese-input-source-jpim10267/mac](https://support.apple.com/guide/japanese-input-method/set-up-the-japanese-input-source-jpim10267/mac). Choose it in the Input menu: Write in another language on Mac, Apple Support, which says that the new language is also added to your list of preferred languages [https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac](https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac)
19. Our test, December 2026, in Chrome 159 and Firefox 162 on a Mac, without a real IME or a phone. Code sent the three rounds to four fields. The field built as on this page passed all of them, also with a Tab during the composition. One that reacted to every key moved, closed and opened its list. One that waited with everything showed no suggestions for "recipe". One that checked only `isComposing` acted on an Enter that came after the end of the composition, with `keyCode` 229. Apple lists "Windows-like shortcuts" as a setting, and does not say how many times to press Return - Change Japanese input source settings on Mac, Apple Support [https://support.apple.com/guide/japanese-input-method/change-japanese-settings-jpim662a12b9/mac](https://support.apple.com/guide/japanese-input-method/change-japanese-settings-jpim662a12b9/mac)
20. "compositionend may fire before keydown when typing the last character that closes the IME. In these cases, isComposing is false even when the event is part of composition. However, KeyboardEvent.keyCode is still 229 in these cases" - Element: keydown event, MDN [https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)
21. Our test, the same as in source 19
