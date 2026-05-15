# Para Checker — Common Rules & Conventions

> **Shared reference · Consumed by every module of the `para-checker` skill**
> First Fold · Main Content · Supplementary Content · Contextual Border · FAQ · Closing

---

## 1. Purpose

This reference is the **single source of truth** for cross-module rules and conventions in the `para-checker` skill. Every module — First Fold, Main Content, Supplementary Content, Contextual Border, FAQ, Closing — applies these rules. Changes here propagate to every module without per-module edits.

This file does not define **input data** — that is `para-checker-shared-inputs-reference.md`. It defines **behavior**: how every module audits, regardless of which section it covers.

The rules in this file are organized bottom-up by linguistic granularity:

| § | Group | Granularity | Scope |
|---|---|---|---|
| 2 | Universal Paragraph Rules (5/6/7) | Paragraph | Every paragraph in every section |
| 3 | Sentence Structure | Sentence | Every sentence in every section |
| 4 | Micro-Semantics at the Word Level | Word | Verb / word-order choices throughout |
| 5 | Entity, Attribute, and Lexical Coverage | Concept | Entity mentions and lexical breadth article-wide |
| 6 | Factual Precision | Claim | Every factual claim in the article |
| 7 | Heading Structure | Section | H1/H2/H3 hierarchy and form defaults |
| 8 | The 40-Word Extractive Answer Pattern | Pattern | Reusable across First Fold (R2) and FAQ (F4) |
| 9 | Internal Links and Structural Discipline | Article | Link anchors, density, boilerplate sizing |

---

## 2. Universal Paragraph Rules

These rules apply to every paragraph in every section the `para-checker` audits. They govern paragraph craft, not section role.

**TL;DR — paragraph structure in three statements:**

1. Open every paragraph with a topic sentence that carries information, not rhetoric.
2. One paragraph = one sub-idea. Do not pack two triples into one paragraph if they belong in two.
3. Paragraph length scales with information density, not with a word-count target.

These three statements correspond to Rules 5, 6, and 7 respectively. The detailed pass/fail criteria below are authoritative for the audit; the TL;DR is the principle in short form.

### 2.1 Rule 5 — Topic Sentence Carries Information (not rhetoric)

**What it checks:** The opening sentence of every paragraph is a topic sentence that delivers information about the paragraph's sub-idea. Rule 5 looks at the whole first sentence (distinct from First Fold Rule 3, which only looks at the first few *words*). A reader who reads only the first sentence of each paragraph should be able to reconstruct the page's argument.

**Pass criteria (ALL):**

- First sentence of each paragraph is a declarative claim or definition — not a question, transition, or filler.
- First sentence contains the noun phrase or claim that the rest of the paragraph develops.
- The paragraph could be summarized accurately by reading only its first sentence.
- First sentence is comprehensible without reading the previous paragraph.

**Fail criteria (ANY):**

- First sentence is a pure transition (*"On top of that…"*, *"Furthermore…"*, *"But here's the kicker…"*).
- First sentence is a rhetorical question answered later in the paragraph.
- First sentence is a filler topic sentence (*"There are many things to consider when…"*, *"Several factors influence…"*).
- First sentence is meta-narrative (*"Let's talk about…"*, *"Now we'll cover…"*, *"This section explains…"*).
- First sentence depends on a pronoun whose antecedent lives in the previous paragraph.

**Evidence to capture:** Quote the first sentence of every paragraph. Classify each as informative, rhetorical, transitional, filler, or meta. Flag any not classified as informative.

**Suggested rewrite approach:** Rewrite the first sentence to state the paragraph's claim directly. Move evidence and qualifiers into sentence 2+.

> Filler: *"There are several things to consider when calculating international shipping rates."*
> Informative: *"Carrier surcharges add 15–25% on top of base rates for most international lanes."*

---

### 2.2 Rule 6 — One Paragraph = One Sub-Idea (Atomicity)

**What it checks:** Each paragraph develops exactly one sub-idea. If a paragraph contains two distinct triples (Define → Connect → Cover units) or two distinct claims, it must be split.

**Pass criteria (ALL):**

- Every paragraph develops exactly one claim or sub-idea.
- All sentences in a paragraph support, qualify, illustrate, or evidence that single sub-idea.
- No paragraph contains two unrelated claims joined by a soft transition (*"Also"*, *"Plus"*, *"On another note"*, *"Meanwhile"*).
- The paragraph's first sentence (its topic sentence) describes the same scope as the paragraph's last sentence.

