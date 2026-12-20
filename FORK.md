# Pancakq fork of Dear ReGui

Dear ReGui by depso (MIT), version 1.4.7. depthso's GitHub account and the prefab asset
(71968920594655) are gone, so this fork keeps a working copy.

- `ReGui.lua`: the compiled library, unchanged from the restored upstream.
- `Prefabs.lua`: the UI templates rebuilt as code (from the re-upload 134622524238506).
- `dist/ReGui.lua`: library + bundled prefabs. Build with `python tools/build_dist.py`.

```lua
local ReGui = loadstring(game:HttpGet("https://raw.githubusercontent.com/Pancakq/Dear-ReGui/main/dist/ReGui.lua"))()
ReGui:Init()
```
