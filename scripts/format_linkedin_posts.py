#!/usr/bin/env python3
"""
Formats manually-collected LinkedIn posts into clean Markdown for the repo.

Why manual collection instead of a scraper?
LinkedIn actively blocks unauthenticated/automated scraping at the network
level, and doing it anyway violates LinkedIn's Terms of Service (this is
also established case law territory — see hiQ Labs v. LinkedIn). The
reliable, ToS-compliant way to collect this data is for a logged-in human
to copy the real post text/URL/date from the profile by hand. This script
only automates the formatting step, not the collection step.

Workflow:
  1. Open data/raw/<slug>-posts.yaml
  2. Paste in real post URLs + exact post text you copied from LinkedIn
  3. Run: python scripts/format_linkedin_posts.py data/raw/<slug>-posts.yaml
  4. It (re)generates research/linkedin-posts/<slug>.md

Re-running is safe — it fully regenerates the output file from the YAML
each time, so the YAML file is the source of truth.
"""
import sys
import yaml
from pathlib import Path
from datetime import date


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/format_linkedin_posts.py data/raw/<slug>-posts.yaml")
        sys.exit(1)

    raw_path = Path(sys.argv[1])
    if not raw_path.exists():
        print(f"ERROR: {raw_path} does not exist.")
        sys.exit(1)

    data = yaml.safe_load(raw_path.read_text(encoding="utf-8"))

    slug = data["slug"]
    name = data["name"]
    profile_url = data.get("linkedin_profile", "TODO")
    posts = data.get("posts", []) or []
    # Don't count placeholder/template entries (url still "TODO") as real
    # collected posts — only count ones that actually have a real URL.
    real_posts = [p for p in posts if str(p.get("url", "TODO")).strip().upper() != "TODO"]

    lines = [
        "---",
        f"expert: {name}",
        f"linkedin_profile: {profile_url}",
        f"posts_collected: {len(real_posts)}",
        f"last_updated: {date.today().isoformat()}",
        "---",
        "",
        f"# {name} — LinkedIn Posts",
        "",
        f"Profile: {profile_url}",
        "",
        "All post text below was copied verbatim, by hand, from the public "
        "profile (LinkedIn blocks automated scraping, so this step is manual "
        "by design). Nothing here was invented or paraphrased.",
        "",
    ]

    if not posts:
        lines.append("> TODO — no posts collected yet. See NEEDED-FROM-YOU.md for what's needed.")

    for i, post in enumerate(posts, 1):
        raw_content = str(post.get("content", "TODO - paste exact post text")).strip()
        quoted_content = "> " + raw_content.replace("\n", "\n> ")
        lines += [
            f"## Post {i} — {post.get('date', 'TODO')}",
            "",
            f"**URL:** {post.get('url', 'TODO')}",
            "",
            f"**Engagement (optional):** {post.get('engagement', 'TODO')}",
            "",
            "**Content:**",
            "",
            quoted_content,
            "",
            f"**Why this is a good example of the strategy:** {post.get('notes', 'TODO')}",
            "",
            "---",
            "",
        ]

    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "research" / "linkedin-posts"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{slug}.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
