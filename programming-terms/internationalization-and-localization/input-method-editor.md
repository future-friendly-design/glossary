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
updated: 2026-12-30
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
| Presses `s` | s |
| Presses `i` | し, the [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) for the sound "shi" |
| Presses the space bar | 詩, a character that means poem and is also said "shi" |
| Presses the space bar again | 市, the character that means city |
| Presses Enter, until the underline is gone | 市, now part of the text |

All these keys made one [character](../text-in-software/character.md), and the field showed four different things on the way.<sup>2</sup> Typing `shi` gives the same し as `si`.<sup>3</sup> The time from the first key to the last one is called a composition. It ends when the person accepts the text, or cancels it.<sup>4</sup>

<figure><img src="../../.gitbook/assets/ime-search-field.png" alt="A search field with the character 市, underlined. Below it is a large list with the rows of the product. A small list with 詩 and 市 covers the left part of the first two rows, and 市 is selected."><figcaption><p>A drawing of a search field during a composition. The small list comes from the IME, and it covers the list of the product.</p></figcaption></figure>

**An IME is easy to mix up with a [keyboard layout](keyboard-layout.md).** A layout is a fixed rule: with the French layout, one key gives `é`, every time. An IME asks the person to choose: `shi` gives し, and then 詩 or 市. People often use both at once, because the keys that they press for the IME come from a layout.

People use an IME to type Chinese, Japanese and Korean.<sup>5</sup> Other people can have text in a field that is not finished yet too:

* Somebody writes by hand on a touch screen.<sup>6</sup>
* A phone suggests the rest of a word.<sup>7</sup>
* On some keyboard layouts, people press `^` and then `e` to write `ê`, a letter with an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md). This needs no IME, but browsers have to report a composition here too.<sup>8</sup>

Input method editors are one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>9</sup> That is the design and development work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), an input method editor is part of how people type into your [components](../../design-terms/component.md), and is related to the text field and to everything that is built with it, such as a search or a chat. It matters because the text in the field is not finished while the person is still choosing. So your team has to decide when a text field may react: at each key, or only when the person has confirmed the text. Then people can finish a word before the product does something with it.

Say your product has a search field with a list of suggestions, and it opens in Japan. In English, everything works. In Japanese, people say that the list jumps, and closes. The IME and your component can both react to the same keys:

| Key | What the person wants from the IME<sup>10</sup> | What your component can do with it |
| --- | --- | --- |
| A letter | し in the field | It searches for `s`, and then for し. The list jumps |
| Arrow down | The next character in the small list | It moves down in its own list too |
| Escape | Back to the symbols that they typed | It closes the list |
| Enter | "Use this one" | It opens the row that is selected, and closes the list. In a chat, it sends half a message |

In 2026, people reported a chat that sent the message at this Enter, and a list that took the wrong row.<sup>11</sup>

The team takes these steps:

1. **Write in the specification when the field reacts.** The designer does this for each text field:

   | At each key | Only when the text is confirmed |
   | --- | --- |
   | The field grows with the text. The placeholder, the example text in an empty field, goes away | Searching, sending, choosing a row, showing an error, stopping at a limit |

   Your team can decide otherwise for a search. Microsoft describes one that shows results already for し, before the person has chosen 市.<sup>12</sup> Do this only if your search finds the right things for し. Ask people who type Japanese which way they want.

