#!/usr/bin/env python3
"""Build the shareable rulebook from the Obsidian master notes.

  python3 tools/build_rulebook.py --src <folder of notes> [--denylist <file>]

What it does:
  * Converts each shared note to GitHub-friendly Markdown in ./rulebook/ and
    ./skills/anti-vibe-code/references/ (same files, two homes).
  * Obsidian callouts  `> [!tip] 🟣 Title`  ->  GitHub alerts with a bold title.
  * Wikilinks to other shared notes become relative links; any other wikilink
    becomes plain text.
  * Drops frontmatter, `<!-- private -->...<!-- /private -->` blocks, and the
    notes listed in PRIVATE_NOTES.
  * Privacy gate: if --denylist is given, every text file in the repo is searched
    for each term (one per line, case-insensitive). Any hit fails the build.
    Keep the denylist OUTSIDE the repo; it holds the very words it guards.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PRIVATE_PREFIXES = ("90 ", "🎁")  # personal house rules, share-kit notes
OATH_PREFIX = "00 "
PRIVATE_LINE_MARKERS = ("anti-vibe-code-kit.zip",)
CALLOUT_MAP = {
    "info": "NOTE", "abstract": "NOTE", "note": "NOTE",
    "success": "TIP", "tip": "IMPORTANT",
    "warning": "WARNING", "danger": "CAUTION",
}
TEXT_SUFFIXES = {".md", ".txt", ".sh", ".py", ".json", ".ts", ".tsx", ".js", ".mjs", ".css", ".html", ".yml", ".yaml"}

FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.S)
PRIVATE_BLOCK = re.compile(r"<!--\s*private\s*-->.*?<!--\s*/private\s*-->\n?", re.S)
CALLOUT = re.compile(r"^> \[!(\w+)\][+-]?[ \t]*(.*)$", re.M)
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]+))?\]\]")


def slug(title: str) -> str:
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    text = re.sub(r"\(.*?\)", "", text)
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return text or "note"


def out_name(note_title: str) -> str:
    if note_title.endswith(" MOC"):
        return "README.md"
    return f"{slug(note_title)}.md"


def convert(text: str, names: dict[str, str]) -> str:
    text = FRONTMATTER.sub("", text, count=1)
    text = PRIVATE_BLOCK.sub("", text)

    def callout(m: re.Match) -> str:
        kind = CALLOUT_MAP.get(m.group(1).lower(), "NOTE")
        title = m.group(2).strip()
        return f"> [!{kind}]\n> **{title}**" if title else f"> [!{kind}]"

    def link(m: re.Match) -> str:
        target, alias = m.group(1).strip(), (m.group(2) or "").strip()
        label = alias or target
        return f"[{label}]({names[target]})" if target in names else label

    def keeps(line: str) -> bool:
        """Drop list items and table rows that only point at vault-only notes or files."""
        if any(marker in line for marker in PRIVATE_LINE_MARKERS):
            return False
        if not line.lstrip().startswith(("- ", "| ")):
            return True
        targets = [m.group(1).strip() for m in WIKILINK.finditer(line)]
        return not targets or any(t in names for t in targets)

    text = "\n".join(line for line in text.split("\n") if keeps(line))
    text = CALLOUT.sub(callout, text)
    return WIKILINK.sub(link, text)


def write_rule(oath_body: str) -> None:
    """The one-page oath doubles as the always-on rule, minus its Related links."""
    body = oath_body.split("\n## 🔗 Related", 1)[0].rstrip().rstrip("-").rstrip()
    header = (
        "<!-- Installed by the anti-vibe-code kit. Always loaded; kept to one page on purpose.\n"
        "     The full rulebook is the `anti-vibe-code` skill (loaded on demand). -->\n"
    )
    (REPO / "rules").mkdir(exist_ok=True)
    (REPO / "rules" / "anti-vibe-code.md").write_text(header + body + "\n")
    print("  rules/anti-vibe-code.md                       <- oath")


def write_third_party() -> None:
    """THIRD-PARTY.md: one row per bundled skill, from its SOURCE.txt."""
    rows = []
    for skill in sorted((REPO / "skills").iterdir()):
        source = skill / "SOURCE.txt"
        if not skill.is_dir() or skill.name == "anti-vibe-code":
            continue
        text = source.read_text(errors="ignore") if source.exists() else ""
        url = re.search(r"https://github\.com/[\w.-]+/[\w.-]+", text)
        lic = re.search(r"\b(MIT|Apache-2\.0|CC-BY-4\.0)\b", text, re.I)
        own = "written for this kit" in text.lower() or "written by claude" in text.lower()
        origin = "this kit" if own and not url else (url.group(0) if url else "see SOURCE.txt")
        rows.append(f"| `{skill.name}` | {origin} | {lic.group(1) if lic else 'see LICENSE'} |")
    head = (
        "# Third-party skills\n\n"
        "Every bundled skill keeps its upstream `LICENSE` and a `SOURCE.txt` saying where it came\n"
        "from and what was changed locally (mostly safety edits: ask before paid generation,\n"
        "draft-only posting, no invented proof, installers and telemetry removed).\n\n"
        "| Skill | Upstream | License |\n|---|---|---|\n"
    )
    (REPO / "THIRD-PARTY.md").write_text(head + "\n".join(rows) + "\n")
    print(f"  THIRD-PARTY.md ({len(rows)} skills)")


def privacy_gate(denylist: Path) -> int:
    terms = [t.strip() for t in denylist.read_text().splitlines() if t.strip() and not t.startswith("#")]
    # Plain words match on word boundaries (a short name must not fire inside a longer word);
    # anything with punctuation matches as a raw substring.
    patterns = [
        (t, re.compile(rf"\b{re.escape(t)}\b" if re.fullmatch(r"[\w ]+", t) else re.escape(t), re.I))
        for t in terms
    ]
    hits = []
    for path in REPO.rglob("*"):
        if ".git" in path.parts or not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        body = path.read_text(errors="ignore")
        for term, pattern in patterns:
            if pattern.search(body):
                hits.append(f"{path.relative_to(REPO)}: {term}")
    for hit in hits:
        print(f"PRIVACY HIT  {hit}", file=sys.stderr)
    return len(hits)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, type=Path)
    ap.add_argument("--denylist", type=Path)
    args = ap.parse_args()

    notes = sorted(p for p in args.src.glob("*.md") if not p.name.startswith(PRIVATE_PREFIXES))
    if not notes:
        print(f"No notes found in {args.src}", file=sys.stderr)
        return 1
    names = {p.stem: out_name(p.stem) for p in notes}

    targets = [REPO / "rulebook", REPO / "skills" / "anti-vibe-code" / "references"]
    for folder in targets:
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.glob("*.md"):
            old.unlink()
    for note in notes:
        body = convert(note.read_text(), names)
        for folder in targets:
            (folder / names[note.stem]).write_text(body)
        print(f"  {names[note.stem]:<45} <- {note.name}")
        if note.name.startswith(OATH_PREFIX):
            write_rule(body)

    write_third_party()

    if args.denylist:
        count = privacy_gate(args.denylist)
        if count:
            print(f"Privacy gate FAILED: {count} hit(s).", file=sys.stderr)
            return 1
        print("Privacy gate passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
