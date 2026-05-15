# Para Checker — Closing

> **Reference file · Module 6 of the Para Checker suite**
> Parent skill: `para-checker`
> This module: `para-checker-closing`
> Consumed by: main blog audit skill

---

## 1. Purpose

This reference defines the audit rules the main blog audit skill must apply to the article's **Closing section** — a short, terminal summary that restates the canonical answer in rephrased form. The Closing section sits as the H2 **immediately before the FAQ section** (or as the last H2 in the article if no FAQ exists). It is strictly scoped: 1–3 sentences of summary prose, nothing else.

The Closing is not a sign-off, not a CTA target, not a place for new information. Its single job is to leave the reader with the page's canonical answer restated in fresh wording — confirming what the article delivered without adding to it and without stuffing keywords.

Five rules in total: five are Closing-specific (placement, body length, summary semantics, no keyword stuffing, strict scope). Universal paragraph rules (5, 6, 7) are also applied to the summary sentence(s) and are reused verbatim from the Common Rules Reference.

---

## 2. Required Inputs (from `para-checker-shared-inputs-reference.md`)

Closing consumes the shared inputs object. The specific fields it depends on:

| Input key | Used by | Purpose |
|---|---|---|
| `central_entity.canonical_query` | CL3, CL4 | The summary must semantically answer this query; the audit checks the canonical query is not stuffed |
| `central_entity.macro_context` | CL3 | Backup target for the semantic-answer check if `canonical_query` alone is too narrow |
| `secondary_queries[]` | CL4 | Counts toward the stuffing check — back-to-back variants of these are stuffing |
| `micro_contexts[]` | CL1 | Used to identify which preceding H2s are Supplementary Content (so Closing can be located positionally) |

If `canonical_query` is missing, return `BLOCKED — missing input` — the audit cannot verify the summary's semantic target without it.

---

## 3. Audit Rules

This checker applies five Closing-specific rules plus the three universal paragraph rules reused verbatim from the Common Rules Reference.

### 3.1 Closing-Specific Rules

#### Rule CL1 — Section Placement (Last H2 Before FAQ)

**What it checks:** The Closing section exists as an H2 positioned **immediately before the FAQ section**. If no FAQ section exists in the article, the Closing is the last H2 of the article overall.

**Identification logic:**

1. Locate the FAQ H2 (per Module 5 Rule F1 — recognized FAQ heading patterns).
2. The H2 immediately preceding the FAQ H2 is the Closing — provided it is **not** a Supplementary Content H2 (does not match a `micro_contexts[]` entry) and **not** a Contextual Border H2 (does not end with `?` matching a `contextual_borders[]` entry).
3. If no FAQ H2 exists, the last H2 in the article (after Supplementary Content and any Contextual Borders) is the Closing.

**Pass criteria (ALL):**

- An H2 sits immediately before the FAQ H2 (or as the last H2 of the article if no FAQ).
- That H2 is **not** a Supplementary Content H2 — it does not match any `micro_contexts[].h2_label`.
- That H2 is **not** a Contextual Border H2 — its heading does not end with `?`.
- That H2's body sits between this H2 and the next H2 (or end of article).
- Heading text is informative — typically one of *"Conclusion"*, *"Summary"*, *"Final Thoughts"*, *"Closing"*, *"In Summary"*, *"Wrap-Up"*, *"Key Takeaways"*, *"Bottom Line"*, or close variant. Heading text is **not strictly audited** — identification is position-based — but generic clickbait headings (*"You'll Never Guess…"*, *"The Big Reveal"*) flag as `NEEDS_REVIEW`.

**Fail criteria (ANY):**

- No H2 sits between the last Supplementary Content section (or its Contextual Border) and the FAQ H2.
- The H2 in that position is a Supplementary Content H2 (it matches a `micro_contexts[]` entry) — no separate Closing exists.
- The H2 in that position is a Contextual Border (grouper question) — Closing should not be expressed as a question.
- The H2 exists but its body is empty (no paragraphs).

