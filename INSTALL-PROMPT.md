# Install prompt

Paste everything in the box below into **Claude Code** (terminal, desktop app Code tab, or IDE).
It installs the rulebook and the skills, shows you what it will change first, and never
overwrites anything without a backup.

```text
Install the "anti-vibe-code" kit for me: a rulebook plus about 60 vetted skills that make you
build websites and apps that are designed, verified and maintainable instead of vibe coded.

1. Get the kit. If I gave you a folder or a .zip of it, use that. Otherwise run:
   git clone --depth 1 https://github.com/nickj-11/anti-vibe-code.git ~/anti-vibe-code
2. Before running anything, read README.md, install.sh and THIRD-PARTY.md in the kit and tell
   me in two lines what install.sh will do. Stop and tell me if it does anything other than
   copy files into ~/.claude (no network calls, no sudo, no deleting).
3. Run:  bash ~/anti-vibe-code/install.sh --dry-run
   Show me the summary. If any skill is listed as "skipped" because I already have a
   different copy, list those and ask whether to replace them (install.sh --force backs up
   the old copy first). Otherwise go ahead.
4. Run:  bash ~/anti-vibe-code/install.sh   (add --force only if I said yes in step 3)
5. Check it worked: ~/.claude/skills/anti-vibe-code/SKILL.md and
   ~/.claude/rules/anti-vibe-code.md must exist. Count the skills that were added.
6. Tell me in a few plain lines what was installed, then give me these three tips:
   - Start a new Claude Code session so the skills load.
   - In any project, say "set up anti-vibe-code here" and you will add a DESIGN.md and a
     CONSTRAINTS.md from the templates in the anti-vibe-code skill.
   - Before calling UI work done, say "run the done checklist".
```

## Prefer to do it by hand?

```bash
git clone --depth 1 https://github.com/nickj-11/anti-vibe-code.git ~/anti-vibe-code
```

```bash
bash ~/anti-vibe-code/install.sh --dry-run
```

```bash
bash ~/anti-vibe-code/install.sh
```

Only want it in one project? Add `--dest ./.claude` and run it from that project's folder.
