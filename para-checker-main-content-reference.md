# Para Checker — Main Content (Macro Context)

> **Reference file · Module 2 of the Para Checker suite**
> Parent skill: `para-checker`
> This module: `para-checker-main-content`
> Consumed by: main blog audit skill

---

## 1. Purpose

This reference defines the audit rules the main blog audit skill must apply to the **Main Content section** — a dedicated H2 (typically *"What is X?"*, *"X Explained"*, or similar) that sits between the First Fold and the article's first sub-topic H2.

Main Content is where the macro context gets exhaustive, summary-level treatment. It introduces every context term, topical entry, and main entity. It previews every sub-topic the article will cover. The rest of the article elaborates; Main Content summarizes.

Eight rules in total: five are Main-Content-specific (placement, exhaustive coverage of topical inputs, summary-level depth, sub-topic preview, internal-link discipline); three are universal paragraph rules (topic sentence, atomicity, length-vs-density) reused verbatim from the First Fold reference.

The output of this checker is (a) a per-rule verdict with evidence, (b) suggested rewrites where the rule fails, and (c) a manual checklist the human editor must sign off on before publish.

---

## 2. Required Inputs (from `para-checker-shared-inputs-reference.md`)

Main Content consumes the full shared inputs object. The specific fields it depends on:

| Input key | Used by | Purpose |
|---|---|---|
| `central_entity.canonical_query` | Rule M1 | Heading pattern match (does the H2 paraphrase the canonical query?) |
| `central_entity.macro_context` | Rule M3 | Frames what "summary-level treatment" means for this page |
| `secondary_queries` | M2, universal rules | Should appear naturally in section prose |
| `micro_contexts[].h2_label` | Rule M4 | Every micro context must be previewed in Main Content |
| `context_terms` | Rule M2a | Coverage check — all 15–40 must appear |
| `topical_entries` | Rule M2b | Coverage check — all 6–15 must receive 1–3 sentences |
| `main_entities` | Rule M2c | Coverage check — all 5–20 must be mentioned |

If any required input is missing, this checker returns `BLOCKED — missing input`. Do not attempt the audit with partial inputs.

---

## 3. Audit Rules

This checker applies eight rules. Rules M1–M5 are specific to Main Content (the macro-context summary section). Rules 5–7 are universal paragraph rules reused verbatim from the First Fold reference.

### 3.1 Main-Content-Specific Rules

#### Rule M1 — Section Placement & Heading Pattern

**What it checks:** Main Content exists as a dedicated H2 directly after the First Fold and before any sub-topic H2. Its heading paraphrases the canonical query in an "explanation / overview" pattern.

**Pass criteria (ALL):**

- The first H2 after the First Fold is the Main Content section (no sub-topic H2 sits between First Fold and Main Content).
- The H2 heading matches one of the overview patterns: *"What is [X]?"*, *"What are [X]?"*, *"[X] Explained"*, *"[X] Overview"*, *"Understanding [X]"*, *"The Basics of [X]"*, *"How [X] Works"*, or a close variant.
- The H2 heading contains the canonical query's noun-phrase form, with only minor inflection (singular/plural, definite/indefinite).
- The section is bounded — it ends when the next H2 begins (the first sub-topic / micro context).

**Fail criteria (ANY):**

- The first H2 after First Fold is a sub-topic / micro-context H2 (no Main Content section exists).
- The H2 heading is unrelated to the canonical query.
- The Main Content section has zero paragraphs (heading exists but is empty).
- The H2 heading uses a clickbait pattern (*"You'll Never Guess…"*, *"The Secret of…"*) instead of an explanation pattern.

**Evidence to capture:** Quote the H2 heading verbatim. Record its position (which H2 number after the First Fold). Record the H2 immediately preceding and following it.

**Suggested rewrite template:**

> *"What is {canonical noun-phrase}?"* — e.g., *"What is the cheapest way to send a package?"*

Or:

> *"{Canonical noun-phrase}, Explained"* — e.g., *"The Cheapest Way to Send a Package, Explained"*

---

#### Rule M2 — Exhaustive Coverage of Topical Inputs

