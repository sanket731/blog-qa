# Para Checker — Shared Inputs & Query Taxonomy

> **Shared reference · Consumed by every module of the `para-checker` skill**
> First Fold · Main Content · Supplementary Content · Contextual Border · FAQ Section · Closing

---

## 1. Purpose

This reference is the **single source of truth** for the query taxonomy that drives every audit module in `para-checker`. All six section modules (First Fold, Main Content, Supplementary Content, Contextual Border, FAQ, Closing) consume the same named inputs derived from one keyword research pass. This file defines what each input means, how it's derived from raw keyword data, and which tools produce it.

If two modules disagree about what "central entity" means, this reference wins.

**Prerequisite — hard stop.** The canonical query (also called the main query) must be provided by the user along with the content. It is not derivable from the content alone. If the user has not provided a canonical query, the consuming skill must stop and ask for it before running any audit. See Section 6, Step 1.

---

## 2. Inputs at a Glance

The shared inputs split into two groups: **query taxonomy** (drives page structure — H1, H2, H3, section seams) and **topical coverage** (drives content completeness — what concepts, sub-topics, and named entities must be mentioned).

### 2.1 Query Taxonomy

| # | Term | One-line definition | Cardinality | Becomes (in content) |
|---|---|---|---|---|
| 1 | **Central entity** (aka Macro context, Canonical query) | The single query that best summarizes what this page is for | 1 per page | The H1 + first-fold definition sentence |
| 2 | **Secondary queries** (aka Query variations) | Synonymous rewordings of the canonical query — same intent, different words | 3–8 per page | Naturally woven into first fold + body prose |
| 3 | **Supplementary queries** | Queries about sub-topics or dimensions of the central entity | 10–40 per page | Source material that gets clustered into micro contexts |
| 4 | **Micro contexts** | A sub-topic dimension derived from clustering supplementary queries by shared facet | 3–8 per page | H2 (or H3 for sub-clusters) section labels |
| 5 | **Contextual borders** | A transition query that bridges two adjacent micro contexts, identified during planning | 1 per micro-context seam | Either a transition sentence OR a small sub-heading/callout at the section seam |

### 2.2 Topical Coverage

| # | Term | One-line definition | Cardinality | Becomes (in content) |
|---|---|---|---|---|
| 6 | **Context terms** | Semantically related words and short phrases that establish topical relevance — the *vocabulary* of the topic, not full queries | 15–40 per page | Naturally woven across Main Content and sub-topic sections |
| 7 | **Topical entries** | Sub-topics that must be addressed for topical completeness — the topical map of the central entity, wider than micro contexts | 6–15 per page | All mentioned in Main Content; some elaborate into micro-context H2s |
| 8 | **Main entities** | Named entities (proper nouns, brands, products, regulatory bodies) central to the macro context | 5–20 per page | All mentioned in Main Content; deep comparisons live in sub-topic sections |

### 2.3 Residual Queries

| # | Term | One-line definition | Cardinality | Becomes (in content) |
|---|---|---|---|---|
| 9 | **Residual queries** | Queries from the network (PAA, Related Searches, long-tail keywords) that don't fit the secondary/supplementary buckets but are still in scope. These are the "leftovers" of the query network. | 5–20 per page | FAQ section H3 questions, each with a 40-word extractive answer |

---

## 3. The Worked Example

We'll carry one example through every definition, derivation step, and tool mapping in this document. The raw input is a real keyword cluster a writer might pull from Ahrefs or GSC.

**Raw keyword list (12 queries, package-shipping cluster):**

```
what is the cheapest way to send a package
what is the least expensive way to ship a package
cheapest way to ship 20 lb package
most inexpensive way to ship a package
best way to ship a package
cheapest way to ship a 2lb package
which shipping company is the cheapest
how do you ship a package
cost to ship a package
cheapest way to ship 15 lb package
cheapest shipping for ecommerce
cheapest way to send heavy package
```

By the end of Section 5 every one of these 12 queries will sit in a named slot of the taxonomy.

---

## 4. Term Definitions

### 4.1 Central Entity (Macro Context, Canonical Query)

**Definition.** The central entity is the **theme or main topic** of the article — what the entire piece is about. It is determined from the **canonical query** (also called the **main query**), which is the single query that best summarizes the page's purpose. The same concept is called the **macro context** when framing it at the page level ("what is the overall purpose of this page?"). All three terms point to the same underlying thing: central entity is the concept, canonical query is its query form, macro context is its page-level framing.

**Cardinality.** Exactly one per page. If the page has two "central" intents, it is two pages.

**Source.** The canonical query is **provided by the user** as part of the content brief — it is not derived by the audit skill. The user (writer or SEO lead) chose it at brief stage based on volume, intent, and strategic fit. If the user has not provided a canonical query, **stop and ask** before running any audit:

> "Before I can run the audit, I need the canonical query / main query for this page. This is the single query the page is optimized to rank for. Please provide it."

Do not attempt to infer the canonical query from the content. A guessed canonical query will silently corrupt every downstream classification.

**Worked example.**

