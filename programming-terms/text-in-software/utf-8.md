---
term: UTF-8
slug: utf-8
aliases: []
level: foundational
depth: deep
summary: >-
  UTF-8 is the most common way to store Unicode text on the web, using one to
  four bytes per character.
related:
  - utf-16
  - character-encoding
  - unicode
  - code-point
child_of: character-encoding
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Encoding Standard (WHATWG)
    url: https://encoding.spec.whatwg.org/
    type: code
  - title: UTF-8 Encoding Form (Unicode Glossary)
    url: https://www.unicode.org/glossary/#utf_8_encoding_form
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# UTF-8

## Definition

UTF-8 is the most common way to store Unicode text on the web, using one to four bytes per character.<sup>1</sup>

For example, the letter "A" takes one byte, é takes two, and 👍 takes four. The न of [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), the [script](../../language-terms/writing-systems-and-scripts/script.md) that Hindi is written in, takes three. A byte is a small number, from 0 to 255, and storage is measured in bytes.

[Unicode](unicode.md) is the standard that aims to give every [character](character.md) a number. UTF-8 is a [character encoding](character-encoding.md), a rule that turns each of those numbers into bytes, and back again. It is the one to use for files and the web.

What a reader counts as one character can be several for software, and each one takes its own bytes:

| Text | [Grapheme clusters](grapheme-cluster.md), roughly what a reader counts | Characters | Bytes in UTF-8 |
| --- | --- | --- | --- |
| Anna | 4 | 4 | 4 |
| Άννα, the same name in [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) | 4 | 4 | 8 |
| दीपिका (Deepika), a Hindi name | 3 | 6 | 18 |
| 王小明 (Wang Xiaoming), a Chinese name | 3 | 3 | 9 |
| 👨‍👩‍👧, one emoji made of five characters | 1 | 5 | 18 |

How many bytes a character takes depends mostly on its script, the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) that it belongs to.<sup>2</sup> Plain English letters take one. Letters of modern Greek and Russian take two. Characters of Hindi, [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) and Korean take three, and so do the common ones of Chinese. Many historic scripts take four, and so do some that people use today, such as Adlam.

UTF-8 saves plain English text exactly as an older encoding, ASCII, does.<sup>3</sup> So that text usually looks right even when software reads a file in the wrong way, and the mistake shows only at an é or a न.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), UTF-8 is part of the code that stores text, and is related to the scripts that people write in and to the [components](../../design-terms/component.md) that they type in, such as a form field. It matters because a limit in bytes can have room for a long English name, and not for a short Hindi one. So your team has to decide how much room the database, the place where a product keeps its saved data, gives to the longest text that a field accepts. Then a name that fits in the field is also saved whole.

Say a name field accepts 20 grapheme clusters, and the database has room for 20 bytes. Katherine Richardson has 20 characters, takes 20 bytes, and is saved. दीपिका शर्मा (Deepika Sharma) is only 6 grapheme clusters, and takes 34 bytes. The field accepts the name. Then the database refuses it, or cuts it short.<sup>4</sup>

So the designer writes "20 grapheme clusters" beside the field, and asks a developer for more room in the database. How much? An example by Unicode puts a limit of 300 grapheme clusters beside one of 3000 bytes.<sup>5</sup> That is ten bytes for each cluster. So multiply the limit that people see by ten: 200 bytes for 20 clusters, and 500 for 50. If the database counts characters and not bytes, the same number leaves at least as much room, because each character takes at least one byte.

This is a place to start, and not a guarantee. For a limit below 8, ask for more, because one short word can go over it: राष्ट्र ("nation") is 2 clusters and 21 bytes. And 20 of the family emoji take 360 bytes. So the designer also writes the message that people see when a text is too long to save.

These texts show whether a text that fits in the field is also saved whole. They are for a limit of 20. For another limit, repeat राष्ट्रीय, which is 3 clusters, as many times as fits in the limit, and the emoji as many times as the limit. For 50, that is 16 times and 50 times. A developer saves each one and opens it again:

