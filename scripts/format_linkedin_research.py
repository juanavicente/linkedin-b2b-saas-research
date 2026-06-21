#!/usr/bin/env python3
"""
Renders data/research/<slug>-linkedin-topics.yaml into research/linkedin-posts/<slug>.md.

Why this exists (methodology):
LinkedIn returns HTTP 999 / robots.txt-disallows automated, unauthenticated
access, so direct scraping isn't viable. Instead, each entry in the YAML
input documents a real topic/post identified via PUBLIC WEB SEARCH —
search-engine-indexed snippets, third-party articles analyzing the expert's
LinkedIn content, the expert's own newsletter/blog discussing their LinkedIn
strategy, etc. Every entry must cite where it was found. Nothing is invented.

Usage:
    python scripts/format_linkedin_research.py data/research/justin-welsh-linkedin-topics.yaml
"""
import sys
import yaml
from pathlib import Path
from datetime import date

METHOD_NOTE = (
    "LinkedIn blocks unauthenticated/automated access (HTTP 999) and disallows "
    "it under robots.txt, so this file is NOT built from direct scraping. Each "
    "entry below was identified via public web search — search-engine-indexed "
    "snippets of LinkedIn content, third-party articles analyzing the expert's "
    "LinkedIn strategy, or the expert's own newsletter/blog discussing their "
    "LinkedIn content. Every entry cites its source. Where an exact LinkedIn "
    "post URL was found, it's included; where it wasn't, that's stated "
    "explicitly rather than guessed."
)


def render_topic(i, t):
    lines = [f"## {i}. {t['title']}", ""]
    lines.append(f"- **Approximate timeframe:** {t.get('timeframe', 'TODO — not determined')}")
    post_url = t.get("post_url")
    if post_url:
        lines.append(f"- **LinkedIn post URL:** {post_url}")
    else:
        lines.append(
            "- **LinkedIn post URL:** Not publicly available/confirmable — "
            + t.get("url_note", "no direct post permalink was found via public web search.")
        )
    lines.append("")
    lines.append(f"**Summary:** {t['summary']}")
    lines.append("")
    lines.append("**Key takeaways:**")
    for k in t.get("takeaways", []):
        lines.append(f"- {k}")
    lines.append("")
    lines.append(f"**Source:** [{t['source_label']}]({t['source_url']})")
    if t.get("source_note"):
        lines.append(f"> {t['source_note']}")
    lines.append("")
    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/format_linkedin_research.py data/research/<slug>-linkedin-topics.yaml")
        sys.exit(1)

    raw_path = Path(sys.argv[1])
    data = yaml.safe_load(raw_path.read_text(encoding="utf-8"))

    slug = data["slug"]
    name = data["name"]
    profile_url = data.get("linkedin_profile", "TODO")
    topics = data.get("topics", []) or []

    lines = [
        "---",
        f"expert: {name}",
        f"linkedin_profile: {profile_url}",
        "research_method: secondary-source web search (LinkedIn blocks direct scraping, HTTP 999)",
        f"topics_documented: {len(topics)}",
        f"last_updated: {date.today().isoformat()}",
        "---",
        "",
        f"# {name} — LinkedIn Content Research",
        "",
        f"Profile: {profile_url}",
        "",
        f"> {METHOD_NOTE}",
        "",
    ]

    if not topics:
        lines.append("> TODO — no topics documented yet.")
    else:
        for i, t in enumerate(topics, 1):
            lines.append(render_topic(i, t))

    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "research" / "linkedin-posts"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{slug}.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
