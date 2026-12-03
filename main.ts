// News-image entry for Thursday 3 December 2026 (Node 22, standard library
// only): the front page is drawn by draw_poster.py and shipped as entry.png
// beside this file; this program copies it to the output directory. No
// network, no randomness: two runs write the same bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));

const bytes = statSync(src).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate cap`);
} else {
  console.error(`copied entry.png (${bytes} bytes) to ${outDir}`);
}
