# Para Checker — FAQ Section

> **Reference file · Module 5 of the Para Checker suite**
> Parent skill: `para-checker`
> This module: `para-checker-faq`
> Consumed by: main blog audit skill

---

## 1. Purpose

This reference defines the audit rules the main blog audit skill must apply to the article's **FAQ section** — a dedicated H2 that pulls in *residual questions* from the query network: queries that the canonical, secondary, supplementary, and contextual-border treatment did not cover directly. Each FAQ entry is a real query phrasing as an H3, followed by a 40-word extractive answer.

Two structural commitments shape these rules. First, every FAQ Q must trace back to a real query in the network — no fabricated or invented questions. Second, every expected residual (derived from `residual_queries[]` plus any supplementary queries flagged unanswered upstream) must appear in the FAQ; missing residuals fail the audit. The FAQ is not a marketing add-on — it is the surfacing mechanism for whatever the rest of the article could not absorb.

Four rules in total: four are FAQ-specific (section form & placement, real-query phrasing, residual coverage, 40-word extractive answer). Universal paragraph rules (5, 6, 7) are also applied to each answer paragraph and are reused verbatim from the First Fold reference.

The output is structured as **per-FAQ-entry results + section-level results + an aggregate roll-up**, mirroring the patterns in Modules 3 and 4.

---

## 2. Required Inputs (from `para-checker-shared-inputs-reference.md`)

FAQ consumes the shared inputs object. The specific fields it depends on:

| Input key | Used by | Purpose |
|---|---|---|
| `residual_queries[]` | F2, F3 | Stored residual pool; each entry is expected as an FAQ Q |
| `secondary_queries[]` | F2 | Counts as part of the network for the real-query phrasing check |
| `supplementary_queries[]` | F2, F3 | Counts as part of the network; any flagged unanswered by Module 3 also expected in FAQ |
| `central_entity.canonical_query` | F2 | Counts as part of the network |
| `contextual_borders[].transition_query` | F2 | Counts as part of the network |
| `micro_contexts[]` | F1 | Used to identify section seams (FAQ position) |

**Dynamic input (computed at audit time).** Module 5 also consumes the per-section results from Module 3 (Supplementary Content) — specifically, the list of supplementary queries flagged `MISSING` by Rule S6. Those become dynamically-derived residuals expected in FAQ. If Module 3 has not run, the audit proceeds with the stored `residual_queries[]` only and notes that dynamic derivation was skipped.

If `residual_queries[]` is empty AND no supplementary queries are flagged unanswered upstream, this module returns `PASS — no residual queries to surface in FAQ; section is optional`.

---

## 3. Audit Rules

This checker applies four FAQ-specific rules plus the three universal paragraph rules reused verbatim from the First Fold reference.

### 3.1 FAQ-Specific Rules

#### Rule F1 — Section Form & Placement

**What it checks:** The FAQ section is a dedicated H2 with a recognized heading, positioned after Supplementary Content and before the Closing section. Each Q is its own H3 ending with `?`; each H3 is followed by exactly one body paragraph (the 40-word answer).

**Pass criteria (ALL):**

- An H2 exists with one of the recognized FAQ headings: *"FAQ"*, *"FAQs"*, *"Frequently Asked Questions"*, *"Common Questions"*, *"Questions & Answers"*, or close variant.
- The FAQ H2 sits **after the Closing section, as the last H2 of the article**.
- Every FAQ Q is rendered as an H3 (not bold body text, not H2, not H4).
- Every H3 in the FAQ section ends with `?` (it is a question).
- Every H3 is followed by exactly one body paragraph before the next H3 begins. No multi-paragraph answers, no list/image/embed substitutes for the answer paragraph.
- No H4 or deeper headings appear in the FAQ section.

**Fail criteria (ANY):**

- The H2 heading is unrelated to FAQ (e.g., *"Final Thoughts"*, *"More Questions"*).
- FAQ section appears before the Closing section (FAQ must be the last H2 of the article).
- FAQ section appears before Supplementary Content.
- A Q is rendered as bold body text instead of an H3.
- An H3 in the FAQ section does not end with `?`.
- An H3 has zero body paragraphs below it (orphan question).
- An H3 has multiple paragraphs below it (answer should be exactly one 40-word paragraph; expansion belongs in a sub-topic section, not FAQ).
- An H4 or deeper heading appears within FAQ.