> **Central entity / Canonical query:** *what is the cheapest way to send a package*

This query is the most generic ("send a package", not "ship 20 lb package"), has the highest commercial intent for the cluster, and frames the page's purpose: help users find and select the lowest-cost option for sending a package.

**Downstream usage.**

- First Fold Rule 1 (definition sentence) — the canonical query must appear, verbatim or with minor inflection, in the first sentence.
- First Fold Rule 4 (query placement) — must appear ≥1× in the first fold.
- Main Content module — the H1 should be the canonical query (lightly rephrased for readability).
- All modules — used to score topical relevance of every paragraph.

---

### 4.2 Secondary Queries (Query Variations)

**Definition.** Secondary queries are **synonymous rewordings** of the canonical query. Same intent, different words. The user is asking the same question; they've just chosen a different verb or adjective.

**Cardinality.** Typically 3–8 per page. Below 3, you're under-using available rankings. Above 8, you're likely confusing same-intent rewordings with different-intent supplementary queries.

**Selection rule.** A query is a secondary query if **all** are true:

1. It would be answered by the same body content as the canonical query.
2. Swapping it in for the canonical query would not change what the page covers.
3. The difference is lexical (synonyms, paraphrases), not semantic (different facet, dimension, or qualifier).

**Worked example.**

| Query | Same intent as canonical? | Verdict |
|---|---|---|
| what is the least expensive way to ship a package | Yes — "least expensive" = "cheapest" | ✅ Secondary |
| most inexpensive way to ship a package | Yes — "most inexpensive" = "cheapest" | ✅ Secondary |
| best way to ship a package | Yes when "best" is interpreted as "cheapest"; the page treats them as equivalent in this cluster | ✅ Secondary |
| cost to ship a package | Yes — same intent expressed as a noun ("cost") instead of a comparative ("cheapest") | ✅ Secondary |

> **Secondary queries (4):**
> - *what is the least expensive way to ship a package*
> - *most inexpensive way to ship a package*
> - *best way to ship a package*
> - *cost to ship a package*

**Downstream usage.**

- First Fold Rule 4 — 1–2 secondary queries must appear naturally in the first fold (typically one in the definition sentence, one in the 40-word answer).
- Main Content module — secondary queries should be woven into H2 intros and topic sentences.
- Never enumerated back-to-back (e.g., "the cheapest, least expensive, most inexpensive way…") — this is a Rule 4 fail across modules.

**Distinguishing from supplementary queries.** Secondary queries answer the *same* question with different words; supplementary queries answer a *different* (sub-)question. Test: if you can answer it without adding new content to the page, it's secondary; if it requires a new H2 or H3, it's supplementary. For an additional SERP-based confirmation of supplementary classification, see Section 4.3.

---

### 4.3 Supplementary Queries

**Definition.** Supplementary queries are queries about **sub-topics or dimensions** of the central entity. They share the same root topic (package shipping) but introduce a new facet — weight, carrier, use case, speed, distance, etc. — that the central entity doesn't specify.

**Cardinality.** Typically 10–40 per page. They are raw input; they don't become content directly. Instead, they get clustered into micro contexts (Section 4.4).

**Selection rule.** A query is supplementary if:

1. It shares the root topic with the canonical query.
2. It adds a qualifier (a weight, a number, a use case, a carrier name, a geography, a speed tier).
3. Answering it requires a distinct paragraph, section, or table that the canonical-query answer wouldn't already cover.

**SERP test to confirm supplementary classification.** A supplementary query is one that has *no standalone article ranking for it* — the SERP returns articles where this query is a *subsection*, not the page's main topic. To verify:

1. Search the candidate query on Google.
2. Inspect the top 3 ranking results.
3. If the candidate query appears as the **H1 or page title** of those top 3 pages → it has standalone search demand and is someone else's main query (candidate for its own article on your site, not a subsection).
4. If the candidate query appears only as an **H2 or H3** *inside* larger articles in the top 3 → there is no standalone-article demand and it is correctly classified as a supplementary query.

**SERP test — worked example.** *"Does USPS deliver on Christmas?"* — no standalone article ranks for this. The top 3 SERP results are all *"USPS Holiday Schedule"* articles with *"Christmas delivery"* as an H2 within them. This confirms the query is supplementary (a subsection of a larger topic), not a candidate for its own page.

**Worked example.**

| Query | Qualifier added | Verdict |
|---|---|---|
| cheapest way to ship 20 lb package | weight (20 lb) | ✅ Supplementary |
| cheapest way to ship a 2lb package | weight (2 lb) | ✅ Supplementary |
| cheapest way to ship 15 lb package | weight (15 lb) | ✅ Supplementary |
| cheapest way to send heavy package | weight (qualitative: heavy) | ✅ Supplementary |
| which shipping company is the cheapest | carrier comparison | ✅ Supplementary |
| cheapest shipping for ecommerce | use case (e-commerce) | ✅ Supplementary |
| how do you ship a package | process / how-to | ✅ Supplementary |

> **Supplementary queries (7):** all of the rows above.

**Downstream usage.**

