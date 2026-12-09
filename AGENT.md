# AGENT.md — Vanilla Panorama + (Lite Edition)

Context for AI agents working in this repository. Read this before exploring files.

## What this repo is

A small Minecraft **resource pack** that replaces the title-screen panorama with
one rendered panorama set for the current Minecraft release (3–8 MB). It has
**no RespackOpt support** and no variants — just six static images.

Sibling editions:

| Edition | Repo | Contents |
| --- | --- | --- |
| Full | `bandido-gaming/vanilla-panorama-plus` | all versions × all variants |
| Standard | `Vanilla-Panorama-Plus/vanilla-panorama-standard` | all variants, current version only |
| Lite (this) | `Vanilla-Panorama-Plus/vanilla-panorama-plus-lite` | one static panorama, no RespackOpt |
| Assets | `bandido-gaming/vanilla-panorama-plus-assets` | source renders, maps, branding |

Upstream project page: <https://modrinth.com/project/vanilla-panorama-lite>

## Layout

```
pack.mcmeta                     pack format range + description (manual)
pack.png                        pack icon (manual; not present yet)
sync_structure.py               structure check tool (see below)
LICENSE
README.md
assets/minecraft/textures/gui/title/background/
    panorama_0.png … panorama_5.png
```

There are no `.rpo` files, no `respackopts.json5`, no per-version folders and
nothing to delete. Minecraft loads `panorama_0..5.png` from this fixed path.

## Release process

1. Render/replace the six `panorama_0..5.png` files.
2. Update `pack.mcmeta`: `min_format`/`max_format` and the description (it names
   the Minecraft version, e.g. `Panoramas for 26.2`).
3. Add/replace `pack.png` (pack icon).
4. Optionally run `python3 sync_structure.py` to confirm nothing is missing.
5. Zip the pack contents (the folder itself must be the pack root) and publish
   externally — release `.zip` files are not committed.

## sync_structure.py

Single-file, stdlib-only Python 3 script. Run it from anywhere; it operates on
the folder containing the script.

```
python3 sync_structure.py               # check + create the background folder
python3 sync_structure.py --dry-run     # report only, writes nothing
```

What it does:

- Ensures `assets/minecraft/textures/gui/title/background/` exists.
- Reports which of `panorama_0..5.png` are missing.
- Reminds you when `pack.mcmeta` or `pack.png` is missing.
- Never deletes anything (`--no-delete` is accepted but has no effect).

## Rules for agents

- This edition is intentionally minimal: do not add RespackOpt configs,
  variants, version subfolders or `.rpo` files here — those belong to the
  Full/Standard editions.
- Do not delete or rename the six panorama images without explicit user
  confirmation.
- Keep `pack.mcmeta` valid JSON and update its description/formats when the
  panorama is replaced with a newer Minecraft version.
- `LICENSE` is the project licence — do not edit it.
