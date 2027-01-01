---
term: Keyboard layout
slug: keyboard-layout
aliases: []
level: foundational
depth: deep
summary: >-
  A keyboard layout is the set of rules that decides which character appears
  when a person presses a key on a keyboard or taps one on a screen.
related:
  - input-method-editor
  - internationalization
  - locale
child_of: internationalization
contrasts_with:
  - input-method-editor
status: voice-passed
updated: 2027-01-01
contributors:
  - sam-gordashko
further_reading:
  - title: 'KeyboardEvent: code property (MDN)'
    url: https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/code
    type: code
  - title: CLDR Keyboard Working Group (Unicode)
    url: https://cldr.unicode.org/index/keyboard-workgroup
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Keyboard layout

## Definition

A keyboard layout is the set of rules that decides which character appears when a person presses a key on a keyboard or taps one on a screen.<sup>1</sup>

For example, here are the same keys under two layouts:

<figure><img src="../../.gitbook/assets/keyboard-us-french.png" alt="The left part of two keyboards. On the United States layout, Z is the first key of the bottom row. On the French layout, called AZERTY, Z is the second key of the top row, and W is the first key of the bottom row."><figcaption><p>A drawing. The blue key gives "Z". On the French layout, "W" stands in the old place of "Z", with the dashed line.</p></figcaption></figure>

The layout is a setting in the software. The keys stay where they are, and the layout changes what they give.<sup>2</sup> So the print on a key can be wrong.<sup>3</sup> For example, the key with 2 on a keyboard from the United States gives é with the French layout, and 2 only together with Shift.<sup>4</sup>

On a phone, the keyboard on the screen has a layout too. People hold a key down to get more [characters](../text-in-software/character.md), such as a letter with an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md).<sup>5</sup> Some physical keyboards have a key for the accent alone. It types nothing until the next key: ^ and then "e" give ê.<sup>6</sup>

One [language](../../language-terms/linguistics/language.md) can have several layouts.<sup>7</sup> So the language does not say where the keys are.

**A keyboard layout is easy to mix up with an [input method editor (IME)](input-method-editor.md).** A layout is a fixed rule: with the French layout, one key gives é. An IME makes other characters from what the layout gives. In Korean, ㄱ and ㅏ become 가.<sup>8</sup> In Japanese, "shi" becomes し, and the person can choose 詩 or 市.

**Many languages have no good layout.** For most of the world's languages, support for typing is missing, or it does not give people what they need.<sup>9</sup> After a [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages, gets into [Unicode](../text-in-software/unicode.md), the shared list of characters, it often takes many years until people can type it.<sup>10</sup> [CLDR](cldr.md), a shared collection of data about languages, has a format in which a community can describe its layout.<sup>11</sup>

Keyboard layouts are one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>12</sup> That is the design and development work that makes a product able to be adapted to other languages and places.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a keyboard layout is part of how people type and give commands in your product, and is related to the [components](../../design-terms/component.md) with a shortcut, such as a menu, and to the languages you support. It matters because a shortcut that was chosen on one keyboard can do something else on another, or nothing. So your team has to decide what each shortcut stands for: a character, or the place of a key. Then people press the key that they see in the menu, and get what they expect.

Say your team builds a drawing tool on keyboards from the United States, and Ctrl+Z is undo. The code can ask for the character that the key gives (`key`), or for the place of the key (`code`).<sup>13</sup> The developer chose the place. Then a colleague in France presses Ctrl and "Z", and nothing is undone, because the code waits for the key in the bottom row. In December 2026, somebody with a French layout pressed Ctrl+Z in a program, and it changed the background picture of their screen.<sup>14</sup>

Asking only for the character has a problem too: with an Arabic, Greek or Russian layout, no key gives a "z":<sup>15</sup>

| What the code asks for | French or German, the key that gives "z" | Russian, the key that gives я, in the place of "Z" |
| --- | --- | --- |
| The place | Nothing | Undo |
| The character | Undo | Nothing |
| The rule in step 3 | Undo | Undo |

The team takes these steps:

