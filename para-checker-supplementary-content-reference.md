# Para Checker — Supplementary Content (Micro Contexts)

> **Reference file · Module 3 of the Para Checker suite**
> Parent skill: `para-checker`
> This module: `para-checker-supplementary-content`
> Consumed by: main blog audit skill

---

## 1. Purpose

This reference defines the audit rules the main blog audit skill must apply to the **Supplementary Content sections** — the H2 sub-topic sections of the article, one per micro context. These sections introduce sub-topics, allow brief tangents, host contextual bridges to other spoke articles, and are where lexical semantics (synonyms, related entities) does its widest work in the page.

Two structural commitments shape these rules. First, every micro context from the shared inputs becomes exactly one H2 section in the article — the page's structure mirrors the input taxonomy. Second, every micro-context section must connect back to the macro context; a micro context that floats loose from the macro is boilerplate and dilutes the page.

Nine rules in total: six are Supplementary-Content-specific (H2 identity, macro callback, cross-page link discipline, H3 coverage, lexical breadth, supplementary-query coverage); three are universal paragraph rules (topic sentence, atomicity, length-vs-density) reused verbatim from the First Fold reference.

The output is structured as **per-H2 results + an aggregate roll-up**, so the editor sees both the per-section detail and a page-level verdict.

---

## 2. Required Inputs (from `para-checker-shared-inputs-reference.md`)

Supplementary Content consumes the shared inputs object. The specific fields it depends on:

| Input key | Used by | Purpose |
|---|---|---|
| `central_entity.canonical_query` | S2, S5 | Macro callback detection; canonical-query synonym coverage |
| `central_entity.macro_context` | S2 | Macro-context noun-phrase reference target |
| `secondary_queries` | S5 | Counts toward synonym coverage |
| `supplementary_queries[]` (filtered by `micro_context_id`) | S6 | Per-section query coverage check |
| `micro_contexts[].h2_label` | S1 | Each micro context must map to exactly one H2 |
| `micro_contexts[].sub_micro_contexts[].h3_label` | S4 | Each sub-cluster must map to exactly one H3 |
| `context_terms` | S2, S5 | Callback term pool; vocabulary breadth |
| `main_entities` + related entities | S5 | Related-entity coverage check |

If any required input is missing, this checker returns `BLOCKED — missing input`.

---

## 3. Audit Rules

This checker applies nine rules. Rules S1–S6 are Supplementary-Content-specific. Rules 5–7 are universal paragraph rules reused verbatim from the First Fold reference.

### 3.1 Supplementary-Content-Specific Rules

#### Rule S1 — One H2 per Micro Context (Structural Identity)

**What it checks:** The article's H2 sub-topic sections map 1:1 to the `micro_contexts` input. Every micro context has exactly one H2; every H2 (excluding First Fold, Main Content, FAQ, Closing) corresponds to exactly one micro context.

**Pass criteria (ALL):**

- Every entry in `micro_contexts` has a matching H2 in the article.
- Every H2 in the article that is *not* a Contextual Border H2, *not* the Closing H2, *not* the FAQ H2, and *not* the Main Content H2 has a matching `micro_contexts` entry. (A Contextual Border H2 is a grouper-question heading ending with `?` matching a `contextual_borders[]` entry — audited by Module 4. The Closing H2 is the second-to-last H2 in the article — audited by Module 6. The FAQ H2 matches FAQ heading patterns — audited by Module 5. The Main Content H2 matches the overview pattern — audited by Module 2.)
- H2 heading text matches `micro_contexts[].h2_label` verbatim or with only minor paraphrase (synonym swaps, sentence-case adjustments).
- H2 order in the article matches the order of `micro_contexts` (recommended; flagged as `NEEDS_REVIEW` if out of order, not a hard fail).

**Fail criteria (ANY):**

- A micro context in the input has no corresponding H2 in the article.
- An H2 sub-topic section exists in the article with no matching micro context AND it is not a Contextual Border H2 (orphan).
- An H2 splits a single micro context across two sections.
- Two H2s in the article cover the same micro context.

