# What I need from you

Everything below is currently `TODO` in `config/experts.yaml`. Send these
and I'll populate `sources.md`, the LinkedIn intake files, and run the
transcript scripts (or you can run them yourself — see README.md).

For **each** of the 10 experts, the absolute minimum to make this repo real
(not scaffolding) is:

1. **LinkedIn profile URL** — the official `linkedin.com/in/...` URL
2. **Website URL** (if they have a company/personal site)
3. **YouTube channel, podcast, or interview URL** — wherever their long-form
   content lives
4. **Up to 10 LinkedIn post URLs**, each with the **exact post text** copied
   from the profile (paste into `data/raw/<slug>-posts.yaml`) — required
   because LinkedIn blocks automated scraping, so this step has to be manual
5. **At least 1 YouTube/podcast video URL** to run a transcript on
6. **Why you selected them** — one or two sentences on what makes their own
   content a working example of the strategy (this is your judgment call,
   not something I can verify by searching)

## Per-expert checklist

- [ ] **Justin Welsh** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Lara Acosta** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Amanda Natividad** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Dave Gerhardt** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Chris Walker** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Ross Simmonds** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Gaetano DiNardi** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Devin Reed** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **Katelyn Bourgoin** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected
- [ ] **April Dunford** — LinkedIn URL / website / YouTube or podcast / posts / video / why selected

## A faster way to send this to me

You don't need to format anything — paste it however is convenient, e.g.:

```
Justin Welsh
LinkedIn: https://www.linkedin.com/in/...
Website: https://...
YouTube/podcast: https://...
Why selected: ...

Post 1: https://www.linkedin.com/posts/...
"<paste exact text>"
...
```

I'll take whatever shape you send and slot it into `config/experts.yaml`,
`data/raw/<slug>-posts.yaml`, and run the formatting script. If you'd
rather fill in `config/experts.yaml` and the `data/raw/*.yaml` files
directly yourself, that works too — the scripts don't care who edits them.

## Also worth flagging now

The `company` / `expertise` fields in `config/experts.yaml` currently
contain **DRAFT (unverified)** guesses based on general/training knowledge
of these public figures — not verified facts. A couple (Chris Walker,
Gaetano DiNardi) are flagged as likely-stale since roles like this change
over time. Please correct or confirm each one rather than assuming the
draft is right — that's the whole point of not fabricating data.
