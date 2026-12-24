"""
Write the plain-text list of quartets into web/index.html.

The cards are drawn by JavaScript, so crawlers that don't run scripts see none
of them. This renders web/opera.json as static HTML between the quartet-list
markers. Translated nicknames (Kaiser / Emperor) come from data/quartets.json.

    python3 src/make_list.py            # rewrite web/index.html
    python3 src/make_list.py --check    # exit 1 if the list is stale
"""
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "web/index.html"
BLOCK = re.compile(r"(<!-- quartet-list -->\n).*?([ ]*<!-- /quartet-list -->)", re.S)


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def translations():
    """(opus, number) -> 'Emperor', from nicknames like 'Kaiser / (Emperor)'."""
    alts = {(q["opus"], q.get("#")): re.search(r"/ \((.+)\)", (q.get("nickname") or [""])[0])
            for q in load("data/quartets.json").values()}
    return {k: m[1] for k, m in alts.items() if m}


def item(q, alts):
    num = f" No. {q['number']}" if q["number"] is not None else ""
    s = f"Op. {q['opus']}{num} in {q['key']} {'major' if q['major'] else 'minor'}"
    names = [n for n in (q["nickname"], alts.get((q["opus"], q["number"]))) if n]
    if names:
        s += ", " + " / ".join(f"“{n}”" for n in names)
    if q["hoboken"]:
        s += f" (Hob. {q['hoboken']})"
    return f"<li>{escape(s, quote=False)}</li>"


def render():
    alts = translations()
    out = []
    for o in load("web/opera.json"):
        about = ", ".join(str(x) for x in (o["year"], o["nickname"]) if x)
        out += [f"<section><h3>Opus {o['opus']} ({escape(about)})</h3><ul>",
                *(f"    {item(q, alts)}" for q in o["quartets"]), "</ul></section>"]
    return "".join(f"                {l}\n" for l in out)


def main():
    old = PAGE.read_text(encoding="utf-8")
    new, n = BLOCK.subn(lambda m: m[1] + render() + m[2], old)
    if n != 1:
        sys.exit(f"expected one quartet-list block in {PAGE}, found {n}")
    if "--check" in sys.argv:
        sys.exit("web/index.html: quartet list is stale; run src/make_list.py" if new != old else 0)
    PAGE.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
