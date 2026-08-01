import type { APIRoute } from "astro";

export const prerender = true;

export const GET: APIRoute = () => {
  const body = [
    "Contact: mailto:hello@sautx.com",
    "Expires: 2027-07-28T00:00:00.000Z",
    "Preferred-Languages: en",
    "Canonical: https://sautx.com/.well-known/security.txt",
    "",
  ].join("\n");

  return new Response(body, {
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
    },
  });
};
