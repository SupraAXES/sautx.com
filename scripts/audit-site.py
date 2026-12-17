#!/usr/bin/env python3

import argparse
import json
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
FORBIDDEN_PUBLIC_TERMS = {
    "periscopic access framework": "Use Periscopic Access Fabric (PAF)",
    "sautx fabric": "Use PAF deployment for a specific installed topology",
    "china": "English launch must remain US-focused",
    "chinese": "English launch must remain US-focused",
    "user plane": "Use the official public term User Portal",
    "resource execution": "Use the official public term Resource Edge",
    "active development": "Use the quiet availability boundary instead of a maturity label",
    "being developed": "Use the quiet availability boundary instead of a maturity label",
    "prove task completion": "Use Evaluate task completion until decision-grade proof assets exist",
    "prove the boundary": "Use Evaluate the boundary until decision-grade proof assets exist",
    "patent": "The initial public release has no patent material or patent-rights claim",
    "any app": "Describe supported, administrator-approved applications instead",
    "arbitrary application": "Describe supported, administrator-approved applications instead",
    "instant access to everything": "Do not imply universal support or authority",
    "invisible to the user": "Provisioning may stay out of the way, but task scope and limits remain explicit",
    "zero latency": "Do not convert reduced provisioning friction into a performance claim",
    "privilege escalation": "Describe combined effective authority without implying autonomous escalation",
    "rogue agent": "Avoid alarmist autonomous-agent framing",
    "one-time runtime": "Use product-specific session or request lifecycle language",
    "request an evaluation": "The category-introduction release must not invite an Evaluation offer",
    "book an evaluation": "The category-introduction release must not invite an Evaluation offer",
    "paid evaluation": "The category-introduction release must not publish a paid Evaluation concept",
    "evaluation package": "The category-introduction release must not publish an Evaluation offer",
    "customer proof": "Do not imply customer evidence that has not been approved",
    "validated workflow": "Do not imply validation without implementation evidence",
    "proven workflow": "Do not imply proof without implementation evidence",
    "production-ready": "Do not make an unqualified production-readiness claim",
    "works with every": "Do not imply universal compatibility",
    "supports every": "Do not imply universal compatibility",
}
REQUIRED_ROUTES = {
    "/",
    "/404.html",
    "/agentic-workspace/",
    "/company/",
    "/contact/",
    "/governed-work/",
    "/insights/grant-the-task/",
    "/privacy/",
    "/products/",
    "/resources/governed-work-assessment/",
    "/secure-workspace/",
    "/security/",
    "/solutions/ai-agent-access-governance/",
    "/solutions/secure-third-party-access/",
    "/technology/",
    "/technology/architecture/",
    "/technology/current-fit/",
    "/workflows/",
    "/workflows/protected-data-analysis/",
    "/workflows/third-party-maintenance/",
}
PUBLIC_REQUIRED_FILES = {
    "404.html",
    "robots.txt",
    "sitemap.xml",
    ".well-known/security.txt",
    "_headers",
    "1a42d00ab52c9ca27fb70871e2e418e7.txt",
}
REQUIRED_ROUTE_TERMS = {
    "/": {
        "governed work infrastructure for sensitive environments": "Homepage must state the category",
        "complete sensitive work. without broad access.": "Homepage must state the customer outcome",
        "sautx makes the task—not the environment—the unit of governance": "Homepage must state the approved category-level difference",
        "make more sensitive work feasible": "Homepage must state the first customer benefit",
        "reduce unnecessary standing authority and data movement": "Homepage must state the second customer benefit",
        "one coherent task experience": "Homepage must state the third customer benefit",
        "keep material decisions and actions attributable": "Homepage must state the fourth customer benefit",
        "illustrative workflow pattern, not customer evidence or a product demonstration": "Homepage must qualify the featured workflow",
        "evaluate task completion. evaluate the boundary.": "Homepage must state the evaluation standard",
        "capabilities vary by product, protocol, runtime, integration, site, deployment, and release": "Homepage must carry the quiet availability boundary",
    },
    "/technology/": {
        "periscopic access fabric (paf)": "Technology must identify PAF as the core architecture",
        "three clear responsibilities": "Technology Overview must orient around the PAF responsibility model",
        "site": "Technology Overview must define Site",
        "user portal": "Technology must explain the worker-facing boundary",
        "resource edge": "Technology must explain the execution boundary",
        "secure workspace": "Technology Overview must orient Secure Workspace",
        "agentic workspace": "Technology Overview must orient Agentic Workspace",
        "administrator-approved runtime images": "Technology must explain eligible runtime materialization",
        "customer-specific images where supported": "Technology must qualify custom image support",
        "approval of the image is not authorization": "Technology must distinguish image eligibility from permission",
    },
    "/technology/architecture/": {
        "six core patterns": "Architecture must contain the six core patterns",
        "request lifecycle": "Architecture must contain the request lifecycle",
        "periscopic access fabric (paf)": "Architecture must expand the canonical PAF name",
        "paf deployment topology": "Architecture must identify the deployed PAF topology",
        "interface or image eligibility is not authority": "Architecture must contain boundary rules",
        "data and state responsibility": "Architecture must explain data responsibility",
        "effective capability = image ceiling": "Architecture must explain capability intersection",
    },
    "/security/": {
        "authority has an owner": "Security must explain the trust model",
        "govern every request from entry through expiry": "Security must explain the enforcement lifecycle",
        "inspect content only by exception": "Security must explain the content boundary",
        "deployment still matters": "Security must explain shared responsibility",
        "security is contextual": "Security must state claim limitations",
        "what effective authority results": "Security must review combined authority",
        "runtime and endpoint security": "Security must retain shared runtime and endpoint responsibility",
    },
    "/products/": {
        "bounded unit of work": "Products must explain the governed-unit difference",
        "secure workspace": "Products must include Secure Workspace",
        "agentic workspace": "Products must include Agentic Workspace",
        "use both": "Products must include the combined workflow choice",
        "ai sandbox, agent runtime": "Products must include the qualified generic AI runtime comparison",
        "materializes the approved application or protocol interaction": "Products must explain Secure materialization",
        "materializes selected model, sandbox, application, or endpoint": "Products must explain Agentic materialization",
        "automatically composes approved infrastructure into a governed workspace": "Products must state the approved configured-composition claim",
        "automation depends on configured eligibility": "Products must retain the configured-composition qualification",
    },
    "/secure-workspace/": {
        "administrator-approved image": "Secure Workspace must explain eligible application materialization",
        "without worker-managed local installation or runtime configuration": "Secure Workspace must qualify the endpoint setup advantage",
        "materialize": "Secure Workspace lifecycle must include materialization",
        "third-party maintenance": "Secure Workspace must include its product-specific workflow",
    },
    "/agentic-workspace/": {
        "selected execution": "Agentic Workspace must explain selected execution",
        "effective authority": "Agentic Workspace must explain combined authority",
        "keep durable authority outside the runtime": "Agentic Workspace must preserve durable authority boundaries",
        "proprietary engineering": "Agentic Workspace must include its product-specific workflow",
    },
    "/insights/grant-the-task/": {
        "reviewing those permissions separately": "The insight must explain indirect authority composition",
    },
    "/governed-work/": {
        "governed work is an operating model": "The category page must give a direct definition",
        "begin with the required result": "The category page must begin from the task outcome",
        "no unnecessary standing authority": "The category page must state the authority boundary",
    },
    "/solutions/ai-agent-access-governance/": {
        "an ai agent's authority is the combination": "The solution page must define effective agent authority",
        "durable policy should remain outside the agent and runtime": "The solution page must state the policy boundary",
        "exact controls and integrations vary by implementation": "The solution page must qualify implementation scope",
    },
    "/solutions/secure-third-party-access/": {
        "avoid a standing foothold": "The solution page must state the standing-access outcome",
        "provide the protected-system session the task requires": "The solution page must give a direct answer",
        "does not claim to replace": "The solution page must retain surrounding-stack responsibility",
    },
    "/workflows/protected-data-analysis/": {
        "illustrative workflow pattern, not customer evidence or a product demonstration": "The focused workflow must carry its evidence qualification",
        "review and publication remain explicit operations": "The focused workflow must state the output boundary",
    },
    "/workflows/third-party-maintenance/": {
        "illustrative workflow pattern, not customer evidence or a product demonstration": "The focused workflow must carry its evidence qualification",
        "close the session boundary": "The focused workflow must state closeout",
    },
    "/resources/governed-work-assessment/": {
        "the website does not collect the answers": "The worksheet must state its privacy behavior",
        "do not enter credentials": "The worksheet must warn against sensitive input",
        "authority to avoid": "The worksheet must evaluate unnecessary authority",
    },
    "/technology/current-fit/": {
        "capability and qualification stay together": "The fit matrix must keep scope and qualifications together",
        "does not establish that a particular capability is available": "The fit matrix must reject implied availability",
        "not a contract, service-level commitment, certification": "The fit matrix must state its legal and assurance boundary",
        "automatically composes approved infrastructure into a governed workspace": "The fit matrix must include configured workspace composition",
        "automation depends on configured eligibility": "The fit matrix must attach the configured-composition qualification",
    },
}
REQUIRED_CONTENT_CONCEPTS = {
    "/": {
        "category",
        "audience",
        "shift",
        "workspace-choice",
        "featured-workflow",
        "request-path",
        "evaluation",
        "current-fit",
    },
    "/products/": {"selector", "comparison", "current-fit"},
    "/secure-workspace/": {
        "product-introduction",
        "fit",
        "experience",
        "product-boundary",
        "workflow",
        "current-fit",
    },
    "/agentic-workspace/": {
        "fit",
        "execution",
        "product-boundary",
        "workflow",
        "current-fit",
    },
    "/workflows/": {"workflow-examples", "evaluation", "current-fit"},
    "/governed-work/": {"category-definition"},
    "/solutions/ai-agent-access-governance/": {
        "ai-agent-governance-answer",
        "current-fit",
    },
    "/solutions/secure-third-party-access/": {
        "third-party-access-answer",
        "current-fit",
    },
    "/workflows/protected-data-analysis/": {
        "protected-data-answer",
        "current-fit",
    },
    "/workflows/third-party-maintenance/": {
        "third-party-maintenance-answer",
        "current-fit",
    },
    "/resources/governed-work-assessment/": {"assessment"},
    "/technology/current-fit/": {"current-fit"},
    "/technology/architecture/": {
        "responsibility-model",
        "lifecycle",
        "topology",
        "boundary-rules",
        "data-ownership",
        "current-fit",
    },
    "/security/": {
        "trust",
        "enforcement",
        "evidence-content",
        "shared-responsibility",
        "claim-limits",
        "current-fit",
    },
}
SHARED_CONTENT_CONCEPT_OWNERS = {
    "current-fit": {
        "/",
        "/agentic-workspace/",
        "/insights/grant-the-task/",
        "/products/",
        "/secure-workspace/",
        "/security/",
        "/solutions/ai-agent-access-governance/",
        "/solutions/secure-third-party-access/",
        "/technology/architecture/",
        "/technology/current-fit/",
        "/workflows/",
        "/workflows/protected-data-analysis/",
        "/workflows/third-party-maintenance/",
    },
    "evaluation": {"/", "/workflows/"},
    "fit": {"/secure-workspace/", "/agentic-workspace/"},
    "product-boundary": {"/secure-workspace/", "/agentic-workspace/"},
    "workflow": {"/secure-workspace/", "/agentic-workspace/"},
}
RETIRED_ROUTES = {
    "/use-cases/",
    "/architecture/",
    "/validation/",
    "/fabric/",
    "/insights/",
    "/evaluation/",
    "/terms/",
}
OBSOLETE_HEADLINE_MARKERS = (
    "HeadlineLines",
    "mobileTitleLines",
    "mobileLines",
    "titleLines",
    "lockLines",
    "headline-lines-desktop",
    "headline-lines-mobile",
    "semantic-line",
)