2. **Build it.** The browser tells the code when a composition starts (`compositionstart`) and ends (`compositionend`).<sup>13</sup> While it runs, the component ignores the arrows, Escape and Enter. For the Enter that accepts the text, see "Common mistake".
3. **Draw the field with text that is not finished.** The underline and the small list come from the IME. But the small list can cover your suggestions or an error message. The designer draws it on top, as in the picture. If it hides something that people need at this moment, move your own list or message, for example above the field. Microsoft asks for this check too.<sup>14</sup>
4. **Test it, also when nobody on the team reads Japanese.** On a Mac, open System Settings, Keyboard. Under Text Input, choose Edit, add "Japanese - Romaji", and choose it in the Input menu at the top of the screen.<sup>15</sup> For Windows, Microsoft has [a page](https://support.microsoft.com/en-us/windows/microsoft-japanese-ime-da40471d-6b91-4042-ae8b-713a96476916). Then click into the search field and type `shi`. Press the space bar twice and the arrow down once. Then press Enter until the underline is gone. That can take two presses, depending on the settings:
   * While there is an underline: your own list has not changed, moved or closed, unless your specification allows a search here.
   * When it is gone: the characters are in the field, and a search shows results for them. No row was opened, and no message was sent.
   * Now press Enter once more: the component does what your specification says for Enter, such as sending the message.

   Do the same in Chrome, Firefox and Safari, and in every field: chat, tags, and fields with a limit. After the test, remove the IME, and also Japanese from the list of languages, where the Mac has put it. We took the steps from Apple's pages, and have not tried them with a real IME. In Chrome 159, code that acted like an IME gave these results.<sup>16</sup> If you see something else, type the same in a plain text field on another website first, to see what the IME does.

5. **Then ask people who type Chinese, Japanese or Korean every day** to use the fields, on a computer and on a phone. They also type other things, such as [full-width](../text-in-software/full-width.md) digits like `０`.

### Common mistake

**Checking only `isComposing`.** This is a value that tells the code whether a composition is running. The composition can end just before the last Enter arrives. Then `isComposing` is false, and that Enter opens a row or sends the message.<sup>17</sup> The developer also checks whether `keyCode` is 229, a number that marks a key that the IME has used. In our test, a field that checked only the first value reacted to such an Enter, and a field that checked both did not.<sup>18</sup>

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To design a text field: when is the text finished? (6)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. The field can show several that the person does not want before the right one, so a limit on the length should wait until they confirm
* [Component](../../design-terms/component.md): a reusable piece of an interface. A text field is one, and a search or a chat is often built with it, so say in its specification what it does until the person confirms the text
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write the rule for text that is not finished once, for the text field, so that each search and each chat does not need its own
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. On some keyboards people press `^` and then `e` to write `ê`, so text that is not finished yet can happen in French too
* [Full-width](../text-in-software/full-width.md): a wide form of a digit or a letter. Turn wide digits into ordinary ones when the person sends the form, and not while they are still typing
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. The ones in the field may still be replaced. Do not send a message on an Enter pressed while the person is choosing, because that Enter can mean "use this one"

</details>

<details>

<summary>To know who types this way: which languages, and on which keyboards? (4)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. It has far more characters than a keyboard has keys, so people often type a sound and then choose
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): one of the scripts used to write Japanese. Its symbols can appear in the field first and then be replaced, so wait to search or to show an error until the person confirms
* [Keyboard layout](keyboard-layout.md): the setting that decides which character each key gives. It always gives the same one, while an input method editor usually lets the person choose, so test with both
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Chinese, Japanese and Korean are the best-known cases, and word suggestions on a phone can work the same way in others

</details>

<details>

<summary>Backlinks: 10 pages that link to Input method editor (IME)</summary>

