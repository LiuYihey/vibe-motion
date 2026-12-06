<p align="right">
  <a href="./README.md">简体中文</a> | English
</p>

# Vibe Motion Collection

A complete code-driven motion collection for AI agents: one `vibe-motion` router, independently usable specialist skills, full Remotion and Three.js projects, automated video workflows, sound libraries, and production QA tools.

Maintained by [LiuYihey](https://github.com/LiuYihey), built from the public [vibe-motion](https://github.com/vibe-motion) ecosystem and selected local workflows. Upstream origins, revisions, licenses, and third-party notices remain with their respective packages.

## Install globally for shared-agent directories

```powershell
git clone https://github.com/LiuYihey/vibe-motion.git "$HOME\.agents\skills\vibe-motion"
```

To update an existing checkout:

```powershell
git -C "$HOME\.agents\skills\vibe-motion" pull --ff-only
```

Agents that read `~/.agents/skills` can discover the `vibe-motion` entry point directly. The original 17 specialist skill directories also remain at the repository root if you prefer to expose them as separate skills.

The interactive installer can select individual skills:

```bash
npx skills add LiuYihey/vibe-motion
```

This full collection is substantially larger than a standalone instruction-only skill because it includes project source, textures, models, previews, and sound assets.

## Use

Ask an agent to use `$vibe-motion`, describe the outcome, and provide source assets or an existing project. The agent reads the root [SKILL.md](SKILL.md), selects the relevant specialist, and works in a writable project directory rather than modifying the shared installation.

Search the catalog from the collection root:

```bash
python scripts/vm.py find "logo svg"
python scripts/vm.py find "srt hyperframes"
python scripts/vm.py info procedural-fish
```

Copy a complete project before editing or installing dependencies:

```bash
python scripts/vm.py copy procedural-fish ./work/procedural-fish
```

## What is included

- **17 original root skills** covering Chladni particles, color reveals, prompt typing, fisheye focus, spotlight text, perspective illusions, logo motion, printed curtains, procedural fish, 3D tickers, candlestick charts, vinyl players, ruler progress, Earth routes, WeChat chat, animation principles, and brand launch films.
- **`projects/org/`**: snapshots of all 19 public Vibe Motion repositories, including non-default fish variants and the alternate code-motion branch.
- **`projects/renderers/`**: the external 3D-Chladni, WeChat 2D, and ruler-progress projects used by the render skills.
- **`sound/`**: the personal `sound-skill` fork with an evolved portable local `SKILL.md`.
- **`extensions/official/sound/`**: the official public sound skill.
- **`extensions/local/`**: production orchestration, CC0 sound effects and mixing, motion B-roll, SAM 2 separation, three explainer styles, HyperFrames, GSAP, Remotion best practices, and optional Mobius-specific taste rules.
- **`catalog/`**: complete skill index, project guide, and exact source revision records.

See [PROJECTS.md](catalog/projects.md) for paths and startup notes, [repos.json](catalog/repos.json) for revisions, and [skills.json](catalog/skills.json) for every `SKILL.md`, including workflows embedded inside complete projects.

## Snapshots, not submodules

Cloning this repository includes the bundled files; no submodule initialization is required. Dependencies, virtual environments, caches, rendered frames, credentials, and local outputs are intentionally excluded. Large desktop release binaries and unavailable paid sound packages are documented by their official release or acquisition links rather than fabricated or bypassed.

After deliberately updating upstream source snapshots, update `catalog/repos.json` and run:

```bash
python scripts/vm.py catalog
```

This only rescans local `SKILL.md` files; it does not fetch or replace sources.

## Licensing

This is a multi-source collection. There is no single license covering every subproject. Each package retains its own license, README, third-party notices, trademarks, media restrictions, and attribution requirements. Do not treat a missing license as permission to redistribute or use a package commercially. Local extensions are not represented as official Vibe Motion projects.
