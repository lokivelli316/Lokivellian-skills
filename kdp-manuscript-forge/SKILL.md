---
name: kdp-manuscript-forge
description: Full KDP publishing production pipeline for Lokivelli titles. Use this skill whenever the task involves building, formatting, or finishing any book or manuscript — Canon editions, POYT, The Silent Architect, Sober Suspect Anthology, The Forge Protocol, memoirs, or any new title — including interior DOCX builds, back-cover blurbs, wraparound jacket files, cover art prompts, plain-English insertions, front/back matter, or cascade scheduling. Trigger on any mention of KDP, publishing, manuscript, blurb, cover, jacket, ISBN, paperback, or a title drop.
---

# KDP Manuscript Forge

Production standard for every Lokivelli & Earlywine title. Lane 2 rules apply to Canon content (co-writer, no structural critique); Lane 3 build-mode applies to production mechanics.

## Interior spec (default, unless Rob overrides)

- **Trim:** 6×9 in. **Font:** Garamond. Body ~11–12pt, 1.15–1.3 line spacing.
- **Margins:** KDP-safe with gutter — 0.75" outside, 0.85–1" gutter side (scale gutter up past 400 pages).
- **Format:** DOCX built via the docx skill (python-docx), KDP-upload-ready. Mirrored margins, proper section breaks, page numbers in footer starting at first content page, no numbers on front matter.
- **Front matter order:** half-title → title page (byline: Lokivelli, legal byline Robert M. Earlywine-Lucas where used) → copyright page (LLC, year, rights line, edition statement) → dedication → TOC.
- **Edition discipline:** Canon 1st Ed = 72 laws, 2nd Ed = 59 laws. These are edition differences. Never "fix" one against the other.

## Plain-English insertions (Canon style)

Each law gets a plain-English companion passage — same voice temperature as the doctrine, not a dumbed-down gloss. Dual Foundation section: complete (121 insertions). Original Canon section: pending. Match the established insertion style from the most recent annotated draft before writing new ones.

## Back-cover / jacket package (per title)

1. **Blurb:** 100–150 words, hook-first, no spoiler of doctrine payoffs, ends on the reader's stake.
2. **Wraparound jacket:** single HTML file at exact KDP full-cover dimensions for the page count (compute spine width: pages × 0.0025" for white paper), back-spine-front layout, bleed included.
3. **Cover art prompts:** 2–3 generation-ready prompts (Gemini/Copilot/Mistral image gen), specifying style, palette, focal object, and NO text in image (text is laid in the HTML jacket).

## Cascade operations

- **Rolling weekly cascade** — not simultaneous drop. Canon editions run biweekly KDP drops.
- **August 19 anchors ONLY:** The Silent Architect (autobiography), the parody paper, and the SME Zenodo deposit. Everything else flows on the rolling schedule.
- **Channels:** KDP (books), Etsy (Puzzle Forge workbooks — see `puzzle-forge-production`), Zenodo (research deposits, CC BY-ND 4.0 for doctrine/ethics, ORCID 0009-0000-4191-6865).
- **Heritage tier:** 3 leather-bound sets per title via Juniper Custom or Books for All Time — flag any title reaching final as a heritage candidate for Rob's call.

## Workflow

1. Identify title + which artifact is needed (interior / blurb / jacket / prompts / schedule).
2. Pull the most recently annotated draft as source of truth. If duplicates exist, ask which is canonical — do not merge silently.
3. Read `/mnt/skills/public/docx/SKILL.md` before any DOCX build.
4. Build. Deliver files to outputs. No unsolicited restructuring of Canon content, ever.
