<!-- NON-REGISTERABLE BRANCH GUIDE
This is a branch of the single vibe-motion skill, not a standalone skill.
Original frontmatter preserved for provenance:

---
name: video-production
description: Abstract workflow layer for producing code-rendered promo / explainer / product videos end to end — brief triage, asset capture, deterministic HTML timeline authoring, motion and camera craft, sound pass, render, encode, measurement and delivery. Use when the user asks to make, revise, render or fix a video, promo, app trailer, product demo, explainer or social video (小红书/抖音/视频号). Encodes the house taste: native-screen-first sourcing, seamless camera continuity, one-line-at-a-time typography in safe zones, no overlap with the subject, and measured audio. Delegates concrete motion styling to brand-launch-video-star / vibe-motion / disney-animation-rule-skill, graphic effects to pixel2motion & the vibe-motion renderers, and the audio pass to sound + sound-effects.
metadata:
  requires:
    - brand-launch-video-star
    - sound
    - sound-effects
    - disney-animation-rule-skill
    - pixel2motion
---
-->

> Branch guide for `vibe-motion`. Not a separate registered skill; read only when the router selects this branch.

# Video production

This is the **orchestration layer**. It decides *what* to make, *how* to build it, and *when* it is
actually correct. It does not restate motion styling or audio mechanics — those live in the
specialist skills and you call them (see below).

Read the specialist skills when you need their specific craft. This file decides the sequence.

For Mobius Agent / 大肥鱼 videos and screenshots, also read `mobius-promo-taste` before making visual or copy decisions; it contains project-specific user preferences and v7 constraints.

---

## 0. Preflight: use the bundled collection

The specialist skills are included in this collection. Read `GUIDE.md` at the collection root and use `python scripts/vm.py find "<keywords>"` when you need to locate one. The original standalone skills remain at the collection root; sound is available at `branches/sound/` and `branches/official/sound/`.

For a non-trivial job, read the selected specialist's own `GUIDE.md` before choosing commands. Complete applications live under `projects/`; copy the selected project into the user's workspace before editing or installing dependencies.

## 1. Choose the production library

**Decision rule: render from a deterministic HTML timeline, not from a video framework's own
timeline, when the video contains real app screen recordings.**

| Situation | Use |
|---|---|
| Video embeds real device screen recordings / screenshots | **HTML + headless Chrome frame capture** (the house pipeline, below) |
| A launch film with official brand assets, no real UI | `branches/official/brand-launch-video-star` (Vibe Motion / Remotion) |
| Pure synthetic motion graphics, no real UI | Same HTML page pipeline, or a vibe-motion renderer (`branches/official/procedural-fish-render`, `branches/official/wechat-2d-render`, …) |
| The app's logo needs to become animated | `branches/official/pixel2motion` — PNG → clean animated SVG |
| Footage already exists and needs graphic overlays synced to speech | `motion-broll` |
| Needs a real-time scrubbable deliverable the user can open | HTML page — always ship the page too |

Why HTML + frame capture wins for app promos: real screen recordings are raster assets. A video
framework would need them re-timed inside its own timeline, and every re-time is a place where
the recording desyncs from the app's actual behaviour. A deterministic HTML timeline keeps the
recording untouched and puts **all** motion under explicit, frame-accurate control.

Both routes share the same non-negotiables: deterministic frame-accurate motion, authentic
assets, no invented branding, measured audio.

### The house pipeline

```
index.html + style.css + app.js  →  render.js (puppeteer-core)  →  frames/*.jpg
                                    →  ffmpeg (H.264 + AAC)      →  deliverable.mp4
```

Required libraries: `puppeteer-core` (drive the already-installed Chrome), `ffmpeg` on PATH,
Python + `numpy`/`scipy` for the audio script.

```
npm install puppeteer-core --no-audit --no-fund
```

`render.js` flags:

