# Audit scripts

Copy these into the video project and adapt the element ids / timings. They are the checks that
replaced "looks fine to me". All four run headless Chrome against the same page the renderer uses,
so they see the exact geometry that gets encoded.

Shared preamble:

```js
const puppeteer = require("puppeteer-core");
const path = require("path");
const CHROME = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const URL = "file:///" + path.join(__dirname, "index.html").replace(/\\/g, "/");

const browser = await puppeteer.launch({
  executablePath: CHROME,
  headless: "new",
  args: ["--allow-file-access-from-files", "--force-device-scale-factor=1",
         "--font-render-hinting=none", "--force-color-profile=srgb"]
});
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
await page.goto(URL, { waitUntil: "load" });
await page.waitForFunction("window.__ready === true", { timeout: 300000 });
```

---

## 1. Text overflow + collision with the phone

Detects two defects at once: a line running off the frame, and a line overlapping the phone model.

Requires the page to expose the camera function as `window.__cam(t)` returning
`{x, top, s, rot, op}`.

```js
const CASES = [
  ["s1", 4.0], ["s2", 11.0], ["s2b", 13.0], ["s4a", 22.0],
  ["s5b", 28.8], ["s6", 33.0], ["s10", 37.0], ["s9b", 51.2]
];

for (const [id, t] of CASES) {
  await page.evaluate((tt) => window.renderFrame(tt), t);
  const r = await page.evaluate(([id, t]) => {
    const el = document.getElementById(id);
    const box = el.getBoundingClientRect();
    const lines = [...el.querySelectorAll(".line")].map((ln) => {
      const lr = ln.getBoundingClientRect();
      return {
        text: ln.textContent,
        w: Math.round(lr.width),
        over: ln.scrollWidth > ln.clientWidth + 1
      };
    });
    const cam = window.__cam(t);
    return {
      top: Math.round(box.top), bottom: Math.round(box.bottom),
      left: Math.round(box.left), right: Math.round(box.right),
      lines,
      phoneTop: Math.round(cam.top),
      phoneBottom: Math.round(cam.top + 2452 * cam.s),
      cap: el.classList.contains("cap")
    };
  }, [id, t]);

  const overflow = r.lines.some((l) => l.over);
  const outOfFrame = r.left < 0 || r.right > 1080;
  // a top-zone caption must stay above the phone; a bottom caption below it
  const collide = r.cap ? (r.top < r.phoneBottom + 6) : (r.bottom > r.phoneTop - 6);

  console.log(
    `${id.padEnd(5)} t=${t.toFixed(1)}  box[${r.left},${r.top} → ${r.right},${r.bottom}]  ` +
    `phone[${r.phoneTop},${r.phoneBottom}]  ` +
    `${overflow ? "OVERFLOW " : ""}${outOfFrame ? "OUT-OF-FRAME " : ""}${collide ? "COLLIDE" : "ok"}  ` +
    r.lines.map((l) => `"${l.text}"(${l.w}px)`).join(" + ")
  );
}
```

Expected: every row ends in `ok`, no `OVERFLOW`, no `COLLIDE`.

---

## 2. Camera continuity (no jump, no zoom-back)

Samples the camera track every frame and reports the largest per-frame delta. A jump shows up as a
spike; a "zoom in then back out" shows up as the scale delta changing sign across a cut.

```js
const rows = await page.evaluate(() => {
  const out = [];
  for (let i = 0; i <= 62 * 60; i++) {
    const c = window.__cam(i / 60);
    out.push([c.x, c.top, c.s, c.rot, c.op]);
  }
  return out;
});

let worst = [];
for (let i = 1; i < rows.length; i++) {
  const a = rows[i - 1], b = rows[i];
  worst.push({
    t: i / 60,
    dtop: Math.abs(b[1] - a[1]),
    ds: Math.abs(b[2] - a[2]) * 1000,
    drot: Math.abs(b[3] - a[3]),
    dop: Math.abs(b[4] - a[4])
  });
}
const top = (k) => worst.slice().sort((p, q) => q[k] - p[k]).slice(0, 5)
  .map((d) => `${d.t.toFixed(2)}s ${d[k].toFixed(3)}`).join(", ");
console.log("max dTop/frame:", top("dtop"));
console.log("max dScale/frame(x1000):", top("ds"));
console.log("max dRot/frame:", top("drot"));
```

Read the result:
- `dTop` in the low single digits = smooth. Tens of px in one frame = a visible jump.
- `dScale` should be small **and monotonic across a cut**. If the sign of the scale delta flips
  right at a cut, the camera zoomed in and back out — that is the defect the user flagged.
- `dOpacity` should be 0 except during an intentional fade.

