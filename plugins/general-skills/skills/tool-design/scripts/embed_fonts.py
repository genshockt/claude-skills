#!/usr/bin/env python3
"""Put the bundled fonts inside an HTML file, so it can be sent to someone as one file.

    python embed_fonts.py TOOL.html -o "TOOL to send.html"

Replaces the link to fonts.css with the fonts the page names, and adds their licenses as a
comment, which the licenses require. Keep working on the original, not the copy.
"""
import argparse
import base64
import re
import sys
from pathlib import Path

FONTS = Path(__file__).resolve().parent.parent / "assets" / "fonts"
LINK = re.compile(r'<link\b[^>]*href="[^"]*fonts\.css"[^>]*>')


def embed(page):
    if len(LINK.findall(page)) != 1:
        sys.exit("The page needs exactly one link to fonts.css, and this one doesn't have that.")

    blocks, licenses = [], {}
    for block in re.findall(r"@font-face \{.*?\n\}", (FONTS / "fonts.css").read_text(encoding="utf-8"), re.S):
        family = re.search(r'font-family: "(.*?)"', block)[1]
        if f'"{family}"' not in page:
            continue
        name = re.search(r'url\("(.*?)"\)', block)[1]
        data = base64.b64encode((FONTS / name).read_bytes()).decode()
        blocks.append(block.replace(name, f"data:font/woff2;base64,{data}"))
        license_file = FONTS / "licenses" / f"{family.replace(' ', '')}-OFL.txt"
        licenses[family] = license_file.read_text(encoding="utf-8")

    if not blocks:
        sys.exit("The page doesn't name any of the bundled fonts, so there's nothing to put in it.")
    notes = "\n\n".join(f"{family}\n{text}" for family, text in licenses.items()).replace("*/", "* /")
    style = f"<style>\n/* Font licenses\n\n{notes}\n*/\n" + "\n".join(blocks) + "\n</style>"
    return LINK.sub(lambda _: style, page), list(licenses)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", type=Path)
    parser.add_argument("-o", "--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.resolve() == args.page.resolve():
        sys.exit("Give the copy a different name, so the original stays easy to work on.")

    page, families = embed(args.page.read_text(encoding="utf-8"))
    args.out.write_text(page, encoding="utf-8", newline="\n")
    print(f"{args.out} has {', '.join(families)} inside it and is {args.out.stat().st_size / 1024:.0f} KB.")


if __name__ == "__main__":
    main()
