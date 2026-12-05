---
name: lokivellian-proofreader
description: Recovered verbatim Mistral-supplied skill body from Prompt_1_of_8_Control_Plane__Actual_Skills__Interlock_Receipts.md.
metadata:
  provenance: MISTRAL_ACTUAL_SUPPLIED_SKILL
  source_document: Prompt_1_of_8_Control_Plane__Actual_Skills__Interlock_Receipts.md
  source_drive_id: 1UaJHgTG_7PEiVKhU3HKrH72VR5iheB-n
  recovery: verbatim-body
---

### SKILL 1: LOKIVELLIAN-PROOFREADER

#### PURPOSE
clean up the **mechanical errors** that break immersion and authority. this is your **first pass**—fix the foundation before you build on it.

#### WHEN TO USE
- Any text containing "Lokivelli" or lokivellian terminology
- Transcripts, drafts, or final manuscripts
- User explicitly says: "proofread", "clean up", "fix errors"
- Before any major publication or version release

#### CORE COMPONENTS

**1. Lokivelli Variant Correction Engine**
- **Source:** `lokivelli-variants.txt` (list of all known misspellings)
- **Mechanism:** Search/replace all variants of "Lokivelli"
- **Special Cases:**
  - Preserve "Lokivellian" as adjective
  - Correct to "Lokivelli" as proper noun
  - Flag ambiguous cases for manual review

**2. Custom Term Preservation**
- **Source:** `custom-terms.txt`
- **Function:** Protects lokivellian-specific terms from auto-correction
- **Examples:** Vault, Binary, Forge, Hammer, Anvil, Pressure Gauge, Controlled Detonator, Repair Cycle, Witnesses, Storm, State

**3. Grammar & Spell Check System**
- **Scope:** Full document scan
- **Action:** 
  - Auto-correct obvious errors (transcription artifacts, common typos)
  - Flag ambiguous errors for user review
- **Focus Areas:**
  - Philosophical terms
  - Proper nouns (Lauchi Valley, etc.)
  - Debate-specific terminology

**4. Format Cleanup Module**
- Fix inconsistent spacing
- Correct punctuation (especially in transcribed dialogue)
- Ensure proper capitalization
- Standardize quotation marks and apostrophes

**5. Canvas Integration**
- After approval: creates/updates canvas with cleaned document
- Preserves original structure (headings, lists, dialogue formatting)
- Uses appropriate canvas type (text/markdown)

#### WORKFLOW
```
[RECEIVE TEXT] → [IDENTIFY & CORRECT VARIANTS] → [GRAMMAR/ SPELL CHECK] → [FORMAT CLEANUP] → [USER REVIEW] → [CANVAS SAVE]
```

#### OUTPUT FORMAT
- Present corrected text with **track-changes style** or summary of corrections
- **MUST:** Ask for approval before finalizing to canvas
- **CANVAS NAME:** "[OriginalName] - Proofread"

#### SUPPORT FILES
- `/home/user/skills/lokivellian-proofreader/lokivelli-variants.txt`
- `/home/user/skills/lokivellian-proofreader/custom-terms.txt`

#### QUALITY CHECKPOINTS
- [ ] All "Lokivelli" variants corrected
- [ ] Custom terms preserved
- [ ] Grammar errors flagged or fixed
- [ ] Format consistent
- [ ] User approval obtained
- [ ] Canvas saved with clear name

---
