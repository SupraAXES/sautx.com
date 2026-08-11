export const primaryNavigation = [
  { label: "Home", href: "/" },
  {
    label: "Solutions",
    href: "/workflows/",
    children: [
      { label: "Workflow directory", href: "/workflows/" },
      { label: "AI agent access governance", href: "/solutions/ai-agent-access-governance/" },
      { label: "Secure third-party access", href: "/solutions/secure-third-party-access/" },
      { label: "Protected-data analysis", href: "/workflows/protected-data-analysis/" },
      { label: "Third-party maintenance", href: "/workflows/third-party-maintenance/" },
    ],
  },
  {
    label: "Products",
    href: "/products/",
    children: [
      { label: "Overview", href: "/products/" },
      { label: "Governed work", href: "/governed-work/" },
      { label: "Secure Workspace", href: "/secure-workspace/" },
      { label: "Agentic Workspace", href: "/agentic-workspace/" },
    ],
  },
  {
    label: "Technology",
    href: "/technology/",
    children: [
      { label: "Overview", href: "/technology/" },
      { label: "Architecture", href: "/technology/architecture/" },
      { label: "Security", href: "/security/" },
      { label: "Current fit", href: "/technology/current-fit/" },
    ],
  },
  { label: "Company", href: "/company/" },
] as const;

export const primaryAction = {
  label: "Contact SautX",
  href: "/contact/",
} as const;

export const legalNavigation = [
  { label: "Privacy", href: "/privacy/" },
] as const;

export const footerNavigation = [
  { label: "Governed work", href: "/governed-work/" },
  { label: "Workflow assessment", href: "/resources/governed-work-assessment/" },
  { label: "Current fit", href: "/technology/current-fit/" },
] as const;
