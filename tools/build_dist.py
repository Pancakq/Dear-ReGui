"""Build dist/ReGui.lua: the compiled ReGui.lua with the prefabs bundled as code.

Upstream ReGui loads its UI templates from a Roblox asset. The original asset (71968920594655)
was deleted with depthso's account, so this fork builds the templates from Prefabs.lua instead
(a code reconstruction of the re-upload 134622524238506). ReGui:Init() then needs no asset.
"""
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
regui = (root / "ReGui.lua").read_text(encoding="utf-8")
prefabs = (root / "Prefabs.lua").read_text(encoding="utf-8")

out = f"""-- Dear ReGui (Pancakq fork). Built by tools/build_dist.py, do not edit by hand.
-- ReGui by depso (MIT). Prefabs bundled as code so no Roblox asset is needed.
local BuildPrefabs = (function()
{prefabs}
end)()

local ReGui = (function()
{regui}
end)()

ReGui.BuildPrefabs = BuildPrefabs
ReGui.PrefabsId = 134622524238506
ReGui.Repository = "https://github.com/Pancakq/Dear-ReGui/"

-- Bundled templates first; the asset only as a fallback.
function ReGui:LoadPrefabs()
	local ok, ui = pcall(BuildPrefabs)
	if ok and ui then return ui end
	local ok2, asset = pcall(function()
		return game:GetService("InsertService"):LoadLocalAsset("rbxassetid://" .. tostring(self.PrefabsId))
	end)
	return ok2 and asset or nil
end

function ReGui:CheckImportState()
	if self.Initialised then return end
	self:Init({{ Prefabs = self:LoadPrefabs() }})
end

return ReGui
"""
(root / "dist").mkdir(exist_ok=True)
(root / "dist" / "ReGui.lua").write_text(out, encoding="utf-8")
print("wrote dist/ReGui.lua", len(out), "bytes")
