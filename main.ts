import { readFile, mkdir, writeFile, chmod } from 'node:fs/promises';
import { join } from 'node:path';

// The browser-rendered artwork ships with the entry; runtime needs only Node.
const png = await readFile(new URL('./entry.png', import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
await mkdir(outputDir, { recursive: true });
const destination = join(outputDir, 'entry.png');
await writeFile(destination, png);
await chmod(destination, 0o644);

// Validate the actual copy that the grader receives.
const copy = await readFile(destination);
const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
if (copy.length < 33 || !copy.subarray(0, 8).equals(signature)) {
  throw new Error('Output is not a PNG');
}
if (copy.toString('ascii', 12, 16) !== 'IHDR' ||
    copy.readUInt32BE(16) !== 1024 || copy.readUInt32BE(20) !== 1024) {
  throw new Error('Output must be 1024 × 1024');
}
if (copy.length > 1_048_576) throw new Error('Output exceeds 1 MiB');
if (!copy.equals(png)) throw new Error('Output differs from committed artwork');
console.log(`entry.png: ${copy.length} bytes`);
