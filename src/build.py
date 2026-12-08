"""Build the public wiki from the Markdown vault."""
import argparse
from html import escape
from pathlib import Path
import re
from shutil import copyfile
from string import Template
from urllib.parse import quote

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
WIKILINK = re.compile(r"\[\[([^\[\]\n|]+)(?:\|([^\[\]\n]+))?\]\]")


def build(output):
    sources = ROOT / "src"
    notes = {path.stem: path for path in sorted((ROOT / "vault").glob("*.md"))}
    names = ["Home", *(name for name in notes if name != "Home")]
    filenames = {
        name: "index.html" if name == "Home" else f"note-{name}.html"
        for name in names
    }
    markdown = MarkdownIt("commonmark", {"html": False}).enable("table")

    def wikilink(state, silent):
        match = WIKILINK.match(state.src, state.pos, state.posMax)
        if match is None:
            return False
        target = match[1].strip()
        if target not in filenames:
            raise ValueError(f"{state.env['note']}: unknown wiki link {target!r}")
        if not silent:
            opening = state.push("link_open", "a", 1)
            opening.attrSet("href", quote(filenames[target]))
            state.push("text", "", 0).content = match[2] or target
            state.push("link_close", "a", -1)
        state.pos = match.end()
        return True

    markdown.inline.ruler.before("link", "wikilink", wikilink)
    template = Template((sources / "index.html").read_text(encoding="utf-8"))
    output.mkdir(parents=True, exist_ok=True)

    for name in names:
        navigation = []
        for destination in names:
            current = ' aria-current="page"' if name == destination else ""
            href = quote(filenames[destination])
            navigation.append(f'<li><a href="{href}"{current}>{escape(destination)}</a></li>')
        body = markdown.render(notes[name].read_text(encoding="utf-8"), {"note": name})
        body = body.replace("<table>", '<div class="table-scroll"><table>')
        body = body.replace("</table>", "</table></div>")
        page = template.substitute(title=escape(name), navigation="\n".join(navigation), content=body)
        (output / filenames[name]).write_text(page, encoding="utf-8")

    for asset in ("style.css", "search.js"):
        copyfile(sources / asset, output / asset)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