**Evidence to capture:** Position of the Closing H2 in the article (which H2 number), the preceding H2's identity (Supplementary / Contextual Border / Main Content), the following H2's identity (FAQ / none / other).

**Suggested rewrite:** Add a Closing H2 with a 1–3 sentence summary between the last Supplementary section and FAQ. If a section currently in that position is a Supplementary H2, either relocate it or add a separate Closing.

---

#### Rule CL2 — Body Length (1–3 Sentences)

**What it checks:** The Closing body contains between 1 and 3 sentences. No word cap is imposed — the universal Rule 7 (length-vs-density) governs sentence-level length.

**Pass criteria (ALL):**

- Sentence count: 1, 2, or 3.
- All sentences are in a single paragraph (no paragraph break inside the Closing body).
- Each sentence carries information (passes universal Rule 5 — topic sentence informativeness).

**Fail criteria (ANY):**

- Zero sentences — the H2 has no body content. Hard `FAIL`.
- 4 or more sentences — flagged as `NEEDS_REVIEW` (possible scope creep into elaboration; Closing should be terminal, not exhaustive).
- Multiple paragraphs in the Closing body.

**Evidence to capture:** Sentence count, paragraph count, each sentence quoted in order.

**Suggested rewrite:** If Closing is empty, write a 1–3 sentence summary using the Rule CL3 semantic target. If Closing exceeds 3 sentences, trim to the strongest 1–3 — the ones that most cleanly restate the canonical answer. Move any elaborative content into a sub-topic section earlier in the article.

---

#### Rule CL3 — Summary Semantics (Rephrased Canonical Answer)

**What it checks:** The Closing body restates **the answer to the canonical query** in rephrased form. The summary must semantically convey what the page concluded — the answer a reader gets after reading the article — without using the canonical query verbatim.

**Pass criteria (ALL):**

- The summary semantically answers the canonical query. A reader who reads *only* the Closing sentence(s) should understand what the page's main answer was.
- The phrasing is **rephrased** — the summary does not duplicate the First Fold's definition sentence or the First Fold 40-word extractive answer verbatim. It restates the same idea in fresh words.
- The summary maintains continuity with the article's macro context — the topic of the summary matches the canonical query's topic (not a tangent, not a side-claim).

**Fail criteria (ANY):**

- The summary does not semantically answer the canonical query — it's about a different topic or a peripheral point.
- The summary is a verbatim copy of the First Fold definition or 40-word answer (failure of "rephrased" requirement).
- The summary is purely meta (*"In this article we covered…"*) without any actual answer content — that's a Rule 5 failure too.

**Evidence to capture:** Quoted summary sentence(s). Semantic similarity score to canonical query / macro context (Yes / Partial / No). Verbatim-overlap check against First Fold definition and First Fold 40-word answer (must be < 80% lexical overlap to count as "rephrased").

**Suggested rewrite:** Use the canonical query's intent as the target. For *"what is the cheapest way to send a package"* → *"The cheapest option depends on weight and carrier — USPS Ground Advantage typically wins under 5 lb; UPS Ground often wins above 20 lb."*. Same answer; different wording from the First Fold block.

---

#### Rule CL4 — No Keyword Stuffing

**What it checks:** The summary does not stuff keywords. The canonical query (and its variants) appears naturally — at most once, in natural sentence flow.

**Pass criteria (ALL):**

- The canonical query (verbatim or close variant) appears **at most once** in the Closing body.
- No back-to-back variants — *"the cheapest, least expensive, most inexpensive way…"* fails.
- Secondary queries (`secondary_queries[]`) are not piled into a single sentence; if a secondary appears, it appears once and reads naturally.
- The summary reads as natural prose — a human reader would not flag it as keyword-stuffed.

**Fail criteria (ANY):**