**What it checks:** Main Content references every context term, topical entry, and main entity from the shared inputs. The section is the only place in the article that is responsible for *complete* coverage — sub-topic sections deepen, but Main Content must touch everything first.

This rule has three sub-checks; all three must pass for Rule M2 to pass.

##### M2a — Context Terms Coverage

**Pass criteria:** Every term in `context_terms` (15–40 items) appears at least once in the Main Content section, in natural prose (not enumerated as a list).

**Fail criteria:**

- Any context term is absent from the section.
- Context terms are enumerated back-to-back (*"shipping rates, postage, parcel, courier, dimensions…"*) rather than woven into sentences.
- A context term appears only as part of a hyperlink anchor — must also appear in prose body text.

**Evidence to capture:** List of context terms found vs. missing. For each found term, quote the host sentence.

##### M2b — Topical Entries Coverage

**Pass criteria:** Every entry in `topical_entries` receives **1–3 sentences** of summary-level treatment in Main Content.

**Fail criteria:**

- Any topical entry is absent (zero sentences).
- Any topical entry receives more than 3 sentences in Main Content (that's Rule M3 territory — deep dive belongs in a sub-topic section).
- Topical entries are listed as a bullet roll-up without prose treatment.

**Evidence to capture:** For each topical entry, count of sentences addressing it and the quoted sentences themselves.

##### M2c — Main Entities Coverage

**Pass criteria:** Every entity in `main_entities` (5–20 items) is mentioned by name at least once in Main Content.

**Fail criteria:**

- Any main entity is absent.
- A main entity is referenced only by a generic noun (*"a carrier"* instead of *"USPS"*) — the audit requires the specific name.

**Evidence to capture:** List of entities found vs. missing. For each found entity, quote the host sentence.

**Suggested rewrite approach (for any M2 failure):** Add a sentence (or expand an existing one) that addresses the missing input. Do not pad — the new sentence should carry information about the missing term/entry/entity, not just name it.

**Cross-reference to common rules.** The EAV principle (`para-checker-common-rules-reference.md` §5.1) states that every central-entity mention should pair with a relevant attribute or value. Rule M2's coverage check is the Main-Content-specific application of that principle to the topical inputs. Heuristic flag: any entity mention in Main Content without an associated attribute or value in the same paragraph is a candidate for review under the EAV principle.

---

#### Rule M3 — Summary-Level Treatment (No Deep Dive)

**What it checks:** Main Content stays at summary depth. No micro context, topical entry, or main entity is elaborated beyond 3 sentences in this section. Deep elaboration belongs in the sub-topic sections that follow.

**Pass criteria (ALL):**

- No single topic (micro context, topical entry, or entity) gets more than 3 sentences within Main Content.
- No H3 sub-heading appears inside Main Content (the section stays flat).
- No paragraph is dedicated to a single sub-topic's mechanics, comparison, or step-by-step process — those belong in the sub-topic section.
- The reader leaves Main Content with a *map* of the article, not a *deep understanding* of any one sub-topic.

**Fail criteria (ANY):**

- A topic receives 4+ sentences within Main Content.
- An H3 appears inside the Main Content H2 block.
- A paragraph reads as if it were lifted from a sub-topic section (deep mechanics, comparison tables, step-by-step instructions).

**Evidence to capture:** For each topic addressed in Main Content, sentence count. Flag any topic exceeding 3 sentences. Flag any H3 found inside the section.

**Suggested rewrite approach:** Cut the deep paragraph down to 2–3 summary sentences. Move the cut content into the matching sub-topic section. If the deep content has nowhere to live, that sub-topic is missing from the article structure and should be added.

---

#### Rule M4 — Sub-Topic Preview (Every Micro Context Mentioned)

**What it checks:** Every micro context (H2 that follows Main Content) is named or hinted in Main Content. The reader should finish Main Content knowing what's coming — Main Content acts as the article's table of contents in prose form.

**Pass criteria (ALL):**

- Every `micro_contexts[].h2_label` is referenced at least once in Main Content prose. A reference can be the exact H2 phrase, a paraphrase, or the qualifier dimension (e.g., *"by weight"*, *"by carrier"*).
- Mentions appear in the same order as the H2s downstream (recommended; not a hard fail, but flagged as NEEDS_REVIEW if out of order).
- Each mention is brief (typically embedded in the 1–3 sentences of topical-entry coverage from Rule M2b) — Main Content previews, the sub-topic section elaborates.

**Fail criteria (ANY):**

- A micro context is never mentioned in Main Content.
- A "preview" elaborates a single micro context to 4+ sentences (Rule M3 violation chained with M4).
- The article jumps to a sub-topic H2 that has no prior mention in Main Content (reader is surprised).

**Evidence to capture:** For each micro context, the quoted sentence(s) that preview it (or "MISSING"). Order of mentions vs. order of H2s downstream.

**Suggested rewrite approach:** Add a preview sentence for each missing micro context. Keep it brief. Position previews in the order matching the H2s. A standard preview pattern:

> *"{Qualifier dimension} also plays a major role — {one-sentence summary of what the dedicated section will cover}."*

---

#### Rule M5 — Internal Links Constrained to Macro Context

**What it checks:** Any internal link in Main Content points only to pages within the macro context. No links to deep sub-topic pages that would pull the reader away from the macro overview.

**Pass criteria (ALL):**

- Every internal link in Main Content targets a page whose own canonical query is *the same as, broader than, or a tightly related macro topic* to this page's canonical query.
- No internal link targets a page whose canonical query is a supplementary query of this page (those are sub-topic-level links and belong in the matching sub-topic section, not in Main Content).
- Internal link density in Main Content is low — Main Content is summary content, not a hub of references.

**Fail criteria (ANY):**

- An internal link in Main Content targets a page whose canonical query is a sub-topic of this page (e.g., a "Weight-Based Shipping Rates" page linked from a Main Content section that is supposed to summarize, not direct away).
- An internal link targets a page unrelated to the macro context.
- Main Content contains more than ~3 internal links — high density signals the section has drifted away from summary mode.

**Evidence to capture:** List of internal links in the section with their anchor text, target URL, and target page's canonical query. Flag any whose target is a supplementary or unrelated query.

**Cross-reference to common rules.** The general anchor-text discipline (no *"click here"* / *"read more"* / etc.) is the canonical Rule LL1 in `para-checker-common-rules-reference.md` §9.1. The "small number of well-chosen links" principle is Rule LL2 in §9.2. Module M5's contribution on top of those common rules is the macro-context targeting constraint specific to Main Content.

**Note.** The detailed criteria for *how* to classify a link's target (e.g., how to detect that a linked page is a sub-topic of this page) will be added to the shared inputs reference in a later revision. Until then, this rule operates on the user's manual judgment plus the canonical-query comparison heuristic above.

---

### 3.2 Universal Paragraph Rules (Reused from Common Rules Reference)

The Main Content section is also audited against the three universal paragraph-craft rules defined in `para-checker-common-rules-reference.md` §2. They are reused verbatim — same pass/fail criteria, same evidence requirements, same suggested rewrites.

- **Rule 5 — Topic Sentence Carries Information.** Every paragraph's first sentence must be informative (a fact, claim, or answer), not rhetoric, transition, filler, or meta-narration.
- **Rule 6 — One Paragraph = One Sub-Idea (Atomicity).** Every paragraph develops exactly one sub-idea. No two-triple paragraphs joined by *Also / Plus / On another note*.
- **Rule 7 — Paragraph Length Scales with Information Density.** Paragraph length reflects information carried — *as short as possible, as long as necessary*. No filler padding, no over-splits, no uniform-cadence templating.

These rules apply to every paragraph in the Main Content section. See `para-checker-common-rules-reference.md` §2 for full pass/fail criteria, anti-patterns, and rewrite templates.

---

## 4. Output Contract (returned to the main skill)

Each rule returns a structured result with the following shape. The main skill should serialize all eight into the parent audit object.

```json
{
  "rule_m1_section_placement": {
    "verdict": "PASS | FAIL | NEEDS_REVIEW",
    "evidence": "<quoted H2 heading + position>",
    "details": {
      "h2_position_after_first_fold": 1,
      "heading_matches_overview_pattern": true,
      "contains_canonical_noun_phrase": true,
      "section_has_paragraphs": true
    },
    "suggested_rewrite": "<rewrite or null>",
    "manual_check_note": "<note if NEEDS_REVIEW, else null>"
  },
  "rule_m2a_context_terms_coverage": {
    "verdict": "PASS | FAIL",
    "details": {
      "total_terms": 20,
      "found": 18,
      "missing": ["dimensional weight", "oversize surcharge"]
    },
    "suggested_rewrite": "<rewrite>"
  },
  "rule_m2b_topical_entries_coverage": {
    "verdict": "PASS | FAIL",
    "details": {
      "per_entry": [
        { "entry": "Weight-based pricing", "sentence_count": 2, "verdict": "PASS" },
        { "entry": "Insurance options", "sentence_count": 0, "verdict": "FAIL" }
      ]
    }
  },
  "rule_m2c_main_entities_coverage": {
    "verdict": "PASS | FAIL",
    "details": {
      "total_entities": 14,
      "found": 12,
      "missing": ["USPS First-Class Package", "UPS SurePost"]
    }
  },
  "rule_m3_summary_level": {
    "verdict": "PASS | FAIL",
    "details": {
      "topics_exceeding_3_sentences": ["Weight-based pricing (5 sentences)"],
      "h3_found_inside_section": false
    }
  },
  "rule_m4_micro_context_preview": {
    "verdict": "PASS | FAIL | NEEDS_REVIEW",
    "details": {
      "previewed": ["weight", "carriers", "ecommerce"],
      "missing": ["howto"],
      "order_matches_h2_order": true
    }
  },
  "rule_m5_internal_links": {
    "verdict": "PASS | FAIL",
    "details": {
      "links_found": 4,
      "violations": [
        { "anchor": "weight-based pricing guide", "target": "/blog/shipping-by-weight", "reason": "target is a supplementary query of this page" }
      ]
    }
  },
  "rule_5_topic_sentence":  { "...": "same shape, per-paragraph results array" },
  "rule_6_atomicity":       { "...": "same shape, per-paragraph results array" },
  "rule_7_length_density":  { "...": "same shape, per-paragraph results array" },
  "overall_verdict": "PASS | FAIL",
  "manual_checklist": [ "<item>", "..." ]
}
```

Rules 5–7 emit per-paragraph result arrays (see First Fold reference Section 4 for full shape).

---

## 5. Manual Checklist (human-facing, final sign-off)

After running the eight rules, the main skill must render this checklist below the structured output. The reviewer initials each item before publish.

- [ ] Main Content sits as a dedicated H2 directly after First Fold, before any sub-topic H2.
- [ ] The H2 heading paraphrases the canonical query in an overview/explanation pattern.
- [ ] Every context term appears at least once in the section, in natural prose.
- [ ] Every topical entry receives 1–3 summary sentences (no more, no less).
- [ ] Every main entity is mentioned by its specific name (not a generic noun).
- [ ] No single topic exceeds 3 sentences within Main Content (no deep dive).
- [ ] No H3 sub-heading appears inside the Main Content H2 block.
- [ ] Every downstream micro context (H2) is previewed at least in passing within Main Content.
- [ ] Previews appear in the same order as the downstream H2s.
- [ ] No internal link in Main Content targets a sub-topic page of this page's macro context.
- [ ] Every paragraph opens with an informative topic sentence (universal Rule 5).
- [ ] Every paragraph develops exactly one sub-idea (universal Rule 6).
- [ ] Paragraph lengths follow *as short as possible, as long as necessary* (universal Rule 7).

---

## 6. How the Main Skill Should Call This Reference

1. **Identify the Main Content section** — the first H2 after the First Fold and its body paragraphs, ending at the next H2.
2. **Verify section bounds** — confirm there is no sub-topic H2 between First Fold and Main Content. If there is, Rule M1 fails immediately and the audit short-circuits.
3. **Tokenize** — split the section into ordered paragraphs and sentences.
4. **Resolve inputs** — fetch `central_entity`, `secondary_queries`, `micro_contexts`, `context_terms`, `topical_entries`, `main_entities` from the shared inputs reference. If any are missing, return `BLOCKED`.
5. **Apply Main-Content-specific rules in order** — M1 → M2 (a, b, c) → M3 → M4 → M5. If M1 fails (no Main Content section), still attempt M2 and M5 on whatever content sits between First Fold and the first sub-topic H2, but mark M3 and M4 as `N/A — UPSTREAM_BLOCKED`.
6. **Apply universal paragraph rules** — Rule 5 (topic sentence), Rule 6 (atomicity), Rule 7 (length scales with density) to every paragraph in the Main Content section. These emit per-paragraph results.
7. **Build output** — emit the output contract object, then append the manual checklist.

---

## 7. Anti-Pattern Quick Reference

Any match auto-flags with the listed verdict.

| Pattern detected in Main Content | Rule violated | Verdict |
|---|---|---|
| First H2 after First Fold is a sub-topic (no Main Content H2 exists) | M1 | FAIL |
| H2 heading is unrelated to the canonical query | M1 | FAIL |
| H2 heading is clickbait (*"You'll Never Guess…"*) instead of overview pattern | M1 | FAIL |
| Main Content H2 exists but contains zero paragraphs | M1 | FAIL |
| Any context term is missing from the section | M2a | FAIL |
| Context terms enumerated back-to-back instead of woven into sentences | M2a | FAIL |
| Any topical entry receives zero sentences | M2b | FAIL |
| Any topical entry receives 4+ sentences | M2b / M3 | FAIL |
| Any main entity is missing | M2c | FAIL |
| Main entity referenced only by generic noun (*"a carrier"* not *"USPS"*) | M2c | FAIL |
| Single topic gets 4+ sentences within Main Content | M3 | FAIL |
| H3 sub-heading appears inside the Main Content H2 block | M3 | FAIL |
| Paragraph reads like a step-by-step from a sub-topic section | M3 | FAIL |
| A downstream micro context is never previewed in Main Content | M4 | FAIL |
| Micro contexts previewed out of H2 order | M4 | NEEDS_REVIEW |
| Internal link targets a sub-topic page of this page | M5 | FAIL |
| Internal link targets a page unrelated to the macro context | M5 | FAIL |
| More than 3 internal links in the section | M5 | NEEDS_REVIEW |
| Topic sentence is *"There are several…"* / *"Many factors…"* | Rule 5 | FAIL |
| Paragraph joins two claims with *"Also"* / *"Plus"* | Rule 6 | FAIL |
| Removable filler sentence | Rule 7 | FAIL |

---

## 8. Suite Context

This is Module 2 of the `para-checker` skill. The parent skill comprises six sibling audit modules plus one shared inputs reference. All modules share the same output shape (per-rule verdict + evidence + suggested rewrite + manual checklist).

| # | Module | Reference file | Role |
|---|---|---|---|
| 1 | First Fold | `para-checker-first-fold-reference.md` | Above-the-fold initial contact |
| 2 | **Main Content** | `para-checker-main-content-reference.md` (this file) | The macro context — summary-level treatment of the whole article |
| 3 | Supplementary Content | `para-checker-supplementary-content-reference.md` | The micro contexts — H3s within each H2 |
| 4 | Contextual Border | `para-checker-contextual-border-reference.md` | Transition queries at section seams |
| 5 | FAQ Section | `para-checker-faq-reference.md` | Extractive Q&A, schema readiness |
| 6 | Closing | `para-checker-closing-reference.md` | Summary, CTA, no new information |

| Shared references | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy and topical-coverage inputs every module above consumes |
| `para-checker-common-rules-reference.md` | Defines cross-module behavior every module applies — universal rules 5/6/7, the 40-word extractive-answer pattern, heading hierarchy |

**Universal-rule inheritance.** Main Content reuses the universal paragraph rules (5, 6, 7) from `para-checker-common-rules-reference.md` §2 verbatim. Every other module does the same. If the universal rules change, they change in one place (the common rules reference) and every consuming module picks up the update automatically.

**What Main Content does *not* check.** Internal-link target classification logic (how to determine whether a linked page is a sub-topic of this page) is intentionally left abstract in Rule M5 — the detailed heuristic will be added to the shared inputs reference in a later revision. Until then, Rule M5 operates on the user's judgment plus the canonical-query comparison.
