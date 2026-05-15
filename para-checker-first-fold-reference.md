# Para Checker — First Fold Content

> **Reference file · Module 1 of the Para Checker suite**
> Parent skill: `para-checker`
> This module: `para-checker-first-fold`
> Consumed by: main blog audit skill

---

## 1. Purpose

This reference defines the deterministic audit rules the main blog audit skill must apply to the **first fold** of a blog landing page — the content visible above the fold, before any scroll. The first fold is the page's relevance anchor for both search engines (featured-snippet eligibility) and humans (the decide-to-stay moment).

Seven rules in total: four govern the first fold's structural role (definition placement, snippet candidacy, opener semantics, query placement), three govern paragraph craft itself (topic sentences, atomicity, length-vs-density). The three paragraph-craft rules are universal — every later module of the suite reuses them verbatim.

The output of this checker is (a) a per-rule verdict with evidence, (b) suggested rewrites where the rule fails, and (c) a manual checklist the human editor must sign off on before publish.

---

## 2. Required Inputs (from sibling references)

The main skill MUST pass the following into this checker. These come from the sibling reference file that defines the central entity, canonical query, and supplementary query.

| Input key | Source reference | Example |
|---|---|---|
| `central_entity` | Central Entity reference | international shipping rates |
| `canonical_query` | Canonical Query reference | international shipping rates |
| `phrase_variations` | Canonical Query reference (1–2 items) | international shipping costs; global shipping rates |
| `dominant_intent` | Supplementary Query reference | Compare and calculate international shipping rates |

If any required input is missing, this checker returns: `BLOCKED — missing input`. Do not attempt the audit without all four inputs resolved.

---

## 3. Audit Rules

This checker applies seven rules. Rules 1–4 are specific to the first fold (definition placement, snippet candidacy, opener semantics, query placement). Rules 5–7 are universal paragraph rules that every module of the Para Checker suite reuses — they govern paragraph craft regardless of which section is being audited.

### 3.1 First-Fold-Specific Rules

#### Rule 1 — Central Entity Definition Sentence

**What it checks:** The very first sentence of the body must be a one-sentence definition of the central entity AND it must contain the canonical query (verbatim or a tight grammatical variant).

**Pass criteria (ALL):**

- The sentence is structurally a definition (pattern: `[entity] is/are/refers to [definition]`).
- It mentions the central entity by name.
- It contains the canonical query verbatim, or with minor inflection only (singular/plural, possessive).
- It is a single sentence — terminated by one period, question mark, or exclamation mark.
- Length: 15–35 words.

**Fail criteria (ANY):**

- First sentence is a hook, question, story, stat, or anecdote rather than a definition.
- Definition omits the canonical query.
- Definition spans two or more sentences.
- Definition is overly long (>40 words) or fragmentary (<10 words).

**Evidence to capture:** Quote the first sentence verbatim. Record word count, whether the canonical query is present, and whether the structural definition pattern is satisfied.

**Suggested rewrite template:**

> `{Central Entity} is {definition that contains the canonical query}, used to {core function or benefit}.`

Example: *International shipping rates are the fees carriers charge to move a parcel from one country to another, calculated by weight, dimensions, destination, and service level.*

---

#### Rule 2 — 40-Word Extractive Answer

**What it checks:** Immediately below the definition sentence, there must be a self-contained answer to the page's dominant search intent. This is the featured-snippet candidate.

**Pattern.** This rule applies the **40-Word Extractive Answer Pattern** defined in `para-checker-common-rules-reference.md` §3. The pattern enforces: 40 words ± 10% (36–44 inclusive), stand-alone readability, no unresolved pronouns, no transitional or meta-references, single paragraph.

**First-Fold-specific overlay (on top of the pattern):**

- The answer is located in the paragraph **directly below the Rule 1 definition sentence** — no intervening H2, image, list, or callout.
- The answer directly addresses the `dominant_intent` input from shared inputs.

**Evidence to capture:** Quote the candidate answer in full. Word count. Stand-alone test result (Yes/No). Whether it answers the `dominant_intent` (Yes/Partial/No). Position relative to the definition sentence.

**Suggested rewrite:** Use the rewrite template defined in `para-checker-common-rules-reference.md` §3.3.

---

#### Rule 3 — No Rhetorical Openings (Semantic Payload Test)

**What it checks:** Every paragraph in the first fold must lead with a word that carries semantic weight relevant to the central entity or dominant intent. No greetings, no rhetorical questions, no curiosity hooks devoid of information. A skimming reader who reads only the first 3–5 words of each paragraph should already know what the page is about.

**Pass criteria (ALL):**

- First word of the first paragraph is a noun, verb, or qualifier directly tied to the central entity. Not "Have", "Are", "Do", "Imagine", "Picture", "Let's", "Welcome".
- No paragraph in the first fold ends in a question mark that exists for rhetorical effect.
- No paragraph opens with throat-clearing: "In this article", "Today", "Did you know", "If you've ever".
- Reading only the first 3–5 words of each first-fold paragraph would, on its own, suggest the page's topic.

**Fail criteria (ANY):**

