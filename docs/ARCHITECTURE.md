# Architecture

## Files

- `src/MyAddon/Logic.lua`: logic with no game calls, unit tested offline.
- `src/MyAddon/MyAddon.lua`: the game calls and the `/myaddon` command.

## Saved data

The global `MyAddonData`, written to `SavedVariables/MyAddon.lua`.
