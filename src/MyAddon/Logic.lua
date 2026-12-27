-- Pure logic: no game calls, so it can be tested offline.

local Logic = {}

function Logic.Greeting(name)
    return "hello, " .. name .. "."
end

MyAddonLogic = Logic
return Logic