To inspect specific transitions directly:

```js
console.log([9.5, 10.0, 10.5, 11.0].map((t) => {
  const c = rows[Math.round(t * 60)];
  return `${t}: top=${c[1].toFixed(1)} s=${c[2].toFixed(4)}`;
}).join(" | "));
```

---

## 3. Path smoothness (no tiny kinks)

Counts how often the tangent direction reverses along the path. The window is a **fixed arc
length**, not a fixed number of samples — otherwise sampling density is mistaken for kinks.

```js
const res = await page.evaluate(() => {
  const el = document.getElementById("routePath");
  const L = el.getTotalLength();
  const N = 3000;
  const pts = [];
  for (let i = 0; i <= N; i++) {
    const p = el.getPointAtLength((L * i) / N);
    pts.push([p.x, p.y]);
  }
  const cum = [0];
  for (let i = 1; i < pts.length; i++)
    cum.push(cum[i - 1] + Math.hypot(pts[i][0] - pts[i-1][0], pts[i][1] - pts[i-1][1]));
  const at = (s) => {
    let i = 1; while (i < cum.length && cum[i] < s) i++;
    const a = pts[i-1], b = pts[Math.min(pts.length-1, i)];
    const sp = cum[i] - cum[i-1];
    const f = sp > 0 ? (s - cum[i-1]) / sp : 0;
    return [a[0] + (b[0]-a[0])*f, a[1] + (b[1]-a[1])*f];
  };
  const win = 14, step = 4, hs = [];
  for (let s = win; s + win <= L; s += step) {
    const p0 = at(s - win), p1 = at(s + win);
    hs.push(Math.atan2(p1[1]-p0[1], p1[0]-p0[0]));
  }
  const un = [hs[0]];
  for (let i = 1; i < hs.length; i++) {
    let d = hs[i] - un[i-1];
    while (d > Math.PI) d -= 2*Math.PI;
    while (d < -Math.PI) d += 2*Math.PI;
    un.push(un[i-1] + d);
  }
  let flips = 0, prevSign = 0;
  for (let i = 1; i < un.length; i++) {
    const d = un[i] - un[i-1];
    const sgn = d > 0.004 ? 1 : (d < -0.004 ? -1 : 0);
    if (sgn !== 0 && prevSign !== 0 && sgn !== prevSign) flips++;
    if (sgn !== 0) prevSign = sgn;
  }
  const curv = [];
  for (let i = 1; i < un.length; i++) curv.push(Math.abs(un[i]-un[i-1])/step);
  curv.sort((a,b) => a-b);
  return {
    len: Math.round(L),
    headingFlips: flips,
    medianCurvPerPx: curv[Math.floor(curv.length/2)].toExponential(3),
    p95CurvPerPx: curv[Math.floor(curv.length*0.95)].toExponential(3)
  };
});
console.log(res);
```

- `headingFlips: 0` = no reversals = clean curve. Each flip is one kink.
- Compare against the previous implementation (uniform Catmull-Rom gave 2 flips and a p95
  curvature around `3.9e-3`; the explicit C1 Bézier gave 0 flips and `1.8e-3`).

Do **not** use raw curvature `area/(A·B·C)` on densely sampled points: near-collinear samples make
the value explode to `1e7` and the metric becomes meaningless.

---

## 4. Audio measurement on the exported MP4

Always on the final MP4, never the intermediate WAV.

```bash
ffmpeg -nostats -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
ffmpeg -nostats -i out.mp4 -ac 1  -af ebur128=peak=true -f null - 2>&1 | tail -12
```

Target: **≈ -16 LUFS integrated**, **true peak < -4 dBFS**, in both stereo and mono.

If the peak is hot, fix it on the final mux rather than re-rendering frames:

```bash
ffmpeg -i out.mp4 -c:v copy \
  -af "volume=-1.6dB,alimiter=limit=0.631:attack=5:release=60:level=disabled" \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart out_limited.mp4
```

---

## 5. Final-video stills + black frame scan

Verification must run against the **encoded** file, not the preview renders.

```bash
for t in 1.2 12.6 13.3 18.4 23.4 31.8 36.9 40.8 48.4 55.6; do
  ffmpeg -y -ss $t -i out.mp4 -frames:v 1 verify/v_$t.png
done
ffmpeg -i out.mp4 -vf "blackdetect=d=0.2:pix_th=0.02" -an -f null - 2>&1 | grep black_start
ffmpeg -i out.mp4 -vf "freezedetect=n=-60dB:d=1" -an -f null - 2>&1 | grep freeze
```

Then **look at every still**. A numeric pass cannot tell you that the composition feels empty.