**Fail criteria (ANY):**

- Paragraph contains two claims joined by *"Also"*, *"Plus"*, *"On another note"*, *"That said"*, or similar.
- Paragraph contains two triples — two subject-claim-evidence blocks — that should be separate paragraphs.
- Paragraph's first half and second half could be summarized as two different sub-ideas.
- Topic sentence promises one scope; later sentences expand into a second, different scope.

**Evidence to capture:** For each paragraph, enumerate the sub-ideas detected. Quote the seam (the sentence where the second sub-idea begins) when a paragraph fails.

**Suggested rewrite approach:** Split the paragraph at the seam. Each half becomes its own paragraph with its own informative topic sentence (Rule 5). Do not preserve the soft transition (*"Also…"*) — replace it with a new topic sentence.

---

### 2.3 Rule 7 — Paragraph Length Scales with Information Density

**What it checks:** Paragraph length reflects how much information the paragraph is carrying — not a target word count, not visual rhythm, not a "three-sentence sweet spot" template. Short claims get short paragraphs. Dense explanations get longer ones. Length is governed by *as short as possible, as long as necessary*.

**Pass criteria (ALL):**

- No paragraph is padded with filler clauses, hedges, or restatements added purely for length.
- No sub-idea is over-split — two consecutive short paragraphs that, when joined, are clearly about the same sub-idea.
- Removing any single sentence would either lose information or change the meaning.
- Length variance across paragraphs in the section feels driven by content, not by visual cadence.

**Fail criteria (ANY):**

- Paragraph contains filler sentences — sentences that, if removed, would not change the paragraph's meaning.
- Two consecutive short paragraphs cover the same sub-idea and should be merged.
- A long paragraph could be cut by 30%+ without losing information (padding diagnostic).
- The section reads as if every paragraph was sized to a fixed target (e.g., consistently 2–3 sentences regardless of topic complexity).

**Evidence to capture:** Identify candidate filler sentences (those removable without information loss). Identify candidate over-splits (consecutive short paragraphs on the same sub-idea). For each paragraph, record sentence count and a density estimate (information units per sentence).

**Suggested rewrite approach:**

- Padding: delete the filler sentence.
- Over-split: merge the two paragraphs and rewrite the topic sentence to cover the combined scope.
- Under-developed paragraph (one sub-idea, but evidence is thin): add the missing evidence/example rather than padding with restatement.

---

## 3. Sentence Structure

These six rules govern individual sentence craft. They apply to every sentence in every section. They are evaluated as **sentence-level flags** rolled up into a per-paragraph or per-section verdict (the consuming module aggregates).

### 3.1 Rule SS1 — One Fact per Sentence (where possible)

**What it checks:** Each sentence carries one fact — a single subject-predicate-object claim, optionally qualified by attribute or value. Short dependency trees parse cleanly for both readers and language models.

**Pass criteria:**

- Sentence presents one primary claim.
- Qualifying clauses (relative clauses, prepositional phrases) attach to that one claim, not to a second independent claim.
- Sentence can be diagrammed as a tree of depth ≤ 3 in most cases.

**Fail criteria:**

- Sentence packs two independent claims joined by *"and"*, *"but"*, *"while"*, *"yet"* without semantic need.
- Sentence runs > 35 words without earning the length through density.

**Note:** *"Where possible"* — complex topics may legitimately need multi-clause sentences. The audit flags egregious cases, not borderline ones.

---

### 3.2 Rule SS2 — Subject → Predicate → Object (passive only by intent)

**What it checks:** Default sentence order is subject-verb-object (SVO). Passive constructions distribute relevance differently — they shift focus from the actor to the patient. Use passives only when the agent is unknown, less relevant, or deliberately de-emphasized.

**Pass criteria:**

- Most sentences are active voice (SVO).
- Passive sentences exist where the agent is genuinely unimportant or unknown (*"Packages are weighed at intake."* — the agent is "the carrier", which is obvious).

**Fail criteria:**

- Passive used as default without semantic reason (*"Better shipping rates can be obtained by…"* → active: *"You can obtain better shipping rates by…"*).
- Active voice obscured by nominalization (*"The calculation of shipping rates is performed by…"* → *"The carrier calculates shipping rates by…"*).

**Heuristic.** Aim for ≤ 20% of sentences in passive voice across any single section, unless the section's domain has a reason to skew higher (e.g., procedural/instructional content describing what happens to objects).