OBSOLETE_REVEAL_MARKERS = (
    "motion-ready",
    "hero-enter",
    "data-visible",
    'class="reveal',
)


class PageAudit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.html_lang = ""
        self.in_head = False
        self.title_depth = 0
        self.title = ""
        self.h1_count = 0
        self.heading_depth = 0
        self.heading_text = ""
        self.headings = []
        self.metadata_titles = []
        self.description = ""
        self.robots = ""
        self.og_image_alt = ""
        self.twitter_image_alt = ""
        self.canonical = ""
        self.text_content = []
        self.links = []
        self.link_stack = []
        self.link_text = []
        self.in_primary_nav = False
        self.primary_links = []
        self.assets = []
        self.images_without_alt = []
        self.buttons_without_name = []
        self._button_stack = []
        self.ids = set()
        self.content_concepts = set()
        self.main_count = 0
        self.footer_count = 0
        self.primary_nav_count = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if values.get("data-content-concept"):
            self.content_concepts.add(values["data-content-concept"])
        if tag == "html":
            self.html_lang = values.get("lang", "")
        elif tag == "head":
            self.in_head = True
        elif tag == "title" and self.in_head:
            self.title_depth += 1
        elif tag in {"h1", "h2", "h3"}:
            if tag == "h1":
                self.h1_count += 1
            self.heading_depth += 1
            self.heading_text = ""
        elif tag == "meta":
            name = values.get("name", "").lower()
            property_name = values.get("property", "").lower()
            if name == "description":
                self.description = values.get("content", "").strip()
            elif name == "robots":
                self.robots = values.get("content", "").lower()
            elif name == "twitter:image:alt":
                self.twitter_image_alt = values.get("content", "").strip()
            elif property_name == "og:image:alt":
                self.og_image_alt = values.get("content", "").strip()
            if name in {"twitter:title"} or property_name in {"og:title"}:
                self.metadata_titles.append(values.get("content", ""))
        elif tag == "main":
            self.main_count += 1
        elif tag == "footer":
            self.footer_count += 1
        elif tag == "nav" and values.get("id") == "primary-navigation":
            self.in_primary_nav = True
            self.primary_nav_count += 1
        elif tag == "a":
            href = values.get("href")
            if href:
                self.links.append(href)
                self.link_stack.append(
                    {
                        "href": href,
                        "text": "",
                        "primary": self.in_primary_nav,
                        "current": values.get("aria-current", ""),
                    }
                )
        elif tag in {"img", "script", "link", "video", "source", "track"}:
            source = values.get("src") or values.get("href")
            if source:
                self.assets.append(source)
            if tag == "video" and values.get("poster"):
                self.assets.append(values["poster"])
            if tag == "link" and "canonical" in values.get("rel", "").lower():
                self.canonical = values.get("href", "").strip()
            if tag == "img" and "alt" not in values:
                self.images_without_alt.append(source or "<inline>")
        elif tag == "button":
            self._button_stack.append(
                {
                    "aria": values.get("aria-label", "").strip(),
                    "text": "",
                }
            )

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        elif tag == "title" and self.title_depth:
            self.title_depth = max(0, self.title_depth - 1)
        elif tag in {"h1", "h2", "h3"} and self.heading_depth:
            self.headings.append(self.heading_text.strip())
            self.heading_depth -= 1
            self.heading_text = ""
        elif tag == "button" and self._button_stack:
            button = self._button_stack.pop()
            if not button["aria"] and not button["text"].strip():
                self.buttons_without_name.append("<button>")
        elif tag == "a" and self.link_stack:
            link = self.link_stack.pop()
            self.link_text.append(link)
            if link["primary"]:
                self.primary_links.append(link)
        elif tag == "nav" and self.in_primary_nav:
            self.in_primary_nav = False

    def handle_data(self, data):
        self.text_content.append(data)
        if self.title_depth:
            self.title += data
        if self.heading_depth:
            self.heading_text += data
        if self._button_stack:
            self._button_stack[-1]["text"] += data
        if self.link_stack:
            self.link_stack[-1]["text"] += data


