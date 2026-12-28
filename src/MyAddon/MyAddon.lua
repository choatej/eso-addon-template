-- The part that talks to the game. /myaddon

local Logic = MyAddonLogic
local ADDON = "MyAddon"

local function OnSlash()
    d("MyAddon: " .. Logic.Greeting(GetUnitName("player")))
end

EVENT_MANAGER:RegisterForEvent(ADDON, EVENT_ADD_ON_LOADED, function(_, name)
    if name ~= ADDON then
        return
    end
    EVENT_MANAGER:UnregisterForEvent(ADDON, EVENT_ADD_ON_LOADED)
    MyAddonData = MyAddonData or {}
    SLASH_COMMANDS["/myaddon"] = OnSlash
end)
