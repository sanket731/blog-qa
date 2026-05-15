# Para Checker — Contextual Border

> **Reference file · Module 4 of the Para Checker suite**
> Parent skill: `para-checker`
> This module: `para-checker-contextual-border`
> Consumed by: main blog audit skill

---

## 1. Purpose

This reference defines the audit rules the main blog audit skill must apply to the article's **Contextual Borders** — transitional passages, each consisting of **a grouper-question H2 plus at least one body paragraph**, that signal the page is shifting contextual hierarchy: from macro to supplementary, or from one micro context to the next.

Contextual Borders are not decorative. They are the signal — to both the reader and to Google — that the contextual frame is changing. Google uses the grouper question as a label for the candidate answer passages around it. A page that runs from one micro context to the next with no borders reads to crawlers as one monolithic block; borders give it the labeled hierarchy that drives passage-level ranking.

Four rules in total: four are Contextual-Border-specific (form, grouper-question heading, position, shared-inputs mapping). Universal paragraph rules (5, 6, 7) are also applied — to the body paragraph(s) below each border H2 — and are reused verbatim from the First Fold reference.

The output is structured as **per-border results + an aggregate roll-up**, mirroring Module 3's pattern.

---

## 2. Required Inputs (from `para-checker-shared-inputs-reference.md`)

Contextual Border consumes the shared inputs object. The specific fields it depends on:

| Input key | Used by | Purpose |
|---|---|---|
| `contextual_borders[]` | CB1, CB2, CB3, CB4 | One entry per planned border; the audit verifies each entry has a matching H2 + paragraph in the article |
| `contextual_borders[].between` | CB3, CB4 | Identifies which two sections the border sits between |
| `contextual_borders[].transition_query` | CB2, CB4 | The bridging query the grouper H2 must paraphrase |
| `contextual_borders[].suggested_h2_heading` | CB2 | Optional pre-written H2 phrasing — used as a match target |
| `micro_contexts[]` (with `h2_label`) | CB3 | Identifies the Supplementary Content section boundaries (so seams can be located) |
| `central_entity.canonical_query` | CB4 (light) | Used when the grouper question references the macro context |

If `contextual_borders[]` is empty AND the article has no Supplementary Content sections, this module returns `PASS — no contextual borders required for this article`. If `contextual_borders[]` is empty but Supplementary Content sections exist, return `NEEDS_REVIEW — contextual borders are likely missing from inputs`.

---

## 3. Audit Rules

This checker applies four Contextual-Border-specific rules plus the three universal paragraph rules reused verbatim from the First Fold reference.

### 3.1 Contextual-Border-Specific Rules

#### Rule CB1 — Structural Form (H2 + at least one paragraph)

**What it checks:** Each Contextual Border in the article consists of an H2 heading followed by at least one body paragraph before the next H2 begins.

**Pass criteria (ALL):**

- The H2 is followed by at least one body paragraph (not just an image, not just a list, not just another heading).
- The body paragraph sits between this H2 and the next H2 (no intervening H2 cuts the border short).
- The H2 is at the H2 heading level — not H3, not H4. Contextual Borders are siblings of Main Content and Supplementary Content H2s.

**Fail criteria (ANY):**

- The grouper-question H2 is immediately followed by another H2 (no body paragraph).
- The "border" is only an H2 with an image/list/embed below it — no prose paragraph.
- The Contextual Border is rendered as an H3 or H4 instead of H2.
- The Contextual Border is rendered as a transition sentence with no H2 (the earlier shared-inputs "sentence or sub-heading" framing is superseded — see Section 4.5 of shared inputs).

**Evidence to capture:** The H2 heading text, position in the article (which H2 number), and the first paragraph that follows it (quoted). If a body paragraph is missing, mark `MISSING — H2 has no body paragraph before next H2`.

