# Work table

An adjustable pine work table for Blender, with tapered legs and a drawer that opens, in the plain American style of about 1800.

![The table, with its drawer open](images/preview.jpg)

- **The drawer opens,** and is properly made, with sides, a back and a bottom
- **Any size:** the boards, legs and drawer follow
- **61 separate pieces:** every board, peg and nail
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/work-table
python3 asset-format/asset_tool.py fetch work-table
```

Then append the collection **Work table** from the file you need:

| File | For | Faces |
|---|---|---|
| `Work table - Hero.blend` | Close-ups | 4,299,147 |
| `Work table - Standard.blend` | Normal shots | 169,244 |
| `Work table - Background.blend` | Filling a scene | 4,352 |
| `Work table.blend` | Changing its size and shape | |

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

## Getting the big files

`Work table - Hero.blend` (154 MB) is attached to the [release](https://github.com/StoryUniverseStudio/work-table/releases), and doesn't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch work-table`. It downloads the file and checks it.
- **Or by hand:** download from the release, change the dots in the name back to spaces (`Work table - Hero.blend`), and put it in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch work-table --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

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

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.0:** first version
