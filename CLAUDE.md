# CLAUDE.md

Guidance for Claude Code sessions in this repository. Read this first, then
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/PROJECT_PLAN.md](docs/PROJECT_PLAN.md).
[docs/CI_AND_RELEASES.md](docs/CI_AND_RELEASES.md) says how CI and releasing work and
[docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) sets up a machine.

## What this is

MyAddon is an Elder Scrolls Online add-on. Describe it here.

## Where we are

Created from the template. Nothing is released.

## Git workflow (strict)

- Never commit or push to `main`. Branch, open a PR, squash-merge. No rebase, no force-push.
- Do not merge PRs, or change repository settings or secrets, unless the maintainer asks.
- Use the `open-pr` skill (`.claude/skills/open-pr/`) to open every PR.
- PR titles are Conventional Commits; the title becomes the squash commit.
- Commit with `401076+choatej@users.noreply.github.com`, never the personal address.
- Do not edit `CHANGELOG.md`: release-please generates it from PR titles.
- If a CI job is renamed, the ruleset's required check names must change with it.

## Commands

```sh
task check            # everything CI runs, except Markdown
task markdown:check   # markdownlint and the link check
task format           # apply StyLua
task deploy           # copy the add-on into the game (only when asked, or for an in-game check)
```

## Conventions

- Lua targets ESO's Lua 5.1: no `goto`, no 5.2+ features, 4-space indent, 120 columns.
- Run both LuaJIT and stock `lua5.1`; `task test` does.
- `src/MyAddon/Logic.lua` makes no game calls and is unit tested. Anything that touches the
  game needs an in-game check, described in the PR with the game version.
- Real SavedVariables files and personal data never enter the repo.
- Manifest folder name must equal the manifest file name.
