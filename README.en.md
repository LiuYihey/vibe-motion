<p align="right">
  <a href="./README.md">简体中文</a> | English
</p>

# Vibe Motion Collection

One agent skill that bundles Vibe Motion's rendered effects, complete projects, and video production workflows. Describe the result you want, and the agent reads only the guide it needs, then writes motion code that runs.

- **One entry point**: the root `SKILL.md` is the only registered skill; everything else is read on demand.
- **17 ready-made effects**: fish schools, Earth, candlestick charts, Chladni patterns, WeChat chat, and more, with full source.
- **End-to-end production**: product explainers, brand films, HyperFrames, Remotion, sound, and QA.
- **Copyable projects**: 19 upstream repositories and 3 external renderer projects.

Content is assembled from public [vibe-motion](https://github.com/vibe-motion) repositories, external renderer projects, and local production workflows. Every project keeps its original source, revision, and license, recorded in [`catalog/repos.json`](catalog/repos.json). Maintained by [LiuYihey](https://github.com/LiuYihey).

## Getting started

### 1. Install

```powershell
git clone https://github.com/LiuYihey/vibe-motion.git "$HOME\.agents\skills\vibe-motion"
```

Agents usually scan skill directories at startup. Restart the agent or open a new session after installing, then check that `vibe-motion` appears in the skill list.

### 2. Describe the result you want

```text
Use $vibe-motion to turn this PNG logo into an editable SVG reveal animation.
Deliver HTML, MP4, and keyframe QA stills.
```

```text
Use $vibe-motion to make a WeChat chat animation with wechat-2d.
Copy the project into my workspace first, then change messages, size, and duration.
```

The agent starts from the root `SKILL.md`, routes the task, reads the matching branch `GUIDE.md`, and handles implementation, rendering, and checks from there.

## What's inside

| Area | Contents |
| --- | --- |
| Rendered effects (17) | Chladni, colorize, typewriter, fisheye, spotlight, perspective illusion, Pixel2Motion, printed curtain, procedural fish, 3D photo wall, candlestick, vinyl player, ruler progress, Earth, WeChat chat, animation principles, brand launch |
| Product video | Three explainer styles (calm demo, high-energy promo, one-take journey), production orchestration, motion B-roll, SAM 2 separation |
| Code motion | HyperFrames, GSAP, Remotion best practices, 2D and 3D scaffolds |
| Audio | Sound-effect search, CC0 library, beat matching, mixing, and loudness QA |
| Source projects | 19 vibe-motion organization repositories (including 3 fish variants and 2 Code Motion Explainer branches) and 3 external renderer projects |

Large installer packages and unreleased paid sound effects from official releases are not duplicated here; see [project notes](catalog/projects.md) for where to obtain them.

## Usage

### Search and inspect

```bash
python scripts/vm.py find "logo svg"
python scripts/vm.py find "srt hyperframes"
python scripts/vm.py info procedural-fish
```

`find` searches branch guides and project documentation; `info` shows source and revision details for a project.

### Copy a project into your workspace

```bash
python scripts/vm.py copy procedural-fish ./work/procedural-fish
```

`copy` duplicates a complete project into the target directory and restores the project-local `SKILL.md` files that auto-motion and Remotion starter projects need at runtime. Those files only exist in your copy, never in the global skill directory.

See [project notes](catalog/projects.md) for the full project list and startup commands.

## Layout

```text
vibe-motion/
├── SKILL.md                 # sole registered entry: routes each task
├── branches/
│   ├── official/            # 17 original effect branches + official sound
│   ├── local/               # production, explainers, HyperFrames, audio, QA
│   └── sound/               # personal evolved sound workflow
├── projects/
│   ├── org/                 # 19 upstream repositories and complete works
│   └── renderers/           # external Chladni, WeChat 2D, ruler projects
├── scripts/vm.py            # search, copy, diagnose, rebuild index
└── catalog/                 # branch tree, project notes, upstream revisions
```

- [`catalog/skills.json`](catalog/skills.json): structured index of the branch tree and the registered entry.
- [`catalog/projects.md`](catalog/projects.md): navigation and startup notes for every project.
- [`catalog/repos.json`](catalog/repos.json): upstream repositories, branches, revisions, and licenses.

Everything under `branches/` and `projects/` is on-demand documentation and source. Do not copy individual subdirectories into a skills root or register them as separate skills.

## Upgrading

If you installed an older multi-entry layout, `git pull` only updates the repository. Sibling copies already placed in a skills directory stay behind, so the agent still sees many separate entries. Run the cleanup once while upgrading:

```bash
# 1. Update the repository
git -C ~/.agents/skills/vibe-motion pull --ff-only

# 2. Preview legacy directories
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills

# 3. Apply: directories move to ~/.agents/skill-backups/, nothing is deleted
python ~/.agents/skills/vibe-motion/scripts/vm.py cleanup-installed --skills-root ~/.agents/skills --apply
```

- Locally modified legacy skills are left in place by default. Add `--include-modified` once you have confirmed they can be backed up.
- For `~/.claude/skills`, `~/.codex/skills`, or other paths, repeat for each skills root, or inspect first:

```bash
python ~/.agents/skills/vibe-motion/scripts/vm.py doctor --skills-root ~/.agents/skills
```

- If you installed by copying files instead of Git, remove the entire old `vibe-motion` directory before copying the new version; otherwise stale `*/SKILL.md` files remain.

Restart the agent afterwards. The skill list should contain only `vibe-motion`.

## Maintenance

After updating upstream source, edit the revision info in [`catalog/repos.json`](catalog/repos.json) and rebuild the index:

```bash
python scripts/vm.py catalog
```

This only refreshes the files under `catalog/`; it does not fetch upstream or modify source.

## Licensing

This is a multi-source collection with no single overarching license. Each project's LICENSE, third-party notices, fonts, music, models, characters, and trademark terms remain in effect. Review the relevant `LICENSE`, `THIRD_PARTY_NOTICES`, and `LICENSES` files before redistribution or commercial use.

`branches/local/` is an integration of local production workflows, not official Vibe Motion content.
