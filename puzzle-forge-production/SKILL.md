---
name: puzzle-forge-production
description: Production protocol for the Dual Foundation Puzzle Forge — Canon-themed workbooks and activity books sold on Etsy as digital downloads. Use this skill whenever building puzzle pages, workbook generators, daily activity layouts, hidden-items scenes, comic strips, or print-ready React artifacts for the workbook line. Trigger on any mention of Puzzle Forge, workbooks, Etsy products, puzzles, word search, crossword, cryptogram, hidden items, or comic strips for the Canon line.
---

# Puzzle Forge Production

Lane 3 build-mode. The core lesson of this project: **build the working thing directly** — Claude builds functional React artifacts here rather than routing through app pipelines. Specs are blueprints on the forge floor; only executing generators count.

## Hard rule: puzzles must be REAL and SOLVABLE

Every puzzle must be algorithmically valid before it ships. Known failure modes from prior pipeline attempts (all are disqualifying):

- Word search grids of random letters with no placed words → must use real placement (8-direction, 14×14 default grid)
- Crosswords without genuine intersections → auto-intersecting layout required
- Cryptograms without a valid substitution cipher → generate cipher first, encode second
- Answers displayed inline on matching puzzles → answers go to a Solutions section only
- Unstable anagram scrambles, non-solvable mazes, undersized color-by-number grids → verify solvability programmatically

## Page format (validated)

**Daily page = newspaper DNA:** 50/50 split layout —
- Half A: hidden-items scene, 10–15 objects rotated from a master bank (~30–40 Canon-seeded objects). Little Shit (tuxedo cat) appears in every scene. Illustrated style, NOT photorealistic (print-scale visibility).
- Half B: rotating puzzle type.
- Plus: Law of the Day, Daily Reflection, Receipts Log, double comic strip (3–4 panels, recurring cast — forge master/apprentice dynamic, Little Shit as silent observer).

30-day book ≈ 60 puzzles + 60 comic panels → $12–15 digital product.

## Content system

- **Content packs:** Containment, Creation, Lokivellian Ethics, Navigation — pull vocabulary from the Canon term bank (500+ terms), difficulty scaled Acolyte → Lokivellian.
- **Visual styles:** Forge dark, Parchment, Vault blue, Clinical white.
- **Layouts:** single and dual modes, print function built in.
- **Sequencing:** Canon publishes first; workbooks follow.

## Build baseline

Working reference artifacts exist: Dual Foundation Puzzle Forge v2.0 (nine functional puzzle types, Week 1 wired, four styles) and Workbook Companion v1.0 (Law of the Day / Reflection / Receipts / Comic Scripts / Solutions tabs). Extend from these, don't restart from spec documents.

## Cross-model division

Mistral runs its own pipeline on Le Chat (its skills don't port here). When Rob asks for fix prompts for Mistral: target each specific failure explicitly, one fix per numbered item, include image-gen addendum if art is involved. Gemini handles scene art generation; keep hidden-items art style and comic art style consistent within a book.