- Canonical query appears 2+ times in the Closing body.
- Two or more secondary-query variants appear back-to-back in a single sentence.
- The summary contains a comma-separated list of synonyms (*"the cheapest, low-cost, inexpensive option"*).
- Combined canonical + secondary mentions exceed 3 across all Closing sentences.

**Evidence to capture:** Count of canonical-query mentions. List of secondary-query mentions with host sentences. Combined mention count.

**Suggested rewrite:** Replace duplicate canonical-query mentions with pronouns or rephrasings. Replace synonym lists with a single chosen variant. Aim for one clean mention; the article's body has already done the keyword work.

---

#### Rule CL5 — Strict Scope (Summary Only — Nothing Else)

**What it checks:** The Closing section contains **only the summary sentence(s)** — nothing else. No CTAs, no buttons, no callouts, no sign-offs, no related-posts blocks, no images, no lists, no quotes, no embeds.

**Pass criteria (ALL):**

- The Closing body is pure prose — 1–3 sentences in a single paragraph.
- No HTML elements other than `<p>` (and inline elements within: `<strong>`, `<em>`, link if absolutely needed though typically zero).
- No CTA-style content — *"Try our service free for 30 days"*, *"Sign up below"*, *"Get a quote"* all fail.
- No author sign-off (*"— John Doe"*, *"Happy shipping!"*).
- No share / social-media widget.
- No related-posts callout or "you might also like" block.
- Internal links: **zero**. The Closing must stand alone without redirecting the reader.

**Fail criteria (ANY):**

- Any of the disallowed elements above are present in the Closing.
- The Closing contains a hyperlink of any kind.
- The Closing contains a list (ordered or unordered).
- The Closing contains an image, video, or embed.

**Evidence to capture:** List of any non-prose elements detected in the Closing body. List of any links found with their anchors. Confirmation that the body is a single paragraph.

