"""Four mistakes that are right in the file and wrong on the page. check_glossary.py and check_templates.py use this."""
import html
import re
import unicodedata

START, END = "\x02", "\x03"  # these stand for <sup> and </sup>
TAG = "\x04"  # a line that held one of GitBook's own tags, such as {% hint %}
LINK_END = r"\]\((?:[^()]|\([^()]*\))*\)"


def without_frontmatter(text):
    return re.sub(r"\A---\n.*?\n---(?:\n|$)", "", text, flags=re.S)


def text_blocks(body):
    """The paragraphs, list items, table rows and headings, without the code blocks. Backticks pair only inside one of them."""
    blocks, fence = [""], None
    items, after_blank = [], True  # how far in the text of each open list item starts, and whether a paragraph can not go on here
    for line in body.split("\n"):
        if not fence and line.strip():
            far = len(re.match(r"[ \t]*", line)[0].expandtabs(4))
            marker = re.match(r"[ \t]*(?:[*+-]|\d+[.)])[ \t]+", line)
            while items and far < items[-1] and (after_blank or marker):
                items.pop()
            if after_blank and far >= (items[-1] if items else 0) + 4:
                continue  # code, because it is indented
            if line.strip() == TAG:  # the text after it starts anew, and is no code without an empty line
                items = [i for i in items if far >= i]
                blocks.append("")
                after_blank = False
                continue
            if marker:
                items.append(len(marker[0].expandtabs(4)))
        after_blank = bool(re.match(r"[ \t]*(?:$|#{1,6}[ \t]|([-*_])(?:[ \t]*\1){2,}[ \t]*$)", line))  # or after a heading or a rule
        mark = re.match(r"[ \t]*(`{3,}(?=[^`]*$)|~{3,})(.*)", line)
        if fence:  # it ends at a fence of the same kind that is at least as long, with nothing after it
            if mark and mark[1].startswith(fence) and not mark[2].strip():
                fence = None
        elif mark:
            fence = mark[1]
            blocks.append("")
        elif re.match(r"[ \t]*(?:$|[|>]|#{1,6}[ \t]|[*+-][ \t]|\d+[.)][ \t])", line):
            blocks += [line, ""] if re.match(r"[ \t]*[|#]", line) else [line]
        else:
            blocks[-1] += "\n" + line
    return blocks


