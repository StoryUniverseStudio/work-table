# Work table: notes for AI agents

An adjustable pine work table for Blender, with tapered legs and a drawer that opens, in the plain American style of about 1800. It's put together from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Work table - *.blend` | Plain meshes, at each detail level. Materials are linked |
| `Work table.blend` | The adjustable one, with every modifier and driver kept |
| `source/work_table.py` | Where every piece goes, and how it follows the controls. **This is the master** |
| `source/live.py` | Turns the sizes in that script into drivers |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

**`Work table - Hero.blend` isn't in git.** It's attached to the GitHub release, and `release_files` in `asset.json` has the size and checksum. Run `asset_tool.py fetch` from [Asset format](https://github.com/StoryUniverseStudio/asset-format) to get it. If you rebuild, update both and attach those exact files, because a rebuilt file never has the same checksum.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Work table.blend", link=False) as (src, dst):
    dst.collections = ["Work table"]
bpy.context.scene.collection.children.link(dst.collections[0])
control = bpy.data.objects["Work table"]
for name, value in {"Length": 1.6, "Drawer open": 0.2}.items():
    control[name] = value
control.update_tag()
bpy.context.view_layer.update()
```

- **For a fixed size,** load the same collection from the Standard file instead. It has no controls.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or parts of it will be missing.
- Units are metres, and angles are radians.

## What to rely on

- **Collection:** `Work table`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, under the middle of the top. X is the length and Z is up.
- **The drawer is on the -Y side.**
- **To open the drawer in the ready-made files,** move `Work table, drawer` along -Y. Limits stop it going too far.
- **Objects:** `Work table, <piece>`. For example, `Work table, top board 2`, `Work table, front left leg` and `Work table, knob`.
- **Identical pieces share a mesh** in the ready-made files. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Drivers are simple expressions,** so they work without allowing scripts to run.

## Known traps

- **The curves are hidden on purpose.** The turned pieces in the adjustable file are made from them, so don't delete them. The ready-made files don't have them.
- **The drawer's width isn't a control.** Change `DRAWER` in the source and rebuild.
- **The top always has four boards.** They get wider as the table does. Change `BOARDS` for more.

## Change it

1. Edit `source/work_table.py`. Sizes are at the top. `control(...)` makes a size adjustable in Blender.
2. Get every repository it needs with `asset_tool.py fetch work-table --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps or a driver is broken. Set `LEVELS="Master Standard"` to build only some files.
4. Try the controls at both ends of their ranges, look for gaps and collisions, and look at renders.
5. Keep collection, object and control names, and origins, the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
