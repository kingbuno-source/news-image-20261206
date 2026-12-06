// news-image-20261206 — entrypoint.
// Reads the front page this repository ships (entry.png), checks it is a
// whole PNG inside the competition's limits, and writes the same bytes to
// the output directory. No network, no randomness: both runs agree.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

function fail(message: string): never {
  console.error(`entry failed: ${message}`);
  process.exit(1);
}

const bytes = readFileSync(join(HERE, "entry.png"));
if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the ${MAX_BYTES} cap`);
}
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  fail("entry.png does not start with the PNG magic");
}
if (bytes.subarray(12, 16).toString("ascii") !== "IHDR") {
  fail("entry.png has no IHDR chunk where one belongs");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
const bitDepth = bytes[24];
const colorType = bytes[25];
if (width === 0 || height === 0) {
  fail("entry.png has a zero dimension");
}
if (bitDepth !== 8 || (colorType !== 2 && colorType !== 6)) {
  fail(`entry.png uses bit depth ${bitDepth} / colour type ${colorType}, expected 8-bit RGB(A)`);
}
if (width > MAX_SIDE || height > MAX_SIDE) {
  fail(`entry.png is ${width}x${height}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
}
const iend = bytes.subarray(bytes.length - 12);
if (iend.readUInt32BE(0) !== 0 || iend.subarray(4, 8).toString("ascii") !== "IEND") {
  fail("entry.png does not end with an IEND chunk");
}
if (!existsSync(OUT_DIR)) mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(join(OUT_DIR, "entry.png"), bytes);
console.log(`wrote ${width}x${height} entry.png (${bytes.length} bytes)`);