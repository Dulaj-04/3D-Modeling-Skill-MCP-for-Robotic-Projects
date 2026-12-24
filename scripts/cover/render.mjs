// Draws docs/images/cover-robots.png, the see-through picture that make_images.py puts on the cover.
//   cd scripts/cover && npm install && npx playwright install chromium && node render.mjs
import { build } from "esbuild";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import path from "node:path";

const { chromium } = createRequire(import.meta.url)("playwright");
const here = path.dirname(fileURLToPath(import.meta.url));
const out = process.argv[2] || path.join(here, "../../docs/images/cover-robots.png");
const [W, H] = [860, 640];
const js = (await build({ entryPoints: [path.join(here, "robots.js")], bundle: true, write: false, format: "iife" })).outputFiles[0].text;
const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
page.on("pageerror", (e) => { console.error(e); process.exitCode = 1; });
await page.setContent("<style>body{margin:0;background:transparent}canvas{display:block}</style>");
await page.addScriptTag({ content: js });
await page.evaluate(([w, h]) => window.draw(w, h, 2), [W, H]);
await page.screenshot({ path: out, omitBackground: true });
await browser.close();