---

### 3.3 Rule SS3 — Avoid Coreference Ambiguity

**What it checks:** When two entities in a sentence could match the same pronoun, name them explicitly. Coreference ambiguity breaks both reader comprehension and language-model parsing.

**Pass criteria:**

- Every pronoun has exactly one plausible antecedent in the surrounding text.
- When two entities share gender / number, the second mention uses the explicit name, not a pronoun.

**Fail criteria:**

- *"USPS and UPS both raised rates, but it announced a freeze for 2024."* — *"it"* could be either.
- *"The shipper sent the package to the carrier when they confirmed receipt."* — *"they"* is ambiguous.

**Suggested rewrite:** Replace the ambiguous pronoun with the entity's name. *"USPS announced a freeze for 2024."*

---

### 3.4 Rule SS4 — Verb-Semantic Matching

**What it checks:** Choose verbs that match the semantic context. *"Provide"*, *"offer"*, *"deliver"*, and *"supply"* are not interchangeable in every query context. Verb choice signals the precise relationship between subject and object.

**Pass criteria:**

- Verb fits the domain's typical usage (e.g., *"USPS delivers packages"*, not *"USPS provides packages"*).
- Verb fits the query intent (*"compare"* vs. *"contrast"*; *"buy"* vs. *"order"*; *"use"* vs. *"apply"*).

**Fail criteria:**

- Generic verbs (*"do"*, *"have"*, *"get"*, *"provide"*) used where a domain-specific verb fits better.
- Verb that contradicts domain semantics (*"USPS supplies packages to recipients"* — supplies suggests inventory provision, not delivery).

---

### 3.5 Rule SS5 — Verifiable Facts, Not Opinion

**What it checks:** Avoid opinion-based statements unless the genre demands them. Use verifiable facts.

**Pass criteria:**

- Claims are factual, sourced, or empirically verifiable.
- Hedged claims are either tightened to facts or removed.

**Fail criteria:**

- *"Many experts believe…"*, *"It's widely thought that…"*, *"Some say…"* — vague hedges without a named source.
- *"This is the best option"* — unsupported opinion in a non-opinion genre.

**Genre exception:** Op-eds, editorials, and personal-experience pieces legitimately use opinion. The rule applies to informational / reference / how-to content. Each module's `genre` input (if provided) modulates this rule's strictness.

---

### 3.6 Rule SS6 — Include Numeric Values

**What it checks:** Include numeric values where they exist. Specific numbers (*"3 methods"*, *"40 words"*, *"6 months"*) are more retrievable than vague quantifiers (*"several methods"*, *"a short answer"*, *"a few months"*).

**Pass criteria:**

- Counts, durations, prices, weights, and measurements are stated as numbers when known.
- Numbers carry their unit (lb, kg, $, %, etc.).

**Fail criteria:**

- *"USPS offers several flat-rate boxes."* — should be *"USPS offers 5 flat-rate boxes."*
- *"Shipping takes a few days."* — should be *"Shipping takes 2–5 business days."*

---

## 4. Micro-Semantics at the Word Level

These three rules govern word-level choices: predicate selection, word sequence, and entity diversification.

### 4.1 Rule WL1 — Predicate Matches Search-Intent Context

**What it checks:** Choose the predicate (verb) that matches the search-intent context of the surrounding query.

**Pass criteria:**

- Verb pair / triple choice reflects the intent the page targets: *compare* vs. *contrast*; *buy* vs. *order*; *use* vs. *apply*; *send* vs. *ship* vs. *mail*.

**Fail criteria:**

- Verb chosen for stylistic variation that drifts away from the canonical query's verb spine.
- Verb that implies a different intent than the page targets (e.g., page targets *"how to ship"* but uses *"how to mail"* throughout — minor synonym, but if the canonical query is *"ship"*, prefer that root in topic sentences).

---

### 4.2 Rule WL2 — Word Sequence for Responsiveness

**What it checks:** Sequence words in the order that matches the canonical query form. Phrase order is semantically meaningful for retrieval.

**Pass criteria:**

- Phrasings in topic sentences and H2/H3 labels follow the canonical query's word order (*"Best running shoes for beginners"* matches *"best running shoes for beginners"*).

**Fail criteria:**

- Phrasing inverts the canonical query's word order (*"Running shoes best for beginners"* ≠ *"Best running shoes for beginners"*) without semantic reason.

