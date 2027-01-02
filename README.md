# Work table

An adjustable pine work table for Blender, with tapered legs and a drawer that opens, in the plain American style of about 1800.

![The table, with its drawer open](images/preview.jpg)

- **The drawer opens,** and is properly made, with sides, a back and a bottom
- **Any size:** the boards, legs and drawer follow
- **61 separate pieces:** every board, peg and nail
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/work-table
python3 asset-format/asset_tool.py fetch work-table
```

Then link or append the **Work table** collection from `Work table.blend`. It has no scripts inside.

Move or turn it with the empty called **Work table**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Work table.blend`, select the empty called **Work table**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Length, Width, Height | The size of the table |
| Drawer open | Pulls the drawer out. It stops before it falls |

**In the ready-made files,** slide the empty called **Work table, drawer** along Y.

The design is original, based on plain American furniture of about 1800. It isn't a copy of a real one. No measured example was used, so the sizes are estimates.

![Pegs, nails and board ends](images/close-up.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Boards, legs and drawer | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board), [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged) |
| Knob | [Turned part](https://github.com/StoryUniverseStudio/turned-part), [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) |
| Pegs | [Wooden peg](https://github.com/StoryUniverseStudio/wooden-peg), [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener), [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Work table.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch work-table --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "work-table/Work table.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Work table:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 4,299,147 |
| Standard | Normal shots | 169,244 |
| Background | Filling a scene | 4,352 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Oak | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.2.1:** now lists Aged pine 1.0.3. It looks and works the same as before
- **2.2.0:** [Human figure](https://github.com/StoryUniverseStudio/human-figure) can write at it. It has a new place, `top front`. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Work table.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.0. It looks and works the same
- **1.0.0:** first version