| Save this | What has to happen |
| --- | --- |
| राष्ट्रीय ("national") six times, without spaces: 18 clusters and 162 bytes | It is saved whole |
| The longest names that readers of each script give you, up to 20 clusters | Each one is saved whole |
| 👨‍👩‍👧 20 times | It is saved whole, or a message says that the text is too long |

If something else happens, a developer finds out where: in the form, on the server (the computer that receives the text) or in the database. The page on [grapheme clusters](grapheme-cluster.md) shows how a form has to count, the page on [UTF-16](utf-16.md) how a server can count in another way, and this page what a database needs. After the repair, save all the texts again.

### Common mistake

Thinking that a file in UTF-8 looks right in every program. Say your product lets people download a list of customers as a CSV file, a simple text file that holds a table. A colleague opens it in Excel, and José looks like JosÃ©. The file can still be right. Excel looks for a hidden character at the start of the file, which says "this is UTF-8". It is called a byte order mark (BOM).<sup>6</sup> With it, Excel opens the file normally.<sup>7</sup> Without it, Excel can read the names with an older encoding. The English names look right, so your team may not notice.

### In practice

* **Add a byte order mark to a CSV file that people open in Excel.** A developer puts the character `U+FEFF` at the very start of the file. To see whether Excel reads the file as UTF-8, put José and दीपिका in the list, and open the file with a double click. Both have to be right. José alone can also be right in an older encoding such as Latin-1, which loses दीपिका. Another program may not expect this character.<sup>8</sup> So leave it out of a file that only programs read, unless the makers of that program ask for it.
* **When you open a CSV file and see JosÃ©, close it without saving.** Then import it again, and choose UTF-8 yourself. In Excel, go to Data, Get Data, From File, From Text/CSV,<sup>7</sup> and look for "File Origin".<sup>9</sup> In Numbers on a Mac, it is "Text Encoding", under "Adjust Import Settings".<sup>10</sup> In LibreOffice, it is "Character set".<sup>11</sup> If somebody has already saved the broken file, download the list again, and do not repair the names by hand. If José is still wrong, ask a developer what the product wrote into the file.
* **In MySQL, ask for `utf8mb4`.** It has room for four bytes for each character. An older setting has room for three, so it cannot save 👍 or a word in Adlam. Its name was long `utf8`, so that name alone is not a safe answer.<sup>12</sup> The developer changes the tables that already exist too. To see whether a form still uses the older setting, save 👍 there, or 𨋢 if it takes no emoji, and open it again. A name in Hindi does not show this mistake.
* **Ask a developer what the database counts.** The same limit can mean more room in one database than in another, as the table shows. None of these count grapheme clusters:

| Database, and its kind of text | What its limit counts | How many of them दीपिका needs |
| --- | --- | --- |
| PostgreSQL 19, `varchar`<sup>13</sup> | Characters | 6 |
| MySQL 8.4, `VARCHAR`<sup>14</sup> | Characters | 6 |
| Oracle, `VARCHAR2`<sup>15</sup> | Bytes, unless a developer chooses characters | 18 |
| SQL Server, `varchar`<sup>16</sup> | Bytes | 18, when the text is saved in UTF-8 |
| SQL Server, `nvarchar`<sup>17</sup> | Pairs of bytes, because it uses [UTF-16](utf-16.md) | 6 |

Ten times the limit is not always possible. The `varchar` in this table stops at 8000 bytes in SQL Server.<sup>16</sup> For a longer text, such as a comment, ask the developer for a kind of text with more room.

***

## References

**Parent:** [Character encoding](character-encoding.md)

### Related terms and mentions

<details>

