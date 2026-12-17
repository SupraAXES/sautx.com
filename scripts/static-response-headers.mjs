const SECURITY_RESPONSE_HEADERS = Object.freeze({
  "Content-Security-Policy":
    "default-src 'self'; base-uri 'self'; connect-src 'self'; font-src 'self'; form-action 'none'; frame-ancestors 'none'; frame-src https://www.youtube-nocookie.com; img-src 'self' data:; object-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; upgrade-insecure-requests",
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
]);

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

  return `${lines.join("\n")}\n`;
}
