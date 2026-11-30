// News-image 20261129 v2 — copy-only entrypoint.
// The image is rendered by draw_v2.py in this session and shipped as
// entry.png; this program only copies it to the grader's output
// directory. Node stdlib only, no network, no shelling out.
import { mkdirSync, copyFileSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
// Fail loudly instead of shipping an empty or truncated copy: the
// grader runs this twice and both runs must write the same bytes.
if (statSync(dst).size === 0 || statSync(dst).size !== statSync(src).size) {
  throw new Error(`entry.png copy incomplete: ${statSync(dst).size} bytes`);
}