---

### 4.3 Rule WL3 — Diverse Related Entities

**What it checks:** When writing about a topic, introduce related entities the topic warrants. Each related entity should be qualified by attribute or value (per Rule 5.2 below).

**Pass criteria:**

- Topical entity (e.g., *"Germany"*) is accompanied by related entities the macro context calls for: *"Berlin"* (capital), *"Euro"* (currency), *"Bundesliga"* (sports league), *"Bundestag"* (parliament) — each qualified.

**Fail criteria:**

- Topic mentioned in isolation; no related entities introduced where the macro context expects them.
- Related entities listed without qualification (just names, no attribute/value pairs).

---

## 5. Entity, Attribute, and Lexical Coverage

This group governs how entities, their attributes, and their values are surfaced in prose; how instances are qualified for specificity; and how lexical relations broaden coverage without stuffing.

### 5.1 The Entity–Attribute–Value (EAV) Principle

**Definition.** The Entity–Attribute–Value (EAV) model is a data-modeling approach for sparse, highly variable datasets — vast attribute space, few attributes per entity. In content auditing, EAV manifests as: every central-entity mention should pair with a relevant attribute or value, so the entity becomes retrievable for queries that ask about that attribute.

Reference: https://pbedn.github.io/post/2020-05-25-entity-attribute-value/

**Pass criteria:**

- Entity mentions are accompanied — in the same paragraph, ideally the same sentence — by at least one attribute or value relevant to the macro context.
- Examples:
  - *"USPS Priority Mail covers packages up to **70 lb**."* — entity + attribute + value.
  - *"The **2023** iPhone 15 Pro Max launched at **$1,199**."* — entity (qualified by year) + value.
  - *"FedEx Ground delivers within **1–5 business days** for domestic shipments."* — entity + attribute + value.

**Fail criteria:**

- Entity mentioned with no attribute or value pairing: *"USPS Priority Mail is a good option for packages."* — no attribute, no value, low retrievability.
- Attribute or value mentioned without the specific entity: *"There's a 70 lb weight cap on flat-rate boxes."* — which flat-rate boxes? Pair with the entity.

**Audit approach:** Heuristic. The audit flags entity mentions that don't have at least one attribute / value in the same paragraph. Not all flags are failures — the author may have a reason — but the editor reviews each.

**No structured EAV input.** This module does not require an `eav_triplets[]` input. The principle is applied as a content guideline, with heuristic flagging. (If you later want deterministic EAV coverage, we can add a structured input.)

---

### 5.2 Qualify Instances (Specificity)

**What it checks:** When referring to a particular thing, qualify it with year, version, model, location, or other distinguishing attribute. *"The 2023 iPhone 15 Pro Max"* is more retrievable than *"the iPhone"*.

**Pass criteria:**

- Specific products, services, regulations, or events are qualified by the distinguishing attribute (year, version, model, location).
- Generic terms (*"the iPhone"*, *"the carrier"*) are used only when the broader class is intended.

**Fail criteria:**

- Specific instance is intended but unqualified: *"The iPhone has a faster chip this year."* — which iPhone, which year?
- Inconsistent qualification: same entity sometimes qualified, sometimes not, across the article.

---

### 5.3 Synonyms and Lexical Relations

**What it checks:** Use synonyms and lexical relations to broaden coverage. Without stuffing. The four lexical relations to use:

- **Synonym** — same meaning (*"shipping"* / *"mailing"* / *"sending"*).
- **Hypernym** — broader category (*"vehicle"* → *"car"*).
- **Hyponym** — narrower instance (*"car"* → *"sedan"*).
- **Holonym** — whole containing part (*"car"* → *"engine"*).
- **Meronym** — part of whole (*"engine"* → *"piston"*).

**Pass criteria:**

- Article uses synonyms and lexical relations to broaden vocabulary naturally.
- No back-to-back stuffing (*"shipping, mailing, sending, dispatching all refer to…"* — stuffed list).
- Module 3 Rule S5b (MATTR ≥ 0.45) is the quantitative diversity check that complements this rule.

**Fail criteria:**

- Same noun/verb repeated to the point Module 3 Rule S5b fails (MATTR < 0.45).
- Lexical relations enumerated rather than woven into prose.

**Module-specific specifics live in modules.** Module 3 Rule S5a defines the minimum counts (≥ 2 canonical-query synonyms, ≥ 3 related entities per supplementary H2). This common-rules section defines the underlying principle; the counts are Module 3's.