**Suggested rewrite:** Remove every non-prose element. If a CTA is needed, place it OUTSIDE the Closing section (e.g., in the article's footer template, the sidebar, or a dedicated banner). The Closing is for the reader to leave with the page's answer — nothing else.

---

### 3.2 Universal Paragraph Rules (Reused from Common Rules Reference)

The Closing body's sentence(s) are also audited against the three universal paragraph-craft rules defined in `para-checker-common-rules-reference.md` §2. They are reused verbatim.

- **Rule 5 — Topic Sentence Carries Information.** The first sentence of the Closing must be informative (the rephrased canonical answer), not rhetoric, transition, filler, or meta-narration (*"In this article we covered…"* fails).
- **Rule 6 — One Paragraph = One Sub-Idea (Atomicity).** The Closing paragraph develops exactly one sub-idea — the page's main answer. No two-triple paragraphs.
- **Rule 7 — Paragraph Length Scales with Information Density.** Within the 1–3 sentence band imposed by Rule CL2, length is governed by *as short as possible, as long as necessary*. No filler clauses.

---

## 4. Output Contract (returned to the main skill)

```json
{
  "rule_cl1_section_placement": {
    "verdict": "PASS | FAIL | NEEDS_REVIEW",
    "evidence": "<H2 heading and position>",
    "details": {
      "closing_h2_heading": "Bottom Line",
      "closing_h2_position_in_article": 9,
      "preceding_h2_type": "supplementary | contextual_border | main_content",
      "following_h2_type": "faq | none",
      "heading_matches_recognized_pattern": true
    },
    "suggested_rewrite": "<rewrite or null>",
    "manual_check_note": "<note if NEEDS_REVIEW, else null>"
  },
  "rule_cl2_body_length": {
    "verdict": "PASS | FAIL | NEEDS_REVIEW",
    "details": {
      "sentence_count": 2,
      "paragraph_count": 1
    }
  },
  "rule_cl3_summary_semantics": {
    "verdict": "PASS | FAIL",
    "evidence": "<quoted summary>",
    "details": {
      "answers_canonical_query": "yes | partial | no",
      "verbatim_overlap_with_first_fold_definition": 0.12,
      "verbatim_overlap_with_first_fold_40_word_answer": 0.18,
      "is_rephrased": true
    }
  },
  "rule_cl4_no_keyword_stuffing": {
    "verdict": "PASS | FAIL",
    "details": {
      "canonical_query_mentions": 1,
      "secondary_query_mentions": [],
      "back_to_back_variants_found": false,
      "combined_mention_count": 1
    }
  },
  "rule_cl5_strict_scope": {
    "verdict": "PASS | FAIL",
    "details": {
      "disallowed_elements_found": [],
      "links_found": 0,
      "is_pure_prose": true,
      "is_single_paragraph": true
    }
  },
  "rule_5_topic_sentence":  { "...": "single-paragraph result" },
  "rule_6_atomicity":       { "...": "single-paragraph result" },
  "rule_7_length_density":  { "...": "single-paragraph result" },
  "overall_verdict": "PASS | FAIL",
  "manual_checklist": [ "<item>", "..." ]
}
```

The `overall_verdict` is `FAIL` if any Closing-specific rule fails or if any universal rule fails on the Closing paragraph.

---

## 5. Manual Checklist (human-facing, final sign-off)

After running the five rules, the main skill must render this checklist below the structured output. The reviewer initials each item before publish.

- [ ] Closing exists as an H2 immediately before the FAQ section (or as the last H2 if no FAQ).
- [ ] The Closing H2 is not a Supplementary Content section, not a Contextual Border.
- [ ] Closing body contains 1–3 sentences in a single paragraph.
- [ ] The summary semantically answers the canonical query.
- [ ] The summary is rephrased — not a verbatim copy of the First Fold definition or 40-word answer.
- [ ] Canonical query appears at most once in the Closing.
- [ ] No back-to-back synonym lists or stuffed secondary queries.
- [ ] Closing contains no CTAs, sign-offs, share widgets, related-posts callouts, lists, images, or embeds.
- [ ] Closing contains no hyperlinks.
- [ ] First sentence is informative — answers the canonical query directly (universal Rule 5).
- [ ] Closing paragraph develops one sub-idea (universal Rule 6).
- [ ] Sentence lengths follow *as short as possible, as long as necessary* (universal Rule 7).

---

## 6. How the Main Skill Should Call This Reference

1. **Resolve inputs** — fetch `central_entity`, `secondary_queries`, `micro_contexts`, `contextual_borders` from the shared inputs reference. If `canonical_query` is missing, return `BLOCKED — missing input`.
2. **Locate the Closing H2** — identify the FAQ H2 (per Module 5 Rule F1). The H2 immediately before it is the Closing candidate. If no FAQ exists, the last H2 of the article is the Closing candidate.
3. **Disambiguate** — verify the candidate H2 is not a Supplementary H2 (matching a `micro_contexts[]` entry) and not a Contextual Border (grouper-question form). If the candidate fails either check, Rule CL1 fails — no valid Closing exists.
4. **Tokenize** — extract the body paragraph(s) of the Closing section.
5. **Apply Rules CL1 → CL2 → CL3 → CL4 → CL5** in order.
6. **Apply universal Rules 5, 6, 7** to the Closing paragraph.
7. **Build output** — emit the output contract object, then append the manual checklist.

---

## 7. Anti-Pattern Quick Reference

Any match auto-flags with the listed verdict.

| Pattern detected in Closing | Rule violated | Verdict |
|---|---|---|
| No H2 between last Supplementary and FAQ | CL1 | FAIL |
| H2 in Closing position is a Supplementary section (matches `micro_contexts[]`) | CL1 | FAIL |
| H2 in Closing position is a Contextual Border (grouper question) | CL1 | FAIL |
| Closing H2 exists but has no body paragraphs | CL1 | FAIL |
| Closing heading is clickbait (*"You'll Never Guess…"*) | CL1 | NEEDS_REVIEW |
| Closing body has 0 sentences | CL2 | FAIL |
| Closing body has 4+ sentences | CL2 | NEEDS_REVIEW |
| Closing body has multiple paragraphs | CL2 | FAIL |
| Summary doesn't answer the canonical query | CL3 | FAIL |
| Summary is verbatim copy of First Fold definition or 40-word answer | CL3 | FAIL |
| Summary is pure meta (*"In this article we covered…"*) with no answer content | CL3 / Rule 5 | FAIL |
| Canonical query mentioned 2+ times in Closing | CL4 | FAIL |
| Back-to-back synonyms / variants in one sentence | CL4 | FAIL |
| Comma-separated synonym list in summary | CL4 | FAIL |
| Combined canonical + secondary mentions exceed 3 | CL4 | FAIL |
| Closing contains a CTA (*"Try our service free"*, *"Sign up"*, *"Get a quote"*) | CL5 | FAIL |
| Closing contains an author sign-off (*"— John Doe"*, *"Happy shipping!"*) | CL5 | FAIL |
| Closing contains a share widget or related-posts callout | CL5 | FAIL |
| Closing contains a hyperlink | CL5 | FAIL |
| Closing contains a list, image, video, or embed | CL5 | FAIL |
| First sentence is rhetorical / filler topic sentence | Rule 5 | FAIL |
| Closing paragraph develops two sub-ideas | Rule 6 | FAIL |
| Sentence contains removable filler | Rule 7 | FAIL |

---

## 8. Suite Context

This is Module 6 of the `para-checker` skill — the final audit module. The Closing section is the **second-to-last H2** in the article structure (FAQ is the last H2).

| # | Module | Reference file | Role | Article position |
|---|---|---|---|---|
| 1 | First Fold | `para-checker-first-fold-reference.md` | Above-the-fold initial contact | 1st (after H1, before first H2) |
| 2 | Main Content | `para-checker-main-content-reference.md` | The macro context — summary-level treatment | 1st H2 |
| 3 | Supplementary Content | `para-checker-supplementary-content-reference.md` | The micro contexts — sub-topic H2s + H3s | H2s after Main Content |
| 4 | Contextual Border | `para-checker-contextual-border-reference.md` | Transitional grouper-question H2s | Between Supplementary H2s |
| 6 | **Closing** | `para-checker-closing-reference.md` (this file) | Short rephrased summary of the canonical answer | **Second-to-last H2 (before FAQ)** |
| 5 | FAQ | `para-checker-faq-reference.md` | Residual queries surfaced as H3 + 40-word answers | **Last H2 (after Closing)** |

| Shared references | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy and topical-coverage inputs every module consumes |
| `para-checker-common-rules-reference.md` | Defines cross-module behavior every module applies — universal rules 5/6/7, sentence/word rules, EAV principle, heading hierarchy, 40-word pattern, link discipline |

**Cross-module separation of concerns.**

- **Closing (this module)** is the article's terminal summary — pure prose, no extras.
- **FAQ (Module 5)** follows Closing and surfaces residual queries that didn't fit upstream. FAQ is genuinely the last H2.
- **Supplementary Content (Module 3)** owns the micro-context H2s; Module 3's Rule S1 excludes Closing and FAQ H2s from its orphan-H2 check.

**Universal-rule inheritance.** Rules 5, 6, 7 are reused verbatim from `para-checker-common-rules-reference.md` §2.

**Article structure now finalized.**

```
H1 (canonical-query title)
   First Fold body (no H2 inside)
H2: Main Content
H2: Supplementary Content #1
   (optional H2: Contextual Border)
H2: Supplementary Content #2
   ...
   (optional H2: Contextual Border)
H2: Supplementary Content #N
H2: Closing
H2: FAQ
   H3: Q1
   H3: Q2
   ...
```
