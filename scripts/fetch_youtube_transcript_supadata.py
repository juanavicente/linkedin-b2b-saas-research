#!/usr/bin/env python3
"""
YouTube transcript fetcher using the Supadata API (https://supadata.ai).

IMPORTANT — read before relying on this script:
I (Claude) wrote this without live internet access, so I could not verify
Supadata's *current* endpoint URL, auth header name, or exact response
shape against their live docs at the time of writing. The request/response
handling below reflects Supadata's commonly documented REST pattern
(GET request, x-api-key header, JSON response with a `content` field),
but you should sanity-check it yourself before trusting the output:

    curl -G "https://api.supadata.ai/v1/youtube/transcript" \\
         -H "x-api-key: $SUPADATA_API_KEY" \\
         --data-urlencode "url=https://www.youtube.com/watch?v=VIDEO_ID"

Compare that raw response to what this script expects in `fetch_transcript_supadata()`
below, and adjust if Supadata's API has changed. If in doubt, use
fetch_youtube_transcript_free.py instead — it depends only on YouTube's own
public captions, not on a third party's API contract.

Requires:
    pip install -r requirements.txt
    export SUPADATA_API_KEY=your_key_here   (free tier available at supadata.ai)

Usage:
    python scripts/fetch_youtube_transcript_supadata.py <youtube_url> <expert-slug> \
        --title "Real video title" --channel "Real channel name" --published 2026-05-01
"""
import os
import sys
import argparse
import requests
from pathlib import Path
from datetime import date

SUPADATA_TRANSCRIPT_ENDPOINT = os.environ.get(
    "SUPADATA_TRANSCRIPT_ENDPOINT",
    "https://api.supadata.ai/v1/youtube/transcript",
)


def fetch_transcript_supadata(video_url: str, api_key: str):
    headers = {"x-api-key": api_key}
    params = {"url": video_url, "text": "true"}
    resp = requests.get(SUPADATA_TRANSCRIPT_ENDPOINT, headers=headers, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json()


def main():
    parser = argparse.ArgumentParser(description="Fetch a YouTube transcript via Supadata and save as Markdown.")
    parser.add_argument("video_url", help="Full YouTube video URL")
    parser.add_argument("slug", help="Expert slug, e.g. justin-welsh (must match config/experts.yaml)")
    parser.add_argument("--title", default="TODO - fill in real video title")
    parser.add_argument("--channel", default="TODO - fill in real channel name")
    parser.add_argument("--published", default="TODO - fill in real publish date (YYYY-MM-DD)")
    args = parser.parse_args()

    api_key = os.environ.get("SUPADATA_API_KEY")
    if not api_key:
        print("ERROR: SUPADATA_API_KEY environment variable not set.")
        print("Get a free key at https://supadata.ai and `export SUPADATA_API_KEY=...`,")
        print("or use fetch_youtube_transcript_free.py instead (no key needed).")
        sys.exit(1)

    try:
        data = fetch_transcript_supadata(args.video_url, api_key)
    except Exception as e:
        print(f"ERROR calling Supadata API: {e}")
        print("Double-check SUPADATA_TRANSCRIPT_ENDPOINT and your API key against")
        print("https://supadata.ai/docs, or fall back to fetch_youtube_transcript_free.py.")
        sys.exit(1)

    # Defensive parsing: Supadata's documented shape has varied between a
    # plain string and a list of {text, offset, duration} segments depending
    # on the `text` param. Handle both rather than assuming one.
    content = data.get("content", data)
    if isinstance(content, list):
        full_text = " ".join(seg.get("text", "").strip() for seg in content)
    else:
        full_text = str(content)

    if "v=" in args.video_url:
        video_id = args.video_url.split("v=")[-1].split("&")[0]
    else:
        video_id = args.video_url.rstrip("/").split("/")[-1]

    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "research" / "youtube-transcripts" / args.slug
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{video_id}.md"

    content_md = f"""---
expert_slug: {args.slug}
video_title: "{args.title}"
channel: "{args.channel}"
video_url: {args.video_url}
published_date: {args.published}
collected_date: {date.today().isoformat()}
collection_method: Supadata API (YouTube transcript)
---

# Transcript

> Source: {args.video_url}
> Collected automatically via Supadata — verify against the raw API response
> if anything looks malformed (see script header for a curl sanity-check).

{full_text}
"""
    out_path.write_text(content_md, encoding="utf-8")
    print(f"Saved transcript -> {out_path}")


if __name__ == "__main__":
    main()
