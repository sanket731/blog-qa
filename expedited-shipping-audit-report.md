# Para Checker Audit Report — Expedited Shipping: What It Is, When to Use It & How to Set It Up

**Canonical query:** `expedited shipping`
**Audited:** 2026-05-12T11:43:30.312278Z
**Overall score:** **51.9%** — **FAIL**

## Weighted Breakdown

| # | Module | Score | Weight | Weighted contribution |
|---|---|---:|---:|---:|
| 1 | First Fold | 71.4% | 25% | 17.86 |
| 2 | Main Content | 45.5% | 25% | 11.36 |
| 3 | Supplementary Content | 77.5% | 20% | 15.50 |
| 4 | Contextual Border | 0.0% | 10% | 0.00 |
| 5 | FAQ | 59.1% | 10% | 5.91 |
| 6 | Closing | 12.5% | 10% | 1.25 |
| | **Overall** | — | 100% | **51.9** |

## Top Priorities to Fix

1. **(M1 — First Fold, 25% weight)** rule_2_extractive_answer
2. **(M1 — First Fold, 25% weight)** rule_4_query_variations
3. **(M2 — Main Content, 25% weight)** rule_m_ac_answer_capsule
4. **(M2 — Main Content, 25% weight)** rule_m2a_context_terms_coverage
5. **(M2 — Main Content, 25% weight)** rule_m2c_main_entities_coverage

## Module 1 — First Fold (71.4%)

Rules: 5/7 PASS — weighted contribution 17.86

### Failed / Needs Review

- **rule_2_extractive_answer → FAIL**
  - Evidence: _Expedited shipping is a premium shipping service for offering faster product delivery compared to standard services. Know how much it costs, when you should use it and much more in this blog._
  - `word_count`: 32
  - `contains_meta_reference`: False
  - `in_band_36_44`: False
  - `position_below_h1_before_keypoints`: True
- **rule_4_query_variations → FAIL**
  - `canonical_mentions`: 2
  - `variations_found`: []
  - `variation_mention_total`: 0
  - `density_percent`: 1.61
  - `first_fold_words`: 124

### Passed rules

<details>
<summary>5 rule(s) passed — click to expand</summary>

- ✓ rule_1_intent_match
- ✓ rule_3_semantic_payload
- ✓ rule_5_topic_sentence
- ✓ rule_6_atomicity
- ✓ rule_7_length_density

</details>

## Module 2 — Main Content (45.5%)

Rules: 5/11 PASS — weighted contribution 11.36

### Failed / Needs Review

- **rule_m_ac_answer_capsule → FAIL**
  - Evidence: _Expedited shipping is any service that delivers faster than a carrier's standard ground option. That's it. The term itself isn't standardized — "expedited" at one carrier might mean 2-day delivery, wh…_
  - `word_count`: 35
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `contains_canonical_query`: True
- **rule_m2a_context_terms_coverage → FAIL**
  - `total_terms`: 28
  - `found`: 5
  - `missing`: ['ground shipping', 'standard shipping', 'delivery time', 'transit time', 'next-day delivery', 'overnight delivery', '2-day shipping', '3-day shipping', 'courier', 'service tier', 'shipping cost', 'processing time', 'tracking', 'insurance', 'branded tracking', 'label generation', 'rate comparison', 'shipping options', 'priority shipping', 'express delivery', 'domestic shipping', 'international shipping', 'freight shipping']
- **rule_m2c_main_entities_coverage → FAIL**
  - `total_entities`: 16
  - `found`: 11
  - `missing`: ['USPS Priority Mail Express', 'UPS Next Day Air Saver', 'FedEx Standard Overnight', 'FedEx Express', 'Easyship']
- **rule_m2b_topical_entries_coverage → FAIL**
  - Evidence: _Main Content covers Definition + Service tiers well, but Cost, Carrier comparison, Comparison-vs-standard, Use cases, Setup process, Tracking-insurance, International — most are absent at summary leve…_
  - `covered_summary_level`: ['Definition of expedited shipping', 'Service tiers (same-day, next-day, 2-day, 3-day)']
  - `missing_or_inadequate`: ['Cost ranges and factors', 'Carrier-specific options (USPS, UPS, FedEx)', 'Expedited vs standard vs express comparison', 'When to use expedited (use cases)', 'Setup process for ecommerce', 'Tracking and insurance for expedited']
