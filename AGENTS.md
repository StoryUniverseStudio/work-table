# Work table: notes for AI agents

An adjustable pine work table for Blender, with tapered legs and a drawer that opens, in the plain American style of about 1800. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Work table.json` | The recipe: every setting, part and position. **This is the master** |
| `Work table.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Work table`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, under the middle of the top. X is the length and Z is up.
- **A place to write at:** `top front` is on top, at the middle of the front edge. It follows the height.
- **The drawer is on the -Y side.**
- **To open the drawer in a ready-made version,** move `Work table, drawer`. The `motion` property on it says how far it can go.
- **Objects:** `Work table, <piece>`. For example, `Work table, top board 2`, `Work table, front left leg` and `Work table, knob`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The curves are hidden on purpose.** The turned pieces in the adjustable file are made from them, so don't delete them. Ready-made versions don't have them.
- **The drawer's width isn't a control,** and the top always has four boards, which get wider as the table does. For anything else, change the recipe.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Work table.json`, then follow the shared guide. Try the settings at both ends of their ranges, and look for gaps and collisions.
