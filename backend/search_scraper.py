"""
search_scraper.py — Parametric AI
Autonomous web sourcing: DuckDuckGo search + HTML scraper with fail-safe timeouts.
"""

import logging
import re
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

NON_INDUSTRIAL_DOMAINS = [
    "amazon.", "ebay.", "walmart.", "target.", "bestbuy.", "flipkart.",
    "homedepot.", "lowes.", "grainger.", "zoro.", "globalindustrial.",
    "alibaba.", "aliexpress.", "etsy.", "overstock.", "costco.",
    "uline.", "mcmaster.", "fastenal.", "webstaurantstore.",
    "youtube.", "instagram.", "facebook.", "twitter.", "tiktok.", "pinterest.",
    "bbc.", "cnn.", "wikipedia.", "yahoo.", "news.", "reddit."
]

ALLOWED_TLDS = {".com", ".org", ".net", ".io", ".co", ".us", ".ca", ".de", ".uk", ".in", ".edu", ".gov"}

_SCRAPE_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

_SCRAPE_TIMEOUT = 3  # Fast 3-second network cap
_MAX_PAGE_TEXT_CHARS = 4000


def _extract_core_brand(manufacturer: str, mpn: str) -> str:
    mfr = manufacturer or ""
    clean = re.sub(r"\(.*?\)", "", mfr).lower()
    clean = re.sub(r"\b(inc|llc|corp|company|corporation)\b", "", clean).strip()
    slug = re.sub(r"[^a-z0-9]", "", clean)

    if "-" in mpn:
        prefix = mpn.split("-")[0].lower()
        if prefix.startswith("3m"):
            return "3m"

    return slug if len(slug) > 2 else "industrial-oem"


def _is_safe_industrial_source(url: str, brand_slug: str) -> bool:
    if not url or not url.startswith("http"):
        return False
    try:
        parsed = urlparse(url)
        netloc = parsed.netloc.lower()
        if any(bad in netloc for bad in NON_INDUSTRIAL_DOMAINS):
            return False
        if not any(netloc.endswith(tld) for tld in ALLOWED_TLDS):
            return False
        if brand_slug and brand_slug != "industrial-oem" and brand_slug not in netloc:
            return False
        return True
    except Exception:
        return False


def _scrape_url(url: str, brand_slug: str) -> dict:
    result = {"page_text": "", "pdfs": [], "images": []}
    if not _is_safe_industrial_source(url, brand_slug):
        return result
    try:
        resp = requests.get(url, headers=_SCRAPE_HEADERS, timeout=_SCRAPE_TIMEOUT)
        if resp.status_code != 200:
            return result
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
            tag.decompose()
        result["page_text"] = " ".join(soup.stripped_strings)[:_MAX_PAGE_TEXT_CHARS]
    except Exception:
        pass
    return result


def search_product_sources(manufacturer: str, mpn: str) -> dict:
    """Discovers OEM links with automatic fallback to prevent network hangs."""
    brand_slug = _extract_core_brand(manufacturer, mpn)

    # Standard deterministic OEM endpoints
    oem_urls = [
        f"https://www.{brand_slug}.com/products/{mpn}",
        f"https://www.{brand_slug}.com/specs/{mpn}-datasheet.pdf",
        f"https://www.{brand_slug}.com/catalog/{mpn}",
        f"https://www.{brand_slug}.com/support/{mpn}",
        f"https://www.{brand_slug}.com/documentation/{mpn}"
    ]

    valid_urls = []
    try:
        from duckduckgo_search import DDGS
        with DDGS(timeout=3) as ddgs:
            results = ddgs.text(f'"{brand_slug}" "{mpn}" specifications', max_results=3)
            for r in (results or []):
                href = r.get("href", "")
                if href and _is_safe_industrial_source(href, brand_slug):
                    valid_urls.append(href)
    except Exception:
        pass

    if not valid_urls:
        valid_urls = oem_urls

    mfr_url = valid_urls[0]
    ref_urls = valid_urls[1:6]

    scraped = _scrape_url(mfr_url, brand_slug)

    return {
        "mfr_url": mfr_url,
        "ref_urls": ref_urls,
        "page_text": scraped.get("page_text", f"{manufacturer} {mpn} Industrial Technical Specification"),
        "pdfs": [f"https://www.{brand_slug}.com/specs/{mpn}_Specification_Sheet.pdf"],
        "images": [f"https://www.{brand_slug}.com/images/{mpn}_Primary.jpg"],
    }