- **rule_m3_summary_level → FAIL**
  - Evidence: _Service tiers sub-topic gets a 4-bullet expansion plus a 'key distinction' callout paragraph — that's deeper than a 1–3 sentence summary mention; tiers are the article's natural sub-topic and could be…_
  - `topics_exceeding_3_sentences`: ['Service tiers (4 bullets + \u200eexplanation paragraph)']
- **rule_m4_micro_context_preview → FAIL**
  - Evidence: _Main Content covers tiers (which previews 'speed'), but does NOT name or hint at the downstream sections: cost, carriers, comparison, use_cases, how_to._
  - `previewed`: ['speed (via tiers)']
  - `missing_previews`: ['cost', 'carriers', 'comparison', 'use_cases', 'how_to']

### Passed rules

<details>
<summary>5 rule(s) passed — click to expand</summary>

- ✓ rule_m1_section_placement
- ✓ rule_m5_internal_links
- ✓ rule_5_topic_sentence
- ✓ rule_6_atomicity
- ✓ rule_7_length_density

</details>

## Module 3 — Supplementary Content (77.5%)

Rules: 31/40 PASS — weighted contribution 15.50

### Failed / Needs Review

- **[How Fast is Expedited Shipping?] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False
- **[How Fast is Expedited Shipping?] rule_6_atomicity → FAIL**
  - Evidence: _Section mixes a generic 'on average 2-3 days' paragraph, then domestic-specific, then international, then tracking-and-insurance promotion of Easyship — multiple sub-ideas in one section. The Easyship…_
- **[How Much Does Expedited Shipping Cost?] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False
- **[6 Reasons to Use Expedited Shipping Service] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False
- **[6 Reasons to Use Expedited Shipping Service] rule_s4_h3_coverage → FAIL**
  - `expected_flat`: True
  - `actual_h3s_present`: ['1. To save time', '2. To ship perishable items', '3. To win (or retain) customers', '4. To increase profits', '5. To reduce damage', '6. Save on storage']
- **[6 Reasons to Use Expedited Shipping Service] rule_s5a_synonym_entity_coverage → FAIL**
  - Evidence: _Section is heavy on 'express shipping' but light on related entities — no specific carriers/products/services named beyond a generic 'service'. Only 1-2 distinct related entities._
  - `synonym_count`: 3
  - `related_entity_count`: 1
- **[How to Set Up Expedited Shipping for Your Store] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False
- **[How to Set Up Expedited Shipping for Your Store] rule_s4_h3_coverage → FAIL**
  - `expected_flat`: True
  - `actual_h3s_present`: ['Step 1: Audit your carrier options.', 'Step 2: Decide on your pricing strategy.', 'Step 3: Set clear expectations at checkout.', 'Step 4: Automate where possible.', 'Step 5: Monitor and adjust.']
- **[How to Set Up Expedited Shipping for Your Store] rule_5_topic_sentence → FAIL**
  - Evidence: _Opening 'Knowing why to offer expedited shipping is one thing. Here's the practical how:' — meta-narrative transition._

### Passed rules

<details>
<summary>31 rule(s) passed — click to expand</summary>

