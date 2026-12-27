-- Luacheck configuration. ESO runs Lua 5.1.
std = "lua51"
max_line_length = 120

exclude_files = { ".claude/", ".local/" }

-- The add-on writes its saved variables global, its logic namespace and its slash command.
-- The rest are game globals it reads.
files["src/MyAddon/"] = {
    globals = { "MyAddonData", "MyAddonLogic", "SLASH_COMMANDS" },
    read_globals = {
        "d",
        "EVENT_MANAGER",
        "EVENT_ADD_ON_LOADED",
        "GetUnitName",
    },
}

-- The stand-in game defines the globals the add-on reads.
files["tests/"] = {
    allow_defined = true,
    globals = { "MyAddonData", "SLASH_COMMANDS" },
    read_globals = { "describe", "it", "before_each", "eq", "truthy", "falsy", "raises", "ESO" },
    ignore = { "111", "112", "113", "121", "131", "212" },
}