**Evidence to capture:** For each micro context, the matching H2 heading (or `MISSING`). For each H2, the matching `micro_contexts[].h2_label` (or `ORPHAN`). Order of H2s vs. order of `micro_contexts`.

**Suggested rewrite:** Add the missing H2 section, or merge duplicate H2s into one, or remove the orphan H2 if its content does not warrant a new micro context (add to shared inputs first, then re-run).

---

#### Rule S2 — Macro Context Callback (Per H2 Section)

**What it checks:** Each micro-context H2 section contains at least one explicit sentence that connects the section's sub-topic back to the macro context. A floater (section with no macro callback) dilutes the page and fails this rule.

**Pass criteria (ALL):**

- The section contains at least one sentence that references one of: the canonical query (verbatim or close paraphrase), the central entity noun phrase, or the macro_context framing.
- The callback sentence is unambiguous — a reader can identify it as "this sub-topic connects to [macro topic] because…".
- The callback sentence is in body prose, not in a heading, image alt-text, or hyperlink anchor only.

**Fail criteria (ANY):**

- Section contains zero sentences referencing the canonical query, central entity, or macro_context noun phrase.
- The only macro reference is in the section's H2 heading itself (the heading doesn't count — body prose must contain the callback).
- The macro reference appears only inside a hyperlink anchor.

**Evidence to capture:** Quote the callback sentence and identify which macro reference it contains (canonical query / central entity / macro_context noun phrase). If missing, mark `MISSING — section is a floater`.

**Suggested rewrite template:** Add a short sentence in the section's opening or closing paragraph that frames the sub-topic against the macro:

> *"When you're choosing the cheapest way to send a package, weight is the single biggest cost lever — most carriers price every label by it."*

The sentence must include a macro reference; otherwise the section reads as standalone content.

---

#### Rule S3 — Cross-Page Internal Link Discipline

**What it checks:** Each micro-context H2 section contains cross-page internal links to other spoke articles on adjacent topics. Within-page H2-to-H2 jump links are out of scope here — those belong to the Contextual Border module (Module 4).

**Pass criteria (ALL):**

