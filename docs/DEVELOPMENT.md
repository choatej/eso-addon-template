# Development setup

You need [Task](https://taskfile.dev), LuaJIT, Lua 5.1, Luacheck, StyLua 0.20.0,
[uv](https://docs.astral.sh/uv/), Node.js (for markdownlint), [lychee](https://lychee.cli.rs)
and a logged-in `gh`. `tools/dev-setup.sh` says which are missing; it installs nothing.
ESOExporter's `docs/DEVELOPMENT.md` says how to get each one.

`task deploy` finds the game folder itself; set `ESO_LIVE_DIR` if yours is elsewhere.

`task api:check` needs ZOS's API documentation (`ESOUIDocumentationP*.txt`) in `docs/`, in the
primary checkout's `docs/`, or in a sibling `ESOExporter/docs/`. Without it the check is skipped,
as it is in CI.
