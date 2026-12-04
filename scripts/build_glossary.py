"""Build content/<course>/glossary.md from the topic notes.

Collects
  - "## Key terms" sections ("Term :: definition" lines), and
  - "Where:" symbol lists under equations ("+ $sym$: meaning" lines)
from every notes page listed in the course manifest, in course order.

Run from the repo root after editing notes:
    python3 scripts/build_glossary.py            # all courses
    python3 scripts/build_glossary.py aero prop  # selected courses
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"


def note_items(course):
    man = json.loads((ROOT / course / "course.json").read_text())
    for sec in man["sections"]:
        for it in sec["items"]:
            if it.get("kind") == "notes":
                yield it


def parse(text):
    terms, symbols = [], []
    # key terms block
    m = re.search(r"^## Key terms\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if m:
        for line in m.group(1).splitlines():
            if " :: " in line:
                t, d = line.split(" :: ", 1)
                terms.append((t.strip(), d.strip()))
    # where blocks
    for block in re.finditer(r"^Where:\n((?:[-+] .*\n?)+)", text, re.M):
        for line in block.group(1).splitlines():
            line = line[2:].strip()
            if not line.startswith("$"):
                continue
            # split at the first ':' that is outside $...$
            depth, cut = False, -1
            for i, ch in enumerate(line):
                if ch == "$" and (i == 0 or line[i - 1] != "\\"):
                    depth = not depth
                elif ch == ":" and not depth:
                    cut = i
                    break
            if cut < 0:
                continue
            symbols.append((line[:cut].strip(), line[cut + 1:].strip()))
    return terms, symbols


def sort_key(sym):
    s = re.sub(r"\\(mathbf|boldsymbol|hat|bar|dot|tilde|vec|mathcal|text|operatorname)\b", "", sym)
    s = re.sub(r"[^A-Za-z]", "", s.replace("\\", ""))
    greek = re.match(r"\$?\\?(alpha|beta|gamma|delta|epsilon|zeta|eta|theta|lambda|mu|nu|xi|pi|rho|sigma|tau|phi|chi|psi|omega|Gamma|Delta|Theta|Lambda|Phi|Psi|Omega)", sym.strip("$").lstrip("\\").replace("\\dot ", "").replace("\\hat ", ""))
    return (1 if greek else 0, s.lower(), sym)


def norm(meaning):
    m = re.sub(r"\(.*?\)", "", meaning.lower())
    return " ".join(re.findall(r"[a-z]+", m)[:4])


def build(course):
    man = json.loads((ROOT / course / "course.json").read_text())
    terms = {}
    syms = {}
    for it in note_items(course):
        text = (ROOT / course / it["file"]).read_text()
        link = f"[{it['title']}]({it['file']})"
        t, s = parse(text)
        for name, d in t:
            key = name.lower()
            if key not in terms:
                terms[key] = [name, d, [link]]
            elif link not in terms[key][2]:
                terms[key][2].append(link)
        for sym, meaning in s:
            entry = syms.setdefault(sym, [])
            for e in entry:
                if norm(e[0]) == norm(meaning):
                    if link not in e[1]:
                        e[1].append(link)
                    break
            else:
                entry.append([meaning, [link]])

    out = [f"# Glossary and symbols: {man['title']}", ""]
    out.append("Built from the **Key terms** and **Where** lists on each topic page "
               "(`python3 scripts/build_glossary.py`). Do not edit by hand; edit the topic page and rebuild.")
    out.append("")
    out.append("## Terms")
    out.append("")
    for key in sorted(terms):
        name, d, links = terms[key]
        out.append(f"{name} :: {d} <span class=\"gloss-src\">{', '.join(links)}</span>")
    out.append("")
    out.append("## Symbols")
    out.append("")
    out.append("Some symbols mean different things in different topics; each meaning is listed with the page that uses it.")
    out.append("")
    out.append("| Symbol | Meaning | Defined on |")
    out.append("|---|---|---|")
    for sym in sorted(syms, key=sort_key):
        for meaning, links in syms[sym]:
            cell = meaning.replace("|", "\\vert{}")
            out.append(f"| {sym.replace('|', '\\vert{}')} | {cell} | {', '.join(links)} |")
    out.append("")
    (ROOT / course / "glossary.md").write_text("\n".join(out))
    print(course, len(terms), "terms,", sum(len(v) for v in syms.values()), "symbol rows")


if __name__ == "__main__":
    courses = sys.argv[1:] or [c["id"] for c in json.loads((ROOT / "courses.json").read_text())["courses"]]
    for c in courses:
        build(c)