- The section contains at least 1 cross-page internal link.
- The section contains no more than 5 cross-page internal links (above this, the section reads as a link dump and dilutes information).
- Every link's anchor text is descriptive — names the topic of the target page. Not `"click here"`, `"this guide"`, `"more info"`, `"read here"`, `"learn more"`.
- Every link's target is a page whose own canonical query is a related (adjacent) topic to this page's macro context. Detailed classification logic for "adjacent" will be added to the shared inputs reference in a later revision; until then, this rule operates on the user's manual judgment plus a basic relatedness heuristic.
- Within-page jump links to other H2s within this same article are not counted toward this rule (and are not penalized either — they're audited by Module 4).

**Fail criteria (ANY):**

- Section has zero cross-page internal links.
- Section has 6+ cross-page internal links (flagged as `NEEDS_REVIEW` — possible link dump).
- A link anchor is one of the banned generic phrases.
- A link targets a page that is clearly off-topic from the macro context.

**Evidence to capture:** List of internal links in the section with `{ anchor_text, target_url, link_type: cross_page | within_page, target_canonical_query }`. Flag any failure cases with their reason.

**Suggested rewrite:**

- If link count is 0, add a link to a related spoke article using descriptive anchor text.
- If a banned anchor phrase is present, rewrite the anchor to name the target topic.
- If a link is off-topic, either remove it or replace with a related-topic alternative.

**Cross-reference to common rules.** The anchor-text discipline (no *"click here"* / *"read more"* / etc.) is the canonical Rule LL1 in `para-checker-common-rules-reference.md` §9.1 — including the full auto-flag list. The "small number of well-chosen links" principle is Rule LL2 in §9.2. Module S3's contribution on top of those common rules is the cross-page-only constraint plus the 1–5 link count for Supplementary sections.

---

#### Rule S4 — H3 Sub-Cluster Coverage

**What it checks:** When a micro context has `sub_micro_contexts` defined in the shared inputs, each sub-cluster has exactly one H3 in the matching H2 section. When `sub_micro_contexts` is empty, no H3s appear in the section.

**Pass criteria (ALL):**

- For each `sub_micro_contexts[]` entry, an H3 with matching label exists in the section.
- Every H3 in the section corresponds to a `sub_micro_contexts` entry (no orphan H3s).
- H3 order matches `sub_micro_contexts` order (recommended; flagged if out of order).
- For flat micro contexts (empty `sub_micro_contexts`), the section contains zero H3 headings — it is a single flat block.

**Fail criteria (ANY):**

- A `sub_micro_contexts` entry has no matching H3 in the section.
- An H3 exists in the section with no matching `sub_micro_contexts` entry.
- A flat micro context (no `sub_micro_contexts` in input) contains H3 sub-headings.
- An H4 appears anywhere in the section (Supplementary Content is two-level — H2 + optional H3, no deeper).

**Evidence to capture:** For each sub-cluster, matching H3 heading (or `MISSING`). For each H3 in the section, matching `sub_micro_contexts` entry (or `ORPHAN`). Presence of any H4+ headings.

**Suggested rewrite:** Add the missing H3 with its assigned supplementary queries' content beneath it; or remove the orphan H3 and roll its content into the parent micro-context flow; or update the shared inputs to add the missing `sub_micro_contexts` entry first.

---

#### Rule S5 — Lexical Breadth (Coverage + Diversity)

**What it checks:** Supplementary Content is where lexical semantics does its widest work. Two checks: a **coverage** check on synonyms and related entities, and a **diversity** check on vocabulary repetition (Type-Token Ratio).

##### S5a — Synonym & Related-Entity Coverage (per H2)

**Pass criteria (ALL):**

- The section uses **at least 2 distinct synonyms or paraphrases** of the canonical query. Sources counted: `secondary_queries`, derived paraphrases of `canonical_query`, and verb/adjective synonyms of the canonical query (e.g., for "cheapest way to send" — "least expensive", "low-cost option", "most affordable route").
- The section references **at least 3 related entities** beyond those in `main_entities` that already appeared in Main Content. Related entities include product variants, sub-brands, specific tools, regulatory references, or named methodologies relevant to the sub-topic.

**Fail criteria (ANY):**

- Fewer than 2 distinct canonical-query synonyms in the section.
- Fewer than 3 related entities in the section.
- All synonyms cluster in one paragraph instead of being distributed.

**Evidence to capture:** List of canonical-query synonyms found with host sentences. List of related entities found with host sentences. Mark which were drawn from `secondary_queries` vs. newly introduced.

##### S5b — Vocabulary Diversity (Type-Token Ratio)

**Pass criteria:** Moving-Average Type-Token Ratio (MATTR), 100-word window, computed across the section's body prose (excluding headings and link anchors), is **≥ 0.45**.

**Fail criteria:** MATTR < 0.45 — section reads as lexically monotonous; same nouns and verbs are recycled too tightly.

**Implementation note.** Use MATTR rather than plain TTR — plain TTR drops as section length grows, so it cannot be compared across sections of different lengths. MATTR with a 100-word window normalizes for length. If MATTR isn't computable (section < 100 words), report `N/A — section too short`.

**Evidence to capture:** Computed MATTR value, section word count, top 10 repeated content-words (stopwords excluded) so the editor can spot the offending repetition.

**Suggested rewrite (for S5 failures):** Replace 2–3 repeated content words per paragraph with synonyms or paraphrases. Introduce missing related entities by naming a specific product/service/methodology that contextually fits.

**Cross-reference to common rules.** The lexical-breadth principle — synonyms, hypernyms, hyponyms, holonyms, meronyms used to broaden coverage without stuffing — lives in `para-checker-common-rules-reference.md` §5.3. Module S5a's contribution on top of that principle is the quantitative threshold (≥ 2 canonical-query synonyms, ≥ 3 related entities per H2 section). S5b's MATTR check (≥ 0.45) is the diversity-side companion to the qualitative coverage check.

---

#### Rule S6 — Supplementary Query Coverage

**What it checks:** Every supplementary query assigned to a given micro context (by `micro_context_id`) is answered within that H2 section. If the supplementary query has a `sub_micro_context_id`, its answer should sit under the matching H3.

**Pass criteria (ALL):**

- Every `supplementary_queries[]` entry with `micro_context_id` = this section's ID has its answer present in the section.
- Queries with a `sub_micro_context_id` have their answer under the matching H3 (not in a sibling H3 or in the H2's intro prose).
- The answer is identifiable — a reader could lift the relevant sentence/paragraph and treat it as an answer to that supplementary query.

**Fail criteria (ANY):**

- A supplementary query assigned to this section has no answer in the section.
- A query's answer sits under the wrong H3 sub-cluster.
- The answer requires the reader to mentally combine content from multiple paragraphs without it being explicitly stated.

**Evidence to capture:** For each supplementary query in this section's bucket: matching answer paragraph (quoted) or `MISSING`. Note misplaced answers (correct content, wrong H3).

**Suggested rewrite:** Add a sentence or short paragraph answering the missing query. If an answer is misplaced, move it under the correct H3.

---

### 3.2 Universal Paragraph Rules (Reused from Common Rules Reference)

Each Supplementary Content section is also audited against the three universal paragraph-craft rules defined in `para-checker-common-rules-reference.md` §2. They are reused verbatim — same pass/fail criteria, same evidence requirements, same suggested rewrites.

- **Rule 5 — Topic Sentence Carries Information.**
- **Rule 6 — One Paragraph = One Sub-Idea (Atomicity).**
- **Rule 7 — Paragraph Length Scales with Information Density.**

These rules apply to every paragraph in every Supplementary Content section. The aggregate roll-up reports a section-level FAIL if any paragraph in that section fails any universal rule.

---

## 4. Output Contract (returned to the main skill)

The output is structured as **per-H2 results** (one entry per micro-context section) plus an **aggregate roll-up** across all supplementary sections.

```json
{
  "per_micro_context": [
    {
      "micro_context_id": "weight",
      "h2_label": "Cheapest Way to Ship a Package Based on Weight",
      "h2_position_in_article": 3,
      "rule_s1_structural_identity": {
        "verdict": "PASS | FAIL | NEEDS_REVIEW",
        "evidence": "<H2 heading matches input>",
        "details": {
          "input_h2_label": "Cheapest Way to Ship a Package Based on Weight",
          "actual_h2_heading": "Cheapest Way to Ship a Package by Weight",
          "label_match_type": "verbatim | paraphrase | mismatch"
        }
      },
      "rule_s2_macro_callback": {
        "verdict": "PASS | FAIL",
        "evidence": "<quoted callback sentence>",
        "details": {
          "callback_type": "canonical_query | central_entity | macro_context",
          "callback_paragraph_index": 1
        }
      },
      "rule_s3_internal_links": {
        "verdict": "PASS | FAIL | NEEDS_REVIEW",
        "details": {
          "links_count": 2,
          "links": [ { "anchor": "...", "target_url": "...", "target_canonical_query": "...", "link_type": "cross_page" } ],
          "violations": [ { "anchor": "click here", "reason": "banned generic anchor" } ]
        }
      },
      "rule_s4_h3_coverage": {
        "verdict": "PASS | FAIL",
        "details": {
          "input_sub_micro_contexts": ["light", "medium", "heavy"],
          "matched_h3s": ["Light packages (≤5 lb)", "Medium packages (6–20 lb)", "Heavy packages (20+ lb)"],
          "missing": [],
          "orphans": []
        }
      },
      "rule_s5_lexical_breadth": {
        "verdict": "PASS | FAIL",
        "details": {
          "s5a_synonym_count": 3,
          "s5a_related_entity_count": 4,
          "s5b_mattr": 0.51,
          "top_repeated_words": ["package", "shipping", "weight", "carrier", "rate"]
        }
      },
      "rule_s6_supplementary_query_coverage": {
        "verdict": "PASS | FAIL",
        "details": {
          "queries_assigned": 4,
          "queries_answered": 4,
          "missing": [],
          "misplaced": []
        }
      },
      "rule_5_topic_sentence":  { "...": "per-paragraph array" },
      "rule_6_atomicity":       { "...": "per-paragraph array" },
      "rule_7_length_density":  { "...": "per-paragraph array" },
      "h2_verdict": "PASS | FAIL | NEEDS_REVIEW"
    }
  ],
  "aggregate": {
    "sections_audited": 4,
    "sections_passed": 3,
    "sections_failed": 1,
    "rule_s1_pass_rate": "4/4",
    "rule_s2_pass_rate": "3/4",
    "rule_s3_pass_rate": "4/4",
    "rule_s4_pass_rate": "4/4",
    "rule_s5_pass_rate": "3/4",
    "rule_s6_pass_rate": "4/4",
    "universal_rules_pass_rate": "4/4"
  },
  "overall_verdict": "PASS | FAIL",
  "manual_checklist": [ "<item>", "..." ]
}
```

The `overall_verdict` is `FAIL` if any section fails any rule. The per-H2 results give editors the exact section to fix.

---

## 5. Manual Checklist (human-facing, final sign-off)

After running the nine rules across every supplementary section, the main skill must render this checklist below the structured output. The reviewer initials each item before publish.

- [ ] Every micro context in the shared inputs has its own H2 section in the article.
- [ ] No H2 sub-topic section exists in the article without a matching micro-context input.
- [ ] H2 headings match the input labels verbatim or with only minor paraphrase.
- [ ] H2 order in the article matches the order in the shared inputs.
- [ ] Each micro-context section contains at least one explicit callback to the macro context.
- [ ] Each section contains 1–5 cross-page internal links to other spoke articles.
- [ ] All internal-link anchors are descriptive (not "click here", "this guide", "learn more").
- [ ] Cross-page links target pages adjacent to the macro context.
- [ ] Each section has the correct H3 structure — one H3 per sub-cluster, no orphan H3s, no H3s on flat sections, no H4+ anywhere.
- [ ] Each section uses ≥2 canonical-query synonyms and ≥3 related entities.
- [ ] MATTR (vocabulary diversity) is ≥ 0.45 in every section.
- [ ] Every supplementary query in the inputs is answered in its assigned section (and under its assigned H3 where applicable).
- [ ] Every paragraph opens with an informative topic sentence (universal Rule 5).
- [ ] Every paragraph develops exactly one sub-idea (universal Rule 6).
- [ ] Paragraph lengths follow *as short as possible, as long as necessary* (universal Rule 7).

---

## 6. How the Main Skill Should Call This Reference

1. **Identify all Supplementary Content sections** — every H2 in the article excluding the Main Content H2 (Module 2), any Contextual Border H2 (grouper-question form matching `contextual_borders[]` — Module 4), the Closing H2 (second-to-last H2 — Module 6), and the FAQ H2 (last H2 — Module 5). Each remaining H2 (and its body until the next H2) is one Supplementary Content section.
2. **Match each H2 to a `micro_contexts` input** — if a match fails (Rule S1), record it and continue auditing other sections; do not short-circuit the whole module.
3. **Resolve inputs** — fetch `central_entity`, `secondary_queries`, `supplementary_queries`, `micro_contexts`, `context_terms`, `main_entities`, plus any related-entity set from the shared inputs reference. If any required input is missing, return `BLOCKED`.
4. **For each Supplementary Content section, in article order:**
   a. Tokenize into paragraphs and sentences.
   b. Apply Rules S1 → S2 → S3 → S4 → S5 (S5a then S5b) → S6.
   c. Apply universal Rules 5, 6, 7 to every paragraph.
   d. Build the per-H2 result object.
5. **Aggregate** — compute pass rates across sections for every rule; set `overall_verdict` to FAIL if any section fails any rule.
6. **Build output** — emit the output contract object (`per_micro_context[]` + `aggregate` + `overall_verdict`), then append the manual checklist.

---

## 7. Anti-Pattern Quick Reference

Any match auto-flags with the listed verdict.

| Pattern detected in Supplementary Content | Rule violated | Verdict |
|---|---|---|
| Micro context in input has no matching H2 in the article | S1 | FAIL |
| H2 sub-topic exists in article with no matching micro-context input | S1 | FAIL |
| Two H2s cover the same micro context | S1 | FAIL |
| H2 heading bears no resemblance to the input label | S1 | FAIL |
| H2 order in article differs from input order | S1 | NEEDS_REVIEW |
| Section contains zero macro callbacks (floater) | S2 | FAIL |
| Only macro reference is in the H2 heading, not in body prose | S2 | FAIL |
| Section has zero cross-page internal links | S3 | FAIL |
| Section has 6+ cross-page internal links | S3 | NEEDS_REVIEW |
| Link anchor is "click here" / "this guide" / "learn more" / "read here" | S3 | FAIL |
| Cross-page link targets an off-topic page | S3 | FAIL |
| Sub-cluster in input has no matching H3 in section | S4 | FAIL |
| Section has an orphan H3 (no matching sub-cluster) | S4 | FAIL |
| Flat micro context has unexpected H3 sub-headings | S4 | FAIL |
| H4 (or deeper) heading anywhere in the section | S4 | FAIL |
| Fewer than 2 canonical-query synonyms in section | S5a | FAIL |
| Fewer than 3 related entities in section | S5a | FAIL |
| MATTR < 0.45 | S5b | FAIL |
| Supplementary query assigned to this section has no answer | S6 | FAIL |
| Supplementary query answered under the wrong H3 | S6 | FAIL |
| Topic sentence is *"There are several…"* / *"Many factors…"* | Rule 5 | FAIL |
| Paragraph joins two claims with *"Also"* / *"Plus"* | Rule 6 | FAIL |
| Removable filler sentence | Rule 7 | FAIL |

---

## 8. Suite Context

This is Module 3 of the `para-checker` skill.

| # | Module | Reference file | Role |
|---|---|---|---|
| 1 | First Fold | `para-checker-first-fold-reference.md` | Above-the-fold initial contact |
| 2 | Main Content | `para-checker-main-content-reference.md` | The macro context — summary-level treatment |
| 3 | **Supplementary Content** | `para-checker-supplementary-content-reference.md` (this file) | The micro contexts — sub-topic H2s + their H3s |
| 4 | Contextual Border | `para-checker-contextual-border-reference.md` | Transition queries at section seams (within-page) |
| 5 | FAQ Section | `para-checker-faq-reference.md` | Extractive Q&A, schema readiness |
| 6 | Closing | `para-checker-closing-reference.md` | Summary, CTA, no new information |

| Shared references | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy and topical-coverage inputs every module above consumes |
| `para-checker-common-rules-reference.md` | Defines cross-module behavior every module applies — universal rules 5/6/7, the 40-word extractive-answer pattern, heading hierarchy |

**Cross-module separation of concerns.**

- **Supplementary Content (this module)** audits the body of each micro-context H2 — what goes inside the section.
- **Contextual Border (Module 4)** audits the transitions *between* sections — the section seams. Within-page H2-to-H2 jump links and bridging sentences are Module 4's responsibility, not this one's.
- **Main Content (Module 2)** audits the summary-level macro section that comes before all Supplementary Content sections.

**Internal-link target classification.** Rule S3 currently uses a light heuristic for what counts as a "related adjacent topic." The detailed classification rules (how to determine whether a linked page is a valid spoke target for this page's macro context) will be added to the shared inputs reference in a later revision. Until then, Rule S3 operates on the user's judgment plus the basic anchor-text discipline and link-count thresholds defined above.

**Universal-rule inheritance.** Rules 5, 6, 7 are reused verbatim from `para-checker-common-rules-reference.md` §2 — same pass/fail criteria, same anti-patterns. If the universal rules ever change, they change in one place (the common rules reference).
