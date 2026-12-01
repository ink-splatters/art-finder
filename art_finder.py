"""Fetch high-resolution album artwork and metadata from the iTunes Search API."""

import sys
import json
import argparse
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Iterator

from importlib.metadata import version

import httpx
from art_finder_C import fetch_albums  # ty: ignore[import-not-found]

ART_FINDER= "art-finder"
__version__ = version(ART_FINDER)


@dataclass(frozen=True, slots=True)
class CliArgs:
    query: str
    as_json: bool
    limit: int


def parse_args(argv: list[str]) -> CliArgs:
    parser = argparse.ArgumentParser(
        prog=ART_FINDER,
        description="Search iTunes API for album metadata and high-res cover URLs.",
    )
    parser.add_argument("terms", nargs="+", help="Artist, album, or search query terms.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON.")
    parser.add_argument("--limit", type=int, default=200, help="Max results (1-200).")
    parser.add_argument("--version", action="version", version=__version__)

    parsed = parser.parse_args([arg for arg in argv if arg != "--"])
    query = " ".join(parsed.terms).strip()
    if not query:
        parser.error("search query cannot be empty")
    if not 1 <= parsed.limit <= 200:
        parser.error("--limit must be between 1 and 200")

    return CliArgs(query=query, as_json=parsed.as_json, limit=parsed.limit)


def render_human(items: Iterator[dict[str, Any]]) -> None:
    for idx, item in enumerate(items, start=1):
        year = str(item.get("releaseDate", ""))[:4] or "----"
        artist = item.get("artistName", "Unknown Artist")
        album = item.get("collectionName", "Unknown Album")
        url = item.get("artworkUrl3000", "")
        print(f"{idx:>3}. [{year}] {artist} — {album}\n     {url}")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)

    try:
        albums = fetch_albums(args.query, limit=args.limit)
        if args.as_json:
            json.dump(list(albums), sys.stdout, indent=2, ensure_ascii=False)
            sys.stdout.write("\n")
        else:
            render_human(albums)
    except httpx.HTTPStatusError as exc:
        print(f"HTTP error {exc.response.status_code}: {exc.response.text[:120]}", file=sys.stderr)
        return 1
    except httpx.RequestError as exc:
        print(f"Network error: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"Invalid JSON response: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