def without_comments(text):
    """The text without its HTML comments. Code, and a mark after a backslash, such as \\<!--, start none."""
    code = r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1|(?<!`)(`+)(?!`).*?(?<!`)\2(?!`)"
    either = re.compile(code + r"|\\[!-/:-@[-`{-~]|<!--.*?-->", re.S | re.M)
    kept, at = "", 0
    while m := either.search(text, at):
        kept += text[at:m.start()]
        at = m.end()
        if not m[0].startswith("<!--"):
            kept += m[0]
        elif not any(START in b for b in text_blocks(kept + START)):  # it is in indented code, which text_blocks leaves out
            kept += "<!--"
            at = m.start() + 4
    return kept + text[at:]


def without_tags(text):
    """The page without its frontmatter and HTML comments, and with TAG in place of GitBook's own tags at the start of a line."""
    return re.sub(r"^([ \t]*)\{%.*?%\}[ \t]*(?:\n|\Z)?", rf"\1{TAG}\n", without_comments(without_frontmatter(text)), flags=re.M)


def cells(block):
    """The cells of a table row, or nothing when the block is no table row."""
    return re.split(r"(?<!\\)\|", block.strip().removesuffix("|"))[1:] if re.match(r"[ \t]*\|", block) else []


def shown(text):
    """The text as a reader sees it, without link addresses, pictures and tags. A source number is between START and END."""
    def code(m):  # a reader sees all of it, so nothing in it is a tag or a link
        return re.sub(r"[][<>()&!]", lambda c: f"&#{ord(c[0])};", m[2])
    text = re.sub(r"(?<![`\\])(`+)(?!`)(.*?)(?<!`)\1(?!`)", code, text, flags=re.S)
    text = re.sub(r"!\[[^]]*" + LINK_END, "", text)
    text = re.sub(r"\[([^][]*)" + LINK_END, r"\1", text)
    text = text.replace("<sup>", START).replace("</sup>", END)
    return html.unescape(re.sub(r"</?[a-zA-Z][\w-]*(?:\s[^<>]*)?/?>", "", text))


def blocks_of(text):
    """(text as shown, whether it is a table cell) for each block of a page, each cell, and each line that <br> starts."""
    for block in text_blocks(without_tags(text)):
        row = cells(block)
        for part in row or [block]:
            for line in re.split(r"<br */?>", part):
                yield shown(line), bool(row)


def strong(c):
    """"L" or "R" for a letter, and "" for a digit, a space or a mark, which take their direction from what is around them."""
    return {"L": "L", "R": "R", "AL": "R"}.get(unicodedata.bidirectional(c), "")


def first_direction(text):
    return next(filter(None, map(strong, text)), "")


def last_direction(text):
    """The direction of the last letter. Brackets with only right-to-left letters in them count as what stands before them."""
    i = len(text) - 1
    while i >= 0:
        if text[i] in ")]}":
            opener, depth, j = "([{"[")]}".index(text[i])], 1, i
            while depth and j:
                j -= 1
                depth += (text[j] == text[i]) - (text[j] == opener)
            inside = set() if depth else set(map(strong, text[j:i]))
            if "L" in inside or "R" in inside and last_direction(text[:j]) != "R":
                return "L"
        if strong(text[i]):
            return strong(text[i])
        i -= 1
    return ""


def misplaced_numbers(text):
    """The places where a source number comes right after right-to-left letters, so a browser draws it in front of them.

    A digit takes the direction of the last letter before it, and a full stop or a quotation mark in between changes
    nothing (Unicode Bidirectional Algorithm, rules W2, W7 and N1). A full stop with no number after it stays in place.
    A block that starts with a right-to-left letter is left out, because GitBook can draw all of it from right to left.
    """
    for block, _ in blocks_of(text):
        if first_direction(block) == "R":
            continue
        for m in re.finditer(rf"(?<!{END})(?<!{END} ){START}\d", block):
            before = re.sub(f"{START}.*?{END}", "", block[:m.start()])
            if last_direction(before) == "R":
                yield " ".join(before[-30:].split())


def swapped_items(text):
    """The lists of right-to-left items in a line that runs from left to right, such as "ك, ت and ب". The second one is drawn in front of the first.

    What stands between two such items takes their direction, a digit counts as an item after them, and a bracket
    follows what is in it and before it (Unicode Bidirectional Algorithm, rules N0 to N2). An English word in between
    keeps the order. Left out: a sum such as ل + ا, which is read from right to left, and a sample in quotation marks.
    """
    def one_sample(m):
        return m[0] if "L" in map(strong, m[0]) else m[0][0] + re.sub(r"[^\w\s]", " ", m[0][1:-1]) + m[0][-1]
    for block, _ in blocks_of(text):
        if first_direction(block) == "R":
            continue
        line = " ".join(re.sub(f"{START}.*?{END}", "", block).split())
        plain = re.sub(r'"[^"]*"|“[^”]*”', one_sample, line)
        pairs, opened = {}, []
        for i, c in enumerate(plain):
            if c in "([{":
                opened.append(i)
            elif c in ")]}" and opened and plain[opened[-1]] == "([{"[")]}".index(c)]:
                pairs[opened.pop()] = i
        item, letter, english, found = None, "", set(), []  # the last item, the last letter's direction, the brackets that run as English, and the places
        for i, c in enumerate(plain):
            if i in pairs:
                inside = set(map(strong, plain[i:pairs[i]]))
                if "L" in inside or "R" in inside and item is None:
                    english |= {i, pairs[i]}
            letter = strong(c) or letter
            kind = unicodedata.bidirectional(c)
            if strong(c) == "L" or i in english or kind == "EN" and letter != "R":
                item = None
            elif strong(c) == "R" or kind in ("AN", "EN"):
                between = plain[item + 1:i] if item is not None else ""
                in_a_number = between in tuple(".,:/") and plain[i - 2].isdigit() and c.isdigit()
                if re.search(r'[][,;:.!?/|·•→←⇒↔–—(){}"“”&]', between) and not in_a_number:
                    start = line.rfind(" ", 0, item) + 1
                    if found and found[-1][1] >= start:
                        start = found.pop()[0]
                    found.append((start, (line + " ").index(" ", i)))
                item = i
        for start, end in found:
            yield line[start:end].rstrip(",;:.")


def english_in_cells(text):
    """The table cells whose first letter is right to left, and that also have two Latin letters in a row."""
    for cell, in_table in blocks_of(text):
        cell = " ".join(re.sub(f"[{START}{END}]", "", cell).split())
        if in_table and first_direction(cell) == "R" and re.search("[A-Za-z]{2}", cell):
            yield cell


def lost_steps(text):
    """The numbered lines that are drawn as part of the text before them.

    Markdown starts a list straight after a line of text only when its number is 1 (CommonMark, "List items").
    After another step or a bullet it is fine. A longer number is left out, because a year can start a line.
    """
    blocks = text_blocks(without_tags(text))
    for before, step in zip(blocks, blocks[1:]):
        m = re.match(r"([ \t]*)(?!0*1[.)])\d{1,2}[.)][ \t]+\S", step)
        lines = before.strip("\n").split("\n")
        if not m or not before.strip() or re.search(r"^[ \t]*(?:<|>)", before, re.M) or re.fullmatch(r"[ \t]*([-*_=][ \t]*)+", lines[-1]):
            continue
        # How far the text before it is indented. A step that is less far in belongs to the list around that text
        marker = re.match(r"[ \t]*(?:(?:[*+-]|\d+[.)])[ \t]+)?", lines[0])[0]
        if len(m[1]) >= len(marker):
            yield step.split("\n")[0].strip()