| Flag | Use |
|---|---|
| `--preview 1.2,12.6,51.0` | Render single stills at those times. **Always do this before a full render.** |
| `--out frames --workers 1 --quality 95` | Full render. Use `--workers 1` when frames must be byte-stable. |
| `--from N --to N` | Re-render only a frame range when a late fix lands. |

---

## 2. The page contract (non-negotiable)

The page is the source of truth. This contract is what makes the render reproducible.

- `window.renderFrame(t)` is an **async pure function of time**. It sets every element's style
  explicitly. No CSS `transition`/`animation` dependency, no `setTimeout`, no state carried from
  the previous frame.
- Any frame must render correctly on its own, in any order, at any time in the video.
- `await img.decode()` before using a frame — otherwise a freshly swapped `<img>` paints blank.
- Randomness (stars, grain, particles) comes from a **seeded** generator, never `Math.random()`.
- Fonts are embedded locally as variable fonts so weights never silently fall back.
- Layer order: `bg` → `phone` → `ui` (overlays) → `persona` → `endcard` → vignette/grain.
- The stage is exactly 1080×1920 at deviceScaleFactor 1 with `--force-color-profile=srgb` and
  `--font-render-hinting=none`, or text weight and colour shift between renders.

---

## 3. Asset sourcing: native first, never regenerated

**The house rule: the app's own pixels are the product. Regenerated imagery breaks the promise.**

- Screen recordings and screenshots must come from a real device/emulator via `adb`.
- Never use AI-generated or re-illustrated UI in a promo for an app that already exists.
- Asset capture commands (this project):

```bash
adb shell "screenrecord --time-limit 260 --bit-rate 8000000 /sdcard/x.mp4"   # real device
adb pull /sdcard/x.mp4
ffmpeg -i x.mp4 -vf fps=30,scale=1080:2400:flags=lanczos frames/f_%04d.jpg
```

- Screenshots must be captured with `Start-Process adb -ArgumentList 'exec-out','screencap','-p' -RedirectStandardOutput out.png`.
  PowerShell `>` corrupts PNG by encoding it as text.
- `adb emu screenrecord` is **not** supported on this emulator; use `adb shell screenrecord`.
- The app picks idle animations from a randomised deck. To capture a specific animation you must
  record long (e.g. 260 s) and locate the target frame with a colour-calibrated detector, then
  re-slice from that timestamp. Do not assume a trigger exists.
- Empty-looking screens are usually missing seed data, not a rendering bug. Seed the DB, recapture.

---

## 4. Motion craft

### Camera is one continuous track, never per-scene

**The single most common defect in this house's videos is a camera that jumps or
"zooms in then back out" across a cut.** Both come from the same mistake: computing the camera
per scene and re-deriving it at each cut.

The fix is a **single keyframe track** that spans the whole video:

```js
const CAMKEY = [
  [2.45, 0, 250, 0.600, 0],      // [time, x, top, scale, rotation]
  [9.90, 0, 250, 0.600, 0],
  ...
];
// interpolate between neighbouring keys with smoothstep; a new scene's camera
// is just a new keyframe, so the transition is inherently continuous.
```

Rules that follow from it:
- The fly-in's **last** keyframe must equal the first held keyframe, or the phone visibly jumps.
- Entering a scene must not change scale in one direction and then back. If the scale has to
  change (e.g. zooming into a dense page), let it be **monotonic** across the cut.
- Only add camera motion *inside* a scene if the scene is long enough to read it.
- Verify, do not eyeball:

```js
// sample cameraAt(t) every frame; the max per-frame delta must be tiny
const maxDelta = Math.max(...deltas);   // top px, scale×1000, rotation
```

### Scene changes: dissolve, never flash

A hard cut or a white flash between scenes reads as a mistake. Use a **blur cross-dissolve**
inside the phone screen:

- Keep a `#shotGhost` layer holding the outgoing frame.
- Over ~0.34 s, the new frame fades in while the ghost fades out and both blur slightly.
- Cross-fade the *screen content*, and let the camera keyframe track carry the *motion*. These are
  two different mechanisms and both are needed.

