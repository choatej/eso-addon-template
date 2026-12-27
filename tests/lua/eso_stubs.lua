-- A stand-in game. `ESO.load()` loads the add-on into it.

local Stubs = {}

function Stubs.load()
    local game = { chat = {} }

    EVENT_ADD_ON_LOADED = 1
    SLASH_COMMANDS = {}
    MyAddonData = nil
    function d(text)
        game.chat[#game.chat + 1] = text
    end
    function GetUnitName()
        return "Tester"
    end

    local onLoaded
    EVENT_MANAGER = {
        RegisterForEvent = function(_, _, _, callback)
            onLoaded = callback
        end,
        UnregisterForEvent = function() end,
    }
    dofile(Stubs.root .. "/src/MyAddon/Logic.lua")
    dofile(Stubs.root .. "/src/MyAddon/MyAddon.lua")
    onLoaded(EVENT_ADD_ON_LOADED, "MyAddon")
    game.run = SLASH_COMMANDS["/myaddon"]
    return game
end

return Stubs
