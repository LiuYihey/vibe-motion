---
name: vibe-motion
description: Complete Vibe Motion collection for code-driven video, Remotion, Three.js, motion effects, sound, and production QA. Use when making or locating animations, promos, explainers, or rendered effects.
---

# Vibe Motion

This directory is both the `vibe-motion` skill and a self-contained collection. Use it as a router and source library, not as one rigid template.

## First steps

1. Resolve this skill's directory from the `SKILL.md` that was loaded. Keep all paths below relative to it.
2. Identify the requested outcome, source material, output format, and whether an existing project must be modified.
3. Read the matching specialist `SKILL.md` before executing its workflow. For a broad production request, start with `extensions/local/video-production/SKILL.md`.
4. Use `catalog/skills.json` to search every available skill and `catalog/projects.md` to locate complete applications. `catalog/repos.json` records exact upstream revisions, compatibility edits, and excluded artifacts.
5. Work in the user's project or a copied workspace. Do not install dependencies, render outputs, or edit scenes inside this shared collection unless the user explicitly asks to update it.

`python scripts/vm.py find "<keywords>"` searches the catalog. `python scripts/vm.py info <id-or-path>` prints a source record. `python scripts/vm.py copy <project-id> <destination>` copies a complete project without Git metadata.

## Choose a workflow

| Request | Read first | Bundled implementation |
| --- | --- | --- |
| End-to-end app promo, feature video, social video, render QA, encoding | `extensions/local/video-production/SKILL.md` | `extensions/local/video-production/references/audit-scripts.md` |
| Brand launch film from a website or official product assets | `brand-launch-video-star/SKILL.md` | `brand-launch-video-star/references/`, validation scripts |
| Product demo with a calm, high-energy, or one-take style | `extensions/local/explainer-default/SKILL.md`, `explainer-high-energy/SKILL.md`, or `explainer-engaging/SKILL.md` | Renderer instructions embedded in each skill |
| Long explanation, technical mechanism, data flow, UI operation, shot library | `projects/org/remotion-code-motion-explainer/SKILL.md` | 63-shot library, compositions, references, validation tools |
| SRT to automatically generated multi-scene video | `projects/org/auto-motion/PROMPT.md` and `README.md` | `projects/org/auto-motion/` including its HyperFrames workflows |
| HTML/HyperFrames composition, captions, narration, transitions | `extensions/local/hyperframes/SKILL.md`; CLI in `hyperframes-cli`; media in `hyperframes-media` | Complete local HyperFrames guidance; another version is embedded in auto-motion |
| Remotion project, deterministic frames, compositions, rendering | `extensions/local/remotion-best-practices/SKILL.md` | `projects/org/create-vibe-motion/`, `projects/org/remotion-starter/` |
| Three.js deterministic 3D scaffold | `projects/org/create-vibe-motion-3d/README.md` | `projects/org/create-vibe-motion-3d/` |
| Logo image to clean SVG and animated reveal | `pixel2motion/SKILL.md` | Vector fitting, motion, capture, and QA scripts |
| Animation feels stiff, mechanical, unclear, or weightless | `disney-animation-rule-skill/SKILL.md` | Twelve principles and implementation patterns |
| Existing talking-head footage with synchronized graphic overlays | `extensions/local/motion-broll/SKILL.md` | Full engine, scripts, fonts, and examples |
| Separate a subject from video background | `extensions/local/object-separation/SKILL.md` | SAM 2 workflow |
| Sound-effect search and download | `sound/SKILL.md` (personal evolved edition) or `extensions/official/sound/SKILL.md` | Freesound scripts and setup references |
| Complete sound pass, beat matching, mix and loudness evidence | `extensions/local/sound-effects/SKILL.md` | 100+ CC0 effects, manifest, analysis and mixing scripts |
| Mobius Agent / 大肥鱼-specific promo or screenshot work | `extensions/local/mobius-promo-taste/SKILL.md` | Product-specific taste rules; use with video-production |

## Rendered effects

For each row, read the skill at the listed path and then use the matching project in `projects/`. The project contains the source, assets, and package files; the skill contains the effect-specific parameters and acceptance rules.