**Evidence to capture:** The H2 heading, its position in the article, the list of H3 questions, and the count of paragraphs below each H3.

**Suggested rewrite:**

- If H2 heading is wrong, rename to *"Frequently Asked Questions"*.
- If a Q is bold-only, promote it to H3.
- If an answer has multiple paragraphs, consolidate to one 40-word paragraph (Rule F4); move overflow content into the matching sub-topic section or drop it.

---

#### Rule F2 — Real Query Phrasing (Every Q Traces to the Network)

**What it checks:** Every H3 in the FAQ section is a real query phrasing. It must match an entry in the query network — `residual_queries[]`, `secondary_queries[]`, `supplementary_queries[]`, `contextual_borders[].transition_query`, or `central_entity.canonical_query` — verbatim or with minor inflection (singular/plural, definite/indefinite, capitalization).

**Pass criteria (ALL):**

- Each H3 matches at least one entry in the network (any of the five sources above).
- Match type can be:
  - **Verbatim** — H3 equals the network query exactly.
  - **Inflectional** — minor inflection (e.g., *"package"* vs. *"packages"*, *"how do I"* vs. *"how do you"*).
  - **Question-form rephrase** — the network query is a noun-phrase or statement, and the H3 is the natural question form of it (e.g., network: *"shipping rates for heavy packages"*; H3: *"What are the shipping rates for heavy packages?"*).
- The match is unambiguous — a human reviewer would agree the H3 is sourced from the matched network entry.

**Fail criteria (ANY):**

- An H3 has no matching network entry (fabricated question — author wrote it themselves, not pulled from the network).
- An H3 matches a network entry but via heavy paraphrase (rewording so substantial that the search intent shifts).
- An H3 is grammatically a question but not actually traceable to any network query.

**Evidence to capture:** For each H3, the matched network entry, the match type (verbatim / inflectional / question-form rephrase / NO MATCH), and the source bucket (`residual_queries` / `secondary_queries` / `supplementary_queries` / `contextual_borders` / `canonical_query`).

**Suggested rewrite:** If an H3 is fabricated, either (a) replace it with a real query from `residual_queries[]` that isn't yet covered, or (b) remove the H3 entirely. Authors should not invent FAQ questions; the network is the source of truth.

---

#### Rule F3 — Residual Coverage (Every Expected Residual Has a Matching H3)

**What it checks:** Every expected residual query has a matching H3 in the FAQ section. The expected set is derived at audit time from two sources: (1) the stored `residual_queries[]` pool, and (2) any supplementary query flagged `MISSING` by Module 3 Rule S6.

**Pass criteria (ALL):**

- For each entry in `residual_queries[]`, an H3 exists in FAQ that matches it (per Rule F2 match criteria).
- For each supplementary query flagged `MISSING` by Module 3, an H3 exists in FAQ that matches it.
- No expected residual is silently dropped from the FAQ.

**Fail criteria (ANY):**

- An entry in `residual_queries[]` has no matching H3 in FAQ (missing residual).
- A supplementary query flagged `MISSING` by Module 3 also has no matching H3 in FAQ — it is unanswered both upstream and in FAQ.

**Evidence to capture:** For each `residual_queries[]` entry, the matching FAQ H3 (or `MISSING`). For each supplementary query flagged unanswered by Module 3, the matching FAQ H3 (or `MISSING`). Dynamic-derivation status — whether Module 3 results were available.

**Suggested rewrite:** Add the missing residual as a new FAQ entry — H3 with the residual query as the question, followed by a 40-word extractive answer.

**Note on extra FAQ entries.** FAQ entries that don't match a `residual_queries[]` entry but DO match another network bucket (secondary, supplementary, contextual-border) are not flagged as failures here — Rule F2 already validates that every H3 is a real query. Rule F3 is one-directional: it ensures expected residuals appear; it does not cap how many extras are allowed (subject to the count guidance in Rule F1).

---

#### Rule F4 — Answer Block (40-Word Extractive Answer)