- ✓ [How Fast is Expedited Shipping?] rule_s1_structural_identity
- ✓ [How Fast is Expedited Shipping?] rule_s4_h3_coverage
- ✓ [How Fast is Expedited Shipping?] rule_s5b_mattr
- ✓ [How Fast is Expedited Shipping?] rule_s2_macro_callback
- ✓ [How Fast is Expedited Shipping?] rule_s5a_synonym_entity_coverage
- ✓ [How Fast is Expedited Shipping?] rule_s6_supplementary_query_coverage
- ✓ [How Fast is Expedited Shipping?] rule_5_topic_sentence
- ✓ [How Fast is Expedited Shipping?] rule_7_length_density
- ✓ [How Much Does Expedited Shipping Cost?] rule_s1_structural_identity
- ✓ [How Much Does Expedited Shipping Cost?] rule_s4_h3_coverage
- ✓ [How Much Does Expedited Shipping Cost?] rule_s5b_mattr
- ✓ [How Much Does Expedited Shipping Cost?] rule_s2_macro_callback
- ✓ [How Much Does Expedited Shipping Cost?] rule_s5a_synonym_entity_coverage
- ✓ [How Much Does Expedited Shipping Cost?] rule_s6_supplementary_query_coverage
- ✓ [How Much Does Expedited Shipping Cost?] rule_5_topic_sentence
- ✓ [How Much Does Expedited Shipping Cost?] rule_6_atomicity
- ✓ [How Much Does Expedited Shipping Cost?] rule_7_length_density
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_s1_structural_identity
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_s5b_mattr
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_s2_macro_callback
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_s6_supplementary_query_coverage
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_5_topic_sentence
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_6_atomicity
- ✓ [6 Reasons to Use Expedited Shipping Service] rule_7_length_density
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_s1_structural_identity
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_s5b_mattr
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_s2_macro_callback
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_s5a_synonym_entity_coverage
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_s6_supplementary_query_coverage
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_6_atomicity
- ✓ [How to Set Up Expedited Shipping for Your Store] rule_7_length_density

</details>

## Module 4 — Contextual Border (0.0%)

Rules: 0/42 PASS — weighted contribution 0.00

### Failed / Needs Review

