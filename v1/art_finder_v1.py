#!/usr/bin/env python3
"""Fetch high-resolution album artwork and metadata from the iTunes Search API."""

from __future__ import annotations

import re
import sys
import json
import argparse
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any

API_ENDPOINT = urllib.parse.urlunparse(("https", "itunes." + "apple.com", "/search", "", "", ""))
ARTWORK_SIZE_RE = re.compile(r"/\d+x\d+bb\.")


@dataclass(frozen=True, slots=True)
class CliArgs:
    query: str
    as_json: bool
    limit: int


def parse_args(argv: list[str]) -> CliArgs:
    parser = argparse.ArgumentParser(
        prog="covers",
        description="Search iTunes API for album metadata and high-res cover URLs.",
    )
    parser.add_argument(
        "terms",
        nargs="+",
        help="Artist, album, or search query terms.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Output full API metadata enriched with high-res URLs as JSON.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=200,
        help="Maximum number of results to fetch (1-200, default: 200).",
    )

    cleaned_argv = [arg for arg in argv if arg != "--"]
    parsed = parser.parse_args(cleaned_argv)
    query = " ".join(parsed.terms).strip()
    if not query:
        parser.error("search query cannot be empty")

    if not 1 <= parsed.limit <= 200:
        parser.error("--limit must be between 1 and 200")

    return CliArgs(query=query, as_json=parsed.as_json, limit=parsed.limit)


def resize_artwork_url(url: str, size: int) -> str:
    return ARTWORK_SIZE_RE.sub(f"/{size}x{size}bb.", url)


def fetch_albums(query: str, limit: int, timeout: float = 10.0) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode(
        {
            "term": query,
            "entity": "album",
            "limit": limit,
        }
    )
    req = urllib.request.Request(
        f"{API_ENDPOINT}?{params}",
        headers={"Accept": "application/json", "User-Agent": "covers-cli/1.0"},
    )

    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw_body = resp.read().decode("utf-8")
        try:
            payload = json.loads(raw_body)
        except json.JSONDecodeError as exc:
            content_type = resp.headers.get("Content-Type", "unknown")
            preview = raw_body[:120].replace("\n", " ")
            raise RuntimeError(f"Expected JSON, got {content_type} ({exc}): {preview!r}") from exc

    results: list[dict[str, Any]] = payload.get("results", [])
    for item in results:
        if raw_url := item.get("artworkUrl100"):
            item["artworkUrl600"] = resize_artwork_url(raw_url, 600)
            item["artworkUrl3000"] = resize_artwork_url(raw_url, 3000)

    return results


def render_human(results: list[dict[str, Any]]) -> None:
    for idx, item in enumerate(results, start=1):
        year = str(item.get("releaseDate", ""))[:4] or "----"
        artist = item.get("artistName", "Unknown Artist")
        album = item.get("collectionName", "Unknown Album")
        url = item.get("artworkUrl3000", "")
        print(f"{idx:>3}. [{year}] {artist} — {album}\n     {url}")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)

    try:
        results = fetch_albums(args.query, limit=args.limit)
    except urllib.error.HTTPError as exc:
        print(f"HTTP error {exc.code}: {exc.reason}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Network error: {exc.reason}", file=sys.stderr)
        return 1
    except (RuntimeError, UnicodeDecodeError) as exc:
        print(f"API error: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        json.dump(results, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        render_human(results)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