**What it checks:** Each FAQ answer paragraph is a self-contained 40-word extractive answer that directly answers its H3 question.

**Pattern.** This rule applies the **40-Word Extractive Answer Pattern** defined in `para-checker-common-rules-reference.md` §3. The pattern enforces: 40 words ± 10% (36–44 inclusive), stand-alone readability, no unresolved pronouns, no transitional or meta-references, single paragraph.

**FAQ-specific overlay (on top of the pattern):**

- The answer is located as the **single paragraph** directly below the FAQ H3, ending at the next H3. Multi-paragraph answers fail (already structurally enforced by Rule F1).
- The answer directly answers the H3 question — not adjacent content, not a redirect to another section.
- **No hyperlinks inside the answer block** — the answer must stand alone without forcing the reader to click out. (Hyperlinks belong in body content, not in extractive answers.)
- No pointers elsewhere in the article (*"See the carriers section for details"*) — the answer block must be self-sufficient.

**Evidence to capture:** Quoted answer paragraph, word count, stand-alone test result (Yes/No), whether it answers the H3 (Yes/Partial/No), list of detected meta-references or broken pronouns, count of hyperlinks inside the answer.

**Suggested rewrite:** Use the rewrite template defined in `para-checker-common-rules-reference.md` §3.3. Tune the word count by trimming qualifiers (over 44) or adding a one-sentence qualifying detail (under 36).

---

### 3.2 Universal Paragraph Rules (Reused from Common Rules Reference)

Each FAQ answer paragraph is also audited against the three universal paragraph-craft rules defined in `para-checker-common-rules-reference.md` §2. They are reused verbatim.

- **Rule 5 — Topic Sentence Carries Information.** The first sentence of the answer is informative — it directly answers the H3. No filler topic sentences, no rhetorical openings, no meta-narration.
- **Rule 6 — One Paragraph = One Sub-Idea (Atomicity).** Each answer paragraph develops exactly one claim — the answer to the H3. No two-triple paragraphs joined by *Also / Plus / On another note*.
- **Rule 7 — Paragraph Length Scales with Information Density.** Within the 36–44 word band imposed by Rule F4, length is governed by *as short as possible, as long as necessary*. Filler clauses added purely to hit word count fail Rule 7.

The 40-word band in Rule F4 is the hard constraint; the universal rules govern the quality within that band.

---

## 4. Output Contract (returned to the main skill)

The output is structured as **per-FAQ-entry results** plus **section-level results** plus an **aggregate roll-up**.

```json
{
  "per_faq_entry": [
    {
      "h3_question": "Are shipping rates cheaper on weekdays?",
      "h3_position_in_faq": 1,
      "rule_f2_real_query_phrasing": {
        "verdict": "PASS | FAIL",
        "details": {
          "matched_network_entry": "are shipping rates cheaper on weekdays",
          "match_type": "verbatim | inflectional | question_form_rephrase | NO_MATCH",
          "source_bucket": "residual_queries"
        }
      },
      "rule_f4_extractive_answer": {
        "verdict": "PASS | FAIL",
        "evidence": "<quoted answer paragraph>",
        "details": {
          "word_count": 41,
          "stand_alone_test": "PASS | FAIL",
          "directly_answers_h3": "yes | partial | no",
          "meta_references_found": [],
          "broken_pronouns_found": [],
          "links_in_answer": 0
        }
      },
      "rule_5_topic_sentence":  { "...": "single-paragraph result" },
      "rule_6_atomicity":       { "...": "single-paragraph result" },
      "rule_7_length_density":  { "...": "single-paragraph result" },
      "entry_verdict": "PASS | FAIL"
    }
  ],
  "section_level": {
    "rule_f1_section_form_placement": {
      "verdict": "PASS | FAIL",
      "details": {
        "h2_heading_text": "Frequently Asked Questions",
        "h2_position_in_article": 8,
        "preceding_section_type": "supplementary | contextual_border | other",
        "following_section_type": "closing | other",
        "h3_count": 7,
        "h3_with_no_paragraph": [],
        "h3_with_multiple_paragraphs": [],
        "h4_or_deeper_found": false
      }
    },
    "rule_f3_residual_coverage": {
      "verdict": "PASS | FAIL",
      "details": {
        "expected_residuals_from_input": 7,
        "matched_in_faq": 6,
        "missing_from_inputs": ["does package size matter more than weight"],
        "dynamic_residuals_from_module3": ["cheapest way to send a 30 lb package"],
        "matched_dynamic": [],
        "missing_dynamic": ["cheapest way to send a 30 lb package"],
        "module3_results_available": true
      }
    }
  },
  "aggregate": {
    "faq_entries_audited": 7,
    "faq_entries_passed": 6,
    "faq_entries_failed": 1,
    "rule_f1_section_verdict": "PASS",
    "rule_f2_pass_rate": "7/7",
    "rule_f3_section_verdict": "FAIL",
    "rule_f4_pass_rate": "6/7",
    "universal_rules_pass_rate": "7/7"
  },
  "overall_verdict": "PASS | FAIL",
  "manual_checklist": [ "<item>", "..." ]
}
```

