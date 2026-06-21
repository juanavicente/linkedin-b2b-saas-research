# LinkedIn Organic Content Strategy for B2B SaaS — Research Repository

A research repository profiling 10 experts who **practice what they teach**
on LinkedIn organic content strategy for B2B SaaS — built as a technical
assessment for 100Hires.

## Purpose

The goal isn't a list of marketing influencers — it's a working evidence
base of *how* a small set of credible practitioners actually execute their
own advice in public: what they post, how often, in what format, and (where
available) how they talk about strategy in long-form audio/video. Quality
of sourcing matters more than volume.

## The 10 experts

Justin Welsh · Lara Acosta · Amanda Natividad · Dave Gerhardt · Chris Walker
· Ross Simmonds · Gaetano DiNardi · Devin Reed · Katelyn Bourgoin · April Dunford

Selection rationale per expert lives in [`research/sources.md`](research/sources.md).

## Repository structure

```
.
├── README.md                    you are here
├── NEEDED-FROM-YOU.md            exact checklist of data still needed
├── config/
│   └── experts.yaml              single source of truth for expert metadata
├── data/
│   └── raw/
│       └── <slug>-posts.yaml     manual LinkedIn post intake (1 per expert)
├── templates/
│   ├── linkedin-post-template.md
│   └── youtube-transcript-template.md
├── scripts/
│   ├── scaffold_repo.py                      generates per-expert stub files
│   ├── format_linkedin_posts.py              data/raw/*.yaml -> research/linkedin-posts/*.md
│   ├── fetch_youtube_transcript_free.py      free transcript fetch (youtube-transcript-api)
│   ├── fetch_youtube_transcript_supadata.py  transcript fetch via Supadata API
│   └── build_sources_table.py                config/experts.yaml -> research/sources.md table
└── research/
    ├── sources.md                 master index (auto-generated table + selection rationale)
    ├── linkedin-posts/<slug>.md   up to 10 real posts per expert
    ├── youtube-transcripts/<slug>/<video-id>.md   one file per collected video
    └── other/<slug>.md            podcast guest spots, interviews, talks, etc.
```

## Methodology

1. **One source of truth.** `config/experts.yaml` holds every expert's
   metadata. `scripts/build_sources_table.py` regenerates the table in
   `research/sources.md` from it, so the two files can't drift apart.

2. **LinkedIn posts are collected manually, not scraped.** LinkedIn blocks
   unauthenticated/automated scraping at the network level, and doing it
   anyway would violate its Terms of Service. So a logged-in human copies
   the real post URL + exact text into `data/raw/<slug>-posts.yaml`, and
   `scripts/format_linkedin_posts.py` turns that into the final Markdown
   file. This matches the assignment's own fallback instruction: if
   scraping is blocked, don't invent data — leave an explicit TODO instead.
   Every `research/linkedin-posts/<slug>.md` file starts as exactly that
   kind of TODO stub until real data is supplied.

3. **YouTube transcripts are fetched programmatically**, in priority order:
   - `fetch_youtube_transcript_free.py` — uses the `youtube-transcript-api`
     Python package to pull YouTube's own public captions. No API key.
   - `fetch_youtube_transcript_supadata.py` — falls back to the Supadata
     API (`SUPADATA_API_KEY` env var) for videos where free captions aren't
     available. See the script's header comment — its exact endpoint/response
     shape should be sanity-checked against Supadata's live docs before
     trusting it, since it was written without live internet access.

4. **Never fabricate.** No post, transcript, date, or metadata in this repo
   is invented. Anything not yet collected is marked `TODO` with an
   explanation of why, never filled with a plausible-sounding guess. The
   `DRAFT (unverified)` fields in `config/experts.yaml` are the one
   exception worth knowing about: they're general-knowledge placeholders
   inserted to bootstrap the scaffold, explicitly labeled as unverified,
   and meant to be corrected — not treated as fact.

## How to use the scripts

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in SUPADATA_API_KEY if you have one

# 1. Re-scaffold after editing config/experts.yaml (safe to re-run, won't clobber real data)
python scripts/scaffold_repo.py

# 2. After pasting real posts into data/raw/<slug>-posts.yaml:
python scripts/format_linkedin_posts.py data/raw/justin-welsh-posts.yaml

# 3. Fetch a transcript (free method first):
python scripts/fetch_youtube_transcript_free.py "<youtube_url>" justin-welsh \
    --title "Real title" --channel "Real channel" --published 2026-05-01

# If captions are disabled, fall back to Supadata:
python scripts/fetch_youtube_transcript_supadata.py "<youtube_url>" justin-welsh \
    --title "Real title" --channel "Real channel" --published 2026-05-01

# 4. After editing config/experts.yaml metadata (company/expertise/why-selected):
python scripts/build_sources_table.py
```

## Current status

This repository is currently a **scaffold**: structure, scripts, and
templates are complete and tested, but every expert's data fields are
`TODO` or `DRAFT (unverified)`. See [`NEEDED-FROM-YOU.md`](NEEDED-FROM-YOU.md)
for the exact list of what's needed to turn this into a populated,
fact-checked repository.

## A note on copyright

Transcripts and posts collected here are for private research/competitive
analysis. If any of this material is ever published or redistributed
publicly, keep quoted excerpts short and attribute the original creator —
don't republish full posts or transcripts as standalone content.
