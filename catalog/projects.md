# Project catalog

All 19 public repositories in [vibe-motion](https://github.com/vibe-motion) are covered, plus external renderer dependencies, the personal sound fork, and selected local production workflows. Exact branches and commit SHAs are in [`repos.json`](repos.json).

## Single entry and branch index

| Path | Purpose |
| --- | --- |
| [`SKILL.md`](../SKILL.md) | The only registered `vibe-motion` skill and router |
| [`skills.json`](skills.json) | One registered entry plus every on-demand `GUIDE.md` branch |
| [`legacy-entries.json`](legacy-entries.json) | Mapping from the old 47 registered paths to their new guides |
| `scripts/vm.py` | Search, inspect, copy, doctor, cleanup, and catalog commands |

Never install `branches/` or `projects/` subdirectories as separate skills. Use `python scripts/vm.py find "<keywords>"` to locate a branch and `python scripts/vm.py copy <project-id> <destination>` before editing a complete application.

## Official organization repositories

| Repository | Bundled path | Contents / startup |
| --- | --- | --- |
| `.github` | `projects/org/github-profile/` | Organization profile, community links, invitation workflow |
| `3D-Chladni` | `projects/renderers/3d-chladni/` | Electron/web visualizer and deterministic exporter; same commit as `nolangz/3D-Chladni` |
| `auto-motion` | `projects/org/auto-motion/` | SRT-driven Codex + Claude Code pipeline; read `PROMPT.md`, `README.md`, and `AGENTS.md` |
| `claude-typer` | `projects/org/claude-typer/` | Claude prompt-typing Remotion app, `clawd-jump` branch |
| `colorize` | `projects/org/colorize/` | Standalone color-transition workflow, Python renderer, maps and assets |
| `create-vibe-motion` | `projects/org/create-vibe-motion/` | Remotion scaffolding monorepo |
| `create-vibe-motion-3d` | `projects/org/create-vibe-motion-3d/` | Three.js + Puppeteer scaffolding monorepo |
| `cursorswam` | `projects/org/cursorswam/` | Swarm Rebuild Chrome extension; load `swarm-rebuild/` unpacked |
| `fisheye-motion` | `projects/org/fisheye-motion/` | WebGL playground and `vibe-motion-app/` Remotion renderer |
| `hoverslam` | `projects/org/hoverslam/` | XPBD vehicle simulation, cold-gas landing, MPC/PPO and film tools |
| `jumping-clawd` | `projects/org/jumping-clawd/` | WXT browser-extension game |
| `procedural-fish` | `projects/org/procedural-fish/` | Remotion fish renderer; pnpm 10 |
| `remotion-code-motion-explainer` | `projects/org/remotion-code-motion-explainer/` | Main code-motion explainer, shot library and compositions |
| `remotion-code-motion-explainer` semantic branch | `projects/org/remotion-code-motion-explainer-semantic/` | Separate `codex/semantic-motion-sound-design` snapshot |
| `remotion-starter` | `projects/org/remotion-starter/` | Three-layer workbench, hooks, reviewer and three workflow guides |
| `sound` | `branches/official/sound/` | Official Freesound search/download workflow |
| `threejs-boids` | `projects/org/threejs-boids-aquarium/` | `交互鱼缸` branch |
| `threejs-boids` | `projects/org/threejs-boids-bait-ball/` | `bait-ball` branch |
| `threejs-boids` | `projects/org/threejs-boids-bait-particles/` | `bait-ball-particles` branch |
| `threejs-earth` | `projects/org/threejs-earth/` | `dist` branch, Earth textures, route config and export hooks |
| `vibe-motion.github.io` | `projects/org/website/` | Official static site; `node server.js` |

The `skills` repository itself is the root of this fork. Its original 17 effect packages now live under `branches/official/`; their instructions are `GUIDE.md`, not independently registered skills.

## External renderer projects

| Repository | Path | Used by |
| --- | --- | --- |
| `nolangz/3D-Chladni` | `projects/renderers/3d-chladni/` | `branches/official/3d-chladni-render/` |
| `sxhzju/wechat-2d` | `projects/renderers/wechat-2d/` | `branches/official/wechat-2d-render/` |
| `sxhzju/ruler-progress-animator` | `projects/renderers/ruler-progress-animator/` | `branches/official/ruler-progress-render/` |

## Personal and local branches

- `branches/sound/`: personal `LiuYihey/sound-skill` fork plus the locally evolved guide.
- `branches/local/video-production/`: end-to-end production orchestration and audit scripts.
- `branches/local/sound-effects/`: measured sound pass, CC0 library and mixing/report scripts.
- `branches/local/motion-broll/`: transcript-synchronized overlays and engine.
- `branches/local/object-separation/`: SAM 2 subject isolation.
- `branches/local/explainer-default/`, `explainer-engaging/`, `explainer-high-energy/`: product-film styles.
- `branches/local/hyperframes/`, `hyperframes-cli/`, `hyperframes-media/`, `gsap/`: HTML video workflows.
- `branches/local/remotion-best-practices/`: Remotion implementation rules.
- `branches/local/mobius-promo-taste/`: optional product-specific preferences, not official Vibe Motion content.

## Release binaries and unavailable material

Source and tracked media are included; dependencies, caches, and generated output are not. Official desktop installers and screensavers remain release artifacts:

- `3D-Chladni v0.1.0`: <https://github.com/vibe-motion/3D-Chladni/releases/tag/v0.1.0>
- `create-vibe-motion` has `v1.0.0` and `v1.1.0` releases without binary assets.
- The organization profile mentions a paid/full sound package distributed through Bilibili. It is not publicly available and is not fabricated or bypassed here.

## Maintenance

This is a point-in-time snapshot, not a submodule mirror. After replacing an upstream project, update its revision in `repos.json` and run `python scripts/vm.py catalog`. The catalog command preserves the single-entry format and never turns branch guides back into `SKILL.md`.