- Cluster into micro contexts (Section 4.4) during planning.
- Each supplementary query should be answerable within the H2 or H3 its cluster generates.
- Main Content / Supplementary Content modules verify that every supplementary query has a home in the page structure.

---

### 4.4 Micro Contexts

**Definition.** A micro context is a **sub-topic dimension** derived from clustering supplementary queries by their shared qualifier. Each micro context becomes an H2 in the page (or an H3 if it's a sub-cluster of a larger micro context). Micro contexts are the page's *structure*.

**Cardinality.** Typically 3–8 H2-level micro contexts per page. Each can have 0–6 H3-level sub-micro-contexts.

**Selection rule.** Apply two passes to the supplementary queries:

1. **Group by shared qualifier.** Weight queries together. Carrier queries together. Speed queries together. The dimension that distinguishes the queries from each other within the cluster (e.g., 2 lb vs. 20 lb) is the H3 axis; the dimension shared across the cluster (e.g., weight) is the H2 axis.
2. **Label each cluster as a topical phrase** that combines the canonical query's intent with the cluster's qualifier — this becomes the H2 text.

**Worked example.**

Clustering the 7 supplementary queries:

| H2 micro context (label) | Member supplementary queries | H3 sub-micro-contexts |
|---|---|---|
| **Cheapest Way to Ship a Package Based on Weight** | cheapest way to ship 20 lb package · cheapest way to ship a 2lb package · cheapest way to ship 15 lb package · cheapest way to send heavy package | Light packages (≤5 lb) · Medium packages (6–20 lb) · Heavy packages (20+ lb) |
| **Cheapest Shipping Carriers Compared** | which shipping company is the cheapest | USPS · UPS · FedEx · DHL |
| **Cheapest Shipping for E-commerce Sellers** | cheapest shipping for ecommerce | Low-volume sellers · High-volume sellers |
| **How to Ship a Package — Step by Step** | how do you ship a package | (no sub-clusters; flat H2) |

**Illustrative extension (not from the 12 queries — to show structure).** If the cluster had also contained speed-related queries like "fastest cheap shipping" or "cheapest overnight shipping", that would form another H2:

> **Cheapest Way to Ship a Package Based on Delivery Speed** → H3s: Cheapest overnight delivery · Cheapest 2–3 day shipping · Cheapest cross-country rates (NY → LA)

**Hierarchy rule.** A micro context becomes an H3 (not an H2) when it is a *subdivision* of another micro context (e.g., "2 lb packages" is a subdivision of "by weight"). When in doubt, ask: does this cluster live independently as a section, or only as a sub-section of another?

**Downstream usage.**

- Main Content module — verifies each H2 corresponds to a micro context, in priority order.
- Supplementary Content module — verifies H3s correspond to sub-micro-contexts and that every cluster member is addressed.
- Closing module — checks that the closing summary mentions every H2-level micro context.

---

### 4.5 Contextual Borders

**Definition.** A contextual border is a **transitional passage** — specifically, a **grouper-question H2 followed by at least one body paragraph** — that signals the page is shifting contextual hierarchy: from macro to supplementary, or from one micro context to the next. It is not decorative. Google uses it when scoring candidate answer passages, treating the grouper question as a label for the passages around it.

**Form (strict).** Always H2 + ≥1 body paragraph. The H2 is a **grouper question** — it ends with `?` and follows patterns such as *"How does X relate to Y?"*, *"What about X?"*, *"Why does X matter for Y?"*. Statement-form H2s do not qualify as contextual borders. Transition sentences (without an H2) do not qualify either — they are body prose, not borders.

**Position (strict).** A contextual border can never appear at the start of the content. It always sits **after Main Content / the primary-topic section**. Valid positions: between Main Content and the first Supplementary H2; between any two adjacent Supplementary H2s; before FAQ or Closing when a transition is needed.

**Cardinality.** One per micro-context seam in the post-Main-Content portion of the article. If a page has 4 H2-level micro contexts after Main Content, it typically has 3 inter-Supp borders (1↔2, 2↔3, 3↔4) plus 1 Main→Supp border = 4 borders.

**Selection rule.** For each adjacent pair of sections (A, B), find a query in the user's search universe that:

1. References both dimensions (e.g., a query that mentions both weight and speed).
2. Reads as a bridging question a reader might naturally ask after finishing A and before reading B.
3. If no such query exists, generate one from the People-Also-Ask / Related Searches set, or write one that captures the natural reading bridge.

That transition query becomes the **grouper-question H2** at the seam.

**Worked example.**

Between **Cheapest Way to Ship a Package Based on Weight** (H2 #1) and **Cheapest Shipping Carriers Compared** (H2 #2):

> **Transition query (planning):** *does the cheapest carrier change with package weight*
>
> **Suggested grouper-question H2 (in the article):** *Does the cheapest carrier change with package weight?*

The paragraph below answers the question and bridges the two sections. The paragraph itself is governed by the universal paragraph rules (informative topic sentence, atomicity, length-vs-density) — no length cap is imposed by the Contextual Border audit.

**Downstream usage.**

- Contextual Border module (Module 4) verifies that every entry in `contextual_borders[]` has a matching H2 + paragraph at the specified seam in the article.
- Supplementary Content module (Module 3) excludes grouper-question H2s from its orphan-H2 check — a grouper-question H2 in the article is a Contextual Border, not an undeclared micro context.

---

### 4.6 Context Terms

**Definition.** Context terms are semantically related words and short phrases that establish the page's topical relevance. They are not full queries (those are Sections 4.2–4.3) but the **vocabulary** of the topic — entity-class nouns, attributes, adjacent concepts, and domain terminology that a topically authoritative page is expected to use.

**Cardinality.** Typically 15–40 per page. Below 15, the page lacks topical breadth. Above 40, you are cataloging rather than covering.

**Selection rule.** A word or short phrase is a context term if:

1. It would appear in expert prose about the canonical query without feeling forced.
2. It is an entity class, attribute, or concept distinct from the central entity itself.
3. It is **not** a full query — full queries are secondary queries (4.2) or supplementary queries (4.3).

**Worked example.** For canonical query *"what is the cheapest way to send a package"*:

> shipping rates · postage · parcel · courier · package dimensions · dimensional weight · ground shipping · expedited shipping · time-in-transit · delivery confirmation · package tracking · insurance · packaging materials · shipping zones · flat-rate shipping · prepaid label · drop-off location · pickup service · weight tier · oversize surcharge

**Distinguishing from secondary/supplementary queries.** Secondary and supplementary queries are full searches a user types (sentences or noun-phrase searches). Context terms are individual words or short phrases that appear *inside* sentences. Test: would a user type this into Google? If yes → query. If no → context term.

**Downstream usage.** Main Content module verifies that every context term is referenced at least once across the section. Sub-topic sections may expand on individual terms.

---

### 4.7 Topical Entries

**Definition.** Topical entries are the **sub-topics** that must be covered for topical completeness — the topical map of the central entity. They are *wider* than micro contexts: every micro context is a topical entry, but not every topical entry is significant enough to become a micro context (some are only mentioned in passing in Main Content).

**Cardinality.** Typically 6–15 per page. Below 6, the topical map is thin. Above 15, the page is overscoped.

**Selection rule.** A sub-topic is a topical entry if:

1. A reader looking for the canonical-query answer would expect to see it addressed.
2. It can be summarized in 1–3 sentences at the macro level.
3. It is a sub-topic of the macro context, not a peer topic.

**Worked example.** For canonical query *"what is the cheapest way to send a package"*:

| Topical entry | Becomes a micro context (H2)? |
|---|---|
| Weight-based pricing | Yes — H2: Cheapest by Weight |
| Carrier comparison | Yes — H2: Carriers Compared |
| E-commerce shipping | Yes — H2: For E-commerce Sellers |
| Process / how-to | Yes — H2: How to Ship a Package |
| Dimensional weight rules | No — covered in passing in Main Content |
| Insurance options | No — mentioned in passing |
| Customs / international | No — out of scope for this domestic-focused page |

**Relationship to micro contexts.** Every micro context (Section 4.4) is a topical entry. The reverse is not true — some topical entries are only summary-level in Main Content and never elaborated into their own H2.

**Downstream usage.** Main Content module verifies every topical entry is at least mentioned. Topical entries that become micro contexts get full H2 elaboration; the rest are summary-only.

---

### 4.8 Main Entities

**Definition.** Main entities are the **named entities** — proper nouns, brands, products, services, regulatory bodies, named methodologies — central to the macro context. They are the "who and what" of the topic: specific things a reader would search for by name.

**Cardinality.** Typically 5–20 per page. Comparison/listicle pages have more; abstract concept pages have fewer.

**Selection rule.** A noun is a main entity if:

1. It is a proper noun (capitalized name) or a named product/service/methodology.
2. It is central to the canonical query, not just incidentally mentioned.
3. Most readers know or search for it by that specific name.

**Worked example.** For canonical query *"what is the cheapest way to send a package"*:

> USPS · UPS · FedEx · DHL · USPS Priority Mail · USPS Ground Advantage · USPS First-Class Package · UPS Ground · UPS SurePost · FedEx Ground · FedEx Home Delivery · Pirate Ship · ShipStation · Easyship

**Downstream usage.** Main Content module verifies that every main entity is mentioned at least once in the section. Specific entity comparisons live in the sub-topic sections.

---

### 4.9 Residual Queries

**Definition.** Residual queries are queries from the network — typically pulled from Google's People-Also-Ask (PAA) block, Related Searches at the SERP footer, or the long-tail of the position-1 page's keyword list — that don't fit the secondary or supplementary buckets but are still in topical scope. They are the "leftovers" of the query network: too narrow or too tangential to anchor a section, but legitimate questions a reader of this page might still ask.

The FAQ section is where residual queries get surfaced. Each becomes an H3 question with a 40-word extractive answer.

**Cardinality.** Typically 5–20 per page. Below 5, you've probably under-mined the PAA / Related Searches. Above 20, the FAQ section becomes its own page rather than a tail of this one.

**Selection rule.** A query is a residual query if:

1. It belongs to the query network gathered in Steps 1–4 of Section 6 (top-ranking page's keywords, PAA, Related Searches, top-3-page headers).
2. It was *not* classified as canonical, secondary, or supplementary in Step 5.
3. It is still topically related to the canonical query (not noise; if unrelated, discard rather than mark as residual).
4. It is phrased as a question or could be naturally rephrased as one — FAQ format requires the H3 to read as a question.

**Worked example.** For canonical query *"what is the cheapest way to send a package"*:

> *do USPS flat-rate boxes weigh more than what's inside* · *can I ship a package without going to the post office* · *what happens if my package is over the weight limit* · *are shipping rates cheaper on weekdays* · *does package size matter more than weight* · *can I reuse old boxes for shipping* · *is it cheaper to ship from home or a UPS store*

None of these are paraphrases of the canonical (so not secondary), none anchor a full sub-topic H2 (so not supplementary), but each is a legitimate question a reader might bring to this page. They surface in the FAQ.

**Distinguishing from supplementary queries.** Supplementary queries cluster into micro contexts that become H2 sections. Residual queries do not cluster — they're individual, one-off questions. Test: if you tried to make this query an H2, would it have enough sub-topic depth to fill a section? If yes → supplementary. If no → residual.

**Downstream usage.**

- FAQ module (Module 5) verifies that every entry in `residual_queries[]` has a matching H3 in the FAQ section, that the H3 ends with `?`, and that the answer paragraph is a 40-word extractive answer.
- The audit may also flag any supplementary query that was *not* answered in its assigned section (Module 3 Rule S6) and expect it in FAQ as well — Module 5 handles this dynamic residual derivation at audit time.

---

## 5. The Worked Example, Fully Traced

Applying the taxonomy to all 12 input queries:

| Query | Taxonomy slot |
|---|---|
| what is the cheapest way to send a package | **Central entity / Canonical query** |
| what is the least expensive way to ship a package | Secondary query |
| most inexpensive way to ship a package | Secondary query |
| best way to ship a package | Secondary query |
| cost to ship a package | Secondary query |
| cheapest way to ship 20 lb package | Supplementary → micro context: Weight (H3: Medium) |
| cheapest way to ship a 2lb package | Supplementary → micro context: Weight (H3: Light) |
| cheapest way to ship 15 lb package | Supplementary → micro context: Weight (H3: Medium) |
| cheapest way to send heavy package | Supplementary → micro context: Weight (H3: Heavy) |
| which shipping company is the cheapest | Supplementary → micro context: Carriers |
| cheapest shipping for ecommerce | Supplementary → micro context: E-commerce use case |
| how do you ship a package | Supplementary → micro context: How-to process |

**Resulting page outline.**

```
H1: What Is the Cheapest Way to Send a Package?
  [First fold — definition + 40-word answer]

H2: Cheapest Way to Ship a Package Based on Weight
  H3: Light packages (≤5 lb)
  H3: Medium packages (6–20 lb)
  H3: Heavy packages (20+ lb)

→ Contextual border: "does the cheapest carrier change with package weight"

H2: Cheapest Shipping Carriers Compared
  H3: USPS
  H3: UPS
  H3: FedEx
  H3: DHL

→ Contextual border: "is cheap shipping different for online stores"

H2: Cheapest Shipping for E-commerce Sellers
  H3: Low-volume sellers
  H3: High-volume sellers

→ Contextual border: "how do you actually ship a package once you've chosen the cheapest option"

H2: How to Ship a Package — Step by Step
  (flat; no H3s)

[Closing — summary referencing all four H2 micro contexts]
```

---

## 6. Derivation Walkthrough — From Canonical Query to Full Taxonomy

Six ordered steps. **Step 1 is a hard stop on user input.** Do not proceed without it.

### Step 1 — Get the canonical query from the user (HARD STOP)

The canonical query (main query) must be provided by the user along with the content. It is not derivable by the audit skill. The user chose it at brief stage based on volume, intent, and strategic fit.

**If the user has not provided a canonical query, stop and ask:**

> "Before I can run the audit, I need the canonical query / main query for this page. This is the single query the page is optimized to rank for. Please provide it."

Do not attempt to infer the canonical query from the content. A guessed canonical query will silently corrupt every downstream classification.

### Step 2 — Search the SERP for the canonical query (US locale)

With the canonical query in hand, run a Google search in the US locale (signed-out / incognito to avoid personalization bias). The US is the default locale for this skill; override only if the page explicitly targets another market.

Gather two artifacts from the SERP:

1. **The top-ranking page** (organic position 1) — its URL is the input for Step 3.
2. **The top 3 ranking pages** (organic positions 1–3) — their URLs are the input for Step 4.

### Step 3 — Pull every keyword the top-ranking page ranks for

Use a keyword intelligence tool (Ahrefs, Semrush, or equivalent) to retrieve the full list of organic keywords the position-1 page ranks for. In Ahrefs this is **Site Explorer → paste the URL → Organic Keywords**. Filter to a sensible volume floor (e.g., ≥10/month) to drop long-tail noise.

This list is the **raw query pool** that will be split into secondary queries and supplementary queries in Step 5.

### Step 4 — Scrape headers from the top 3 ranking pages

Open each of the top 3 ranking pages and extract every **H1, H2, and H3** heading. Each heading is a query in disguise — competitor pages used these as section labels because they answer a related search.

Add these headings to the raw query pool from Step 3, de-duplicating against keywords already in the pool.

Headings reveal three classes of query:

- **H1s** confirm (or challenge) the canonical query. If all three pages have an H1 that paraphrases the user's canonical query → canonical query is correctly chosen. If their H1s diverge from the user's canonical query → flag this to the user; the canonical query may be wrong or the SERP may have shifted.
- **Reworded H1s** are candidate secondary queries.
- **H2s and H3s** are candidate supplementary queries.

### Step 5 — Classify each query in the pool

For every query in the raw pool (keywords from Step 3 + headers from Step 4), apply this decision:

**It is a secondary query if** it would be answered by the same body content as the canonical query (Section 4.2 selection rule). Same intent, different words.

**It is a supplementary query if** it adds a qualifier — weight, carrier, use case, speed, geography — and answering it requires a distinct paragraph, section, or table (Section 4.3 selection rule).

**Confirm supplementary classification with the SERP test (Section 4.3).** Search the candidate query on Google and inspect the top 3 results:

- If the candidate appears as the **H1 / page title** of the top 3 → it is someone else's main query. It has standalone-article demand and may belong on its own page rather than as a subsection here.
- If the candidate appears only as an **H2 / H3** inside larger articles in the top 3 → it is correctly a supplementary query.

**Discard** any query in the pool that is not topically related to the canonical query.

### Step 6 — Cluster, label, and identify contextual borders

Once every query is classified:

1. **Cluster supplementary queries** by their shared qualifier dimension (weight queries together, carrier queries together, etc.). Within each cluster, sub-cluster by specific value to form H3s under each H2.
2. **Label each cluster** as a micro context — combine the canonical query's intent with the cluster's qualifier to form the H2 text (Section 4.4 selection rule). H3 labels are derived the same way for sub-clusters.
3. **Identify contextual borders** between adjacent micro contexts using People-Also-Ask and Related Searches that bridge two dimensions (Section 4.5 selection rule). If no PAA exists for a seam, write a transition query that captures the natural reading bridge.

### Step 7 — Extract topical-coverage inputs (context terms, topical entries, main entities)

Steps 1–6 produce the query taxonomy (page structure). Step 7 adds the **topical coverage** inputs (what must be mentioned). Three extractions, run in parallel:

1. **Context terms (15–40).** Pull from three sources and merge:
   - **Competitor pages (top 3).** Run noun-phrase / keyphrase extraction on the body text — TextRazor, Diffbot Natural Language, or a local KeyBERT pass.
   - **Google Knowledge Graph** entry for the canonical query (if one exists) — its "described by" and "related" fields list domain vocabulary.
   - **Manual domain glossary.** Domain experts know the vocabulary; if available, augment with their list.
   - De-duplicate; drop any term that is also a full query (those are queries, not context terms).

2. **Topical entries (6–15).** Start from the H2/H3 headings of the top 3 pages (already gathered in Step 4). Every micro context from Step 6 is a topical entry. Add any other sub-topic that appears in competitor headings but did *not* become a micro context — those are passing-mention entries for Main Content.

3. **Main entities (5–20).** Run named-entity recognition (NER) on the top 3 competitor pages, filter to proper nouns / brand names / product names central to the topic. Augment with the Google Knowledge Graph's "related entities" panel. Manual review removes incidental mentions.

### Step 8 — Identify residual queries (FAQ source)

After Steps 1–7, identify what's left over. Pull from three sources and merge:

1. **People-Also-Ask block** for the canonical query on Google US — every PAA question is a residual candidate.
2. **Related Searches** at the SERP footer for the canonical query — short-tail variants that didn't fit secondary or supplementary buckets.
3. **The position-1 page's keyword list** (from Step 3) — any query that wasn't classified as canonical / secondary / supplementary in Step 5 and is still topically related to the canonical query.

Filter the merged list:

- Discard queries that are noise (off-topic, branded competitor queries, navigational queries).
- Keep queries that read as natural questions or can be rephrased as one without forcing.
- Aim for 5–20 final entries.

These become `residual_queries[]`. Module 5 (FAQ) surfaces them as H3 questions with 40-word extractive answers.

---

## 7. Tool Integration

Each row in the table maps a derivation step (Section 6) to the tools that produce its inputs. The workflow is SERP-anchored: the canonical query (user input) seeds a Google search, and the top-ranking page + top 3 headers feed the full classification.

| Input | Derivation step | Primary tool | Secondary | Where / how |
|---|---|---|---|---|
| Canonical query | Step 1 | **USER INPUT** | — | Not derivable from any tool. If missing, hard-stop and ask the user (Section 6, Step 1). |
| SERP results for the canonical query (US locale) | Step 2 | Google (US, signed-out / incognito) | SERPapi, DataForSEO, ScrapingBee | Incognito avoids personalization bias. Note positions 1 (for Step 3) and 1–3 (for Step 4). |
| Full keyword list of the top-ranking page | Step 3 | Ahrefs Site Explorer → Organic Keywords | Semrush → Domain → Organic Search | Paste the position-1 URL. Filter volume ≥10/month to remove long-tail noise. |
| H1 / H2 / H3 headers of top 3 ranking pages | Step 4 | Browser DOM inspection (`document.querySelectorAll('h1,h2,h3')`) | Screaming Frog Custom Extraction (CSS selectors `h1,h2,h3`); manual copy | One tab per page; Screaming Frog scales if you do this often. |
| Secondary vs. supplementary classification | Step 5 | Manual judgment using Section 4.2 / 4.3 rules | AI assist (paste query + canonical query and ask "same intent or different facet?") | Decision-tree on each query in the pool. |
| SERP confirmation test for supplementary candidates | Step 5 | Google SERP for the candidate query | Manual review of top 3 pages' H1s | "Does this query appear as an H1 anywhere in the top 3?" — No = confirmed supplementary. |
| Clustering supplementary queries → micro contexts | Step 6 | Spreadsheet pivot tagged by qualifier dimension | AI sentence embeddings (OpenAI / Voyage), cosine similarity ≥0.7 | Tag each query with its qualifier (weight / carrier / speed / use case / geography); group by tag. |
| Micro context labels (H2 / H3 text) | Step 6 | Manual — the writer composes the label | — | Combine canonical query intent + cluster qualifier. |
| Contextual borders | Step 6 | Google SERP People-Also-Ask | AlsoAsked.com, SERP Related Searches | For each pair of adjacent micro contexts, pull PAA and pick a bridging query, or write one. |
| Context terms | Step 7 | Keyphrase extraction on top 3 competitor pages (TextRazor, KeyBERT, Diffbot NL) | Google Knowledge Graph "described by" fields; manual domain glossary | Merge sources, drop full-query strings, de-duplicate. |
| Topical entries | Step 7 | H2 / H3 headers from top 3 competitor pages (already gathered in Step 4) | Manual additions from domain knowledge | Every micro context is a topical entry; add other competitor sub-topics that didn't become H2s. |
| Main entities | Step 7 | Named-entity recognition (NER) on top 3 competitor pages — spaCy, TextRazor, Google Cloud NL | Google Knowledge Graph "related entities" panel | Filter to proper nouns / brands / products central to the topic. |
| Residual queries | Step 8 | Google SERP People-Also-Ask + Related Searches | Long-tail filter of Step 3 keyword list; AlsoAsked.com | Merge sources; discard noise; keep 5–20 question-form queries that didn't fit secondary/supplementary buckets. |

**Minimum viable stack.** Browser + Ahrefs covers the full process: Ahrefs for Step 3, browser for Steps 2 / 4 / 5 / 6.

**No-paid-tool fallback.** Without Ahrefs or Semrush, Step 3 (full keyword list for the position-1 page) is the only step that loses depth. Substitute with: (a) GSC Queries for your own page if it already ranks, and (b) People-Also-Ask + Related Searches expansion off the canonical query. Steps 2, 4, 5, and 6 work on a free Google SERP alone.

**Locale note.** US is the default. If the page targets a different market, run Step 2 in that locale (`google.co.uk`, `google.com.au`, etc.) and pull keywords with the corresponding country filter in Step 3.

---

## 8. Input Contract — What Para-Checker Modules Receive

Every section module of `para-checker` receives the same structured object derived from this reference.

```json
{
  "central_entity": {
    "canonical_query": "what is the cheapest way to send a package",
    "macro_context": "Help users find and select the lowest-cost option for sending a package"
  },
  "secondary_queries": [
    "what is the least expensive way to ship a package",
    "most inexpensive way to ship a package",
    "best way to ship a package",
    "cost to ship a package"
  ],
  "supplementary_queries": [
    { "query": "cheapest way to ship 20 lb package", "micro_context_id": "weight", "sub_micro_context_id": "medium" },
    { "query": "cheapest way to ship a 2lb package", "micro_context_id": "weight", "sub_micro_context_id": "light" },
    { "query": "cheapest way to ship 15 lb package", "micro_context_id": "weight", "sub_micro_context_id": "medium" },
    { "query": "cheapest way to send heavy package", "micro_context_id": "weight", "sub_micro_context_id": "heavy" },
    { "query": "which shipping company is the cheapest", "micro_context_id": "carriers", "sub_micro_context_id": null },
    { "query": "cheapest shipping for ecommerce", "micro_context_id": "ecommerce", "sub_micro_context_id": null },
    { "query": "how do you ship a package", "micro_context_id": "howto", "sub_micro_context_id": null }
  ],
  "micro_contexts": [
    {
      "id": "weight",
      "h2_label": "Cheapest Way to Ship a Package Based on Weight",
      "sub_micro_contexts": [
        { "id": "light",  "h3_label": "Light packages (≤5 lb)" },
        { "id": "medium", "h3_label": "Medium packages (6–20 lb)" },
        { "id": "heavy",  "h3_label": "Heavy packages (20+ lb)" }
      ]
    },
    { "id": "carriers", "h2_label": "Cheapest Shipping Carriers Compared", "sub_micro_contexts": [] },
    { "id": "ecommerce", "h2_label": "Cheapest Shipping for E-commerce Sellers", "sub_micro_contexts": [] },
    { "id": "howto", "h2_label": "How to Ship a Package — Step by Step", "sub_micro_contexts": [] }
  ],
  "contextual_borders": [
    {
      "between": ["main_content", "weight"],
      "transition_query": "what role does package weight play in shipping cost",
      "suggested_h2_heading": "What role does package weight play in shipping cost?"
    },
    {
      "between": ["weight", "carriers"],
      "transition_query": "does the cheapest carrier change with package weight",
      "suggested_h2_heading": "Does the cheapest carrier change with package weight?"
    },
    {
      "between": ["carriers", "ecommerce"],
      "transition_query": "is cheap shipping different for online stores",
      "suggested_h2_heading": "Is cheap shipping different for online stores?"
    },
    {
      "between": ["ecommerce", "howto"],
      "transition_query": "how do you actually ship a package once you've chosen the cheapest option",
      "suggested_h2_heading": "How do you actually ship a package once you've chosen the cheapest option?"
    }
  ],
  "context_terms": [
    "shipping rates", "postage", "parcel", "courier", "package dimensions",
    "dimensional weight", "ground shipping", "expedited shipping", "time-in-transit",
    "delivery confirmation", "package tracking", "insurance", "packaging materials",
    "shipping zones", "flat-rate shipping", "prepaid label", "drop-off location",
    "pickup service", "weight tier", "oversize surcharge"
  ],
  "topical_entries": [
    { "label": "Weight-based pricing", "becomes_micro_context": "weight" },
    { "label": "Carrier comparison", "becomes_micro_context": "carriers" },
    { "label": "E-commerce shipping", "becomes_micro_context": "ecommerce" },
    { "label": "Process / how-to", "becomes_micro_context": "howto" },
    { "label": "Dimensional weight rules", "becomes_micro_context": null },
    { "label": "Insurance options", "becomes_micro_context": null }
  ],
  "main_entities": [
    "USPS", "UPS", "FedEx", "DHL",
    "USPS Priority Mail", "USPS Ground Advantage", "USPS First-Class Package",
    "UPS Ground", "UPS SurePost", "FedEx Ground", "FedEx Home Delivery",
    "Pirate Ship", "ShipStation", "Easyship"
  ],
  "residual_queries": [
    "do USPS flat-rate boxes weigh more than what's inside",
    "can I ship a package without going to the post office",
    "what happens if my package is over the weight limit",
    "are shipping rates cheaper on weekdays",
    "does package size matter more than weight",
    "can I reuse old boxes for shipping",
    "is it cheaper to ship from home or a UPS store"
  ]
}
```

If any required field is missing, the consuming module returns `BLOCKED — missing input` rather than proceeding with partial data.

---

## 9. Vocabulary Reconciliation — Changes Required in the First Fold Reference

The First Fold reference (`para-checker-first-fold-reference.md`) was drafted before this taxonomy was finalized. Its field names need to align with the canonical vocabulary defined here.

| First Fold reference (current) | This reference (canonical) | Action |
|---|---|---|
| `central_entity` | `central_entity.canonical_query` | Update — central entity is the wrapper; canonical query is the field |
| `canonical_query` | `central_entity.canonical_query` | Same field, now nested under `central_entity` |
| `phrase_variations` | `secondary_queries` | **Rename** — these are query variations, not phrase variations |
| `dominant_intent` | `central_entity.macro_context` | Rename — frame as macro context, not dominant intent |

The First Fold reference's seven rules don't change in substance; only the input field names referenced in Section 2 (Required Inputs) and Section 4 (Output Contract) need updating. The same rename applies to every future section module — none should use the old vocabulary.

---

## 10. Suite Context

`para-checker` is a six-module skill. This file is the **shared inputs reference** that all six modules consume. It is not itself an audit module.

| Audit modules | Role |
|---|---|
| `para-checker-first-fold-reference.md` | Above-the-fold initial contact |
| `para-checker-main-content-reference.md` | The macro context — primary H2s |
| `para-checker-supplementary-content-reference.md` | The micro contexts — H3s within each H2 |
| `para-checker-contextual-border-reference.md` | Transition queries at section seams |
| `para-checker-faq-reference.md` | Extractive Q&A, schema readiness |
| `para-checker-closing-reference.md` | Summary, CTA, no new information |

| Shared reference (this file) | Role |
|---|---|
| `para-checker-shared-inputs-reference.md` | Defines the query taxonomy that drives every module above |

Every module above consumes the input contract in Section 8 of this file. No module derives its own taxonomy; all derivation happens once, here, and propagates downstream.
