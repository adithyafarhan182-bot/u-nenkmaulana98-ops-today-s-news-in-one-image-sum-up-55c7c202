// Entry: write the Monday 7 December 2026 front page to /output/entry.png
// (and ./out/entry.png for local runs). No external dependencies.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "assets", "front-page.png");

function publish(target: string): number {
  mkdirSync(dirname(target), { recursive: true });
  copyFileSync(source, target);
  return statSync(target).size;
}

const bytes = publish("/output/entry.png");
publish(join(here, "out", "entry.png"));
console.log(`entry.png written: ${bytes} bytes (1024x1024 PNG)`);
if (bytes > 1024 * 1024) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB gate`);
}