<summary>To set a limit in a database: how much room does a name need? (8)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. A text field can accept a name that the database then refuses, so give the component a message for a text that is too long to save
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there that the limit on the screen and the limit in the database are two numbers, each with its unit
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. A vowel mark is a character too and takes three bytes, so a short name can need more room than it seems
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. The limit that people see counts these, and one can take 18 bytes or more
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): used to write Greek. Each letter of modern Greek takes two bytes, so a field of 20 bytes holds about 10 letters
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. The same limit in bytes gives people more or less room, depending on theirs, so test it with names in several
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. Each character takes three bytes, marks included, so a field of 20 bytes holds six characters
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short. Some databases can cut a name that is too long and only give a warning that no person sees, so ask what yours does

</details>

<details>

<summary>To ask a developer for it: which words are exact? (6)</summary>

* [Character](character.md): the basic unit of text that software stores. One takes from one to four bytes, so a field of 20 bytes does not have room for 20 characters of every name
* [Code point](code-point.md): the number Unicode gives a character. é is number `U+00E9`, and UTF-8 stores it in two bytes. When you see Ã©, software probably read each byte as a character of its own
* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. In UTF-8 it is one byte, so a count of code units and a count of bytes are the same here, and not in UTF-16
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. One with a mark, such as दी, is two characters and takes six bytes, so do not work out the room from what you see
* [Unicode](unicode.md): the standard that gives every character a number. It has other encodings too, so write "UTF-8" and not "Unicode" in a specification
* [UTF-16](utf-16.md): another way to store Unicode text. Code can use it inside while the files are in UTF-8, so a limit in the code and a limit in the database can count one name differently

</details>

<details>

<summary>Backlinks: 8 pages that link to UTF-8</summary>

