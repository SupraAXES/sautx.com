const SECURITY_RESPONSE_HEADERS = Object.freeze({
  "Content-Security-Policy":
    "default-src 'self'; base-uri 'self'; connect-src 'self'; font-src 'self'; form-action 'none'; frame-ancestors 'none'; frame-src 'none'; img-src 'self' data:; media-src 'self'; object-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; upgrade-insecure-requests",
  "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
  "Permissions-Policy": "camera=(), geolocation=(), microphone=()",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "X-Content-Type-Options": "nosniff",
  "X-Frame-Options": "DENY",
});

const ASSET_CACHE_RULES = Object.freeze([
  {
    prefix: "/brand/",
    value: "public, max-age=604800",
  },
  {
    prefix: "/fonts/",
    value: "public, max-age=31536000, immutable",
  },
  {
    prefix: "/media/secure-workspace-introduction/",
    value: "public, max-age=604800",
  },
]);

const MEDIA_CONTENT_TYPES = Object.freeze({
  "/media/secure-workspace-introduction/introduction.mp4": "video/mp4",
  "/media/secure-workspace-introduction/en.vtt": "text/vtt; charset=utf-8",
  "/media/secure-workspace-introduction/hls/index.m3u8": "application/vnd.apple.mpegurl",
  "/media/secure-workspace-introduction/hls/init.mp4": "video/mp4",
  "/media/secure-workspace-introduction/hls/segment*.m4s": "video/iso.segment",
});

export function renderStaticHeadersFile() {
  const lines = [
    "https://:version.:subdomain.workers.dev/*",
    "  X-Robots-Tag: noindex",
    "",
    "/*",
  ];

  for (const [name, value] of Object.entries(SECURITY_RESPONSE_HEADERS)) {
    lines.push(`  ${name}: ${value}`);
  }

  for (const { prefix, value } of ASSET_CACHE_RULES) {
    lines.push("", `${prefix}*`, `  Cache-Control: ${value}`);
  }

  for (const [path, value] of Object.entries(MEDIA_CONTENT_TYPES)) {
    lines.push("", path, `  Content-Type: ${value}`);
  }

  return `${lines.join("\n")}\n`;
}