- First paragraph opens with a rhetorical question.
- First paragraph opens with a greeting ("Hi", "Hello", "Welcome").
- First paragraph opens with an information-free hook ("Picture this", "Imagine", "Have you ever…").
- Any first-fold paragraph opens with a meta-reference to the article.

**Evidence to capture:** List the first 3–5 words of every paragraph in the first fold. Flag any opener that is rhetorical, empty, or meta.

**Auto-flag opener list (case-insensitive):**

- "Have you ever", "Did you know", "Imagine", "Picture", "Welcome to"
- "In this article", "Today, we", "Today we'll", "Let's"
- "Are you tired", "If you've ever", "Ever wondered"
- Any first paragraph ending with a single, standalone question mark

**Suggested rewrite approach:** Replace the rhetorical opener with the Rule 1 definition sentence. The information embedded in the rhetorical question — if there was any — can be repackaged into the Rule 2 40-word answer.

---

#### Rule 4 — Canonical Query + Phrase Variations Present Naturally

**What it checks:** The first fold must contain the canonical query and 1–2 of its most important phrase variations, used naturally inside grammatical sentences — never stuffed, enumerated, or repeated.

**Pass criteria (ALL):**

- Canonical query appears at least once in the first fold (Rule 1 typically satisfies this).
- 1–2 phrase variations from the input list appear in the first fold.
- No single variant appears more than twice in the first fold.
- Variations appear inside grammatical sentences — never as a comma-separated enumeration.
- Combined keyword density in the first fold ≤ 3% of total first-fold words.

**Fail criteria (ANY):**

- Canonical query missing from the first fold.
- Zero phrase variations present.
- Any variant repeated 3 or more times.
- Variants concatenated in a single sentence (e.g., "international shipping rates, international shipping costs, global shipping rates…").
- Combined density exceeds 3%.

**Evidence to capture:** Count of canonical query occurrences. List of variations found with their host sentence quoted. Combined density percentage.

**Suggested rewrite approach:** If variations are missing, weave one into the Rule 2 40-word answer and one into a follow-up sentence. Never list variations back-to-back.

---

### 3.2 Universal Paragraph Rules (Reused from Common Rules Reference)

Rules 5, 6, 7 are universal paragraph-craft rules that apply to every paragraph in every section the `para-checker` audits — First Fold included. Their canonical wording lives in `para-checker-common-rules-reference.md` §2.

- **Rule 5 — Topic Sentence Carries Information.** Every paragraph's first sentence must be informative (a declarative claim or definition), not a transition, rhetorical question, filler topic sentence, or meta-narration.
- **Rule 6 — One Paragraph = One Sub-Idea (Atomicity).** Every paragraph develops exactly one sub-idea. No two-triple paragraphs joined by *Also / Plus / On another note*.
- **Rule 7 — Paragraph Length Scales with Information Density.** Length is governed by *as short as possible, as long as necessary* — no filler padding, no over-splits, no uniform-cadence templating.

See `para-checker-common-rules-reference.md` §2 for full pass / fail criteria, evidence requirements, and suggested rewrites for each rule. These rules apply to every paragraph in the first fold.

---

## 4. Output Contract (returned to the main skill)

Each rule returns a structured result with the following shape. The main skill should serialize all seven into the parent audit object.

```json
{
  "rule_1_definition": {
    "verdict": "PASS | FAIL | NEEDS_REVIEW",
    "evidence": "<quoted first sentence>",
    "details": {
      "word_count": 0,
      "contains_canonical_query": true,
      "is_definition_pattern": true
    },
    "suggested_rewrite": "<rewrite or null>",
    "manual_check_note": "<note if NEEDS_REVIEW, else null>"
  },
  "rule_2_extractive_answer": { "...": "same shape" },
  "rule_3_semantic_payload":   { "...": "same shape" },
  "rule_4_query_variations":   { "...": "same shape" },
  "rule_5_topic_sentence":     { "...": "same shape, per-paragraph results array" },
  "rule_6_atomicity":          { "...": "same shape, per-paragraph results array" },
  "rule_7_length_density":     { "...": "same shape, per-paragraph results array" },
  "overall_verdict": "PASS | FAIL",
  "manual_checklist": [ "<item>", "..." ]
}
```

Rules 5–7 emit per-paragraph result arrays, not a single verdict, since they evaluate every paragraph in the section. The section-level verdict for each is `FAIL` if any paragraph fails.

---

## 5. Manual Checklist (human-facing, final sign-off)

After running the seven rules, the main skill must render this checklist below the structured output. The reviewer initials each item before publish.

- [ ] First sentence defines the central entity in one sentence and contains the canonical query.
- [ ] 40-word answer (±10%) sits directly below the definition and reads as a stand-alone snippet.
- [ ] No paragraph in the first fold opens with a rhetorical question, greeting, or empty hook.
- [ ] First words of all first-fold paragraphs carry semantic payload.
- [ ] Canonical query appears, plus 1–2 phrase variations, all natural — no stuffing, no enumerations.
- [ ] Definition + 40-word answer, lifted together, would function as a Google featured snippet.
- [ ] A skimming reader who sees only the first fold can articulate what the page is about.
- [ ] Every paragraph opens with an informative topic sentence — no transitions, rhetorical questions, filler topic sentences, or meta-narration.
- [ ] Every paragraph develops exactly one sub-idea — no two-triple paragraphs joined by "Also" / "Plus" / "On another note".
- [ ] Paragraph lengths track information density — no filler padding, no over-splits, no uniform-cadence templating.

