# skills

Matt Goodwin's personal Claude Code skills. These are the ones wired to his own
machine, domains, and data: they are published for reference, not for drop-in
reuse. Everything here is scoped under the `matt:` prefix.

The general-purpose companion collection lives at
[m4ttstack/skills](https://github.com/m4ttstack/skills) under the `mattstack:`
prefix, and browser skills ship inside
[Fast Browser](https://github.com/m4ttstack/fast-browser).

## Skills

### infra

- **matt:github-purge-sensitive-data** ... after a history rewrite, file the GitHub Support ticket that dereferences the old commits and purges cached views. A Haiku Fast Browser subagent walks the support form from a filled brief; the skill holds the pre-flight checks and the form route.
- **matt:npm-publish** ... publish to npmjs.com without the login/OTP grind. Auth is a 90-day granular token in `~/.npmrc`; the mandatory 2FA code is pulled from Bitwarden and passed to `npm publish --otp=`. Unlock the vault once per session (master password into a popped Terminal window), then publishing is hands-free.
- **matt:remote-brainstorm** ... expose the superpowers visual brainstorming companion at `https://brainstorm.m4tthew.dev` through the same tunnel pipeline, so a visual brainstorm can be joined away from the machine running it.
- **matt:run-feedback** ... analyze a run against the training plan with per-mile split breakdown, effort classification, and trend context. Generates data-dense feedback stored in the training app.

### orchestration

- **matt:remote-agent** ... launch a Claude Code agent in a fresh herdr pane under a chosen cswap account and model, in a target repo, with `/remote-control` enabled so it can be continued from a phone or claude.ai/code. The single-shot cousin of `mattstack:shepherdr`.

### workflow

- **matt:matts-writing-style** ... voice, concision, and formatting rules for MR descriptions, MR comments, commit messages, and technical writing posted under Matt's name.
- **matt:docs-site** ... build a tool's docs site the way the Lore site was built: structure borrowed from three or four model sites, one layout per page type, every claim from the source, coverage tests that make drift fail the build, and a script that lists sentences to split.
- **matt:wrap-up** ... go through important details, open decisions, and next steps as a form. Uses the current runtime's question tool, or a numbered chat form if the runtime has none.
- **matt:self-compact** ... on "prepare yourself for compaction" or "save to your ledger and self compact": write a post-compaction ledger to the session scratchpad, then queue `/compact` plus a continue line into its own herdr pane through `rt:herdr-inject`.

### utilities

- **matt:tldr** ... redo the previous response shorter and in plain language, keeping the same conclusion.

## Install

Symlink each skill directory into `~/.claude/skills/`, named with its prefix:

```bash
ln -s ~/Documents/GitHub/matt-skills/skills/infra/npm-publish ~/.claude/skills/matt:npm-publish
ln -s ~/Documents/GitHub/matt-skills/skills/infra/remote-brainstorm ~/.claude/skills/matt:remote-brainstorm
ln -s ~/Documents/GitHub/matt-skills/skills/infra/run-feedback ~/.claude/skills/matt:run-feedback
ln -s ~/Documents/GitHub/matt-skills/skills/orchestration/remote-agent ~/.claude/skills/matt:remote-agent
ln -s ~/Documents/GitHub/matt-skills/skills/workflow/matts-writing-style ~/.claude/skills/matt:matts-writing-style
ln -s ~/Documents/GitHub/matt-skills/skills/workflow/wrap-up ~/.claude/skills/matt:wrap-up
ln -s ~/Documents/GitHub/matt-skills/skills/workflow/self-compact ~/.claude/skills/matt:self-compact
ln -s ~/Documents/GitHub/matt-skills/skills/utilities/tldr ~/.claude/skills/matt:tldr
```

The prefix is asserted in two places per skill: the symlink name above and the
`name:` field in that skill's `SKILL.md` frontmatter. They have to agree.

## Claude Code config

`claude/` holds the non-skill Claude Code files that are tracked here and
symlinked into `~/.claude/`:

- **statusline-command.sh** ... the status line: model and effort, account
  (via cswap), an ongoing superpowers implementation's progress bar (filled
  cells color-graded orange/gold/green by completion) and task count (from
  the SDD ledger at `.superpowers/sdd/<plan>/progress.md`
  when one was touched in the last 7 days, counting `Task N: complete` lines
  against the plan's `### Task N:` headings; falls back to a partially
  checked plan under `docs/superpowers/plans/` or
  `.local-dev/superpowers/plans/`), the Fable weekly pool (F, from cswap's
  store), weekly usage (W) and context (C) with values colored on cswap's
  severity ramp (green under 70%, amber from 70%, red from 90%), and rt chat
  presence. No dim styling; everything renders at normal intensity.
  `settings.json` points at the `~/.claude` path, so the symlink is what
  keeps it live.

```bash
ln -s ~/Documents/GitHub/matt-skills/claude/statusline-command.sh ~/.claude/statusline-command.sh
```

## Dependencies

`matt:remote-agent` needs [herdr](https://github.com/ogulcancelik/herdr) and
[claude-swap](https://github.com/m4ttheweric/claude-swap).
`matt:remote-brainstorm` needs the superpowers brainstorming companion and the
portless / Deck pipeline (documented by the deck repo's `deck:add-app` skill).
