export const primaryNavigation = [
  { label: "Home", href: "/" },
  { label: "Workflow examples", href: "/workflows/" },
  {
    label: "Products",
    href: "/products/",
    children: [
      { label: "Overview", href: "/products/" },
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