**Internationalization & localization terms (2):** [Internationalization (i18n)](internationalization.md) · [Keyboard layout](keyboard-layout.md)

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
5. "Input method editors are used in many situations: To enter Chinese, Japanese, or Korean text using a Latin keyboard" - MDN Web Docs Glossary: Input method editor [https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor](https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor)
6. "To enter text on a touch screen using handwriting recognition" - MDN Web Docs Glossary: Input method editor [https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor](https://developer.mozilla.org/en-US/docs/Glossary/Input_method_editor)
7. "An IME MAY also be used for dictionary-based word completion, such as on mobile devices" - UI Events, W3C Working Draft, Glossary [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
8. "In response to any dead key press, composition events must be dispatched by the user agent" - UI Events, W3C Working Draft, section 4.3.2 Dead keys [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
9. "Many writing systems have far too many characters to fit on a keyboard and must rely on more complex input methods, which transform keystroke sequences into character sequences" - Internationalization Best Practices for Spec Developers, W3C Group Note, Text input [https://www.w3.org/TR/international-specs/#char_keystroke](https://www.w3.org/TR/international-specs/#char_keystroke)
10. "Use the Down and Up Arrow keys, or the Space bar and Shift-Space bar to move to the next or previous candidate" - Use the candidate window with a Japanese input source on Mac, Apple Support [https://support.apple.com/guide/japanese-input-method/use-the-candidate-window-jpim10262/mac](https://support.apple.com/guide/japanese-input-method/use-the-candidate-window-jpim10262/mac). "To confirm the candidate, press the Return key" and "Press the Escape key to recover the hiragana characters you typed" - Enter Japanese text using a Japanese input source on Mac, Apple Support [https://support.apple.com/guide/japanese-input-method/enter-japanese-text-jpim10265/mac](https://support.apple.com/guide/japanese-input-method/enter-japanese-text-jpim10265/mac)
11. "pressing `Enter` to confirm an IME composition sends the chat message immediately" - Chat input sends message when confirming Japanese IME composition with Enter, a report on GitHub, June 2026 [https://github.com/omnigent-ai/omnigent/issues/433](https://github.com/omnigent-ai/omnigent/issues/433). "the open dropdown selects its active option on that same Enter" - Combobox: the Enter that commits an IME composition selects the active option, a report on GitHub, November 2026, found by reading the code [https://github.com/ng-primitives/ng-primitives/issues/1117](https://github.com/ng-primitives/ng-primitives/issues/1117)
12. "Users find and select the result they want without converting, just by typing in phonetic" - Input Method Editor (IME) requirements, Microsoft Learn [https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editor-requirements](https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editor-requirements)
13. "a composition session consists of one compositionstart event, one or more compositionupdate events, and one compositionend event" - UI Events, W3C Working Draft, section 3.6 Composition Events [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
14. "adjusting your UI so it isn't occluded by the touch keyboard or IME candidate window" - Input Method Editor (IME), Microsoft Learn [https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editors](https://learn.microsoft.com/en-us/windows/apps/design/input/input-method-editors)
15. "Go to Text Input, then click Edit" - Set up a Japanese input source on Mac, Apple Support, for macOS 27, read 30 December 2026 [https://support.apple.com/guide/japanese-input-method/set-up-the-japanese-input-source-jpim10267/mac](https://support.apple.com/guide/japanese-input-method/set-up-the-japanese-input-source-jpim10267/mac). Choose it in the Input menu: Write in another language on Mac, Apple Support, which says that the new language is also added to your list of preferred languages [https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac](https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac)
16. Our test, December 2026, in Chrome 159 on a Mac without a real IME. Code sent the steps of the table to three fields. The field that reacted at each key searched for s, し, 詩 and 市, and acted on Escape, on the arrow and on both Enters. The two fields that waited searched once, for 市, and acted only on the second Enter. A real IME can need another Enter before that: Apple lists "Windows-like shortcuts" as a setting, and does not say how many times to press Return - Change Japanese input source settings on Mac, Apple Support [https://support.apple.com/guide/japanese-input-method/change-japanese-settings-jpim662a12b9/mac](https://support.apple.com/guide/japanese-input-method/change-japanese-settings-jpim662a12b9/mac)
17. "compositionend may fire before keydown when typing the last character that closes the IME. In these cases, isComposing is false even when the event is part of composition. However, KeyboardEvent.keyCode is still 229 in these cases" - Element: keydown event, MDN [https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)
18. Our test, December 2026, in Chrome 159 on a Mac. Code sent the last Enter after the end of the composition, with `isComposing` false and `keyCode` 229. We did not try it in Safari or Firefox
