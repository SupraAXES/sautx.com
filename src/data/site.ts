export const siteUrl = "https://sautx.com";

export const organizationProfiles = [
  "https://www.linkedin.com/company/sautxworkspace",
  "https://x.com/SautxWorkspace",
  "https://github.com/SupraAXES/sautx.com",
  "https://www.youtube.com/@SautxWorkspace",
] as const;

export const publicPages = [
  { path: "/", lastModified: "2026-12-17" },
  { path: "/agentic-workspace/", lastModified: "2026-08-11" },
  { path: "/company/", lastModified: "2026-12-17" },
  { path: "/contact/", lastModified: "2026-08-11" },
  { path: "/governed-work/", lastModified: "2026-08-11" },
  { path: "/insights/grant-the-task/", lastModified: "2026-08-11" },
  { path: "/privacy/", lastModified: "2026-12-17" },
  { path: "/products/", lastModified: "2026-12-17" },
  { path: "/resources/governed-work-assessment/", lastModified: "2026-08-11" },
  { path: "/secure-workspace/", lastModified: "2026-12-17" },
  { path: "/security/", lastModified: "2026-08-11" },
  { path: "/solutions/ai-agent-access-governance/", lastModified: "2026-08-11" },
  { path: "/solutions/secure-third-party-access/", lastModified: "2026-08-11" },
  { path: "/technology/", lastModified: "2026-12-17" },
  { path: "/technology/architecture/", lastModified: "2026-12-17" },
  { path: "/technology/current-fit/", lastModified: "2026-08-11" },
  { path: "/workflows/", lastModified: "2026-08-11" },
  { path: "/workflows/protected-data-analysis/", lastModified: "2026-08-11" },
  { path: "/workflows/third-party-maintenance/", lastModified: "2026-08-11" },
] as const;

export const publicRoutes = publicPages.map(({ path }) => path);