def resolve_public_path(url, page):
    parsed = urlparse(url)
    if parsed.scheme or parsed.netloc or url.startswith(("mailto:", "tel:", "#")):
        return None
    path = parsed.path
    if not path:
        return None
    if path.startswith("/"):
        relative = path.lstrip("/")
    else:
        relative = str((page.parent / path).relative_to(DIST))
    candidate = DIST / relative
    if path.endswith("/"):
        candidate /= "index.html"
    elif candidate.is_dir():
        candidate /= "index.html"
    return candidate


def iter_json_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from iter_json_strings(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from iter_json_strings(item)


def audit_source_contract(errors):
    source_files = sorted((ROOT / "src").rglob("*.astro")) + [
        ROOT / "src" / "styles" / "global.css"
    ]
    for source in source_files:
        source_text = source.read_text(encoding="utf-8")
        relative_source = source.relative_to(ROOT)
        for marker in OBSOLETE_HEADLINE_MARKERS:
            if marker in source_text:
                errors.append(
                    f"{relative_source}: obsolete duplicated headline marker {marker!r}"
                )
        for marker in OBSOLETE_REVEAL_MARKERS:
            if marker in source_text:
                errors.append(
                    f"{relative_source}: essential content must not depend on reveal marker {marker!r}"
                )
        for marker in ("security-matrix",):
            if marker in source_text:
                errors.append(
                    f"{relative_source}: obsolete presentation marker {marker!r}"
                )

    for page_source in sorted((ROOT / "src" / "pages").rglob("*.astro")):
        if 'class="availability-note"' in page_source.read_text(encoding="utf-8"):
            errors.append(
                f"{page_source.relative_to(ROOT)}: use CurrentFit instead of duplicating availability markup"
            )

    for removed_component in (
        ROOT / "src" / "components" / "HeadlineLines.astro",
        ROOT / "src" / "components" / "ProductStatus.astro",
    ):
        if removed_component.exists():
            errors.append(f"Obsolete component remains: {removed_component.relative_to(ROOT)}")

    architecture_source = (
        ROOT / "src" / "pages" / "technology" / "architecture.astro"
    ).read_text(encoding="utf-8")
    if 'class="pattern-grid"' not in architecture_source:
        errors.append(
            "Architecture core patterns must use the six-item, three-column pattern grid"
        )
    technology_source = (ROOT / "src" / "pages" / "technology.astro").read_text(
        encoding="utf-8"
    )
    if 'class="evaluation-paths"' not in technology_source:
        errors.append(
            "Technology evaluation destinations must use the two-column evaluation grid"
        )
    base_layout_source = (ROOT / "src" / "layouts" / "BaseLayout.astro").read_text(
        encoding="utf-8"
    )
    for marker, reason in {
        'tabindex="-1"': "The main landmark must be a focusable skip-link target",
        'window.matchMedia("(min-width: 921px)")': "Mobile navigation must reset when the desktop breakpoint becomes active",
    }.items():
        if marker not in base_layout_source:
            errors.append(f"BaseLayout: missing {marker!r}; {reason}")

    products_source = (ROOT / "src" / "pages" / "products.astro").read_text(
        encoding="utf-8"
    )
    if "<WorkspaceDecisionList selector" not in products_source:
        errors.append("Products must use the semantic three-link workspace selector")
    if '<table class="comparison-table">' not in products_source:
        errors.append("Products must use a native table for adjacent-category comparison")
    for marker in (
        "product-matrix",
        'role="table"',
        'class="cell-label"',
        'class="comparison-head"',
    ):
        if marker in products_source:
            errors.append(f"Products retains obsolete selector marker {marker!r}")

    searchable_sources = sorted((ROOT / "src").rglob("*"))
    for source in searchable_sources:
        if not source.is_file() or source.suffix not in {".astro", ".css", ".ts", ".js"}:
            continue
        source_text = source.read_text(encoding="utf-8")
        if "#protected-data\"" in source_text or "#protected-data'" in source_text:
            errors.append(
                f"{source.relative_to(ROOT)}: obsolete protected-data fragment remains"
            )
        if "Protected-data investigation" in source_text:
            errors.append(
                f"{source.relative_to(ROOT)}: obsolete protected-data workflow name remains"
            )


def audit_action_symbols(route, parser, errors):
    symbols = {"↓", "→", "↗"}
    for link in parser.link_text:
        present = symbols.intersection(link["text"])
        if not present:
            continue
        href = link["href"]
        parsed = urlparse(href)
        if href.startswith("#"):
            expected = "↓"
        elif href.startswith(("mailto:", "tel:")) or parsed.scheme or parsed.netloc:
            expected = "↗"
        else:
            expected = "→"
        if present != {expected}:
            errors.append(
                f"{route}: action {link['text'].strip()!r} uses {sorted(present)} "
                f"for {href}; expected {expected}"
            )


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mode",
        choices=("preview", "public"),
        default="preview",
        help="Audit the crawl-blocked preview or indexable public build",
    )
    return parser.parse_args()


