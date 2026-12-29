#!/usr/bin/env python3
"""Tell every AI on this computer about the marketing brain, so it works in any folder.

    python3 everywhere.py --business "Your Business" --check    show what would change
    python3 everywhere.py --business "Your Business"            add it
    python3 everywhere.py --remove                              take it back out

It adds one short section to the file each app already reads before it works. Nothing else in those files changes.
"""
import argparse, os
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path(os.environ.get("BRAIN_HOME") or Path.home())
APPS = {"Claude": ".claude/CLAUDE.md", "Codex": ".codex/AGENTS.md", "Gemini and Antigravity": ".gemini/GEMINI.md",
        "OpenCode": ".config/opencode/AGENTS.md"}
START, END = "<!-- open-marketing-brain:start -->", "<!-- open-marketing-brain:end -->"

def section(business):
    return f"""{START}
## Marketing brain for {business}
Any marketing work for {business} runs on the brain in `{HERE}`. That means ads, emails, posts, pages, SEO, offers and plans, whatever folder you're in.
- Before you start, read `{HERE}/AGENTS.md` and follow it. It tells you what already worked.
- When the owner says yes to something going out, write it in `{HERE}/log.csv` yourself, right then. Don't wait to be asked.
- Don't use it for any other business.
{END}
"""

def without(text):
    while START in text and END in text:
        a, b = text.index(START), text.index(END) + len(END)
        text = text[:a].rstrip("\n") + "\n" + text[b:].lstrip("\n")
    return text.lstrip("\n") if not text.strip() else text

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--business", default=""); p.add_argument("--check", action="store_true"); p.add_argument("--remove", action="store_true")
    a = p.parse_args()
    if not a.remove and not a.business.strip():
        p.error('say which business this is for: --business "Your Business"')
    found = 0
    for app, rel in APPS.items():
        f = HOME / rel
        if not f.parent.is_dir():
            continue
        found += 1
        old = f.read_text() if f.exists() else ""
        new = without(old)
        if not a.remove:
            new = (new.rstrip("\n") + "\n\n" if new.strip() else "") + section(a.business.strip())
        if new == old:
            print(f"{app}: nothing to change in ~/{rel}"); continue
        if a.check:
            print(f"{app}: would {'clean up' if a.remove else 'add a section to'} ~/{rel}"); continue
        f.write_text(new)
        print(f"{app}: {'took it out of' if a.remove else 'added to'} ~/{rel}")
    if not found:
        print("No AI apps found on this computer yet. Install one, then run this again.")

if __name__ == "__main__":
    main()
