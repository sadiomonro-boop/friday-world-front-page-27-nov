// Entry program for news-image-20261127: "The World Today — Friday 27 November 2026".
// Winner architecture: the image is pre-rendered and committed as entry.png
// (drawn by render.py with PIL vector art); this program only validates it
// and copies it to the output directory, so both grading runs are
// byte-identical by construction. Node 22, standard library only, no network.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dst = join(outDir, "entry.png");

if (!existsSync(src)) {
  throw new Error("entry.png missing from repository root");
}

const buf = readFileSync(src);
if (buf.length === 0 || buf.length > 1048576) {
  throw new Error(`entry.png size ${buf.length} bytes is outside the 1 MiB limit`);
}
// PNG signature: 89 50 4E 47 0D 0A 1A 0A
const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < sig.length; i++) {
  if (buf[i] !== sig[i]) throw new Error("entry.png is not a PNG file");
}
// PNG dimensions live in the IHDR chunk: width at bytes 16-19, height at 20-23.
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
// The file must end with the IEND chunk (49 45 4E 44 AE 42 60 82):
// a truncated PNG is not a whole image.
const tail = buf.subarray(buf.length - 8);
const iend = [0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82];
for (let i = 0; i < iend.length; i++) {
  if (tail[i] !== iend[i]) throw new Error("entry.png is truncated (no IEND chunk)");
}
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const copied = statSync(dst).size;
if (copied !== buf.length) throw new Error("copied entry.png size mismatch");
console.log(`entry.png ${width}x${height}, ${buf.length} bytes -> ${dst}`);
