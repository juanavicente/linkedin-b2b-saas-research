#!/usr/bin/env python3
"""
Regenerates the expert table inside research/sources.md from
config/experts.yaml, so the two files can never silently drift apart.
Run this any time you update config/experts.yaml.

Usage:
    python scripts/build_sources_table.py
"""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "experts.yaml"
SOURCES = ROOT / "research" / "sources.md"

START_MARK = "<!-- EXPERTS_TABLE_START -->"
END_MARK = "<!-- EXPERTS_TABLE_END -->"


def build_table(experts):
    header = "| Name | Company | Area of Expertise | LinkedIn | Website | YouTube/Podcast | Why Selected |\n"
    header += "|---|---|---|---|---|---|---|\n"
    rows = []
    for e in experts:
        rows.append(
            "| {name} | {company} | {expertise} | {linkedin} | {website} | {youtube} | {why} |".format(
                name=e.get("name", "TODO"),
                company=e.get("company", "TODO"),
                expertise=e.get("expertise", "TODO"),
                linkedin=e.get("linkedin_url", "TODO"),
                website=e.get("website_url", "TODO"),
                youtube=e.get("youtube_url", "TODO"),
                why=e.get("why_selected", "TODO"),
            )
        )
    return header + "\n".join(rows) + "\n"


def main():
    data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    table = build_table(data["experts"])

    text = SOURCES.read_text(encoding="utf-8")
    if START_MARK not in text or END_MARK not in text:
        print(f"ERROR: markers {START_MARK} / {END_MARK} not found in {SOURCES}")
        return
    pre, rest = text.split(START_MARK, 1)
    _, post = rest.split(END_MARK, 1)
    new_text = pre + START_MARK + "\n\n" + table + "\n" + END_MARK + post
    SOURCES.write_text(new_text, encoding="utf-8")
    print(f"Regenerated table in {SOURCES}")


if __name__ == "__main__":
    main()
