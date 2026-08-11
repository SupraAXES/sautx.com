#!/usr/bin/env node

import { copyFileSync, mkdirSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { renderStaticHeadersFile } from "./static-response-headers.mjs";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const rootDir = resolve(scriptDir, "..");
const publicBrandDir = join(rootDir, "public", "brand");
const publicFontDir = join(rootDir, "public", "fonts");
const publicArchitectureDir = join(rootDir, "public", "architecture");

mkdirSync(publicBrandDir, { recursive: true });
mkdirSync(publicFontDir, { recursive: true });
mkdirSync(publicArchitectureDir, { recursive: true });

const assets = [
  ["brand/identity/master/wordmark-primary.svg", "wordmark-primary.svg"],
  ["brand/identity/master/wordmark-reverse.svg", "wordmark-reverse.svg"],
  ["brand/identity/master/mark-primary.svg", "mark-primary.svg"],
  ["brand/identity/master/mark-reverse.svg", "mark-reverse.svg"],
  ["brand/identity/master/lockup-workspace-reverse.svg", "lockup-workspace-reverse.svg"],
  ["brand/identity/master/lockup-secure-workspace-reverse.svg", "lockup-secure-workspace-reverse.svg"],
  ["brand/identity/master/lockup-agentic-workspace-reverse.svg", "lockup-agentic-workspace-reverse.svg"],
  ["brand/identity/master/lockup-fabric-reverse.svg", "lockup-fabric-reverse.svg"],
  ["brand/identity/master/app-icon.svg", "app-icon.svg"],
  ["brand/identity/raster/favicon.ico", "favicon.ico"],
  ["brand/identity/raster/apple-touch-icon-180.png", "apple-touch-icon.png"],
  ["brand/identity/raster/pwa-icon-192.png", "icon-192.png"],
  ["brand/identity/raster/pwa-icon-512.png", "icon-512.png"],
  ["brand/templates/channel/exports/open-graph.png", "open-graph.png"],
];

for (const [source, destination] of assets) {
  copyFileSync(join(rootDir, source), join(publicBrandDir, destination));
}

const architectureAssets = [
  ["brand/architecture/reference-flow.svg", "governed-work-reference-flow.svg"],
  ["brand/architecture/symbol-library.svg", "paf-symbol-library.svg"],
];

for (const [source, destination] of architectureAssets) {
  copyFileSync(join(rootDir, source), join(publicArchitectureDir, destination));
}

copyFileSync(
  join(rootDir, "brand/source/fonts/inter/Inter-Variable.ttf"),
  join(publicFontDir, "inter-variable.ttf"),
);
writeFileSync(
  join(rootDir, "public", "_headers"),
  renderStaticHeadersFile(),
  "utf8",
);

console.log(
  `Synchronized ${assets.length} canonical brand assets, ${architectureAssets.length} architecture assets, Inter, and response policy`,
);
