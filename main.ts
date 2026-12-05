// main.ts — entry program for news-image-20261204.
// Copies the pre-rendered front page (entry.png) to the harness output
// directory: /output/entry.png inside the grader, or $MAKEFUN_OUTPUT_DIR
// when a local run sets it. Deterministic: the same bytes every run,
// no network, no randomness. The image is drawn by generate.py (Pillow,
// system fonts only) and committed in this repo; this program just places
// it where the harness expects it.
//
// Revision note: v1 hardcoded /output. The kit's own run contract is
// `MAKEFUN_OUTPUT_DIR=out node main.ts` for local runs, and an empty
// MAKEFUN_OUTPUT_DIR must NOT redirect the output (an empty env var
// crashed an earlier entry) — so the env var is honoured only when it
// is set and non-empty, and /output stays the default.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dst = join(outDir, "entry.png");
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
console.log("wrote " + dst);
