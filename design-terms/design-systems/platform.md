---
term: Platform
slug: platform
aliases:
  - platforms
keywords:
  - platforms
tags:
  - design-system
level: foundational
depth: core
summary: "A platform is a foundational environment or framework to build and run applications and services that have specific requirements."
related:
  - design-system
  - theme
  - theme-dimension
  - design-token
  - style-dictionary
  - component-library
child_of: design-system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Automatic platform adaptations (Flutter)"
    url: https://docs.flutter.dev/ui/adaptive-responsive/platform-adaptations
    type: code
license: CC-BY-4.0
---

# Platform

## Definition

A platform is a foundational environment or framework to build and run applications and services that have specific requirements.

An application is a program people use, often called an app, and a framework is ready-made code that developers build on. For example, Android and iOS, the operating systems for mobile devices, are considered platforms. They have different requirements for coding and styling the same parts of an app, such as a button. The web is often counted as a platform too.

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, may have to work on one platform or on several.

### Why it matters in design systems

Scroll past the end of a list on an iPhone, and the list moves a little further and snaps back.<sup>1</sup> On an older Android phone, you may see a glow at the edge instead.<sup>2</sup> Even the letters can differ. The usual [typeface](../../programming-terms/fonts/typeface.md) is Roboto on Android and San Francisco on iOS.<sup>3</sup> These are two platforms, the systems that apps are built for and run on, and people get used to how theirs behaves.

So a design made for one platform doesn't always fit another. A team that draws a button for the web and hands it to the people who build the iPhone app has left them with questions: which parts have to look the same, and which parts should follow the phone?

A design system, the set of related systems that manage a team's design decisions, can answer those questions once for everyone. When it says which platforms it serves, and what may change between them, a product can feel like itself everywhere and still feel at home on each device. When it doesn't, each platform slowly gets a design of its own.

### How teams do it

Design systems and tools count different things as a platform.