1. **The designer lists the shortcuts, with what each one stands for.** Undo and save are characters, because people know them by the letter: Ctrl+Z, Ctrl+S. A shortcut that depends on where the fingers rest is a place. Many games use "W", "A", "S" and "D" to move. On a French keyboard, the same places have "Z", "Q", "S" and "D".<sup>16</sup>
2. **Choose keys that people have.** The square bracket (\[), the slash (/) and the backslash (\\) are easy on a United States keyboard, and other layouts may not have a key for them.<sup>17</sup> So for a command such as Ctrl+\[, the designer chooses a letter that nothing else uses, not even the browser.
3. **Build it.** The designer gives the developer this rule: "For a shortcut with a letter, compare the letter that the key gives (`key`), and ignore capitals. When the key gives a character of another script, such as я, compare the place (`code`). For a shortcut that is a place, compare only the place." TanStack Hotkeys, an open-source library, has such a rule, and [explains it](https://tanstack.com/hotkeys/latest/docs/guides/key-matching-and-layouts).<sup>18</sup> On some layouts, a key in the place of a letter gives something else, such as the question mark (;) in Greek or an apostrophe (') in Sinhala. There, the shortcut does nothing.
4. **Show the key in the menu.** For a letter, show that letter, such as Ctrl+Z. A sign such as the backslash (\\) needs other keys on other layouts, so show those, as VS Code, a program for writing code, does: Cmd+\ becomes Ctrl+Shift+Alt+Cmd+7 for German.<sup>19</sup>
5. **Give every shortcut a second way,** such as a button or a menu, and let people change it. For a shortcut that is one character alone, such as "N", the accessibility standard WCAG 2.2 has a requirement at Level A. One of these has to be true: people can turn the shortcut off, people can add a key such as Ctrl to it, or it works only while people are using that part of the page.<sup>20</sup>
6. **Test it.** Somebody adds the French, German and Russian layouts to a computer. On a Mac, this is in System Settings, Keyboard, Text Input, Edit. "Show Keyboard Viewer" in the Input menu then shows what each key gives.<sup>21</sup> After a change in the drawing, press Ctrl, or Cmd on a Mac, with these keys:
   * French, the key that gives "z": undo.
   * Russian, the key that gives я: undo.
   * German, the key that gives "y", in the place of "Z": no undo.

   The developer finds the cause of a difference. Often the code does not follow the rule in step 3.

   Test on Windows too. With Cmd, the Russian layout of a Mac gives "z", so a mistake can stay hidden.<sup>22</sup> We ran these cases in Chrome 159 and Firefox 162 with key presses sent by code, and not with a real layout.

When you add a language, ask the people who write it how they type today, and which layout they use. Test every text field in that way. The page on [endangered languages](../../language-terms/linguistics/endangered-language.md) lists what else a language needs, such as a [font](../fonts/font.md).

### Common mistake

**Naming a key by its place.** "Press the key next to 1" means 2 in the United States and é on a French layout. The writer names the character, "press Z", and never the place. For a shortcut that stands for a place, the writer shows a picture of the keyboard with the place marked.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To choose a shortcut or test a field: what does each key do? (5)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. The key marked 2 in the United States gives é on a French layout, so a shortcut on 2 needs Shift there
* [Component](../../design-terms/component.md): a reusable piece of an interface. Write beside each shortcut in its specification whether it is a character or a place, because the developer cannot see that in the design
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Choose the rule for shortcuts there once, so that undo works in the same way in every product
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Some layouts have a key that types no finished character until the next key, so a field should not show an error at that key
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Several layouts can be in use for one language, so its name does not tell you where the keys are

</details>

<details>

<summary>To support a language fully: can people type it, and not only read it? (6)</summary>

* [CLDR](cldr.md): a shared collection of data about languages. Its format for describing layouts does not cover input method editors, so look for those separately for Chinese or Japanese
* [Endangered language](../../language-terms/linguistics/endangered-language.md): a language that may fall out of use. Being able to type it is one of five steps, from the spelling to the form field, so check the others too
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. With the right one people can read their language in your product, and may still have no way to type it
* [Input method editor (IME)](input-method-editor.md): software that makes other characters from what the keys give. Some languages need one, because the keys do not offer every character that people want to write
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. The keyboard on a phone can also hide some of them behind a long press, so test how people reach each one
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. A script can be in it for many years before people have a keyboard for that script

</details>

<details>

<summary>Backlinks: 12 pages that link to Keyboard layout</summary>

**Internationalization & localization terms (4):** [CLDR](cldr.md) · [Input method editor (IME)](input-method-editor.md) · [Internationalization (i18n)](internationalization.md) · [Localization (l10n)](localization.md)

**Writing systems & script terms (4):** [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (4):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Language](../../language-terms/linguistics/language.md) · [SILICON](../../language-terms/linguistics/silicon.md) · [UNESCO endangerment scale](../../language-terms/linguistics/unesco-endangerment-scale.md)

</details>

### Further learning

* Code & specs: [KeyboardEvent: code property (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/code)
* Foundations: [CLDR Keyboard Working Group (Unicode)](https://cldr.unicode.org/index/keyboard-workgroup)

## Cited sources

1. Key map: "The basic mapping between hardware or on-screen positions and the output characters for each set of modifier combinations associated with a particular layout" - Unicode Technical Standard #35, version 49, Part 7: Keyboards, Definitions [https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html)
2. "While the arrangement of keys on a keyboard may be fixed, the mapping of those keys may vary" - Unicode Technical Standard #35, version 49, Part 7: Keyboards, Definitions [https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html)
3. "the visual appearance of the key has no bearing on its digital representation, and in many configurations may be completely inaccurate" - UI Events, W3C Working Draft, section 4.1.1 Key Legends [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
4. Table "Handling the "2" Key (with and without Shift pressed) on various keyboard layouts", whose rows give 2 for US, and é and 2 for French - UI Events, W3C Working Draft, section 4.2.3 code Examples [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
5. Long-press key: "Secondary keys typically provide access to variants of the top level key, such as accented variants" - Unicode Technical Standard #35, version 49, Part 7: Keyboards, Definitions [https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html)
6. "in many Latin keyboards hitting the ^ dead-key followed by the e key produces ê" - Unicode Technical Standard #35, version 49, Part 7: Keyboards, Definitions [https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html)
7. "The layout attribute describes the layout pattern, such as QWERTY, DVORAK, INSCRIPT, etc. typically used to distinguish various layouts for the same language" - Unicode Technical Standard #35, version 49, Part 7: Keyboards, Element: info [https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-keyboards.html)
8. "typing ‘ㄱ’ (r) and ‘ㅏ’ (k) produces ‘가’ on a Korean keyboard" - Input Method Editor API, W3C Working Group Note, May 2016, section 2.1.2 Radical Composer [https://www.w3.org/TR/ime-api/](https://www.w3.org/TR/ime-api/). "To delete text letter by letter while composing a syllable, choose Jaso" - Korean (Hangul) Input Method User Guide, Apple Support, for macOS 27 [https://support.apple.com/guide/korean-input-method/welcome/mac](https://support.apple.com/guide/korean-input-method/welcome/mac)
9. "keyboard support for most of the world’s languages is either completely missing or often does not adequately support the input needs of language communities" - CLDR Keyboard Working Group, Unicode CLDR [https://cldr.unicode.org/index/keyboard-workgroup](https://cldr.unicode.org/index/keyboard-workgroup)
10. "input support often lags many years behind when a script is added to Unicode" - CLDR Keyboard Working Group, Unicode CLDR [https://cldr.unicode.org/index/keyboard-workgroup](https://cldr.unicode.org/index/keyboard-workgroup)
11. "CLDR will also become the point of contact for keyboard authors and language communities to submit new or updated keyboard layouts to serve those user communities" - CLDR Keyboard Working Group, Unicode CLDR [https://cldr.unicode.org/index/keyboard-workgroup](https://cldr.unicode.org/index/keyboard-workgroup)
12. "nor that keyboards are the same all over the world" - Internationalization Best Practices for Spec Developers, W3C Group Note, Text input [https://www.w3.org/TR/international-specs/#char\_keystroke](https://www.w3.org/TR/international-specs/#char_keystroke)
13. "The key attribute is intended for users who are interested in the meaning of the key being pressed, taking into account the current keyboard layout" and "code holds a string that identifies the physical key being pressed. The value is not affected by the current keyboard layout or modifier state, so a particular key will always return the same value" - UI Events, W3C Working Draft, sections 4.2.2 and 3.5.1 [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/)
14. "on AZERTY Ctrl+Z (undo) sets the wallpaper" - a report on GitHub, 16 December 2026, repaired on 27 December [https://github.com/Trendorin/yami-view/issues/1](https://github.com/Trendorin/yami-view/issues/1)
15. "the v key on a US layout and the ر key on an Arabic layout will generate different events even though they are the same physical key" - UI Events, W3C Working Draft, section 4.3.1 Modifier keys [https://www.w3.org/TR/uievents/](https://www.w3.org/TR/uievents/). Our test, December 2026, in Chrome 159 and Firefox 162: code sent these keys with Ctrl to a page with each of the three kinds of code
16. "Use the WASD (ZQSD on AZERTY) keys to move and steer" - KeyboardEvent: code property, MDN [https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/code](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/code)
17. "Figma’s default keyboard shortcuts are based on the layout of a US QWERTY keyboard. Some of the keys in these shortcuts aren’t available in other languages or layouts" - Select keyboard layout, Figma Learn, read 30 December 2026 [https://help.figma.com/hc/en-us/articles/5665442977431-Select-keyboard-layout](https://help.figma.com/hc/en-us/articles/5665442977431-Select-keyboard-layout)
18. "On a Russian, Greek, Hebrew, or other non-Latin layout, the S key types a local character like ы. Logical bindings such as Mod+S fall back to the key's position" - Key Matching & Layouts, TanStack Hotkeys, read 30 December 2026 [https://tanstack.com/hotkeys/latest/docs/guides/key-matching-and-layouts](https://tanstack.com/hotkeys/latest/docs/guides/key-matching-and-layouts). We read this page, and did not try the library. That Greek has the question mark (;) in the place of Q, and Sinhala the apostrophe (') in the place of Z, is from the keyboard layouts of a Mac, which we read as data
19. "keyboard shortcut Cmd+\ in US keyboard layout will be shown as Ctrl+Shift+Alt+Cmd+7 when the layout is changed to German" - Keyboard shortcuts for Visual Studio Code, Microsoft [https://code.visualstudio.com/docs/configure/keybindings](https://code.visualstudio.com/docs/configure/keybindings)
20. "The keyboard shortcut for a user interface component is only active when that component has focus", the third of the three ways - Understanding Success Criterion 2.1.4: Character Key Shortcuts (Level A), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)
21. "You can click Show Keyboard Viewer in the Input menu to see the keyboard layout for the language that’s currently selected" - Write in another language on Mac, Apple Support, read 30 December 2026 [https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac](https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac)
22. The keyboard layouts of a Mac, read as data in December 2026: in 116 of the 117 layouts with no letter from a to z, the key in the place of Z gives "z" together with Cmd. We did not check what a browser then reports
