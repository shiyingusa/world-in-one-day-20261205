// The World in One Day — 5 December 2026.
// Validates entry.png (a real 1024x1024 PNG under 1 MiB) and copies it
// byte-for-byte to the platform output directory. Node stdlib only.
// Deterministic: the output is an exact copy of the input, so repeated
// runs produce byte-identical files.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1024 * 1024;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function fail(message: string): never {
  throw new Error(`entry validation failed: ${message}`);
}

function validatePng(data: Buffer): void {
  if (data.length < 8 + 25 + 12) {
    fail(`file too short (${data.length} bytes) to be a PNG`);
  }
  if (!data.subarray(0, 8).equals(PNG_SIGNATURE)) {
    fail("missing PNG signature");
  }
  // First chunk must be IHDR: length 13, type "IHDR", then width/height.
  const ihdrLength = data.readUInt32BE(8);
  const ihdrType = data.subarray(12, 16).toString("ascii");
  if (ihdrType !== "IHDR" || ihdrLength !== 13) {
    fail(`first chunk is not IHDR (type=${ihdrType}, length=${ihdrLength})`);
  }
  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    fail(`dimensions are ${width}x${height}, expected 1024x1024`);
  }
  // Last 12 bytes must be the IEND chunk: length 0, type "IEND", CRC.
  const iendLength = data.readUInt32BE(data.length - 12);
  const iendType = data.subarray(data.length - 8, data.length - 4).toString("ascii");
  if (iendLength !== 0 || iendType !== "IEND") {
    fail("missing IEND trailer");
  }
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const sourcePath = join(here, "entry.png");
  if (!existsSync(sourcePath)) {
    fail(`entry.png not found next to main.ts (${sourcePath})`);
  }
  const data = readFileSync(sourcePath);
  if (data.length >= MAX_BYTES) {
    fail(`entry.png is ${data.length} bytes, must be under 1 MiB`);
  }
  validatePng(data);

  const outPath = process.env.MAKEFUN_OUTPUT_DIR
    ? join(process.env.MAKEFUN_OUTPUT_DIR, "entry.png")
    : "/output/entry.png";
  mkdirSync(dirname(outPath), { recursive: true });
  writeFileSync(outPath, data);
  console.log(`wrote ${data.length} bytes to ${outPath}`);
}

main();