| Effect | Skill | Project |
| --- | --- | --- |
| 3D Chladni particles, audio-reactive sand, cosmic web | `3d-chladni-render/` | `projects/renderers/3d-chladni/` |
| Black-and-white to color reveal, Live Photo and motion photo | `colorize/` | `projects/org/colorize/` |
| Claude-style prompt typing animation | `claude-typer/` | `projects/org/claude-typer/` |
| Fisheye, moire, vignette, focus push and highlighted label | `fisheye-motion/` | `projects/org/fisheye-motion/` |
| Swinging spotlight over text | `light-spotlight-render/` | Template and scripts inside the skill |
| Japanese flat-to-3D perspective illusion | `perspective-illusion/` | Templates and scripts inside the skill |
| Printed image or text woven into interactive curtain strands | `printed-curtain-render/` | p5.js template inside the skill |
| Procedural looping fish | `procedural-fish-render/` | `projects/org/procedural-fish/` |
| Infinite 3D photo wall and vertical ticker | `remotion-3d-ticker/` | `assets/VerticalTicker.tsx` in the skill |
| Animated financial candlestick chart | `remotion-candlestick/` | Skill instructions and demo data workflow |
| Vinyl record and music player | `remotion-vinyl-player/` | `assets/VinylPlayer.tsx` in the skill |
| Ruler progress animation | `ruler-progress-render/` | `projects/renderers/ruler-progress-animator/` |
| Three.js Earth routes and globe flight | `threejs-earth-render/` | `projects/org/threejs-earth/` |
| WeChat-style 2D chat animation | `wechat-2d-render/` | `projects/renderers/wechat-2d/` |

Additional complete works and references:

- `projects/org/hoverslam/`: XPBD soft-body vehicle simulation, cold-gas propulsion, MPC/PPO experiments, and film tools.
- `projects/org/threejs-boids-aquarium/`: interactive fish tank.
- `projects/org/threejs-boids-bait-ball/` and `projects/org/threejs-boids-bait-particles/`: distinct bait-ball branches.
- `projects/org/cursorswam/`: multiplayer-cursor page rebuild Chrome extension.
- `projects/org/jumping-clawd/`: browser extension game.
- `projects/org/website/`: official Vibe Motion static website.
- `projects/org/github-profile/`: organization profile and invitation automation.
- `projects/org/remotion-code-motion-explainer-semantic/`: alternate semantic-motion branch, kept separate from the main edition.

## Execution rules

- Preserve deterministic rendering: derive frames from `frame`, `fps`, `props`, time, and seeded data. Do not introduce timers, mutable cross-frame state, or unseeded randomness.
- Inspect actual source assets and rendered representative frames. Downloading or cloning a project is not validation that the requested output looks correct.
- Install only the dependencies required by the selected project. Node package managers and Python virtual environments are project-local choices; do not execute unknown lifecycle scripts without reviewing them when the source is unfamiliar.
- Some older helper scripts still clone or update upstream repositories. When using the bundled source instead, copy it to the workspace and invoke its package commands directly, or adapt the helper's workspace/repository options. Never let an update discard the user's local edits.
- Keep rendered videos, frame sequences, `node_modules`, virtual environments, caches, and credentials out of this collection. Use the user's output directory and archive superseded renders rather than deleting useful evidence.
- Check the license and third-party asset terms in each project and `THIRD_PARTY_NOTICES` or `LICENSES` directory. Source availability does not permit every reuse of trademarks, demo media, characters, music, or non-commercial assets.
- `catalog/repos.json` distinguishes organization repositories, external renderer dependencies, personal forks, and local extensions. Do not claim that local extensions are official Vibe Motion projects.

## Installation and update

For all agents that read the shared skills directory, this repository belongs at `~/.agents/skills/vibe-motion/`. On this Windows machine that is `C:\Users\ASUS\.agents\skills\vibe-motion`.

The original individual skills also remain at the repository root. If they are installed as separate top-level skills, keep those copies synchronized from this repository when updating.

To refresh the catalog after adding or removing a `SKILL.md`, run `python scripts/vm.py catalog`. This scans the current collection and does not fetch anything. Upstream source snapshots are updated separately and intentionally; read `catalog/repos.json` before replacing them.