### Typography: one line at a time, in a safe zone

This is the house voice. Long sentences on screen are a mistake.

- **One line per beat.** If the copy needs two thoughts, show thought A, let it leave, then show
  thought B. Never stack two full sentences at once.
- Main titles live in a **top safe zone** (above the phone's top edge). Supplementary lines live
  in a **bottom strip** below the phone's bottom edge. Nothing else.
- A line must never overlap the subject, the character, or any in-screen UI you want read.
  If it would, move it to a safe zone or reduce it — do not shrink it into illegibility.
- Font size for motion text is large (72 px at 1080×1920 for titles, 56 px for captions).
  The user has repeatedly asked for *bigger*, not smaller.
- `white-space: nowrap` on absolutely positioned text, and **`clip-path` must leave descender
  room**: `inset(-0.16em X% -0.40em 0)`. A plain `inset(0 X% 0 0)` clips the tail of `g`, `y`,
  `p` — the "agent" bug. Always give bottom room.
- Do not repeat the same animation twice in a row. Vary wipe / slide / pop / blur / flip / float.

### The stamp and badge pattern

Status moments (saved, unlocked, +5) use a **pill/badge with an icon**, not a bare word, and:
- no red — this house uses blue/cyan gradients and warm amber for prompts. Red reads as an error.
- the pill needs a real backing (white or gradient) so it stays readable over any photo.
- a sweep/shine pass adds life without extra motion.

### Vector props, not clip art

Draw props (paper plane, icons) as inline SVG symbols with 2–3 facets, a stroke and a highlight.
A single flat triangle reads as a placeholder.

**Flight paths must be smooth by construction.** Use explicit cubic Bézier segments whose
control points enforce C1 continuity at the seam (the outgoing tangent of segment *n* is parallel
to the incoming tangent of segment *n+1*), then re-parameterise by arc length so the prop travels
at constant speed and the trail head stays glued to it.

- Do **not** use uniform Catmull-Rom through hand-placed points: it overshoots on uneven spacing
  and produces exactly the "tiny kinks" the user complains about.
- The trail must be **drawn as the prop flies** (`stroke-dasharray` = arc length already
  travelled), never pre-drawn. A trail that exists before the prop departs is wrong.
- Trail weight: thin core (~3.5 px) + soft glow (~11 px). Express depth with opacity, not thickness.
- Measure smoothness rather than eyeballing it: sample the path, compute the heading angle over a
  **fixed arc-length window**, and count sign changes in its first difference. A sign change is a
  kink. Zero sign changes is a clean curve.

---

## 5. Sound pass

**Read the `branches/sound` and `sound-effects` skills and follow them.** Key house rules:

- **Prefer real recorded SFX over synthesized tones.** Use the `branches/sound` skill to pull clips from
  Freesound. You cannot hear the results, so trust the signals the crowd left: download count,
  rating count (`★4.4(380)` beats `★4.9(6)`), duration, and the uploader's description. A named
  recorder ("Zoom", "Sound Devices") and a stated source mean you know what you will get.
- **Never synthesize the same "whoosh" for every line.** One sound per cue, varied by category
  and pitch. A repeated single sound is the sound of a lazy edit.
- Give each text beat its own timbre and register: a kalimba/pluck on a rising scale for
  headlines, a bell for reveals, a soft bloop for taps, a low stamp for "saved", air/swoosh for
  launches, paper swish for scene changes.
- **Licence matters.** CC0 is free; BY needs a credit; **avoid BY-NC for anything commercial.**
  The `get` command prints the credit line — keep it.
- **Popularity is not fit.** A widely downloaded "thud" can be a 3 s cinematic rumble. Check
  duration and measure with ffmpeg before trusting a top hit.
- Priority: **voiceover > SFX > music**. The bed sits well under the effects.
- **Measure the exported MP4, never the intermediate WAV:**

```bash
ffmpeg -nostats -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
ffmpeg -nostats -i out.mp4 -ac 1  -af ebur128=peak=true -f null - 2>&1 | tail -12
```

  Target **≈ -16 LUFS integrated** with **true peak below -4 dBFS**, checked in **both stereo and
  mono**. If the peak is hot, apply `alimiter` on the final mux rather than re-rendering frames.
- Report the measured numbers. Never say "it sounds good" — the model cannot hear.

---

## 6. Verification before delivery

Never ship on "it looked fine in the preview". Run all of these:

| Check | How |
|---|---|
| No clipped / overflowing text | Script: compare each line's `scrollWidth` vs `clientWidth`, and its box against the 1080×1920 frame |
| No collision with the phone | Script: compare each text box against the phone's computed top/bottom at that timestamp |
| No camera jump | Script: per-frame delta of the camera track |
| No path kink | Script: heading-angle sign-change count |
| Every scene present | Extract stills from the **final MP4** at one timestamp per beat, then look at them |
| Audio in spec | `ebur128` on the final MP4, stereo and mono |
| No black frames / freezes | `ffmpeg -vf blackdetect` and `freezedetect` |

The audit scripts are in `references/audit-scripts.md` — copy and adapt them per project.

---

## 7. Encoding and delivery

```bash
ffmpeg -y -framerate 60 -i frames/%05d.jpg -i audio.wav \
  -c:v libx264 -profile:v high -level 4.2 -pix_fmt yuv420p -crf 19 -preset slow \
  -movflags +faststart -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest out.mp4
```

- H.264 **High** profile, `yuv420p`, CRF 19, `+faststart`, AAC 192 kbps / 48 kHz **stereo**.
- 60 fps for 1080×1920 social video.
- Deliver: the MP4, a cover JPEG (1080×1440 for 小红书), and the **HTML source** so the user can
  scrub it. Include the measured audio numbers in the handover.
- A cover crop must include the headline and the subject, not a random middle slice.

### Archive discipline

The user values a tidy workspace. After every delivery:
- Move superseded renders into an `archive/` folder keyed by version — do not delete history.
- Delete intermediate artefacts: frame sequences, preview folders, probe frames, one-off audit
  scripts, temp downloads.
- Keep the deliverables, the project source, and the evidence (audit output, verification stills).
- Never leave stray `verify*`/`preview*` folders in the source tree.

---

## 8. The house taste

Condensed from the iteration history. When two options are defensible, pick the one that matches
this list.

**Aesthetic**
- Fresh, light, cute. Sky-blue family. Never yellowing, never murky dark blue.
- Warm, rounded, soft. 16 dp corner radii. Edges softened, never hard-cropped.
- Native app materials: the real icon, the real bottom navigation, the real screenshots.
  Consistency with the product outranks prettiness.
- Red is reserved for genuine error states. Use warm amber `#F59E0B` for prompts.

**Motion**
- Smooth is the baseline, not a bonus. A visible jump fails the piece.
- Camera moves read as one continuous take. The viewer should never feel handed a cut.
- Motion should feel alive but never bouncy. No gravity, no bounce, no rubber-band.
- Text animates with restraint: blur, fade, slide, or a single-line reveal.
  No typing effect on long Chinese copy; no confetti; no random sparkles.

**Content**
- One idea per beat. One line on screen. Let it leave, then show the next.
- Never fabricate metrics, testimonials or claims.
- The persona's pronoun is 「它」, never 「她」, for this product.
- Chinese copy is written colloquially and concretely, with the product's own vocabulary
  (大白饭, 游历本, 好感度, 桌宠). No generic marketing filler.
- Copy is stated by the user verbatim when they give it. Do not paraphrase their lines.

**Process**
- Confirm the real screen content before designing around it. Re-capture when the app changed.
- Fix the app itself when the video exposes an app bug (a two-line dialog, a leftover
  FocusCat-era string). The promo should not paper over product defects.
- Do not bump the app version for a small change. Overwrite the existing release asset instead.
- Small tweaks do not get re-brainedstormed. Change only what was asked.
