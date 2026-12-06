---
name: vibe-motion
description: One entry to the complete Vibe Motion tree for code-driven video, Remotion, Three.js, motion effects, sound, and production QA. Use when making or locating animations, promos, explainers, or rendered effects.
---

# Vibe Motion

This is the only agent-registered skill in this collection. Everything under `branches/` and `projects/` is supporting documentation or source code. Read branch guides on demand; do not register, install, or invoke them as separate skills.

## Routing protocol

1. Resolve this collection root from the loaded `SKILL.md`.
2. Identify the requested outcome and source material.
3. Read the selected branch's `GUIDE.md` and its referenced files before executing that workflow. For a broad app-promo or video-production request, start with `branches/local/video-production/GUIDE.md`.
4. Use `python scripts/vm.py find "<keywords>"` to search branch descriptions and project READMEs. Use `catalog/skills.json` for the tree and `catalog/repos.json` for exact upstream revisions.
5. Work in the user's project or a copied workspace. Never install dependencies, render into, or edit the shared collection unless the user explicitly asks to update it.

`python scripts/vm.py copy <project-id> <destination>` copies a complete application to a writable workspace. For auto-motion and Remotion starter projects, it restores the project-local `SKILL.md` files that those runtimes require; those restored files exist only in the user's project copy, not in this global skill.

## Tree

```text
vibe-motion/
├── SKILL.md                 # sole registration and router
├── branches/
│   ├── official/           # 17 original effect skills + official sound
│   ├── local/              # production, explainers, HyperFrames, audio, QA
│   └── sound/              # personal evolved sound workflow
├── projects/
│   ├── org/                # all 19 organization repositories and variants
│   └── renderers/          # external Chladni, WeChat, and ruler projects
├── scripts/vm.py           # find, info, copy, doctor, cleanup, catalog
└── catalog/                # branch tree, sources, revisions, migration records
```

## Production and explanation

| Request | Read |
| --- | --- |
| End-to-end app promo, feature video, social video, QA, encoding | `branches/local/video-production/GUIDE.md` |
| Brand launch film from an official website or product assets | `branches/official/brand-launch-video-star/GUIDE.md` |
| Calm 45–90s product demo | `branches/local/explainer-default/GUIDE.md` |
| 12–20s high-energy promo | `branches/local/explainer-high-energy/GUIDE.md` |
| 10–30s one-take product journey | `branches/local/explainer-engaging/GUIDE.md` |
| Long technical explanation, UI flow, mechanism, shot library | `projects/org/remotion-code-motion-explainer/GUIDE.md` |
| SRT to multi-scene video | `projects/org/auto-motion/PROMPT.md` and `README.md` |
| HTML/HyperFrames, captions, narration, transitions | `branches/local/hyperframes/GUIDE.md`, then `hyperframes-cli/GUIDE.md` and `hyperframes-media/GUIDE.md` as needed |
| Remotion implementation rules | `branches/local/remotion-best-practices/GUIDE.md` |
| Remotion scaffold or workbench | `projects/org/create-vibe-motion/` or `projects/org/remotion-starter/` |
| Three.js deterministic scaffold | `projects/org/create-vibe-motion-3d/README.md` |
| Logo raster to SVG and motion | `branches/official/pixel2motion/GUIDE.md` |
| Stiff, mechanical, unclear, or weightless animation | `branches/official/disney-animation-rule-skill/GUIDE.md` |
| Talking-head footage with motion overlays | `branches/local/motion-broll/GUIDE.md` |
| Subject separation or rotoscoping | `branches/local/object-separation/GUIDE.md` |
| Sound-effect search | `branches/sound/GUIDE.md` or `branches/official/sound/GUIDE.md` |
| Beat matching, mixing, loudness and sound QA | `branches/local/sound-effects/GUIDE.md` |
| Mobius Agent / 大肥鱼-specific work | `branches/local/mobius-promo-taste/GUIDE.md` only for that product |

## Rendered effects

Read the effect guide in `branches/official/<name>/GUIDE.md`, then use the matching project where listed.

| Effect | Branch / project |
| --- | --- |
| 3D Chladni particles, audio-reactive sand, cosmic web | `3d-chladni-render/`; `projects/renderers/3d-chladni/` |
| Black-and-white to color reveal, Live Photo, motion photo | `colorize/`; `projects/org/colorize/` |
| Claude-style prompt typing | `claude-typer/`; `projects/org/claude-typer/` |
| Fisheye, moire, vignette, focus push and label | `fisheye-motion/`; `projects/org/fisheye-motion/` |
| Swinging spotlight over text | `light-spotlight-render/`; template in branch |
| Japanese flat-to-3D perspective illusion | `perspective-illusion/`; templates in branch |
| Artwork or text woven into curtain strands | `printed-curtain-render/`; p5.js template in branch |
| Procedural looping fish | `procedural-fish-render/`; `projects/org/procedural-fish/` |
| Infinite 3D photo wall | `remotion-3d-ticker/`; TSX asset in branch |
| Animated financial candlestick chart | `remotion-candlestick/` |
| Vinyl record and music player | `remotion-vinyl-player/`; TSX asset in branch |
| Ruler progress | `ruler-progress-render/`; `projects/renderers/ruler-progress-animator/` |
| Earth routes and globe flight | `threejs-earth-render/`; `projects/org/threejs-earth/` |
| WeChat-style 2D chat | `wechat-2d-render/`; `projects/renderers/wechat-2d/` |

Additional complete works: `projects/org/hoverslam/` for soft-body physics and cold-gas landing; `threejs-boids-aquarium/`, `threejs-boids-bait-ball/`, and `threejs-boids-bait-particles/` for fish variants; `cursorswam/` and `jumping-clawd/` for browser extensions; `website/` and `github-profile/` for organization assets.

## Execution and licensing

- Keep frames deterministic from `frame`, `fps`, `props`, time, and seeded data. Do not introduce cross-frame mutable state or unseeded randomness.
- Inspect source assets and representative rendered frames. A successful clone or dependency install is not visual validation.
- Some older helper scripts still clone upstream repositories. Prefer a copied local project and its package commands; never let an update discard user edits.
- Keep dependencies, caches, credentials, and render outputs out of this shared collection.
- Each package retains its own license and third-party asset terms. Check `LICENSE`, `THIRD_PARTY_NOTICES`, and `LICENSES` before redistribution or commercial use. Local branches are not official Vibe Motion projects.

## Single-entry maintenance

Run `python scripts/vm.py doctor --skills-root "<agent-skills-dir>"` to detect extra `SKILL.md` files or legacy sibling directories.

When upgrading an older installation that had separate sibling directories such as `threejs-earth-render`, first update this checkout, then preview cleanup:

```bash
python scripts/vm.py cleanup-installed --skills-root "~/.agents/skills"
python scripts/vm.py cleanup-installed --skills-root "~/.agents/skills" --apply --include-modified
```

`--apply` moves recognized legacy directories to a timestamped backup outside the skills root; it does not delete them. By default, only directories whose `SKILL.md` matches the archived old edition are moved. Same-name modified copies are left for review; pass `--include-modified` only after confirming they are old Vibe copies you want to back up. Repeat for every agent-specific skills directory on the machine. Restart or reload the agent afterward because skill inventories are usually computed at startup.

After changing the branch tree, run `python scripts/vm.py catalog`. This only rebuilds `catalog/skills.json` and source metadata; it does not fetch upstream content.