---

## 6. How the Main Skill Should Call This Reference

1. **Identify the first fold** — everything before the first H2, or the first ~100 words if no H2 exists within 250 words.
2. **Tokenize** — split the first fold into ordered paragraphs and sentences.
3. **Resolve inputs** — fetch `central_entity`, `canonical_query`, `phrase_variations`, `dominant_intent` from the sibling reference. If any are missing, return `BLOCKED`.
4. **Apply first-fold-specific rules in order** — Rule 1 → Rule 2 → Rule 3 → Rule 4. If Rule 1 fails (no definition sentence at all), still run Rules 3 and 4, but mark Rule 2 as `N/A — UPSTREAM_BLOCKED` since position is undefined.
5. **Apply universal paragraph rules to every paragraph in the first fold** — Rule 5 (topic sentence), Rule 6 (atomicity), Rule 7 (length scales with density). These emit per-paragraph results.
6. **Build output** — emit the output contract object, then append the manual checklist.

---

## 7. Anti-Pattern Quick Reference

Any match auto-flags with the listed verdict.

| Pattern detected in first fold | Rule violated | Verdict |
|---|---|---|
| Opens with a question mark (rhetorical) | Rule 3 | FAIL |
| Opens with "Imagine", "Picture", "Welcome" | Rule 3 | FAIL |
| Opens with "In this article" / "Today, we" | Rule 3 | FAIL |
| Definition spans 2+ sentences | Rule 1 | FAIL |
| Definition omits the canonical query | Rule 1 | FAIL |
| First paragraph is a stat or story | Rule 1 | FAIL |
| 40-word answer contains "this article" / "we'll cover" | Rule 2 | FAIL |
| Answer length < 36 or > 44 words | Rule 2 | FAIL |
| Answer requires upstream context to parse | Rule 2 | FAIL |
| Same keyword appears 3+ times in first fold | Rule 4 | FAIL |
| Variations listed back-to-back in one sentence | Rule 4 | FAIL |
| First-fold keyword density > 3% | Rule 4 | FAIL |
| Topic sentence is "There are several…" / "Many factors…" | Rule 5 | FAIL |
| Paragraph opens with transition ("Furthermore", "On top of that") | Rule 5 | FAIL |
| First sentence is a rhetorical question | Rule 5 | FAIL |
| Paragraph joins two claims with "Also" / "Plus" / "That said" | Rule 6 | FAIL |
| Two triples (subject-claim-evidence) packed in one paragraph | Rule 6 | FAIL |
| Topic sentence scope ≠ closing sentence scope | Rule 6 | FAIL |
| Removable filler sentence (no information loss if cut) | Rule 7 | FAIL |
| Two adjacent short paragraphs cover the same sub-idea | Rule 7 | FAIL |
| Every paragraph hits the same 2–3 sentence template | Rule 7 | FAIL |

---

## 8. Suite Context

This is Module 1 of the `para-checker` skill. The parent skill is composed of six sibling modules, each auditing a distinct section of a blog landing page. All modules share the same input contract (sibling references) and output shape (per-rule verdict + evidence + suggested rewrite + manual checklist).

| # | Module | Reference file | Role |
|---|---|---|---|
| 1 | First Fold | `para-checker-first-fold-reference.md` | Above-the-fold initial contact (this module) |
| 2 | Main Content | `para-checker-main-content-reference.md` | The macro context — primary H2 sections developing the central entity |
| 3 | Supplementary Content | `para-checker-supplementary-content-reference.md` | The micro contexts — sub-topics, examples, edge cases |
| 4 | Contextual Border | `para-checker-contextual-border-reference.md` | Transitional and bridging content that connects macro to micro |
| 5 | FAQ Section | `para-checker-faq-reference.md` | Extractive Q&A, schema readiness |
| 6 | Closing | `para-checker-closing-reference.md` | Summary, CTA, no new information introduced |

| Shared references | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy and topical-coverage inputs every module consumes |
| `para-checker-common-rules-reference.md` | Defines cross-module behavior every module applies — universal rules 5/6/7, the 40-word extractive-answer pattern, heading hierarchy |

**Universal vs. section-specific rules.** Rules 1–4 in this module are First-Fold-specific (definition placement, snippet candidacy, opener semantics, query placement). Rules 5–7 are universal paragraph-craft rules — their canonical wording lives in `para-checker-common-rules-reference.md` §2 and every module reuses them by reference. Rule 2 (40-word extractive answer) applies the shared 40-word pattern defined in the common rules reference §3, with a First-Fold-specific positional overlay (located directly below the definition sentence).

Maintaining a consistent contract across modules lets the main blog audit skill compose them without per-module branching — it iterates through the page's sections, dispatches each to the matching module, and aggregates the structured output.
