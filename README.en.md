<p align="right">
  <a href="./README.md">简体中文</a> | English
</p>

# Vibe Motion Collection

One registered skill with a tree of on-demand branches. The repository root contains the **only `SKILL.md`**. The 47 old registered entries are now on-demand `GUIDE.md` files, alongside one pre-existing phase guide (48 guides total), not separate skill registrations.

Maintained by [LiuYihey](https://github.com/LiuYihey), with public Vibe Motion projects, external renderer dependencies, and selected local production workflows. Upstream revisions and licenses remain traceable through `catalog/repos.json` and each package's own notices.

## Install

```powershell
git clone https://github.com/LiuYihey/vibe-motion.git "$HOME\.agents\skills\vibe-motion"
```

Restart the agent or start a new session after installation so its skill inventory is rebuilt.

## Upgrade from the old multi-entry layout

The previous version had 17 standalone skills at the repository root and many nested `SKILL.md` files. Updating the repository does **not** remove separately copied sibling directories from an agent's skills root, which is why another server could report one router plus 47 independent entries.

Run this for every agent skills directory on each existing installation:

```bash
# Preview legacy directories before moving them
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills

# Move recognized directories to a timestamped backup outside the skills root
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills --apply --include-modified
```

Repeat with `--skills-root ~/.claude/skills`, `~/.codex/skills`, or the actual agent-specific path as needed. Use `doctor` to inspect the result:

```bash
python ~/.agents/skills/vibe-motion/scripts/vm.py doctor --skills-root ~/.agents/skills
```

Update a Git checkout with:

```bash
git -C ~/.agents/skills/vibe-motion pull --ff-only
```

If the server copies files instead of using Git, replace the entire old `vibe-motion` directory before copying the new version; otherwise old `*/SKILL.md` files can remain. Never copy individual `branches/` or `projects/` subdirectories into the skills root.

## Use

Ask the agent to use `$vibe-motion` and describe the result. It reads the root router, then only the selected branch's `GUIDE.md`.

```bash
python scripts/vm.py find "logo svg"
python scripts/vm.py find "srt hyperframes"
python scripts/vm.py info procedural-fish
python scripts/vm.py copy procedural-fish ./work/procedural-fish
```

For auto-motion and Remotion starter projects, `copy` restores the project-local `SKILL.md` files required by their runtime. Those restored files exist only in the writable project copy, never in the global collection.

## Layout

- `branches/official/`: the 17 original effect branches plus official sound.
- `branches/local/`: production orchestration, explainers, HyperFrames, audio, motion overlays, and QA.
- `branches/sound/`: the personal evolved sound workflow.
- `projects/org/`: all 19 organization repositories and selected variants.
- `projects/renderers/`: Chladni, WeChat 2D, and ruler-progress source projects.
- `catalog/`: the single registered entry, branch tree, source revisions, and legacy-path mapping.

See [PROJECTS.md](catalog/projects.md) for project startup notes and [skills.json](catalog/skills.json) for the structured branch tree.

## Licensing

This is a multi-source collection with no single overarching license. Each package retains its own license, third-party notices, trademarks, media, font, music, model, and character terms. Local branches are not represented as official Vibe Motion projects.