| Who | What it lists as platforms |
| --- | --- |
| [Fluent 2](https://fluent2.microsoft.design/get-started/develop), by Microsoft | iOS, Android and Windows, and also two ways of building for the web, React and Web Components.<sup>4</sup> Each one has its own library of code<sup>5</sup> |
| [React Native](https://reactnative.dev/docs/platform-specific-code), a framework for building one app for several platforms | iOS and Android, and others such as the web.<sup>6</sup> The code can check which one it is running on<sup>7</sup> |
| [Figma](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections), a design tool | Web, Android and iOS. A [variable](../figma-variable.md), a value stored in Figma, can have a different name in the code of each one<sup>8</sup> |
| [Style Dictionary](https://styledictionary.com/reference/config/), a tool that turns [design tokens](../design-token.md), which are named design decisions, into code | Anything you want to make files for.<sup>9</sup> You choose the names yourself<sup>10</sup> |

The last one is the widest. In [Style Dictionary](../design-tokens/style-dictionary.md), "platform" can be a file format, so ask what someone means when they say that tokens are built for four platforms.

### Future friendly approach to platforms

**Treat the platform as one more context for your theme.** A [theme](../theme.md) is the styling decisions for a specific context. A [brand](../design-tokens/brand.md) is one context, and a platform can be another, sitting beside it. You switch the platform, and only the decisions that belong to it change.

Here is a made-up example. A company has its own colours, and it wants the messages for "it worked" and "something went wrong" to look the way they do on each phone.

| Decision | Web | iOS | Android |
| --- | --- | --- | --- |
| Brand colour | the brand's blue | the brand's blue | the brand's blue |
| Success colour | the web green | the iOS green | the Android green |
| Danger colour | the web red | the iOS red | the Android red |

The names stay the same on all three, and the platform supplies the values. [Theme dimension](../design-tokens/theme-dimension.md) shows how a switch like this works together with others, such as light and dark.

If you have more than one platform to think about, start here.

* **Ask how the app is built.** One set of components can serve the web, iOS and Android. A fully native app, built separately for each platform with that platform's own code, is a different job.
* **Talk to someone who knows the platform.** What is different? What stays the same? You don't have to know iOS and Android by heart to ask.
* **Let your files follow the code.** If the web, iOS and Android each have code of their own, try a separate [component library](component-library.md) for each one, so that a developer opens only the one they need. If the same designers work on all three every day, one shared file may suit you better.

***

## References

**Parent:** [Design system](../design-system.md)

### Related terms and mentions

<details>

<summary>To design for more than one platform: what can change, and what stays the same? (5)</summary>

* [Brand](../design-tokens/brand.md): one kind of theme. The brand's blue can be the same everywhere while the green for "it worked" is different on iOS and Android
* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes. A phone and a tablet can run the same platform, so plan for sizes separately
* [Theme](../theme.md): the styling decisions for one context. The platform can be that context, so the names stay the same and your team sets the values for each platform
* [Theme dimension](../design-tokens/theme-dimension.md): one switch, such as brand, or light and dark. The platform can be a switch of its own, so iOS can be combined with dark mode
* [Typeface](../../programming-terms/fonts/typeface.md): the design of the symbols and marks of a script. The usual one is Roboto on Android and San Francisco on iOS, so decide whether your brand's typeface replaces them

</details>

<details>

<summary>To hand a design to the people who build it: what does each platform need? (4)</summary>

* [Component library](component-library.md): the collection of components a team publishes. When the web, iOS and Android each have their own code, a library for each can help a developer open only one
* [Design token](../design-token.md): a design decision written down with a name. It belongs to no platform, so tools can turn it into the code that each one needs
* [Figma variable](../figma-variable.md): a value saved under a name in Figma. It can show a different name for the code of the web, Android and iOS
* [Style Dictionary](../design-tokens/style-dictionary.md): a tool that turns tokens into code. It uses the word "platform" for any set of files you ask it to make, so four platforms there may not be four kinds of device

</details>

<details>

<summary>Backlinks: 11 pages that link to Platform</summary>

**Design systems (3):** [Component library](component-library.md) · [Design system](../design-system.md) · [Theme](../theme.md)

**Language & linguistic terms (1):** [SILICON](../../language-terms/linguistics/silicon.md)

**Design tokens (6):** [Brand](../design-tokens/brand.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Design token](../design-token.md) · [Style Dictionary](../design-tokens/style-dictionary.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Token flattening](../design-tokens/token-flattening.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

</details>

### Further learning

* Code & specs: [Automatic platform adaptations (Flutter)](https://docs.flutter.dev/ui/adaptive-responsive/platform-adaptations)

## Cited sources

1. "On iOS, scrolling past the edge of a scrollable overscrolls with increasing resistance and snaps back." - Automatic platform adaptations, Flutter [https://docs.flutter.dev/ui/adaptive-responsive/platform-adaptations](https://docs.flutter.dev/ui/adaptive-responsive/platform-adaptations)
2. "On Android 11 and earlier, the visual elements display a glow effect." - Animate a scroll gesture, Android Developers [https://developer.android.com/develop/ui/views/touch-and-input/gestures/scroll](https://developer.android.com/develop/ui/views/touch-and-input/gestures/scroll)
3. "the typography automatically defaults to the font family appropriate for the platform. Android uses the Roboto font. iOS uses the San Francisco font." - Automatic platform adaptations, Flutter [https://docs.flutter.dev/ui/adaptive-responsive/platform-adaptations](https://docs.flutter.dev/ui/adaptive-responsive/platform-adaptations)
4. "React Web Components iOS Android Windows" - Develop, Fluent 2 Design System (Microsoft), the list under “Pick your platform” [https://fluent2.microsoft.design/get-started/develop](https://fluent2.microsoft.design/get-started/develop)
5. "Fluent’s cohesive design language is carried through each platform-specific Fluent UI library" - Develop, Fluent 2 Design System (Microsoft) [https://fluent2.microsoft.design/get-started/develop](https://fluent2.microsoft.design/get-started/develop)
6. "other platforms, web for example" - Platform-Specific Code, React Native [https://reactnative.dev/docs/platform-specific-code](https://reactnative.dev/docs/platform-specific-code)
7. "React Native provides a module that detects the platform in which the app is running." - Platform-Specific Code, React Native [https://reactnative.dev/docs/platform-specific-code](https://reactnative.dev/docs/platform-specific-code)
8. "You can create one name per platform, including Web, Android, and iOS." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
9. "A platform is a build target that tells Style Dictionary how to properly transform and format your design tokens for output to a specific platform." - Configuration, Style Dictionary [https://styledictionary.com/reference/config/](https://styledictionary.com/reference/config/)
10. "You can have as many platforms as you need and you can name them anything, there are no restrictions." - Configuration, Style Dictionary [https://styledictionary.com/reference/config/](https://styledictionary.com/reference/config/)
