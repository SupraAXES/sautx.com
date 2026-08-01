export const contactEmail = "hello@sautx.com";

export const contactHref = `mailto:${contactEmail}`;

export const inquiryHref = (subject: string) =>
  `${contactHref}?subject=${encodeURIComponent(subject)}`;
