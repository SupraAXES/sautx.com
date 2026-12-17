# SautX website

This repository contains the source for [sautx.com](https://sautx.com), the
public website for SautX.

SautX is governed work infrastructure for people and approved AI agents in
sensitive environments. The website describes the product architecture,
capability boundaries, and illustrative workflow patterns.

Periscopic Access Fabric (PAF) is the shared architecture of Secure Workspace
and Agentic Workspace. A particular installation is a PAF deployment.

Capabilities vary by product, protocol, runtime, integration, Site, deployment,
and release. Contact SautX to confirm current fit.

## Local development

The site uses Astro, TypeScript, and pnpm.

```sh
pnpm install --frozen-lockfile
pnpm dev
```

## Verification

The public build includes type checking, static generation, and a site-specific
content and accessibility audit.

```sh
pnpm build
```

Questions about SautX may be sent to
[hello@sautx.com](mailto:hello@sautx.com). Do not include credentials or
sensitive operational material.

## License

This source is made publicly viewable for transparency and reproducibility. It
is not open-source software. See `LICENSE`; all rights are reserved.