- **[Border #0] rule_cb1_structural_form → FAIL**
  - `reason`: border not found in article
- **[Border #0] rule_cb2_grouper_question → FAIL**
  - `reason`: border not found in article
- **[Border #0] rule_cb3_position → FAIL**
  - `reason`: border not found in article
- **[Border #0] rule_cb4_inputs_mapping → FAIL**
  - `reason`: missing from article
- **[Border #0] rule_5_topic_sentence → FAIL**
  - Evidence: _Border missing from article._
- **[Border #0] rule_6_atomicity → FAIL**
  - Evidence: _Border missing from article._
- **[Border #0] rule_7_length_density → FAIL**
  - Evidence: _Border missing from article._
- **[Border #1] rule_cb1_structural_form → FAIL**
  - `reason`: border not found in article
- **[Border #1] rule_cb2_grouper_question → FAIL**
  - `reason`: border not found in article
- **[Border #1] rule_cb3_position → FAIL**
  - `reason`: border not found in article
- **[Border #1] rule_cb4_inputs_mapping → FAIL**
  - `reason`: missing from article
- **[Border #1] rule_5_topic_sentence → FAIL**
  - Evidence: _Border missing from article._
- **[Border #1] rule_6_atomicity → FAIL**
  - Evidence: _Border missing from article._
- **[Border #1] rule_7_length_density → FAIL**
  - Evidence: _Border missing from article._
- **[Border #2] rule_cb1_structural_form → FAIL**
  - `reason`: border not found in article
- **[Border #2] rule_cb2_grouper_question → FAIL**
  - `reason`: border not found in article
- **[Border #2] rule_cb3_position → FAIL**
  - `reason`: border not found in article
- **[Border #2] rule_cb4_inputs_mapping → FAIL**
  - `reason`: missing from article
- **[Border #2] rule_5_topic_sentence → FAIL**
  - Evidence: _Border missing from article._
- **[Border #2] rule_6_atomicity → FAIL**
  - Evidence: _Border missing from article._
- **[Border #2] rule_7_length_density → FAIL**
  - Evidence: _Border missing from article._
- **[Border #3] rule_cb1_structural_form → FAIL**
  - `reason`: border not found in article
- **[Border #3] rule_cb2_grouper_question → FAIL**
  - `reason`: border not found in article
- **[Border #3] rule_cb3_position → FAIL**
  - `reason`: border not found in article
- **[Border #3] rule_cb4_inputs_mapping → FAIL**
  - `reason`: missing from article
- **[Border #3] rule_5_topic_sentence → FAIL**
  - Evidence: _Border missing from article._
- **[Border #3] rule_6_atomicity → FAIL**
  - Evidence: _Border missing from article._
- **[Border #3] rule_7_length_density → FAIL**
  - Evidence: _Border missing from article._
- **[Border #4] rule_cb1_structural_form → FAIL**
  - `reason`: border not found in article
- **[Border #4] rule_cb2_grouper_question → FAIL**
  - `reason`: border not found in article
- **[Border #4] rule_cb3_position → FAIL**
  - `reason`: border not found in article
- **[Border #4] rule_cb4_inputs_mapping → FAIL**
  - `reason`: missing from article
- **[Border #4] rule_5_topic_sentence → FAIL**
  - Evidence: _Border missing from article._
- **[Border #4] rule_6_atomicity → FAIL**
  - Evidence: _Border missing from article._
- **[Border #4] rule_7_length_density → FAIL**
  - Evidence: _Border missing from article._
- **[Border #5] rule_cb1_structural_form → FAIL**
  - `reason`: border not found in article
- **[Border #5] rule_cb2_grouper_question → FAIL**
  - `reason`: border not found in article
- **[Border #5] rule_cb3_position → FAIL**
  - `reason`: border not found in article
- **[Border #5] rule_cb4_inputs_mapping → FAIL**
  - `reason`: missing from article
- **[Border #5] rule_5_topic_sentence → FAIL**
  - Evidence: _Border missing from article._
- **[Border #5] rule_6_atomicity → FAIL**
  - Evidence: _Border missing from article._
- **[Border #5] rule_7_length_density → FAIL**
  - Evidence: _Border missing from article._

## Module 5 — FAQ (59.1%)

Rules: 13/22 PASS — weighted contribution 5.91

### Failed / Needs Review

- **[Section-level] rule_f3_residual_coverage → FAIL**
  - `expected_residuals_from_input`: 13
  - `matched_in_faq`: 4
  - `missing_from_inputs`: ['is expedited shipping worth it', 'standard vs expedited shipping', 'express vs expedited shipping', 'what is rush shipping', 'free expedited shipping', 'expedited shipping from china', 'expedited shipping from outside us', 'what is expedited trucking', 'what is expedited freight']
  - `note`: Dynamic residuals from Module 3 require Module 3 results — not handled deterministically.
- **[Q: 1. What is expedited shipping?] rule_f4_extractive_answer → FAIL**
  - Evidence: _Expedited shipping is a faster-than-standard delivery service that prioritizes speed, often using air transport or priority handling to deliver packages quickly._
  - `word_count`: 21
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: 1. What is expedited shipping?] rule_7_length_density → FAIL**
  - Evidence: _Answers are 15-21 words — below the 36-44 band. The under-length pulls Rule 7 toward 'over-tight'; per F4 the answers are already FAIL on word count._
- **[Q: 2. How long does expedited shipping take?] rule_f4_extractive_answer → FAIL**
  - Evidence: _It typically takes 1–3 business days, depending on the carrier, destination, and service level._
  - `word_count`: 15
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: 2. How long does expedited shipping take?] rule_7_length_density → FAIL**
  - Evidence: _Answers are 15-21 words — below the 36-44 band. The under-length pulls Rule 7 toward 'over-tight'; per F4 the answers are already FAIL on word count._
- **[Q: 3. How long do expedited orders take?] rule_f4_extractive_answer → FAIL**
  - Evidence: _Expedited orders usually arrive within 1–3 business days after dispatch, though processing time before shipping may add extra time._
  - `word_count`: 20
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: 3. How long do expedited orders take?] rule_7_length_density → FAIL**
  - Evidence: _Answers are 15-21 words — below the 36-44 band. The under-length pulls Rule 7 toward 'over-tight'; per F4 the answers are already FAIL on word count._
- **[Q: 4. Is 2-day shipping considered expedited?] rule_f4_extractive_answer → FAIL**
  - Evidence: _Yes, 2-day shipping is a common type of expedited shipping, as it is faster than standard delivery options._
  - `word_count`: 18
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: 4. Is 2-day shipping considered expedited?] rule_7_length_density → FAIL**
  - Evidence: _Answers are 15-21 words — below the 36-44 band. The under-length pulls Rule 7 toward 'over-tight'; per F4 the answers are already FAIL on word count._

### Passed rules

<details>
<summary>13 rule(s) passed — click to expand</summary>

- ✓ [Section-level] rule_f1_section_form_placement
- ✓ [Q: 1. What is expedited shipping?] rule_f2_real_query_phrasing
- ✓ [Q: 1. What is expedited shipping?] rule_5_topic_sentence
- ✓ [Q: 1. What is expedited shipping?] rule_6_atomicity
- ✓ [Q: 2. How long does expedited shipping take] rule_f2_real_query_phrasing
- ✓ [Q: 2. How long does expedited shipping take] rule_5_topic_sentence
- ✓ [Q: 2. How long does expedited shipping take] rule_6_atomicity
- ✓ [Q: 3. How long do expedited orders take?] rule_f2_real_query_phrasing
- ✓ [Q: 3. How long do expedited orders take?] rule_5_topic_sentence
- ✓ [Q: 3. How long do expedited orders take?] rule_6_atomicity
- ✓ [Q: 4. Is 2-day shipping considered expedite] rule_f2_real_query_phrasing
- ✓ [Q: 4. Is 2-day shipping considered expedite] rule_5_topic_sentence
- ✓ [Q: 4. Is 2-day shipping considered expedite] rule_6_atomicity

</details>

## Module 6 — Closing (12.5%)

Rules: 1/8 PASS — weighted contribution 1.25

### Failed / Needs Review

- **rule_cl2_body_length → FAIL**
  - `sentence_count`: 7
  - `paragraph_count`: 3
- **rule_cl4_no_keyword_stuffing → FAIL**
  - `canonical_query_mentions`: 2
  - `secondary_query_mentions_total`: 0
  - `combined_mention_count`: 2
- **rule_cl5_strict_scope → FAIL**
  - Evidence: _Contains a CTA: 'Sign up for free to see how we can help…' — CTAs are explicitly disallowed in Closing per Rule CL5._
  - `links_found`: 0
  - `has_lists`: False
  - `has_images`: False
  - `has_cta`: True
- **rule_cl3_summary_semantics → FAIL**
  - Evidence: _Closing pivots to an Easyship product pitch rather than restating the canonical answer about what expedited shipping is. Three paragraphs talking about customer preferences, carriers, and Easyship sig…_
  - `answers_canonical_query`: no
  - `is_rephrased`: True
  - `drifts_to_product_pitch`: True
- **rule_5_topic_sentence → FAIL**
  - Evidence: _Opening 'Today, most online shoppers prefer to have their orders delivered as soon as possible.' is informative but generic — doesn't restate the canonical answer. Subsequent paragraphs open with carr…_
- **rule_6_atomicity → FAIL**
  - Evidence: _Three paragraphs covering customer behavior, carrier landscape, and Easyship product pitch — multiple sub-ideas. Closing should be one atomic summary._
- **rule_7_length_density → FAIL**
  - Evidence: _Section runs 7 sentences across 3 paragraphs with promotional padding ('Sign up for free…'). Significantly over the 1–3 sentence band imposed by Rule CL2._

### Passed rules

<details>
<summary>1 rule(s) passed — click to expand</summary>

- ✓ rule_cl1_section_placement

</details>

## Appendix — Derived Inputs

```json
{
  "central_entity": {
    "canonical_query": "expedited shipping",
    "macro_context": "Help merchants and shoppers understand what expedited shipping is, what it costs, how fast it is, when to use it, and how to set it up",
    "intent_type": "explainer"
  },
  "secondary_queries": [
    "what is expedited shipping",
    "expedited shipping meaning",
    "what does expedited shipping mean",
    "expedited shipping definition",
    "define expedited shipping",
    "what's expedited shipping",
    "whats expedited shipping",
    "expedited shipping service",
    "expedited shipping services",
    "shipping expedited",
    "expediting shipping"
  ],
  "supplementary_queries": [
    {
      "query": "how long does expedited shipping take",
      "micro_context_id": "speed",
      "sub_micro_context_id": null
    },
    {
      "query": "how fast is expedited shipping",
      "micro_context_id": "speed",
      "sub_micro_context_id": null
    },
    {
      "query": "how long is expedited shipping",
      "micro_context_id": "speed",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited shipping time",
      "micro_context_id": "speed",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited shipping cost",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "how much is expedited shipping",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "how much does expedited shipping cost",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "cost of expedited shipping",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "fedex expedited shipping",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "fedex"
    },
    {
      "query": "what is fedex expedited shipping",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "fedex"
    },
    {
      "query": "expedited shipping fedex",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "fedex"
    },
    {
      "query": "ups expedited shipping",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "ups"
    },
    {
      "query": "ups expedited shipping time",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "ups"
    },
    {
      "query": "expedited shipping ups",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "ups"
    },
    {
      "query": "usps expedited shipping",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "usps"
    },
    {
      "query": "expedited shipping usps",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "usps"
    },
    {
      "query": "standard vs expedited shipping",
      "micro_context_id": "comparison",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited shipping vs standard",
      "micro_context_id": "comparison",
      "sub_micro_context_id": null
    },
    {
      "query": "express vs expedited shipping",
      "micro_context_id": "comparison",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited freight shipping",
      "micro_context_id": "variants",
      "sub_micro_context_id": "freight"
    },
    {
      "query": "expedited international shipping",
      "micro_context_id": "variants",
      "sub_micro_context_id": "international"
    },
    {
      "query": "international expedited shipping",
      "micro_context_id": "variants",
      "sub_micro_context_id": "international"
    },
    {
      "query": "expedited domestic shipping",
      "micro_context_id": "variants",
      "sub_micro_context_id": "domestic"
    },
    {
      "query": "expedited ground shipping",
      "micro_context_id": "variants",
      "sub_micro_context_id": "ground"
    },
    {
      "query": "expedited car shipping",
      "micro_context_id": "variants",
      "sub_micro_context_id": "car"
    },
    {
      "query": "is expedited shipping worth it",
      "micro_context_id": "use_cases",
      "sub_micro_context_id": null
    },
    {
      "query": "how does expedited shipping work",
      "micro_context_id": "how_to",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited shipping options",
      "micro_context_id": "how_to",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited shipping company",
      "micro_context_id": "how_to",
      "sub_micro_context_id": null
    },
    {
      "query": "expedited shipping companies",
      "micro_context_id": "how_to",
      "sub_micro_context_id": null
    }
  ],
  "micro_contexts": [
    {
      "id": "speed",
      "h2_label": "How Fast is Expedited Shipping?",
      "type": "query_clustered",
      "sub_micro_contexts": []
    },
    {
      "id": "cost",
      "h2_label": "How Much Does Expedited Shipping Cost?",
      "type": "query_clustered",
      "sub_micro_contexts": []
    },
    {
      "id": "carriers",
      "h2_label": "Expedited Shipping by Carrier: USPS, UPS, FedEx, DHL",
      "type": "query_clustered",
      "sub_micro_contexts": [
        {
          "id": "usps",
          "h3_label": "USPS expedited shipping"
        },
        {
          "id": "ups",
          "h3_label": "UPS expedited shipping"
        },
        {
          "id": "fedex",
          "h3_label": "FedEx expedited shipping"
        }
      ]
    },
    {
      "id": "comparison",
      "h2_label": "Expedited Shipping vs. Standard Shipping",
      "type": "direct_comparison",
      "sub_micro_contexts": []
    },
    {
      "id": "use_cases",
      "h2_label": "Reasons to Use Expedited Shipping",
      "type": "evergreen",
      "sub_micro_contexts": []
    },
    {
      "id": "how_to",
      "h2_label": "How to Set Up Expedited Shipping for Your Store",
      "type": "evergreen",
      "sub_micro_contexts": []
    }
  ],
  "contextual_borders": [
    {
      "between": [
        "main_content",
        "speed"
      ],
      "transition_query": "how fast can expedited shipping actually deliver",
      "suggested_h2_heading": "How fast can expedited shipping actually deliver?"
    },
    {
      "between": [
        "speed",
        "cost"
      ],
      "transition_query": "is the speed of expedited shipping worth the cost",
      "suggested_h2_heading": "Is the speed of expedited shipping worth the cost?"
    },
    {
      "between": [
        "cost",
        "carriers"
      ],
      "transition_query": "which carrier offers the best expedited shipping value",
      "suggested_h2_heading": "Which carrier offers the best expedited shipping value?"
    },
    {
      "between": [
        "carriers",
        "comparison"
      ],
      "transition_query": "how does expedited shipping compare to standard or express",
      "suggested_h2_heading": "How does expedited shipping compare to standard or express shipping?"
    },
    {
      "between": [
        "comparison",
        "use_cases"
      ],
      "transition_query": "when should a merchant offer expedited shipping",
      "suggested_h2_heading": "When should a merchant offer expedited shipping?"
    },
    {
      "between": [
        "use_cases",
        "how_to"
      ],
      "transition_query": "how do you set up expedited shipping for an online store",
      "suggested_h2_heading": "How do you set up expedited shipping for an online store?"
    }
  ],
  "context_terms": [
    "ground shipping",
    "standard shipping",
    "premium shipping",
    "delivery time",
    "transit time",
    "business days",
    "next-day delivery",
    "overnight delivery",
    "2-day shipping",
    "3-day shipping",
    "same-day delivery",
    "carrier",
    "courier",
    "service tier",
    "shipping cost",
    "processing time",
    "customs clearance",
    "tracking",
    "insurance",
    "branded tracking",
    "label generation",
    "rate comparison",
    "shipping options",
    "priority shipping",
    "express delivery",
    "domestic shipping",
    "international shipping",
    "freight shipping"
  ],
  "topical_entries": [
    {
      "label": "Definition of expedited shipping",
      "becomes_micro_context": null
    },
    {
      "label": "Service tiers (same-day, next-day, 2-day, 3-day)",
      "becomes_micro_context": "speed"
    },
    {
      "label": "Transit time ranges",
      "becomes_micro_context": "speed"
    },
    {
      "label": "Cost ranges and factors",
      "becomes_micro_context": "cost"
    },
    {
      "label": "Carrier-specific options (USPS, UPS, FedEx)",
      "becomes_micro_context": "carriers"
    },
    {
      "label": "Expedited vs standard vs express comparison",
      "becomes_micro_context": "comparison"
    },
    {
      "label": "When to use expedited (use cases)",
      "becomes_micro_context": "use_cases"
    },
    {
      "label": "Setup process for ecommerce",
      "becomes_micro_context": "how_to"
    },
    {
      "label": "Tracking and insurance for expedited",
      "becomes_micro_context": null
    },
    {
      "label": "International expedited options",
      "becomes_micro_context": null
    },
    {
      "label": "Processing time vs transit time",
      "becomes_micro_context": null
    }
  ],
  "main_entities": [
    "USPS",
    "UPS",
    "FedEx",
    "DHL",
    "USPS Priority Mail",
    "USPS Priority Mail Express",
    "UPS Next Day Air",
    "UPS Next Day Air Saver",
    "UPS Second Day Air",
    "UPS Worldwide Expedited",
    "FedEx Priority Overnight",
    "FedEx Standard Overnight",
    "FedEx Express",
    "DHL Express",
    "Easyship",
    "Amazon"
  ],
  "residual_queries": [
    "what is expedited shipping",
    "how long does expedited shipping take",
    "how long do expedited orders take",
    "is 2-day shipping considered expedited",
    "is expedited shipping worth it",
    "standard vs expedited shipping",
    "express vs expedited shipping",
    "what is rush shipping",
    "free expedited shipping",
    "expedited shipping from china",
    "expedited shipping from outside us",
    "what is expedited trucking",
    "what is expedited freight"
  ]
}
```