def audit_native_video_assets(errors):
    media = DIST / "media" / "secure-workspace-introduction"
    mp4 = media / "introduction.mp4"
    captions = media / "en.vtt"
    playlist = media / "hls" / "index.m3u8"
    expected = {mp4, captions, playlist, media / "hls" / "init.mp4"}
    if playlist.is_file():
        contents = playlist.read_text(encoding="utf-8")
        if not contents.startswith("#EXTM3U\n") or "#EXT-X-ENDLIST" not in contents or "#EXT-X-PLAYLIST-TYPE:VOD" not in contents or 'URI="init.mp4"' not in contents or "#EXT-X-BYTERANGE" in contents:
            errors.append("Secure Workspace HLS requires a complete VOD playlist made of independent files, not byte ranges")
        segments = [line.strip() for line in contents.splitlines() if line.strip() and not line.startswith("#")]
        if not segments or len(segments) != len(set(segments)):
            errors.append("Secure Workspace HLS playlist has missing or duplicated segments")
        for segment in segments:
            if not re.fullmatch(r"segment\d{3}\.m4s", segment):
                errors.append(f"Secure Workspace HLS has an unexpected segment reference: {segment!r}")
                continue
            expected.add(media / "hls" / segment)
    if captions.is_file():
        cue_text = captions.read_text(encoding="utf-8")
        if not cue_text.startswith("WEBVTT") or "-->" not in cue_text:
            errors.append("Secure Workspace English captions must be timed WebVTT")
    actual = {file for file in media.rglob("*") if file.is_file()}
    for file in sorted(expected - actual):
        errors.append(f"Missing video delivery asset: {file.relative_to(DIST)}")
    for file in sorted(actual - expected):
        errors.append(f"Unexpected video delivery asset: {file.relative_to(DIST)}")
    for file in actual:
        if not 0 < file.stat().st_size <= 25 * 1024 * 1024:
            errors.append(f"Video asset is empty or exceeds Workers Static Assets 25 MiB limit: {file.relative_to(DIST)}")