The `overall_verdict` is `FAIL` if Rule F1 fails at section level, OR if Rule F3 (residual coverage) reports any missing residuals, OR if any FAQ entry fails any of its own rules.

---

## 5. Manual Checklist (human-facing, final sign-off)

After running the four rules across the FAQ section, the main skill must render this checklist below the structured output. The reviewer initials each item before publish.

- [ ] FAQ exists as a dedicated H2 with a recognized heading (*"FAQ"*, *"Frequently Asked Questions"*, etc.).
- [ ] FAQ sits after the Closing section, as the last H2 of the article.
- [ ] Every Q is rendered as H3 (not bold body text).
- [ ] Every H3 ends with `?`.
- [ ] Every H3 is followed by exactly one body paragraph (no multi-paragraph answers, no list/image substitutes).
- [ ] No H4 or deeper headings appear in the FAQ section.
- [ ] Every H3 matches a query in the network (`residual_queries`, `secondary_queries`, `supplementary_queries`, `contextual_borders`, or `canonical_query`).
- [ ] Every entry in `residual_queries[]` has a matching H3 in FAQ.
- [ ] Every supplementary query flagged unanswered by Module 3 has a matching H3 in FAQ.
- [ ] Every answer is 36–44 words.
- [ ] Every answer reads as stand-alone — passes the "copy-paste into Google snippet box" test.
- [ ] No answer contains meta-references (*"As mentioned above…"*) or unresolved pronouns.
- [ ] No answer contains hyperlinks.
- [ ] Every answer opens with an informative topic sentence (universal Rule 5).
- [ ] Every answer develops exactly one sub-idea (universal Rule 6).
- [ ] Every answer respects *as short as possible, as long as necessary* within the 36–44 word band (universal Rule 7).

---

## 6. How the Main Skill Should Call This Reference

1. **Resolve inputs** — fetch `residual_queries`, `secondary_queries`, `supplementary_queries`, `contextual_borders`, `central_entity`, `micro_contexts` from the shared inputs reference. Also pull the per-section results from Module 3 (Supplementary Content) if available — specifically, the list of supplementary queries flagged `MISSING` by Rule S6.
2. **Check for FAQ-needed scenario** — if `residual_queries[]` is empty AND Module 3 reports no unanswered supplementary queries, return `PASS — no residual queries to surface in FAQ; section is optional`.
3. **Identify the FAQ section** — locate the H2 with a recognized FAQ heading. If not found, but `residual_queries[]` is non-empty, return `FAIL — FAQ section missing but residuals exist`.
4. **Apply Rule F1** at section level — verify heading, placement, H3/paragraph structure, no H4+.
5. **For each H3 in the FAQ section, in order:**
   a. Apply Rule F2 — match H3 to a network entry.
   b. Apply Rule F4 — audit the answer paragraph (word count, stand-alone, no meta, no links, directly answers H3).
   c. Apply universal Rules 5, 6, 7 to the answer paragraph.
   d. Build the per-entry result object.
6. **Apply Rule F3** at section level — verify every expected residual has a matching H3, drawing from both `residual_queries[]` and the dynamic residuals from Module 3.
7. **Aggregate** — compute per-rule pass rates; set `overall_verdict` per the rules in Section 4.
8. **Build output** — emit the output contract object, then append the manual checklist.