---

## 6. Factual Precision

Three rules govern claim verifiability, citation, and statistic dating.

### 6.1 Rule FP1 — Verifiable Claims (no vague hedging)

**Pass criteria:**

- Every factual claim can be verified by a reader.
- Hedges that signal uncertainty (*"may"*, *"can"*, *"sometimes"*) are used only when the underlying claim is itself uncertain — not as a default softener.

**Fail criteria:**

- *"Many experts believe…"*, *"Studies show…"* (without naming the study or expert), *"It's widely thought…"*.
- Claims stated as fact without source, where the claim is non-obvious.

---

### 6.2 Rule FP2 — Cite Sources for Precision; No Quote-and-Link Filler

**Pass criteria:**

- Statistics, expert claims, and contested facts are cited with a source link or named reference.
- Quotes from sources support — they don't replace — the article's own synthesis.

**Fail criteria:**

- Article is a chain of pulled quotes with no original analysis between them.
- Citations link out as a substitute for the article doing its own reasoning.

---

### 6.3 Rule FP3 — Dates, Prices, Statistics Carry Year or Source

**Pass criteria:**

- *"In 2024, USPS Priority Mail averaged 2-day delivery."* — year present.
- *"USPS Priority Mail averaged 2-day delivery (USPS Service Standards, 2024)."* — source citation present.

**Fail criteria:**

- *"USPS Priority Mail averages 2-day delivery."* — no year. Statistic could be stale; the reader can't tell.
- *"FedEx is 30% more expensive than USPS."* — no year, no source. Pure assertion.

---

## 7. Heading Structure

### 7.1 Allowed Heading Levels

- **H1** — the page title. Contains the canonical query (verbatim or close paraphrase). Exactly one per article.
- **H2** — section level. Used by Main Content, every Supplementary Content section, every Contextual Border, FAQ, and Closing.
- **H3** — sub-section level. Used only inside Supplementary Content H2s (when `sub_micro_contexts` is defined) and inside FAQ (one H3 per question).

### 7.2 Disallowed

- **H4 or deeper.** Not allowed anywhere in the article body.

### 7.3 Per-Module Hierarchy Constraints

| Section | Owns | Internal heading levels allowed |
|---|---|---|
| First Fold | (No section heading — sits between H1 and the first H2) | Body prose only; no H2 inside |
| Main Content | H2 (overview pattern: *"What is X?"*, etc.) | No H3 inside — Rule M3 (summary-level treatment) |
| Supplementary Content | One H2 per micro context | H3 only when `sub_micro_contexts` is defined for that micro context; otherwise flat |
| Contextual Border | H2 (grouper-question form) | No H3 inside |
| FAQ | H2 (*"FAQ"*, *"Frequently Asked Questions"*, etc.) | Exactly one H3 per question; no H4+ |
| Closing | H2 (overview / CTA / summary pattern — Module 6 spec) | No H3 inside (subject to Module 6 spec) |

### 7.4 Article-Level Heading Order

The expected order of H2s in a complete article:

1. Main Content (overview)
2. (optional Contextual Border)
3. Supplementary Content H2 #1
4. (optional Contextual Border)
5. Supplementary Content H2 #2
6. … (repeat 4–5 for each remaining micro context)
7. Closing (second-to-last H2)
8. FAQ (last H2)

The Closing section precedes the FAQ — Closing is the article's terminal summary, and FAQ surfaces residual queries as a tail. Contextual Borders never appear between Closing and FAQ (a grouper question into FAQ would be redundant with the FAQ's own format).

### 7.5 Heading Form Defaults (advisory)

These are **advisory defaults** — they describe the ideal heading form a content page should aim for. Each module either follows the default or states an exception explicitly. Violations flag as `NEEDS_REVIEW` unless the consuming module's rule converts them to a hard `FAIL` or `PASS`.

#### HD1 — H1 Encodes the Central Search Intent

H1 is the root of the article. It contains the canonical query (verbatim or close paraphrase) and signals to both reader and crawler what the page is about.

**Followed by all modules.** No module exempts this.

#### HD2 — H2 Phrased as a User Question

H2s are ideally phrased as user questions, in the exact shape a user would search. *"What is the cheapest way to send a package?"*, *"How does weight affect shipping cost?"*.

**Per-module status:**