def main():
    args = parse_args()
    public_mode = args.mode == "public"
    errors = []
    audit_source_contract(errors)
    pages = sorted(DIST.rglob("*.html"))
    routes = {
        "/" + str(page.relative_to(DIST)).replace("index.html", "") for page in pages
    }
    robots_file = DIST / "robots.txt"
    if not pages:
        errors.append("No generated HTML pages found")
    robots_text = robots_file.read_text(encoding="utf-8") if robots_file.exists() else ""
    if not robots_file.exists():
        errors.append(f"{args.mode.title()} build is missing robots.txt")
    elif public_mode:
        if "User-agent: *\nAllow: /" not in robots_text:
            errors.append("Public robots.txt must allow general discovery")
        if "Sitemap: https://sautx.com/sitemap.xml" not in robots_text:
            errors.append("Public robots.txt must identify the canonical sitemap")
        if "User-agent: OAI-SearchBot\nAllow: /" not in robots_text:
            errors.append("Public robots.txt must allow OAI-SearchBot")
        if "User-agent: ChatGPT-User\nAllow: /" not in robots_text:
            errors.append("Public robots.txt must allow ChatGPT-User")
        if "User-agent: GPTBot\nDisallow: /" not in robots_text:
            errors.append("Public robots.txt must keep the training-crawler policy explicit")
    elif "Disallow: /" not in robots_text:
        errors.append("Private preview robots.txt must disallow all crawling")
    if public_mode:
        for required_file in sorted(PUBLIC_REQUIRED_FILES):
            if not (DIST / required_file).exists():
                errors.append(f"Public build is missing {required_file}")
        headers_file = DIST / "_headers"
        if headers_file.exists():
            headers_text = headers_file.read_text(encoding="utf-8")
            if "frame-src 'none';" not in headers_text or "media-src 'self';" not in headers_text or "youtube-nocookie.com" in headers_text:
                errors.append("Public response policy must restrict media to the site and deny third-party frames")
            for content_type in ("Content-Type: application/vnd.apple.mpegurl", "Content-Type: video/iso.segment", "Content-Type: text/vtt", "Content-Type: video/mp4"):
                if content_type not in headers_text:
                    errors.append(f"Public response policy missing native video MIME type: {content_type}")
    audit_native_video_assets(errors)
    for route in sorted(REQUIRED_ROUTES - routes):
        errors.append(f"Missing required launch route {route}")
    for route in sorted(routes - REQUIRED_ROUTES):
        errors.append(f"Unexpected public route {route}")
    for route in sorted(RETIRED_ROUTES & routes):
        errors.append(f"Retired route still exists {route}")

    chooser_routes = []
    concepts_by_route = {}
    for page in pages:
        parser = PageAudit()
        page_text = page.read_text(encoding="utf-8")
        parser.feed(page_text)
        visible_text = " ".join(" ".join(parser.text_content).lower().split())
        route = "/" + str(page.relative_to(DIST)).replace("index.html", "")

        if re.search(r"<iframe\b", page_text, re.I) or "youtube-nocookie.com" in page_text:
            errors.append(f"{route}: video playback must not depend on a third-party iframe")
        for asset in parser.assets:
            if urlparse(asset).netloc.lower() in {"www.youtube.com", "www.youtube-nocookie.com", "i.ytimg.com", "youtu.be"}:
                errors.append(f"{route}: media resources must not request YouTube")
        if route == "/secure-workspace/":
            for required in ("id=\"introduction\"", "<video", "preload=\"none\"", "controls", "playsinline", "src=\"/media/secure-workspace-introduction/hls/index.m3u8\"", "src=\"/media/secure-workspace-introduction/introduction.mp4\"", "src=\"/media/secure-workspace-introduction/en.vtt\"", "kind=\"captions\"", "read the video transcript", "illustrative workflow, not a recording of a live product demonstration", "instant application describes on-demand provisioning"):
                if required not in page_text.lower():
                    errors.append(f"{route}: video introduction missing {required!r}")
        if route in {"/", "/products/", "/technology/"} and "/secure-workspace/#introduction" not in parser.links:
            errors.append(f"{route}: missing link to Secure Workspace introduction")
        if route == "/privacy/" and "the sautx player does not connect to youtube" not in visible_text:
            errors.append(f"{route}: first-party playback and optional external-link disclosure missing")

        if parser.html_lang != "en":
            errors.append(f"{route}: expected html lang=en")
        if not parser.title.strip():
            errors.append(f"{route}: missing title")
        elif len(parser.title.strip()) > 60:
            errors.append(
                f"{route}: title exceeds 60 characters ({len(parser.title.strip())})"
            )
        for heading in [parser.title, *parser.metadata_titles, *parser.headings]:
            if "—" in heading:
                errors.append(f"{route}: display or metadata heading contains an em dash: {heading!r}")
        if not parser.description:
            errors.append(f"{route}: missing meta description")
        elif len(parser.description) > 160:
            errors.append(
                f"{route}: meta description exceeds 160 characters ({len(parser.description)})"
            )
        if parser.h1_count != 1:
            errors.append(f"{route}: expected one h1, found {parser.h1_count}")
        elif not parser.headings or not parser.headings[0].strip():
            errors.append(f"{route}: h1 must have an accessible name")
        expected_canonical = f"https://sautx.com{route}"
        if parser.canonical != expected_canonical:
            errors.append(
                f"{route}: expected canonical {expected_canonical!r}, "
                f"found {parser.canonical!r}"
            )
        if public_mode:
            if route != "/404.html" and "noindex" in parser.robots:
                errors.append(f"{route}: public route must be indexable")
            if route == "/404.html" and "noindex" not in parser.robots:
                errors.append("/404.html: error page must remain noindex")
            if "application/ld+json" not in page_text:
                errors.append(f"{route}: missing structured organization metadata")
            if not parser.og_image_alt:
                errors.append(f"{route}: missing Open Graph image alt text")
            if not parser.twitter_image_alt:
                errors.append(f"{route}: missing Twitter image alt text")
            structured_blocks = re.findall(
                r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>',
                page_text,
                flags=re.DOTALL,
            )
            for block in structured_blocks:
                try:
                    structured_data = json.loads(unescape(block))
                except json.JSONDecodeError as error:
                    errors.append(f"{route}: invalid structured data: {error}")
                    continue
                for value in iter_json_strings(structured_data):
                    parsed_value = urlparse(value)
                    if parsed_value.netloc != "sautx.com":
                        continue
                    candidate = resolve_public_path(parsed_value.path or "/", page)
                    if candidate is not None and not candidate.exists():
                        errors.append(
                            f"{route}: broken structured-data reference {value} -> {candidate}"
                        )
            for marker in (
                "private launch preview",
                "not indexed",
                "in preparation",
                "before public launch",
            ):
                if marker in page_text.lower():
                    errors.append(f"{route}: public build contains preview marker {marker!r}")
        elif route == "/404.html":
            if "noindex" not in parser.robots:
                errors.append("/404.html: error page must remain noindex")
        elif "noindex" not in parser.robots or "nofollow" not in parser.robots:
            errors.append(f"{route}: private preview must remain noindex,nofollow")
        if parser.images_without_alt:
            errors.append(f"{route}: images missing alt: {parser.images_without_alt}")
        if parser.buttons_without_name:
            errors.append(f"{route}: unnamed buttons: {parser.buttons_without_name}")
        if parser.main_count != 1:
            errors.append(f"{route}: expected one main landmark, found {parser.main_count}")
        if parser.footer_count != 1:
            errors.append(f"{route}: expected one footer landmark, found {parser.footer_count}")
        if parser.primary_nav_count != 1:
            errors.append(
                f"{route}: expected one named primary navigation, found {parser.primary_nav_count}"
            )
        audit_action_symbols(route, parser, errors)
        concepts_by_route[route] = parser.content_concepts
        if 'data-workspace-selector' in page_text:
            chooser_routes.append(route)
        if '<main id="main-content" tabindex="-1">' not in page_text:
            errors.append(f"{route}: main landmark is not a focusable skip-link target")
        if route == "/products/":
            selector_match = re.search(
                r"<ul[^>]*data-workspace-selector[^>]*>(.*?)</ul>",
                page_text,
                flags=re.DOTALL,
            )
            if not selector_match:
                errors.append("/products/: missing semantic workspace-selector list")
            else:
                selector_html = selector_match.group(1)
                if selector_html.count("<li") != 3:
                    errors.append("/products/: workspace selector must contain three list items")
                if selector_html.count("<a ") != 3:
                    errors.append("/products/: each workspace option must be one complete link")
                if 'role="' in selector_html:
                    errors.append("/products/: workspace selector must use native list semantics")
            if not re.search(r'<table[^>]*class="comparison-table"', page_text):
                errors.append("/products/: adjacent-category comparison must be a native table")
            if "<caption" not in page_text or 'scope="col"' not in page_text or 'scope="row"' not in page_text:
                errors.append("/products/: comparison table requires caption and native headers")
            if not re.search(
                r'class="comparison-table-scroll"[^>]+role="region"[^>]+aria-label=',
                page_text,
            ):
                errors.append("/products/: comparison scroll wrapper must be a named region")
            if 'id="current-fit"' not in page_text:
                errors.append("/products/: missing the single detailed current-fit boundary")
        if (
            not parser.primary_links
            or parser.primary_links[0]["text"].strip() != "Home"
            or parser.primary_links[0]["href"] != "/"
        ):
            errors.append(f"{route}: Home must be the first primary-navigation destination")
        if not any(
            link["text"].strip() == "Architecture"
            and link["href"] == "/technology/architecture/"
            for link in parser.primary_links
        ):
            errors.append(f"{route}: Technology navigation must expose Architecture")
        if route in {"/technology/", "/technology/architecture/"}:
            current_links = [
                link for link in parser.primary_links if link["current"] == "page"
            ]
            expected_current = (
                "/technology/architecture/"
                if route == "/technology/architecture/"
                else "/technology/"
            )
            if [link["href"] for link in current_links] != [expected_current]:
                errors.append(
                    f"{route}: expected only {expected_current} to be current; "
                    f"found {[link['href'] for link in current_links]}"
                )
        for term, reason in FORBIDDEN_PUBLIC_TERMS.items():
            # "Any approved device" is not the unqualified "any app" claim.
            found = re.search(r"\bany app(?:lication)?s?\b", visible_text) if term == "any app" else term in visible_text
            if found:
                errors.append(f"{route}: forbidden public term {term!r}; {reason}")
        for term, reason in REQUIRED_ROUTE_TERMS.get(route, {}).items():
            if term not in visible_text:
                errors.append(f"{route}: missing required term {term!r}; {reason}")
        if route == "/technology/architecture/":
            if page_text.count('class="editorial-item"') != 6:
                errors.append(
                    "/technology/architecture/: core pattern grid must contain six items"
                )
            if "data-core-patterns" not in page_text:
                errors.append(
                    "/technology/architecture/: missing semantic core-pattern grid marker"
                )
        if route == "/technology/":
            if page_text.count('class="evaluation-paths"') != 1:
                errors.append(
                    "/technology/: expected one aligned evaluation-destination grid"
                )
            if "data-evaluation-paths" not in page_text:
                errors.append(
                    "/technology/: missing semantic evaluation-path grid marker"
                )

        for url in parser.links + parser.assets:
            candidate = resolve_public_path(url, page)
            if candidate is not None and not candidate.exists():
                errors.append(f"{route}: broken local reference {url} -> {candidate}")
            if url in parser.links:
                parsed_url = urlparse(url)
                if not parsed_url.fragment or parsed_url.scheme or parsed_url.netloc:
                    continue
                if url.startswith("#"):
                    target_page = page
                else:
                    target_page = resolve_public_path(url, page)
                if target_page is None or not target_page.exists():
                    continue
                target_text = target_page.read_text(encoding="utf-8")
                fragment_pattern = rf'id="{re.escape(parsed_url.fragment)}"'
                if not re.search(fragment_pattern, target_text):
                    errors.append(
                        f"{route}: broken fragment reference {url}; "
                        f"missing id={parsed_url.fragment!r}"
                    )

    if chooser_routes != ["/products/"]:
        errors.append(
            "The complete workspace selector must appear only on /products/; "
            f"found {chooser_routes}"
        )

    for route, required_concepts in REQUIRED_CONTENT_CONCEPTS.items():
        missing = required_concepts - concepts_by_route.get(route, set())
        for concept in sorted(missing):
            errors.append(f"{route}: missing content-ownership concept {concept!r}")

    concept_owners = {}
    for route, concepts in REQUIRED_CONTENT_CONCEPTS.items():
        for concept in concepts:
            concept_owners.setdefault(concept, set()).add(route)
    for concept, owners in SHARED_CONTENT_CONCEPT_OWNERS.items():
        concept_owners.setdefault(concept, set()).update(owners)
    for route, concepts in concepts_by_route.items():
        for concept in concepts:
            owners = concept_owners.get(concept)
            if owners is None:
                errors.append(f"{route}: unregistered content concept {concept!r}")
            elif route not in owners:
                errors.append(
                    f"{route}: content concept {concept!r} belongs on "
                    f"{', '.join(sorted(owners))}"
                )

    workflow_page = DIST / "workflows" / "index.html"
    if workflow_page.exists():
        workflow_text = workflow_page.read_text(encoding="utf-8").lower()
        if "data-workflow-directory" not in workflow_text:
            errors.append("/workflows/: missing semantic workflow-directory marker")
        workflow_count = workflow_text.count("data-workflow-entry")
        if workflow_count != 6:
            errors.append(
                f"/workflows/: expected six concise workflow-directory entries, found {workflow_count}"
            )

    if public_mode:
        sitemap_file = DIST / "sitemap.xml"
        if sitemap_file.exists():
            sitemap_text = sitemap_file.read_text(encoding="utf-8")
            for route in sorted(REQUIRED_ROUTES - {"/404.html"}):
                canonical = f"https://sautx.com{route}"
                if canonical not in sitemap_text:
                    errors.append(f"sitemap.xml is missing {canonical}")

    if errors:
        print("Site audit failed:")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print(
        f"Site audit passed: {len(pages)} pages, {args.mode} discovery policy, US-market "
        "terminology, claims boundaries, route and fragment integrity, metadata, "
        "content ownership, semantic controls, action semantics, and accessible media"
    )


if __name__ == "__main__":
    main()
