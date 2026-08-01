import type { APIRoute } from "astro";

import { siteUrl } from "../data/site";

export const prerender = true;

export const GET: APIRoute = () => {
  const isPublic = import.meta.env.PUBLIC_SITE_MODE === "public";
  const body = isPublic
    ? `User-agent: *\nAllow: /\n\nSitemap: ${siteUrl}/sitemap.xml\n`
    : "User-agent: *\nDisallow: /\n\n# Private launch preview.\n";

  return new Response(body, {
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
    },
  });
};
