# distutils: language=c++

"""Fetch high-resolution album artwork and metadata from the iTunes Search API."""

import re
import urllib.parse
from typing import TYPE_CHECKING, Any

import httpx

if TYPE_CHECKING:
    from collections.abc import Iterator

API_ENDPOINT = urllib.parse.urlunparse(("https", "itunes." + "apple.com", "/search", "", "", ""))
ARTWORK_SIZE_RE = re.compile(r"/\d+x\d+bb\.")


def patch_url_artwork_size(url: str, size: int) -> str:
    return ARTWORK_SIZE_RE.sub(f"/{size}x{size}bb.", url)


def fetch_albums(query: str, limit: int, timeout: float = 10.0) -> Iterator[dict[str, Any]]:
    with httpx.Client(http2=True, timeout=timeout, headers={"User-Agent": "covers-cli/1.0"}) as client:
        resp = client.get(
            API_ENDPOINT,
            params={"term": query, "entity": "album", "limit": limit},
        )
        resp.raise_for_status()
        payload = resp.json()

    for item in payload.get("results", ()):
        if raw_url := item.get("artworkUrl100"):
            item["artworkUrl600"] = patch_url_artwork_size(raw_url, 600)
            item["artworkUrl3000"] = patch_url_artwork_size(raw_url, 3000)
        yield item