| Module | Status | Reason |
|---|---|---|
| Main Content | Consistent | *"What is X?"* / *"How does X work?"* IS a user question. |
| Supplementary Content | **Exception** | H2 is the micro-context label (*"Cheapest by Weight"*) — a noun phrase, not a question. Module 3 Rule S1 governs. |
| Contextual Border | Consistent | H2 is a grouper question by design (Module 4 Rule CB2). |
| FAQ | **Exception** | H2 is the section anchor (*"Frequently Asked Questions"*); the search-target questions are H3s within. |
| Closing | **Exception (probable)** | H2 is a summary / CTA label; not a search query. |

#### HD3 — H2 Followed by a ~40-Word Extractive Answer

When an H2 is a user question, it is ideally followed immediately by a ~40-word extractive answer (see §8). This makes each H2 + first paragraph a featured-snippet candidate.

**Per-module status:**

| Module | Status | Reason |
|---|---|---|
| First Fold | Applied (in spirit) | Rule 2 enforces a 40-word answer below the definition sentence — there's no H2 in First Fold, but the pattern's intent is preserved. |
| Main Content | **Exception** | Rule M2 / M3 require summary-level coverage across topical entries and main entities — broader than a 40-word block. |
| Supplementary Content | **Exception** | Each section is a full sub-topic elaboration, not a 40-word answer. |
| Contextual Border | Optional / consistent in spirit | Rule CB has no length cap; in practice the bridge paragraph is often 1–4 sentences (close to 40 words but not enforced). |
| FAQ | Applied (at H3 level) | Rule F4 enforces a 40-word answer below each H3 question. |
| Closing | TBD — Module 6 spec |

#### HD4 — H3s Deepen the H2's Attribute

H3s are not decorative. Each H3 deepens an attribute of its parent H2 — a specific value, dimension, or instance of the H2's scope.

**Per-module status:**

| Module | Status | Reason |
|---|---|---|
| Supplementary Content | Applied | H3s correspond to `sub_micro_contexts` — explicit sub-clusters of the H2 (Module 3 Rule S4). |
| FAQ | Applied | H3s are the individual questions deepening the FAQ section's scope. |
| Other modules | Not applicable | No H3s inside the section. |

#### HD5 — No Heading-Level Jumps

The heading vector must be logical — don't jump hierarchy levels. H1 → H2 → H3 is allowed; H1 → H3 (skipping H2) is not. H2 → H4 (skipping H3) is not.

**Followed by all modules.** No module exempts this. Module 3 Rule S4 and the article-level structure enforce it.

---

## 8. The 40-Word Extractive Answer Pattern

A self-contained answer paragraph, sized to be lifted out of the page as a featured-snippet candidate. The pattern is reused at multiple points in the article — each consuming module adds its own positional / contextual constraints on top of the shared pattern.

**Where the pattern is used:**

| Module | Rule | Section-specific constraint added on top of the pattern |
|---|---|---|
| First Fold | Rule 2 | Located in the paragraph directly below the definition sentence. Directly answers the `dominant_intent` input. |
| FAQ | Rule F4 | Located as the single paragraph below each FAQ H3. Directly answers the H3 question. No hyperlinks inside the answer block. |

### 8.1 Pattern — Pass Criteria (ALL)

- **Word count: 40 words ± 10% (36–44 words inclusive).**
- Reads as a **stand-alone** answer when removed from the page — passes the "copy-paste into Google snippet box" test.
- Directly answers the question the consuming module is targeting.
- **No unresolved pronouns** (*"it"*, *"they"*, *"this"*) whose antecedents live outside this block.
- **No transitional or meta-references** (*"In this article…"*, *"As mentioned earlier…"*, *"We'll cover…"*).
- The answer is a single paragraph — not split.

### 8.2 Pattern — Fail Criteria (ANY)

- Requires upstream/downstream context (broken stand-alone test).
- Length outside 36–44 words.
- Meta-references to the article.
- Split across multiple paragraphs.

### 8.3 Pattern — Suggested Rewrite Template

> *{Direct, declarative sentence answering the question.} {Key qualifying detail — a list of 2–3 items, a number, a comparison, or a constraint.} {Closing clause that completes the answer with takeaway or scope.}*

### 8.4 Pattern — Module-Specific Overlays

Consuming modules may add additional pass / fail criteria on top of the pattern. Each module's full rule is authoritative for that module's audit. The pattern is necessary but not always sufficient.

---

