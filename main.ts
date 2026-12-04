// news-image-20261203 entrypoint (Node 22, standard library only).
//
// The entry image lives beside this file as entry.png: a 1024x1024 picture
// summing up Thursday 3 December 2026 in 39 dated stories. This program
// validates it against the gate limits, prints the story manifest, then
// copies it to the output directory (MAKEFUN_OUTPUT_DIR, or ./out locally).
// It draws nothing at runtime — the image is the entry.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? join(HERE, "out");
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

// The 39 stories in the image, in reading order (left column, then middle,
// then right). Tags group them by region or beat; CLAIM headlines are marked
// in the image's supporting line.
const STORIES: ReadonlyArray<readonly [string, string]> = [
  ["UKRAINE", "Russian strikes kill 24 in Ukraine"],
  ["UKRAINE", "Kyiv mall strike kills 4"],
  ["UKRAINE", "Zaporizhzhia toll rises to 5"],
  ["UKRAINE", "Russia hits ships off Odesa"],
  ["UKRAINE", "Rubio: war risks spreading"],
  ["UKRAINE", "Russia claims 918 drones downed"],
  ["UKRAINE", "Kyiv declares day of mourning"],
  ["HORMUZ", "Iran vows to break US blockade"],
  ["MIDDLE EAST", "Houthi debris hits Riyadh tower"],
  ["MIDDLE EAST", "Trump bars Israeli strike on Iran"],
  ["ISRAEL", "Gaza stabilisation force pilot"],
  ["GAZA", "Boy, 5, drowns in Gaza floods"],
  ["SUDAN", "UAE quits Sudan peace Quad"],
  ["AFRICA", "UN warns famine risk in 3 nations"],
  ["CHINA", "China patrols as Japan row grows"],
  ["CHINA", "Kim ends China state visit"],
  ["US", "Huang faces Senate on chip sales"],
  ["US", "House passes BAAJA energy bill"],
  ["US", "Senate passes Epstein files act"],
  ["US", "Trump seeks Hegseth successor"],
  ["US", "Lutnick to testify on Nvidia"],
  ["US", "Senate Dems plot Iran-war defund"],
  ["INDIA", "Lok Sabha passes seat bills"],
  ["INDIA", "Aravalli 100m rule rejected"],
  ["MARKETS", "Bitcoin sinks below $56,000"],
  ["MARKETS", "Salesforce falls ~10%"],
  ["MARKETS", "US job cuts hit 75,321 in Nov"],
  ["US", "ADP jobs +76,000 in November"],
  ["US", "Trump seeks $1.5tn defence boost"],
  ["TECH", "Meta eyes Google's AI chips"],
  ["TECH", "OpenAI, Cursor strike new deal"],
  ["TECH", "Hackers steal 740,000 card records"],
  ["TECH", "Big Tech backs post-quantum push"],
  ["SPORT", "Gukesh trails Sindarov 4.5–2.5"],
  ["SPORT", "India–NZ Test ends 0–0"],
  ["WORLD", "Word of the Year: 'slopaganda'"],
  ["WORLD", "Botswana probes 40+ elephant deaths"],
  ["WORLD", "El Niño pushes record heat"],
  ["MARKETS", "Yen breaks 160 per dollar"],
];

function pngDimensions(buf: Buffer): [number, number] {
  const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 33 || !buf.subarray(0, 8).equals(pngMagic)) {
    throw new Error("entry.png is not a PNG file");
  }
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  return [width, height];
}

function main(): void {
  const buf = readFileSync(SRC);
  const size = statSync(SRC).size;
  if (size > MAX_BYTES) {
    throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
  }
  const [w, h] = pngDimensions(buf);
  if (w > MAX_SIDE || h > MAX_SIDE) {
    throw new Error(`entry.png is ${w}x${h}, over the 1024x1024 limit`);
  }
  console.log(`entry.png: ${w}x${h}, ${size} bytes — within the gate limits`);
  console.log(`Thursday 3 December 2026 — ${STORIES.length} stories:`);
  for (const [tag, headline] of STORIES) {
    console.log(`  [${tag}] ${headline}`);
  }
  mkdirSync(OUT_DIR, { recursive: true });
  copyFileSync(SRC, join(OUT_DIR, "entry.png"));
  console.log(`copied to ${join(OUT_DIR, "entry.png")}`);
}

main();
