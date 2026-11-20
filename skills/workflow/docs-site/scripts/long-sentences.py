#!/usr/bin/env python3
"""List prose sentences over a word limit in Markdown pages, so each can be split.

Code blocks, inline code, tables, front matter and headings are skipped:
only running prose counts.

Usage: python3 long-sentences.py [--max 25] page.md [page.md ...]
Exit 1 when any sentence is over the limit.
"""
import re
import sys


def prose(text: str) -> str:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"^(`{3,}|~{3,}).*?^\1[ \t]*$", "", text, flags=re.S | re.M)
    lines = [l for l in text.splitlines() if not l.lstrip().startswith(("|", "#", ">"))]
    text = "\n".join(lines)
    text = re.sub(r"`[^`]*`", "CODE", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return text


def main(argv: list[str]) -> int:
    limit = 25
    if argv[:1] == ["--max"]:
        limit, argv = int(argv[1]), argv[2:]
    found = 0
    for path in argv:
        paragraphs = re.split(r"\n\s*\n", prose(open(path, encoding="utf-8").read()))
        items = [i for para in paragraphs for i in re.split(r"\n(?=\s*(?:[-*]|\d+\.) )", para)]
        for item in items:
            flat = re.sub(r"\s+", " ", item).strip()
            flat = re.sub(r"^([-*]|\d+\.) ", "", flat)
            for sentence in re.split(r"(?<=[.!?:;])[\"')]?\s+(?=[A-Z`*\"])", flat):
                words = len(sentence.split())
                if words > limit:
                    found += 1
                    print(f"{path}: {words} words: {sentence}")
    print(f"{found} sentence(s) over {limit} words")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