**Suggested rewrite:** Add at least one body paragraph between the grouper-question H2 and the next H2. The paragraph should answer the H2's question and bridge the surrounding sections (governed by universal Rules 5, 6, 7 — no length cap imposed here).

---

#### Rule CB2 — Grouper-Question Heading

**What it checks:** The Contextual Border H2 is a grouper question. The heading ends with `?` and follows one of the grouper-question patterns. Statement-form H2s do not qualify.

**Pass criteria (ALL):**

- The H2 heading ends with a question mark (`?`).
- The heading follows a grouper-question pattern. Recognized patterns:
  - *"How does X relate to Y?"*
  - *"What about X?"*
  - *"Why does X matter for Y?"*
  - *"When does X affect Y?"*
  - *"Does X change Y?"*
  - *"How is X different from Y?"*
  - Close variants of the above.
- The H2 paraphrases the input `transition_query` from the matching `contextual_borders[]` entry, or matches `suggested_h2_heading` if provided.
- The heading is in title case or sentence case (consistent with the rest of the article's heading style).

**Fail criteria (ANY):**

- Heading does not end with `?`.
- Heading is statement form (*"Weight vs. Speed"*, *"From Weight to Carriers"*, *"Now, the Carriers"*).
- Heading is a question but does not bridge the two sections (e.g., it asks a question about only one side, not the relationship between them).
- Heading is unrelated to the matching `transition_query` input.

**Evidence to capture:** Quote the H2 heading. Match it against the recognized grouper-question patterns. If `suggested_h2_heading` is in the input, compare heading to it (verbatim / paraphrase / mismatch).

**Suggested rewrite:** Rewrite the H2 as a grouper question that bridges the surrounding sections.

| Bad (statement form) | Good (grouper question) |
|---|---|
| *"From Weight to Carriers"* | *"Does the cheapest carrier change with package weight?"* |
| *"Carriers and Speed"* | *"How does carrier choice change when you need faster delivery?"* |
| *"E-commerce, in Particular"* | *"Is cheap shipping different for online stores?"* |

---

#### Rule CB3 — Position Discipline

**What it checks:** Every Contextual Border sits after Main Content / the primary-topic section and at a valid section seam (between two H2 sections that are not themselves Contextual Borders). No border appears at the start of the article.

**Pass criteria (ALL):**

- Every Contextual Border H2 sits *after* the Main Content H2. None precedes Main Content.
- Every Contextual Border H2 sits at a seam — directly between two non-Contextual-Border H2s. Valid seams: Main Content → Supp; Supp → Supp; Supp → Closing. Contextual Borders **never** sit between Closing and FAQ (Closing flows directly into FAQ; a grouper question into FAQ would be redundant with the FAQ's own Q&A format).
- No Contextual Border H2 sits inside the First Fold or as the first H2 of the article.
- No two Contextual Border H2s sit back-to-back with no Supplementary Content between them.
- The order of Contextual Borders in the article matches the order of `contextual_borders[]` entries (each entry's `between` field implies a position; the article's borders must appear in the same order).

**Fail criteria (ANY):**

- A Contextual Border H2 appears before Main Content.
- A Contextual Border H2 is the first H2 of the article.
- Two Contextual Border H2s appear consecutively with no Supplementary Content between them.
- A Contextual Border's `between` value points to two sections that aren't actually adjacent in the article.

**Evidence to capture:** For each Contextual Border H2, record `{ position_in_article, preceding_section, following_section }`. Flag any border whose preceding section is the article start (First Fold).

**Suggested rewrite:** Move the border H2 to the correct seam, or remove it if it has no valid seam. If a border appears at the article start, the audit usually indicates that the writer is using a grouper question as the page's opening hook — that's a First Fold Rule 3 violation (rhetorical opening) and should be rewritten as a Rule 1 definition sentence.

---

#### Rule CB4 — Shared-Inputs Mapping

**What it checks:** Every `contextual_borders[]` entry in the shared inputs has exactly one matching H2 + paragraph in the article at the specified seam. Conversely, every grouper-question H2 in the article maps to exactly one `contextual_borders[]` entry.

**Pass criteria (ALL):**

- For each `contextual_borders[]` entry, an H2 + paragraph exists in the article at the seam indicated by `between` (e.g., between micro_context `weight` and micro_context `carriers`).
- For each grouper-question H2 in the article, a matching `contextual_borders[]` entry exists (no orphan borders).
- The H2 heading paraphrases the `transition_query` of its matching entry, or matches `suggested_h2_heading` if provided.
- No duplicate borders at the same seam.

**Fail criteria (ANY):**

- A `contextual_borders[]` entry has no matching H2 + paragraph in the article (missing border).
- A grouper-question H2 in the article has no matching `contextual_borders[]` entry (orphan border — writer added a border that wasn't planned).
- The matching H2 is at a different seam than the `between` field specifies (misplaced border).
- The H2 heading is unrelated to the `transition_query` (border exists but doesn't bridge the intended query).

**Evidence to capture:** For each input entry, the matching article H2 (or `MISSING`). For each article H2, the matching input entry (or `ORPHAN`). For each match, similarity of H2 heading to `transition_query` / `suggested_h2_heading` (verbatim / paraphrase / weak / mismatch).

**Suggested rewrite:** Add the missing border H2 + paragraph at the indicated seam; or, if a border is orphaned, either add it to `contextual_borders[]` in shared inputs or remove it from the article.

---

### 3.2 Universal Paragraph Rules (Reused from Common Rules Reference)

The body paragraph(s) below each Contextual Border H2 are audited against the three universal paragraph-craft rules defined in `para-checker-common-rules-reference.md` §2. They are reused verbatim.

- **Rule 5 — Topic Sentence Carries Information.** The paragraph's first sentence must be informative (the answer to the grouper question), not rhetoric, transition, filler, or meta-narration.
- **Rule 6 — One Paragraph = One Sub-Idea (Atomicity).** The bridge paragraph develops exactly one sub-idea: the relationship between the surrounding sections.
- **Rule 7 — Paragraph Length Scales with Information Density.** Length is governed by *as short as possible, as long as necessary*. No filler padding, no over-splits. Contextual Borders are typically short (1–4 sentences in practice) because the bridge concept is narrow — but this module imposes no length cap; the universal rule's density check governs.

These rules apply to every body paragraph between the Contextual Border H2 and the next H2.

---

## 4. Output Contract (returned to the main skill)

The output is structured as **per-border results** plus an **aggregate roll-up**.

```json
{
  "per_contextual_border": [
    {
      "input_entry_index": 0,
      "between": ["main_content", "weight"],
      "input_transition_query": "what role does package weight play in shipping cost",
      "input_suggested_h2_heading": "What role does package weight play in shipping cost?",
      "actual_h2_heading": "What role does package weight play in shipping cost?",
      "h2_position_in_article": 3,
      "preceding_section": "main_content",
      "following_section": "weight",
      "rule_cb1_structural_form": {
        "verdict": "PASS | FAIL",
        "evidence": "<H2 heading + first body paragraph quoted>",
        "details": {
          "has_body_paragraph": true,
          "heading_level": 2,
          "paragraph_count_before_next_h2": 1
        }
      },
      "rule_cb2_grouper_question": {
        "verdict": "PASS | FAIL",
        "details": {
          "ends_with_question_mark": true,
          "matches_recognized_pattern": "Does X change Y?",
          "heading_match_to_input": "verbatim | paraphrase | weak | mismatch"
        }
      },
      "rule_cb3_position": {
        "verdict": "PASS | FAIL",
        "details": {
          "is_after_main_content": true,
          "is_at_valid_seam": true,
          "is_first_h2_in_article": false,
          "order_matches_inputs": true
        }
      },
      "rule_cb4_inputs_mapping": {
        "verdict": "PASS | FAIL",
        "details": {
          "matched_input_entry": 0,
          "seam_matches_between_field": true,
          "is_orphan": false
        }
      },
      "rule_5_topic_sentence":  { "...": "per-paragraph array" },
      "rule_6_atomicity":       { "...": "per-paragraph array" },
      "rule_7_length_density":  { "...": "per-paragraph array" },
      "border_verdict": "PASS | FAIL | NEEDS_REVIEW"
    }
  ],
  "aggregate": {
    "borders_in_inputs": 4,
    "borders_found_in_article": 4,
    "borders_passed": 3,
    "borders_failed": 1,
    "missing_borders": [],
    "orphan_borders": [],
    "rule_cb1_pass_rate": "4/4",
    "rule_cb2_pass_rate": "3/4",
    "rule_cb3_pass_rate": "4/4",
    "rule_cb4_pass_rate": "4/4",
    "universal_rules_pass_rate": "4/4"
  },
  "overall_verdict": "PASS | FAIL",
  "manual_checklist": [ "<item>", "..." ]
}
```

The `overall_verdict` is `FAIL` if any border fails any rule, OR if any `contextual_borders[]` entry has no match in the article (missing border), OR if any grouper-question H2 in the article has no input entry (orphan border).

---

## 5. Manual Checklist (human-facing, final sign-off)

After running the four rules across every Contextual Border, the main skill must render this checklist below the structured output. The reviewer initials each item before publish.

- [ ] Every `contextual_borders[]` entry has a matching H2 + paragraph in the article.
- [ ] No grouper-question H2 in the article is an orphan (every one maps to an input entry).
- [ ] Every Contextual Border H2 is followed by at least one body paragraph before the next H2.
- [ ] Every Contextual Border H2 ends with a question mark and follows a grouper-question pattern.
- [ ] No Contextual Border H2 sits before Main Content or as the first H2 of the article.
- [ ] No two Contextual Border H2s sit back-to-back with no Supplementary Content between them.
- [ ] The order of Contextual Borders in the article matches the order of `contextual_borders[]` entries.
- [ ] Each H2 heading paraphrases its matching `transition_query` (or matches `suggested_h2_heading` if provided).
- [ ] Every bridge paragraph opens with an informative topic sentence (universal Rule 5).
- [ ] Every bridge paragraph develops exactly one sub-idea (universal Rule 6).
- [ ] Bridge paragraph lengths follow *as short as possible, as long as necessary* (universal Rule 7).

---

## 6. How the Main Skill Should Call This Reference

1. **Resolve inputs** — fetch `contextual_borders[]`, `micro_contexts[]`, and `central_entity` from the shared inputs reference. If `contextual_borders[]` is empty and Supplementary Content sections exist, return `NEEDS_REVIEW — contextual borders likely missing from inputs`. If both are empty, return `PASS — no contextual borders required`.
2. **Identify all grouper-question H2s in the article** — every H2 whose heading ends with `?` and matches a grouper-question pattern. Together with `contextual_borders[]`, these are the borders to audit.
3. **Match article H2s to input entries** — for each input entry, locate the matching article H2 by seam (`between` field) and by heading paraphrase. Record matches; flag unmatched input entries (missing) and unmatched article H2s (orphan).
4. **For each Contextual Border (matched pair), in article order:**
   a. Tokenize the H2 and its body paragraph(s) — up to the next H2.
   b. Apply Rules CB1 → CB2 → CB3 → CB4.
   c. Apply universal Rules 5, 6, 7 to every body paragraph.
   d. Build the per-border result object.
5. **Aggregate** — count borders in inputs vs. borders found, compute per-rule pass rates, set `overall_verdict` to FAIL if any border fails any rule OR if any input entry is missing OR if any article H2 is orphaned.
6. **Build output** — emit the output contract object (`per_contextual_border[]` + `aggregate` + `overall_verdict`), then append the manual checklist.

---

## 7. Anti-Pattern Quick Reference

Any match auto-flags with the listed verdict.

| Pattern detected at a Contextual Border | Rule violated | Verdict |
|---|---|---|
| Grouper-question H2 with no body paragraph below it | CB1 | FAIL |
| Bridge content is rendered as H3 / H4 instead of H2 | CB1 | FAIL |
| Bridge rendered as transition sentences only (no H2) | CB1 | FAIL |
| Body below H2 is only an image, list, or embed — no prose | CB1 | FAIL |
| H2 heading does not end with `?` | CB2 | FAIL |
| H2 heading is statement form (*"Weight vs. Speed"*, *"Now, the Carriers"*) | CB2 | FAIL |
| H2 heading is a question but doesn't bridge two sections | CB2 | FAIL |
| H2 heading unrelated to the matching `transition_query` input | CB2 | FAIL |
| Contextual Border appears before Main Content | CB3 | FAIL |
| Contextual Border is the first H2 of the article | CB3 | FAIL |
| Two Contextual Border H2s sit back-to-back | CB3 | FAIL |
| Border's `between` field doesn't match the actual seam in the article | CB3 | FAIL |
| `contextual_borders[]` entry has no matching H2 in the article | CB4 | FAIL |
| Article has a grouper-question H2 with no matching input entry (orphan) | CB4 | FAIL |
| Two H2s in the article match the same input entry (duplicate) | CB4 | FAIL |
| Bridge paragraph opens with filler topic sentence (*"There are many factors…"*) | Rule 5 | FAIL |
| Bridge paragraph joins two claims with *"Also"* / *"Plus"* | Rule 6 | FAIL |
| Bridge paragraph contains removable filler sentence | Rule 7 | FAIL |

---

## 8. Suite Context

This is Module 4 of the `para-checker` skill.

| # | Module | Reference file | Role |
|---|---|---|---|
| 1 | First Fold | `para-checker-first-fold-reference.md` | Above-the-fold initial contact |
| 2 | Main Content | `para-checker-main-content-reference.md` | The macro context — summary-level treatment |
| 3 | Supplementary Content | `para-checker-supplementary-content-reference.md` | The micro contexts — sub-topic H2s + their H3s |
| 4 | **Contextual Border** | `para-checker-contextual-border-reference.md` (this file) | Transitional grouper-question H2s at section seams |
| 5 | FAQ Section | `para-checker-faq-reference.md` | Extractive Q&A, schema readiness |
| 6 | Closing | `para-checker-closing-reference.md` | Summary, CTA, no new information |

| Shared references | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy and topical-coverage inputs every module above consumes |
| `para-checker-common-rules-reference.md` | Defines cross-module behavior every module applies — universal rules 5/6/7, the 40-word extractive-answer pattern, heading hierarchy |

**Cross-module separation of concerns.**

- **Contextual Border (this module)** audits the grouper-question H2s that sit *between* the article's content sections — the section seams.
- **Supplementary Content (Module 3)** audits the body of each micro-context H2 (what goes *inside* a section). Module 3's Rule S1 explicitly excludes grouper-question H2s from its orphan-H2 check — those H2s are this module's responsibility, not Module 3's.
- **Main Content (Module 2)** audits the summary-level macro section that comes before all Supplementary Content sections. Contextual Borders never appear before Main Content (Rule CB3).

**Form discipline.** The earlier shared-inputs framing that allowed a contextual border to be expressed *either* as a transition sentence *or* as a small sub-heading is superseded. Contextual Borders are now strictly **H2 + at least one body paragraph**. Sentence-only bridges fail Rule CB1; sub-heading (H3 / H4) bridges also fail Rule CB1.

**Universal-rule inheritance.** Rules 5, 6, 7 are reused verbatim from `para-checker-common-rules-reference.md` §2 — same pass/fail criteria, same anti-patterns. If the universal rules ever change, they change in one place (the common rules reference) and every consuming module picks up the update.
