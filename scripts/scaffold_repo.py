#!/usr/bin/env python3
"""
Idempotent scaffolding script. Reads config/experts.yaml and makes sure
every expert has:
  - data/raw/<slug>-posts.yaml         (intake file for manual LinkedIn post collection)
  - research/linkedin-posts/<slug>.md  (TODO stub, only if not already generated)
  - research/youtube-transcripts/<slug>/  (directory + .gitkeep + TODO.md)
  - research/other/<slug>.md           (TODO stub for podcasts/interviews/guest posts)

Safe to re-run: it will NOT overwrite files that already have real content,
only creates what's missing.

Usage:
    python scripts/scaffold_repo.py
"""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "experts.yaml"


def ensure_raw_intake(slug, name):
    path = ROOT / "data" / "raw" / f"{slug}-posts.yaml"
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    template = f"""# Manually-collected LinkedIn posts for {name}.
# Paste in REAL post URLs and the EXACT text copied from LinkedIn.
# Leave fields as TODO if you don't have them yet — do not invent content.
#
# After filling this in, run:
#   python scripts/format_linkedin_posts.py data/raw/{slug}-posts.yaml

slug: {slug}
name: {name}
linkedin_profile: TODO

posts:
  - url: TODO
    date: TODO          # e.g. 2026-05-12
    content: |
      TODO - paste the exact post text here, verbatim
    engagement: TODO     # optional, e.g. "412 likes, 38 comments"
    notes: TODO          # why this post is a good example of the strategy

  # Duplicate the block above for up to 10 posts.
"""
    path.write_text(template, encoding="utf-8")
    print(f"created {path}")


def ensure_linkedin_stub(slug, name):
    path = ROOT / "research" / "linkedin-posts" / f"{slug}.md"
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    content = f"""---
expert: {name}
linkedin_profile: TODO
posts_collected: 0
last_updated: TODO
---

# {name} — LinkedIn Posts

> STATUS: Not yet collected.
>
> Reason: LinkedIn blocks automated scraping and doing so would violate its
> Terms of Service, so this data must be collected manually by a logged-in
> human, then formatted with:
>     python scripts/format_linkedin_posts.py data/raw/{slug}-posts.yaml
>
> Needed: the profile URL, plus up to 10 real post URLs (with exact text)
> pasted into data/raw/{slug}-posts.yaml. See NEEDED-FROM-YOU.md.
"""
    path.write_text(content, encoding="utf-8")
    print(f"created {path}")


def ensure_youtube_dir(slug, name):
    dir_path = ROOT / "research" / "youtube-transcripts" / slug
    dir_path.mkdir(parents=True, exist_ok=True)
    todo_path = dir_path / "TODO.md"
    # Only write the TODO stub if the directory has no real transcript files yet.
    has_real_transcript = any(
        p.name != "TODO.md" and p.suffix == ".md" for p in dir_path.glob("*.md")
    )
    if has_real_transcript:
        if todo_path.exists():
            todo_path.unlink()
        return
    if todo_path.exists():
        return
    content = f"""# {name} — YouTube Transcripts

> STATUS: Not yet collected.
>
> Needed: at least one real YouTube video URL (their own channel, a podcast
> appearance, or an interview). Once provided, run either:
>
>     python scripts/fetch_youtube_transcript_free.py <video_url_or_id> {slug} \\
>         --title "..." --channel "..." --published YYYY-MM-DD
>
> or, if the free method fails (captions disabled):
>
>     python scripts/fetch_youtube_transcript_supadata.py <video_url> {slug} \\
>         --title "..." --channel "..." --published YYYY-MM-DD
>
> This file will be removed automatically once a real transcript file exists
> in this folder (re-run scripts/scaffold_repo.py to clean up).
"""
    todo_path.write_text(content, encoding="utf-8")
    print(f"created {todo_path}")


def ensure_other_stub(slug, name):
    path = ROOT / "research" / "other" / f"{slug}.md"
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    content = f"""---
expert: {name}
last_updated: TODO
---

# {name} — Other Public Content

Podcast guest appearances, conference talks, newsletter issues, guest posts,
or interviews that don't fit cleanly under linkedin-posts/ or
youtube-transcripts/. Optional but valuable if available.

> STATUS: Not yet collected. Add real links/notes below as you find them,
> or leave this file as-is if nothing applies.
"""
    path.write_text(content, encoding="utf-8")
    print(f"created {path}")


def main():
    data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    for e in data["experts"]:
        slug, name = e["slug"], e["name"]
        ensure_raw_intake(slug, name)
        ensure_linkedin_stub(slug, name)
        ensure_youtube_dir(slug, name)
        ensure_other_stub(slug, name)
    print("Scaffold complete.")


if __name__ == "__main__":
    main()
