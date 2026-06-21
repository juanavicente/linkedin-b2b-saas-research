#!/usr/bin/env python3
"""
Free YouTube transcript fetcher using the `youtube-transcript-api` package.
No API key required — pulls publicly available captions (manual or
auto-generated) directly from YouTube. This is the recommended first
thing to try before reaching for Supadata.

Install:
    pip install -r requirements.txt

Usage:
    python scripts/fetch_youtube_transcript_free.py <youtube_url_or_video_id> <expert-slug> \
        --title "Real video title" --channel "Real channel name" --published 2026-05-01

Only --lang has a non-TODO default. Always pass real --title/--channel/--published
values you've confirmed yourself — the script will NOT guess them, and will write
literal "TODO" placeholders if you omit them, which is intentional: we don't
fabricate metadata.
"""
import sys
import re
import argparse
from pathlib import Path
from datetime import date


def extract_video_id(url_or_id: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", url_or_id):
        return url_or_id
    patterns = [
        r"(?:v=|/shorts/|/embed/)([A-Za-z0-9_-]{11})",
        r"youtu\.be/([A-Za-z0-9_-]{11})",
    ]
    for p in patterns:
        m = re.search(p, url_or_id)
        if m:
            return m.group(1)
    raise ValueError(f"Could not extract an 11-character video ID from: {url_or_id}")


def fetch_transcript(video_id: str, lang: str = "en"):
    """Handles both the old (<=0.6) static-method API and the newer
    instance-based API of youtube-transcript-api, since the interface
    changed between versions and we can't be sure which one you have."""
    from youtube_transcript_api import YouTubeTranscriptApi

    try:
        api = YouTubeTranscriptApi()
        fetched = api.fetch(video_id, languages=[lang])
        return [
            {"text": s.text, "start": s.start, "duration": s.duration}
            for s in fetched
        ]
    except AttributeError:
        # Older versions exposed this as a static/class method instead.
        return YouTubeTranscriptApi.get_transcript(video_id, languages=[lang])


def main():
    parser = argparse.ArgumentParser(description="Fetch a free YouTube transcript and save as Markdown.")
    parser.add_argument("video", help="YouTube URL or 11-character video ID")
    parser.add_argument("slug", help="Expert slug, e.g. justin-welsh (must match config/experts.yaml)")
    parser.add_argument("--lang", default="en")
    parser.add_argument("--title", default="TODO - fill in real video title")
    parser.add_argument("--channel", default="TODO - fill in real channel name")
    parser.add_argument("--published", default="TODO - fill in real publish date (YYYY-MM-DD)")
    args = parser.parse_args()

    video_id = extract_video_id(args.video)
    video_url = f"https://www.youtube.com/watch?v={video_id}"

    try:
        segments = fetch_transcript(video_id, args.lang)
    except Exception as e:
        print(f"ERROR: could not fetch transcript for {video_url}: {e}")
        print("This usually means captions are disabled for this video, or the")
        print("video is private/region-locked. Try fetch_youtube_transcript_supadata.py,")
        print("a different video, or collect the transcript manually.")
        sys.exit(1)

    full_text = " ".join(s["text"].replace("\n", " ").strip() for s in segments)

    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "research" / "youtube-transcripts" / args.slug
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{video_id}.md"

    content = f"""---
expert_slug: {args.slug}
video_title: "{args.title}"
channel: "{args.channel}"
video_url: {video_url}
published_date: {args.published}
collected_date: {date.today().isoformat()}
collection_method: youtube-transcript-api (free, no key)
language: {args.lang}
---

# Transcript

> Source: {video_url}
> Collected automatically — captions as published by YouTube, unedited.

{full_text}
"""
    out_path.write_text(content, encoding="utf-8")
    print(f"Saved transcript -> {out_path}")
    if "TODO" in args.title or "TODO" in args.channel or "TODO" in args.published:
        print("NOTE: you left some metadata fields as TODO — fill them in by hand "
              "before treating this file as finished.")


if __name__ == "__main__":
    main()
