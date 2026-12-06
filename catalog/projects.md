# Project catalog

This catalog covers all 19 public repositories in [vibe-motion](https://github.com/vibe-motion) as of 2026-12-06, plus the external projects invoked by the render skills, your personal sound fork, and selected local workflow extensions. Exact branches and commit SHAs are in [`repos.json`](repos.json).

## Agent entry points

| Path | Purpose |
| --- | --- |
| [`SKILL.md`](../SKILL.md) | Main `vibe-motion` router; read this first |
| [`skills.json`](skills.json) | Machine-readable index of every `SKILL.md`, including embedded project workflows |
| `scripts/vm.py` | Search, inspect source records, regenerate the index, or copy a project to a workspace |

Use `python scripts/vm.py find "<keywords>"` from the collection root. Use `python scripts/vm.py copy <project-id> <destination>` before modifying a complete application.

## Official organization repositories

| Repository | Bundled path | What it contains / how to start |
| --- | --- | --- |
| `.github` | `projects/org/github-profile/` | Organization profile, community links, and invitation workflow |
| `3D-Chladni` | `projects/renderers/3d-chladni/` | Electron/web particle visualizer and deterministic exporter; `npm ci`, then see `README.md` and `package.json`. Same commit as `nolangz/3D-Chladni` |
| `auto-motion` | `projects/org/auto-motion/` | SRT-driven Codex + Claude Code scene pipeline; read `PROMPT.md`, `README.md`, and `AGENTS.md`; requires Codex CLI, Claude Code, Node 22+, FFmpeg, and jq |
| `claude-typer` | `projects/org/claude-typer/` | Claude prompt-typing Remotion app on the `clawd-jump` branch; `npm install`, then `npm run dev` or the Remotion scripts |
| `colorize` | `projects/org/colorize/` | Standalone color-transition skill, Python renderer, shaders/maps, and tests/assets |
| `create-vibe-motion` | `projects/org/create-vibe-motion/` | Remotion scaffolding monorepo; `node packages/create-vibe-motion/bin/create-vibe-motion.mjs my-app` or `npm create vibe-motion@latest my-app` |
| `create-vibe-motion-3d` | `projects/org/create-vibe-motion-3d/` | Three.js + Puppeteer scaffolding monorepo; see its `README.md` and `packages/template/` |
| `cursorswam` | `projects/org/cursorswam/` | Swarm Rebuild Chrome extension; load `swarm-rebuild/` unpacked, or use `demo/` |
| `fisheye-motion` | `projects/org/fisheye-motion/` | Vite/WebGL fisheye playground plus `vibe-motion-app/` Remotion focus-and-label renderer |
| `hoverslam` | `projects/org/hoverslam/` | XPBD soft-body vehicle crash, cold-gas landing, MPC/PPO experiments, deterministic film tools; run `npm install`, `npm run precompute:all`, `npm run dev` after reading its requirements |
| `jumping-clawd` | `projects/org/jumping-clawd/` | WXT browser-extension game; Node 20.12+, `npm install`, `npm run dev` |
| `procedural-fish` | `projects/org/procedural-fish/` | Remotion fish renderer; pnpm 10, `pnpm install`, `pnpm run remotion:studio`, or `pnpm run remotion:render` |
| `remotion-code-motion-explainer` | `projects/org/remotion-code-motion-explainer/` | Main code-motion explainer skill, 63 shot entries / 65 compositions, references, showcase, and validation scripts |
| `remotion-code-motion-explainer` semantic branch | `projects/org/remotion-code-motion-explainer-semantic/` | Separate snapshot of `codex/semantic-motion-sound-design`; not merged or presented as the main branch |
| `remotion-starter` | `projects/org/remotion-starter/` | Three-layer Remotion workbench, seven hooks, reviewer agent, and `produce` / `overlay` / `evolve` workflow skills; start with its `README.md` and `CLAUDE.md` |
| `sound` | `extensions/official/sound/` | Official Freesound search/download skill and scripts |
| `threejs-boids` | `projects/org/threejs-boids-aquarium/` | `交互鱼缸` default branch with fish-school simulation |
| `threejs-boids` | `projects/org/threejs-boids-bait-ball/` | `bait-ball` variant |
| `threejs-boids` | `projects/org/threejs-boids-bait-particles/` | `bait-ball-particles` variant |
| `threejs-earth` | `projects/org/threejs-earth/` | `dist` default branch with Earth textures, route configuration, and browser export hooks; serve over HTTP and use the capture script in `threejs-earth-render/` |
| `vibe-motion.github.io` | `projects/org/website/` | Official static site; `node server.js`, default `http://localhost:3000` |

The `skills` repository is the root of this fork. Its original 17 standalone skill directories and previews remain unchanged apart from additive integration files.

## External renderer dependencies

| Repository | Path | Used by |
| --- | --- | --- |
| `nolangz/3D-Chladni` | `projects/renderers/3d-chladni/` | `3d-chladni-render`; shared with the official `vibe-motion/3D-Chladni` record because both point to the same commit |
| `sxhzju/wechat-2d` | `projects/renderers/wechat-2d/` | `wechat-2d-render`; pnpm Remotion scaffold and chat scene |
| `sxhzju/ruler-progress-animator` | `projects/renderers/ruler-progress-animator/` | `ruler-progress-render`; `skill/ruler-black-theme` branch |

## Personal and local additions

- `sound/`: your `LiuYihey/sound-skill` fork plus the locally evolved, portable `SKILL.md`; its scripts and assets remain included.
- `extensions/local/video-production/`: end-to-end production orchestration and audit scripts.
- `extensions/local/sound-effects/`: measured sound-pass workflow, CC0 sound library, and mixing/report scripts.
- `extensions/local/motion-broll/`: transcript-synchronized motion overlays and engine.
- `extensions/local/object-separation/`: SAM 2 subject isolation and masks.
- `extensions/local/explainer-default/`, `explainer-engaging/`, `explainer-high-energy/`: three product-film styles.
- `extensions/local/hyperframes/`, `hyperframes-cli/`, `hyperframes-media/`, `gsap/`: HyperFrames authoring, CLI, media preprocessing, and GSAP references.
- `extensions/local/remotion-best-practices/`: Remotion implementation rules.
- `extensions/local/mobius-promo-taste/`: optional project-specific taste and screenshot preferences; not an official Vibe Motion skill.

## Binary releases and unavailable source

The repository contains source and tracked media, not dependency directories or generated output. Official desktop installers and screensaver binaries are release artifacts rather than source snapshots.

- `3D-Chladni v0.1.0`: <https://github.com/vibe-motion/3D-Chladni/releases/tag/v0.1.0>
  - Mac Apple Silicon ZIP: 121,870,653 bytes
  - Mac Screen Saver ZIP: 53,966,777 bytes
  - Web ZIP: 3,666,426 bytes
  - `SHA256SUMS.txt` is available on the release page.
- `create-vibe-motion` has `v1.0.0` and `v1.1.0` releases; these releases have no binary assets.
- The organization profile mentions a paid/full sound package distributed through Bilibili. It is not publicly available in the organization repositories and is not fabricated or bypassed here. The public `sound` skill and local `sound-effects` library are included.

## Maintenance

This is a point-in-time collection, not a Git-submodule mirror. Updating an upstream project requires replacing its recorded directory deliberately, reviewing local changes and licenses, updating `repos.json`, and regenerating `skills.json`. The root `scripts/vm.py catalog` command only rebuilds the skill index.