**Text encoding & character terms (7):** [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Grapheme cluster](grapheme-cluster.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Surrogate pair](surrogate-pair.md) · [Unicode](unicode.md) · [UTF-16](utf-16.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Encoding Standard (WHATWG)](https://encoding.spec.whatwg.org/)
* Foundations: [UTF-8 Encoding Form (Unicode Glossary)](https://www.unicode.org/glossary/#utf_8_encoding_form)

## Cited sources

1. "A multibyte encoding for text that represents each Unicode character with 1 to 4 bytes, and which is backward-compatible with ASCII. UTF-8 is the predominant form of Unicode in web pages" - Unicode Glossary: UTF-8 [https://www.unicode.org/glossary/#UTF\_8](https://www.unicode.org/glossary/#UTF_8)
2. "Beyond the ASCII range of Unicode, many of the non-ideographic scripts are represented by two bytes per code point in UTF-8; all non-surrogate code points between U+0800 and U+FFFF are represented by three bytes; and supplementary code points above U+FFFF require four bytes" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "Unicode code points U+0000..U+007F are converted to single bytes 0x00..0x7F in UTF-8 and are thus indistinguishable from ASCII itself" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "An attempt to store a longer string into a column of these types will result in an error" - PostgreSQL 19 documentation: Character Types [https://www.postgresql.org/docs/current/datatype-character.html](https://www.postgresql.org/docs/current/datatype-character.html); "the value is truncated to fit and a warning is generated", when "strict SQL mode is not enabled" - MySQL 8.4 Reference Manual, 13.3.2 The CHAR and VARCHAR Types [https://dev.mysql.com/doc/refman/8.4/en/char.html](https://dev.mysql.com/doc/refman/8.4/en/char.html)
5. "a form might simultaneously restrict submissions to 300 “characters” defined by a count of grapheme clusters and to 3000 UTF-8 bytes to ensure a bound on storage size" - Unicode Standard Annex #29, section 3 [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundaries](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries). Our own check, December 2026: of 25,700 names of languages, scripts and places, in 26 languages of CLDR 49.1, the 7,158 with 8 clusters or more took at most 8.4 bytes for each cluster. Shorter names took up to 15
6. "An initial BOM is only used as a signature — an indication that an otherwise unmarked text file is in UTF-8" - Unicode FAQ: UTF-8, UTF-16, UTF-32 & BOM [https://www.unicode.org/faq/utf\_bom.html](https://www.unicode.org/faq/utf_bom.html)
7. "You can open a CSV file encoded with UTF-8 normally if it was saved with BOM (Byte Order Mark). Otherwise, you can open it through either of the following ways" ... "Navigate to Data tab > Get Data > From file > Get Data from Text/CSV" - Opening CSV UTF-8 files correctly in Excel, Microsoft Support [https://support.microsoft.com/en-us/office/opening-csv-utf-8-files-correctly-in-excel-8a935af5-3416-4edd-ba7e-3dfd2bc4a032](https://support.microsoft.com/en-us/office/opening-csv-utf-8-files-correctly-in-excel-8a935af5-3416-4edd-ba7e-3dfd2bc4a032). We did not try Excel itself. When we read the UTF-8 bytes of José with an older encoding, Windows-1252, in Chrome 159 and Firefox 162, we got JosÃ© (December 2026)
8. "Note that some recipients of UTF-8 encoded data do not expect a BOM" - Unicode FAQ: UTF-8, UTF-16, UTF-32 & BOM [https://www.unicode.org/faq/utf\_bom.html](https://www.unicode.org/faq/utf_bom.html)
9. "the File Origin dropdown select. This dropdown lets you select which character set was used to generate the file. Currently, the character set isn't inferred, and UTF-8 is only inferred if it starts with a UTF-8 BOM" - Text/CSV, Power Query documentation, Microsoft Learn [https://learn.microsoft.com/en-us/power-query/connectors/text-csv](https://learn.microsoft.com/en-us/power-query/connectors/text-csv)
10. "click Adjust Import Settings" ... "Click the Text Encoding pop-up menu and choose an option" - Numbers User Guide for Mac, Apple [https://support.apple.com/guide/numbers/tan9f3c54bdc/mac](https://support.apple.com/guide/numbers/tan9f3c54bdc/mac)
11. "Specifies the character set to be used in the imported file" - Text Import, LibreOffice Help [https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html](https://help.libreoffice.org/latest/en-US/text/shared/00/00000208.html)
12. "For a supplementary character, utf8mb4 requires four bytes to store it, whereas utf8mb3 cannot store the character at all" - MySQL 8.4 Reference Manual, 12.9.1 The utf8mb4 Character Set [https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8mb4.html](https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8mb4.html). The name `utf8` was an "alias for the utf8mb3 character set, but this usage is now deprecated" - 12.9.3 The utf8 Character Set [https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8.html](https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8.html)
13. "Both of these types can store strings up to n characters (not bytes) in length" - PostgreSQL 19 documentation: Character Types [https://www.postgresql.org/docs/current/datatype-character.html](https://www.postgresql.org/docs/current/datatype-character.html)
14. "MySQL interprets length specifications in character units" - MySQL 8.4 Reference Manual, 13.3.1 String Data Type Syntax [https://dev.mysql.com/doc/refman/8.4/en/string-type-syntax.html](https://dev.mysql.com/doc/refman/8.4/en/string-type-syntax.html)
15. "specifies the default length semantics to use for VARCHAR2 and CHAR table columns", with the default value "BYTE" - NLS\_LENGTH\_SEMANTICS, Oracle AI Database Reference [https://docs.oracle.com/en/database/oracle/oracle-database/23/refrn/NLS\_LENGTH\_SEMANTICS.html](https://docs.oracle.com/en/database/oracle/oracle-database/23/refrn/NLS_LENGTH_SEMANTICS.html)
16. "the n defines the string length in bytes (0 to 8,000). n never defines numbers of characters that can be stored" - char and varchar, SQL Server documentation, Microsoft Learn [https://learn.microsoft.com/en-us/sql/t-sql/data-types/char-and-varchar-transact-sql](https://learn.microsoft.com/en-us/sql/t-sql/data-types/char-and-varchar-transact-sql)
17. "the n defines the string length in byte-pairs (0-4,000)" - nchar and nvarchar, SQL Server documentation, Microsoft Learn [https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql](https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql)