## 9. Internal Links and Structural Discipline

Three rules govern internal-link anchor text, link density, and the visual sizing of boilerplate content. Module-specific link rules (Module 2 M5 internal-link targeting, Module 3 S3 cross-page link counts) reference these principles and add their own specifics.

### 9.1 Rule LL1 — Internal-Link Anchor Discipline

**What it checks:** Internal-link anchors describe the target page's topic. Generic anchors (*"click here"*, *"read more"*) are banned.

**Pass criteria:**

- Anchor text names the target topic or includes the target's canonical query / key noun phrase.

**Fail criteria — auto-flag list (case-insensitive):**

- *"click here"*, *"read more"*, *"this guide"*, *"this article"*, *"learn more"*, *"see here"*, *"more info"*, *"find out more"*, *"check it out"*, *"view here"*.

**Consumed by:** Module 2 Rule M5 (internal links in Main Content), Module 3 Rule S3 (cross-page links in Supplementary Content). The common-rules principle lives here; the module-specific count thresholds and target-classification rules stay in modules.

---

### 9.2 Rule LL2 — Link Density Principle

**What it checks:** Use at most a **small number of well-chosen contextual internal links** per section. Excess internal links dilute focus and read as link-dump SEO rather than informational content.

**Pass criteria:**

- Sections have 1–5 contextually relevant internal links (Module 3 Rule S3 enforces this band for Supplementary; Module 2 Rule M5 applies a similar discipline for Main Content with macro-context targeting).
- Each link's anchor and target are contextually tied to the surrounding prose.

**Fail criteria:**

- 6+ links in a single section → `NEEDS_REVIEW` (possible link dump).
- Links unrelated to the surrounding prose.

**Module specifics:** Counts and target-classification rules live in Module 2 M5 and Module 3 S3. The principle here defines what "small number of well-chosen" means.

---

### 9.3 Rule LL3 — Boilerplate Sizing

**What it checks:** Put the least important boilerplate at the smallest possible size. Heavy boilerplate (author bio, related-posts callouts, share widgets, newsletter signups) dilutes main content when sized large or placed prominently.

**Pass criteria:**

- Boilerplate elements are visually subordinate to the main content (smaller text, lighter color, smaller image size, lower visual hierarchy).
- Boilerplate does not appear above the first fold.
- Boilerplate does not interrupt the main reading flow with a >30% viewport-share callout.

**Fail criteria:**

- Large author bio above the first paragraph.
- Related-posts callout taking ≥30% of viewport in the middle of body content.
- Newsletter signup modal that obscures the page on first scroll.

**Note:** This rule operates at the visual / template level, not the prose level. The audit's role is to flag boilerplate that's too prominent; the fix is a template / CSS change, not a content rewrite.

---

## 10. Suite Context

This is a **shared reference**, not a module. Every audit module of `para-checker` consumes it.

| Audit modules (each owns a section of the article) |
|---|
| `para-checker-first-fold-reference.md` — Module 1 |
| `para-checker-main-content-reference.md` — Module 2 |
| `para-checker-supplementary-content-reference.md` — Module 3 |
| `para-checker-contextual-border-reference.md` — Module 4 |
| `para-checker-faq-reference.md` — Module 5 |
| `para-checker-closing-reference.md` — Module 6 (planned) |

| Shared references |
|---|
| `para-checker-shared-inputs-reference.md` — defines the **input data** every module consumes (query taxonomy, topical coverage, residual queries) |
| `para-checker-common-rules-reference.md` (this file) — defines **cross-module behavior** every module applies (universal rules, sentence/word/heading rules, factual precision, EAV principle, link discipline, the 40-word pattern, heading hierarchy) |

**Separation of concerns.** Shared inputs answers "what data does this module need?". Common rules answers "how does every module behave?". Keeping these two concerns in separate files lets each evolve independently.

**How modules consume this file.** Each module's reference file contains cross-references (typically in its Universal Paragraph Rules subsection and Suite Context) pointing here. The canonical wording of common rules lives only here. Modules do not restate; they cite.

**Migration note.** Some rules previously stated module-specifically have been promoted to common — internal-link anchor discipline (§9.1), link density principle (§9.2), and the lexical-breadth principle (§5.3). Modules retain their section-specific specifics (e.g., Module 3 Rule S3's 1–5 link count, Module 3 Rule S5a's synonym counts) and cross-reference the common principles for the underlying patterns.
