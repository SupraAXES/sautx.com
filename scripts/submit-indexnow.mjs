#!/usr/bin/env node

import { readFile } from "node:fs/promises";
import { resolve } from "node:path";

const host = "sautx.com";
const key = "1a42d00ab52c9ca27fb70871e2e418e7";
const keyLocation = `https://${host}/${key}.txt`;
const sitemapPath = resolve("dist", "sitemap.xml");
const dryRun = process.argv.includes("--dry-run");
const requestedUrls = process.argv
  .slice(2)
  .filter((argument) => argument !== "--dry-run" && argument !== "--")
  .map((value) => new URL(value, `https://${host}`).href);

const sitemap = await readFile(sitemapPath, "utf8");
const sitemapUrls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(
  (match) => match[1],
);
const urlList = [...new Set(requestedUrls.length ? requestedUrls : sitemapUrls)];

if (!urlList.length) {
  throw new Error("No URLs found for IndexNow submission");
}

for (const url of urlList) {
  if (new URL(url).host !== host) {
    throw new Error(`Refusing to submit a URL outside ${host}: ${url}`);
  }
}

const payload = { host, key, keyLocation, urlList };

if (dryRun) {
  console.log(JSON.stringify(payload, null, 2));
  process.exit(0);
}

const response = await fetch("https://api.indexnow.org/indexnow", {
  method: "POST",
  headers: { "content-type": "application/json; charset=utf-8" },
  body: JSON.stringify(payload),
});

if (!response.ok) {
  const body = await response.text();
  throw new Error(`IndexNow submission failed (${response.status}): ${body}`);
}

console.log(`Submitted ${urlList.length} SautX URL(s) to IndexNow`);
