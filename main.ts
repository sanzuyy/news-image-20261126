// news-image-20261126 entry — Node 22, standard library only.
//
// What this program does: it takes the finished front page, entry.png,
// sitting next to this file, and hands it to the judge as
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when that
// variable is set, which is how you test it locally). The copy is made
// world-readable (0644) so the grader can pick it up.
//
// The picture itself is produced by draw.py (Pillow): a code-drawn
// newspaper front page for Thursday 26 November 2026. Run it locally:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { chmodSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const picture = readFileSync(join(here, 'entry.png'));

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

const destination = join(outDir, 'entry.png');
writeFileSync(destination, picture);
chmodSync(destination, 0o644);