---

## 7. Anti-Pattern Quick Reference

Any match auto-flags with the listed verdict.

| Pattern detected in FAQ section | Rule violated | Verdict |
|---|---|---|
| FAQ H2 heading is unrelated (e.g., *"Final Thoughts"*) | F1 | FAIL |
| FAQ section appears before Supplementary Content | F1 | FAIL |
| FAQ section appears before the Closing section (not last H2) | F1 | FAIL |
| Question rendered as bold body text instead of H3 | F1 | FAIL |
| H3 does not end with `?` | F1 | FAIL |
| H3 has zero body paragraphs (orphan Q) | F1 | FAIL |
| H3 has multiple body paragraphs | F1 | FAIL |
| H3 followed by a list/image/embed instead of a paragraph | F1 | FAIL |
| H4 or deeper heading inside FAQ | F1 | FAIL |
| H3 has no matching entry in the query network (fabricated Q) | F2 | FAIL |
| H3 is a heavy paraphrase that shifts intent | F2 | FAIL |
| `residual_queries[]` entry has no matching H3 | F3 | FAIL |
| Supplementary query flagged unanswered by Module 3 has no matching H3 | F3 | FAIL |
| Answer is < 36 or > 44 words | F4 | FAIL |
| Answer requires upstream context (broken stand-alone) | F4 | FAIL |
| Answer points the reader elsewhere instead of answering (*"See section on X"*) | F4 | FAIL |
| Answer contains meta-reference (*"As mentioned above…"*, *"We covered this earlier"*) | F4 | FAIL |
| Answer contains hyperlinks | F4 | FAIL |
| Answer doesn't directly address the H3 | F4 | FAIL |
| Answer opens with filler topic sentence (*"There are many factors…"*) | Rule 5 | FAIL |
| Answer joins two claims with *"Also"* / *"Plus"* | Rule 6 | FAIL |
| Answer contains filler clauses padding to hit 40 words | Rule 7 | FAIL |

---

## 8. Suite Context

This is Module 5 of the `para-checker` skill.

| # | Module | Reference file | Role |
|---|---|---|---|
| 1 | First Fold | `para-checker-first-fold-reference.md` | Above-the-fold initial contact |
| 2 | Main Content | `para-checker-main-content-reference.md` | The macro context — summary-level treatment |
| 3 | Supplementary Content | `para-checker-supplementary-content-reference.md` | The micro contexts — sub-topic H2s + their H3s |
| 4 | Contextual Border | `para-checker-contextual-border-reference.md` | Transitional grouper-question H2s at section seams |
| 5 | **FAQ Section** | `para-checker-faq-reference.md` (this file) | Residual queries from the network surfaced as H3 + 40-word extractive answers |
| 6 | Closing | `para-checker-closing-reference.md` | Summary, CTA, no new information |

| Shared references | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy (including `residual_queries[]`), topical-coverage inputs, and the derivation walkthrough |
| `para-checker-common-rules-reference.md` | Defines cross-module behavior every module applies — universal rules 5/6/7, the 40-word extractive-answer pattern (Rule F4 builds on this), heading hierarchy |

**Cross-module separation of concerns.**

- **FAQ (this module)** handles queries from the network that the rest of the article could not absorb. It is the surfacing mechanism for residuals; it is not a generic Q&A block.
- **Supplementary Content (Module 3)** is the primary place supplementary queries get answered. Anything Module 3 reports as `MISSING` becomes a dynamic residual expected here.
- **Main Content (Module 2)** and **First Fold (Module 1)** cover the canonical query and secondary queries via prose; those rarely belong in FAQ unless an unusual variant slipped through.

**Module ordering dependency.** Rule F3 (residual coverage) ideally consumes Module 3's per-section results to detect dynamic residuals. The main blog audit skill should run Module 3 before Module 5. If Module 3 has not run, Rule F3 falls back to validating only the stored `residual_queries[]` and notes the dynamic check as skipped.

**Universal-rule inheritance.** Rules 5, 6, 7 are reused verbatim from `para-checker-common-rules-reference.md` §2.
