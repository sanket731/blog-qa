# Para Checker Audit Report — Cheapest Way to Ship to Nigeria (2026)

**Canonical query:** `shipping to nigeria`
**Audited:** 2026-05-12T09:20:31.889821Z
**Overall score:** **50.5%** — **FAIL**

## Weighted Breakdown

| # | Module | Score | Weight | Weighted contribution |
|---|---|---:|---:|---:|
| 1 | First Fold | 42.9% | 25% | 10.71 |
| 2 | Main Content | 40.0% | 25% | 10.00 |
| 3 | Supplementary Content | 83.3% | 20% | 16.67 |
| 4 | Contextual Border | 0.0% | 10% | 0.00 |
| 5 | FAQ | 81.0% | 10% | 8.10 |
| 6 | Closing | 50.0% | 10% | 5.00 |
| | **Overall** | — | 100% | **50.5** |

## Top Priorities to Fix

1. **(M1 — First Fold, 25% weight)** rule_1_definition
2. **(M1 — First Fold, 25% weight)** rule_2_extractive_answer
3. **(M1 — First Fold, 25% weight)** rule_5_topic_sentence
4. **(M2 — Main Content, 25% weight)** rule_m1_section_placement
5. **(M2 — Main Content, 25% weight)** rule_m2a_context_terms_coverage

## Module 1 — First Fold (42.9%)

Rules: 3/7 PASS — weighted contribution 10.71

### Failed / Needs Review

- **rule_1_definition → FAIL**
  - Evidence: _Shipping to Nigeria in 2026 demands smart choices—balancing cost, speed, and complex customs rules to avoid delays, reduce fees, and deliver a seamless customer experience._
  - `word_count`: 26
  - `contains_canonical_query`: True
  - `is_definition_pattern`: False
- **rule_2_extractive_answer → FAIL**
  - Evidence: _**Key Points:**_
  - `word_count`: 2
  - `contains_meta_reference`: False
  - `in_band_36_44`: False
- **rule_5_topic_sentence → FAIL**
  - Evidence: _First sentences of P5–P7 are meta-narrative: 'This guide walks through…', 'We'll also flag…', 'By the end, you'll know…'._
  - `flagged_paragraphs`: [{'index': 5, 'first_sentence': 'This guide walks through the cheapest way to ship to Nigeria in 2026.', 'classification': 'meta-narrative'}, {'index': 6, 'first_sentence': "We'll also flag the recent 2026 changes you need to know — including the new $300 de minimis threshold, the 4% FOB levy that replaced CISS, and the expanded import prohibition list released in April 2026.", 'classification': 'meta-narrative'}, {'index': 7, 'first_sentence': "By the end, you'll know which courier fits your shipment profile, how to avoid surprise duties, and how to keep customers happy on delivery day.", 'classification': 'meta-narrative'}]
  - Suggested rewrite: Replace meta-narrative openers with informative claims about shipping to Nigeria. e.g., 'Live cost ranges, transit times by courier, customs rules, and a step-by-step process follow.' becomes 'Cost ranges run $20 to $160 for a 1 kg parcel, transit times span 2 days to 4 weeks…'
- **rule_6_atomicity → FAIL**
  - Evidence: _Opening sentence packs at least 3 sub-ideas: cost, speed, and customs complexity, joined by 'balancing… to avoid delays, reduce fees, and deliver a seamless customer experience.'_
  - `primary_offender`: Shipping to Nigeria in 2026 demands smart choices—balancing cost, speed, and complex customs rules to avoid delays, reduce fees, and deliver a seamless customer experience.
  - `sub_ideas_detected`: ['cost balancing', 'speed/transit', 'customs complexity', 'delays/fees/experience tradeoffs']

### Passed rules

<details>
<summary>3 rule(s) passed — click to expand</summary>

- ✓ rule_3_semantic_payload
- ✓ rule_4_query_variations
- ✓ rule_7_length_density

</details>

## Module 2 — Main Content (40.0%)

Rules: 4/10 PASS — weighted contribution 10.00

### Failed / Needs Review

- **rule_m1_section_placement → FAIL**
  - Evidence: _Cheapest Way to Ship to Nigeria: Key Things to Know_
  - `h2_position_after_first_fold`: 1
  - `heading_matches_overview_pattern`: False
  - `contains_canonical_noun_phrase`: False
  - `section_has_paragraphs`: True
- **rule_m2a_context_terms_coverage → FAIL**
  - `total_terms`: 28
  - `found`: 4
  - `missing`: ['shipping rates', 'customs duties', 'de minimis', 'CIF', 'FOB', 'DDP', 'DDU', 'Form M', 'PAAR', 'SONCAP', 'HS code', 'commercial invoice', 'packing list', 'bill of lading', 'air waybill', 'dimensional weight', 'chargeable weight', 'transit time', 'import duty', 'prohibited goods', 'branded tracking', 'landed cost', 'ecommerce', 'flat rate']
- **rule_m2c_main_entities_coverage → FAIL**
  - `total_entities`: 20
  - `found`: 4
  - `missing`: ['DHL Express', 'DHL Express Worldwide', 'FedEx International Priority', 'FedEx International Economy', 'USPS First-Class Package International', 'USPS Priority Mail International', 'USPS Priority Mail Express International', 'UPS Worldwide Saver', 'UPS Worldwide Expedited', 'NIPOST', 'Nigeria Customs Service', 'NAFDAC', 'Lagos', 'Abuja', 'Port Harcourt', 'Easyship']
- **rule_m2b_topical_entries_coverage → FAIL**
  - Evidence: _Only 1 short transition sentence + 6 bullets. Several topical entries (DDP vs DDU, Carrier comparison, Step-by-step how-to, Best courier per shipment profile) get zero treatment in this section._
  - `covered_summary_level`: ['Cost breakdown (partial)', 'Customs requirements (partial)', 'Prohibited goods (partial)']
  - `missing_or_inadequate`: ['DDP vs DDU', 'Step-by-step how-to', 'Best courier per shipment profile', 'Cheapest option (qualifier)', 'Carrier comparison detail']
  - Suggested rewrite: Expand Main Content from 6 bullets to 2–3 prose paragraphs that touch every topical entry in 1–3 sentences each.
- **rule_m4_micro_context_preview → FAIL**
  - Evidence: _Main Content mentions costs, customs, prohibited goods via bullets, but does NOT explicitly preview the downstream H2s (Cost, Time, Customs, How-to, Couriers) in order. There is no 'we'll cover X, the…_
  - `previewed_explicitly`: []
  - `previewed_indirectly_via_bullets`: ['cost', 'customs (partial)']
  - `missing_previews`: ['time', 'howto', 'carriers']
  - Suggested rewrite: Add a 1–2 sentence preview that names each downstream H2 — e.g., 'Below, we break down what shipping actually costs, how long parcels take, the customs rules you can't skip, the 7-step process, and which couriers fit which profile.'
- **rule_5_topic_sentence → FAIL**
  - Evidence: _First sentence: 'Here's the snapshot before we dive in.' — meta-narrative (announces what's coming, not what's true)._
  - `classification`: meta-narrative

### Passed rules

<details>
<summary>4 rule(s) passed — click to expand</summary>

- ✓ rule_m3_summary_level
- ✓ rule_m5_internal_links
- ✓ rule_6_atomicity
- ✓ rule_7_length_density

</details>

## Module 3 — Supplementary Content (83.3%)

Rules: 25/30 PASS — weighted contribution 16.67

### Failed / Needs Review

- **[Customs Requirements for Shipping to Nigeria] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False
- **[How to Ship to Nigeria in 7 Steps] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False
- **[How to Ship to Nigeria in 7 Steps] rule_s5a_synonym_entity_coverage → FAIL**
  - Evidence: _Section uses 'shipping/ship' but few synonyms; related entities limited (Nigeria Customs Service, NICIS II); only 2 distinct synonym variants and 2 related entities._
  - `synonym_count`: 2
  - `related_entity_count`: 2
- **[How to Ship to Nigeria in 7 Steps] rule_5_topic_sentence → FAIL**
  - Evidence: _'Here's the full shipping process, start to finish.' — meta-narrative._
- **[Best Couriers for Shipping to Nigeria] rule_s3_internal_links → FAIL**
  - `links_count`: 0
  - `banned_anchors`: []
  - `too_few_zero`: True
  - `too_many_6plus`: False

### Passed rules

<details>
<summary>25 rule(s) passed — click to expand</summary>

- ✓ [Customs Requirements for Shipping to Nigeria] rule_s1_structural_identity
- ✓ [Customs Requirements for Shipping to Nigeria] rule_s4_h3_coverage
- ✓ [Customs Requirements for Shipping to Nigeria] rule_s5b_mattr
- ✓ [Customs Requirements for Shipping to Nigeria] rule_s2_macro_callback
- ✓ [Customs Requirements for Shipping to Nigeria] rule_s5a_synonym_entity_coverage
- ✓ [Customs Requirements for Shipping to Nigeria] rule_s6_supplementary_query_coverage
- ✓ [Customs Requirements for Shipping to Nigeria] rule_5_topic_sentence
- ✓ [Customs Requirements for Shipping to Nigeria] rule_6_atomicity
- ✓ [Customs Requirements for Shipping to Nigeria] rule_7_length_density
- ✓ [How to Ship to Nigeria in 7 Steps] rule_s1_structural_identity
- ✓ [How to Ship to Nigeria in 7 Steps] rule_s4_h3_coverage
- ✓ [How to Ship to Nigeria in 7 Steps] rule_s5b_mattr
- ✓ [How to Ship to Nigeria in 7 Steps] rule_s2_macro_callback
- ✓ [How to Ship to Nigeria in 7 Steps] rule_s6_supplementary_query_coverage
- ✓ [How to Ship to Nigeria in 7 Steps] rule_6_atomicity
- ✓ [How to Ship to Nigeria in 7 Steps] rule_7_length_density
- ✓ [Best Couriers for Shipping to Nigeria] rule_s1_structural_identity
- ✓ [Best Couriers for Shipping to Nigeria] rule_s4_h3_coverage
- ✓ [Best Couriers for Shipping to Nigeria] rule_s5b_mattr
- ✓ [Best Couriers for Shipping to Nigeria] rule_s2_macro_callback
- ✓ [Best Couriers for Shipping to Nigeria] rule_s5a_synonym_entity_coverage
- ✓ [Best Couriers for Shipping to Nigeria] rule_s6_supplementary_query_coverage
- ✓ [Best Couriers for Shipping to Nigeria] rule_5_topic_sentence
- ✓ [Best Couriers for Shipping to Nigeria] rule_6_atomicity
- ✓ [Best Couriers for Shipping to Nigeria] rule_7_length_density

</details>

## Module 4 — Contextual Border (0.0%)

Rules: 0/28 PASS — weighted contribution 0.00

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

## Module 5 — FAQ (81.0%)

Rules: 34/42 PASS — weighted contribution 8.10

### Failed / Needs Review

- **[Section-level] rule_f3_residual_coverage → FAIL**
  - `expected_residuals_from_input`: 12
  - `matched_in_faq`: 8
  - `missing_from_inputs`: ['shipping from usa to nigeria takes how many days', 'temu shipping to nigeria', 'shein shipping to nigeria', 'amazon shipping to nigeria']
  - `note`: Dynamic residuals from Module 3 require Module 3 results — not handled deterministically.
- **[Q: What is the cheapest way to ship to Nigeria?] rule_f4_extractive_answer → FAIL**
  - Evidence: _USPS First-Class Package International is the cheapest option for parcels under 4 lb, with rates starting around $20. Transit takes 14 to 28 days. For faster delivery, DHL Express is the cheapest amon…_
  - `word_count`: 58
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: How long does it take to ship from the USA to Nige] rule_f4_extractive_answer → FAIL**
  - Evidence: _Express couriers like DHL and FedEx Priority deliver to Lagos in 2 to 4 business days. Economy services like USPS Priority Mail International take 6 to 10 business days. Postal options such as USPS Fi…_
  - `word_count`: 56
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: Do I need to pay customs duties to ship to Nigeria] rule_f4_extractive_answer → FAIL**
  - Evidence: _Shipments below $300 CIF generally clear duty-free under Nigeria's 2026 de minimis rule. Above $300, expect 5 to 20% import duty, 7.5% VAT, a 4% FOB levy, and other small fees — totalling 20 to 35% of…_
  - `word_count`: 60
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: What documents do I need to ship to Nigeria?] rule_f4_extractive_answer → FAIL**
  - Evidence: _Every commercial shipment needs a commercial invoice with HS codes, a packing list, and an air waybill or bill of lading. Larger or regulated shipments also need Form M, a Pre-Arrival Assessment Repor…_
  - `word_count`: 54
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: What is the cheapest courier from the US to Nigeri] rule_f4_extractive_answer → FAIL**
  - Evidence: _For ecommerce parcels under 4 lb, USPS First-Class Package International offers the lowest cost — though tracking is limited once NIPOST takes over. For higher-value or time-sensitive items, DHL Expre…_
  - `word_count`: 53
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: How does DDP shipping work to Nigeria?] rule_f4_extractive_answer → FAIL**
  - Evidence: _With Delivered Duty Paid (DDP), you collect duties and taxes from your customer at checkout, then pay them on the customer's behalf. The parcel arrives without surprise bills. DDU (Delivered Duty Unpa…_
  - `word_count`: 56
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False
- **[Q: Can I ship to Nigeria from countries other than th] rule_f4_extractive_answer → FAIL**
  - Evidence: _Yes — courier networks cover Nigeria from the UK, EU, China, India, Australia, and more. Transit times and pricing vary by origin. UK senders often use Royal Mail International or Parcelforce; EU send…_
  - `word_count`: 55
  - `in_band_36_44`: False
  - `has_meta_reference`: False
  - `has_link`: False

### Passed rules

<details>
<summary>34 rule(s) passed — click to expand</summary>

- ✓ [Section-level] rule_f1_section_form_placement
- ✓ [Q: What is the cheapest way to ship to Nige] rule_f2_real_query_phrasing
- ✓ [Q: What is the cheapest way to ship to Nige] rule_5_topic_sentence
- ✓ [Q: What is the cheapest way to ship to Nige] rule_6_atomicity
- ✓ [Q: What is the cheapest way to ship to Nige] rule_7_length_density
- ✓ [Q: How long does it take to ship from the U] rule_f2_real_query_phrasing
- ✓ [Q: How long does it take to ship from the U] rule_5_topic_sentence
- ✓ [Q: How long does it take to ship from the U] rule_6_atomicity
- ✓ [Q: How long does it take to ship from the U] rule_7_length_density
- ✓ [Q: Do I need to pay customs duties to ship ] rule_f2_real_query_phrasing
- ✓ [Q: Do I need to pay customs duties to ship ] rule_5_topic_sentence
- ✓ [Q: Do I need to pay customs duties to ship ] rule_6_atomicity
- ✓ [Q: Do I need to pay customs duties to ship ] rule_7_length_density
- ✓ [Q: What documents do I need to ship to Nige] rule_f2_real_query_phrasing
- ✓ [Q: What documents do I need to ship to Nige] rule_5_topic_sentence
- ✓ [Q: What documents do I need to ship to Nige] rule_6_atomicity
- ✓ [Q: What documents do I need to ship to Nige] rule_7_length_density
- ✓ [Q: Can I ship pharmaceuticals to Nigeria?] rule_f2_real_query_phrasing
- ✓ [Q: Can I ship pharmaceuticals to Nigeria?] rule_f4_extractive_answer
- ✓ [Q: Can I ship pharmaceuticals to Nigeria?] rule_5_topic_sentence
- ✓ [Q: Can I ship pharmaceuticals to Nigeria?] rule_6_atomicity
- ✓ [Q: Can I ship pharmaceuticals to Nigeria?] rule_7_length_density
- ✓ [Q: What is the cheapest courier from the US] rule_f2_real_query_phrasing
- ✓ [Q: What is the cheapest courier from the US] rule_5_topic_sentence
- ✓ [Q: What is the cheapest courier from the US] rule_6_atomicity
- ✓ [Q: What is the cheapest courier from the US] rule_7_length_density
- ✓ [Q: How does DDP shipping work to Nigeria?] rule_f2_real_query_phrasing
- ✓ [Q: How does DDP shipping work to Nigeria?] rule_5_topic_sentence
- ✓ [Q: How does DDP shipping work to Nigeria?] rule_6_atomicity
- ✓ [Q: How does DDP shipping work to Nigeria?] rule_7_length_density
- ✓ [Q: Can I ship to Nigeria from countries oth] rule_f2_real_query_phrasing
- ✓ [Q: Can I ship to Nigeria from countries oth] rule_5_topic_sentence
- ✓ [Q: Can I ship to Nigeria from countries oth] rule_6_atomicity
- ✓ [Q: Can I ship to Nigeria from countries oth] rule_7_length_density

</details>

## Module 6 — Closing (50.0%)

Rules: 4/8 PASS — weighted contribution 5.00

### Failed / Needs Review

- **rule_cl2_body_length → FAIL**
  - `sentence_count`: 8
  - `paragraph_count`: 4
- **rule_cl3_summary_semantics → FAIL**
  - Evidence: _Closing summary expands into 4 paragraphs and 8 sentences, repeating customs detail + product pitch — not a tight rephrased restatement of the canonical answer._
  - `answers_canonical_query`: partial
  - `is_rephrased`: True
  - `note`: The first paragraph alone could pass CL3 if extracted; the full Closing block exceeds the 1–3 sentence cap (Rule CL2 fail) AND drifts into CTA territory.
  - Suggested rewrite: Reduce to 1–3 sentences. E.g., 'The cheapest way to ship to Nigeria depends on the shipment profile: postal services for small low-value parcels, express couriers for time-sensitive orders, and sea or container freight for bulk above 100 kg.'
- **rule_6_atomicity → FAIL**
  - Evidence: _Closing block is 4 paragraphs covering: profile-based answer, 2026 customs reminder, Easyship product pitch, CTA. That's multiple sub-ideas — fails atomicity for a closing summary._
- **rule_7_length_density → FAIL**
  - Evidence: _Last paragraph is a CTA ('Use Easyship to compare rates… Sign up today!') — that's filler relative to the summary's purpose and triggers Rule CL5 too._

### Passed rules

<details>
<summary>4 rule(s) passed — click to expand</summary>

- ✓ rule_cl1_section_placement
- ✓ rule_cl4_no_keyword_stuffing
- ✓ rule_cl5_strict_scope
- ✓ rule_5_topic_sentence

</details>

## Appendix — Derived Inputs

```json
{
  "central_entity": {
    "canonical_query": "shipping to nigeria",
    "macro_context": "Help users plan and execute parcel/cargo shipping to Nigeria — choose carrier, estimate cost and time, comply with customs rules"
  },
  "secondary_queries": [
    "shipping to nigeria from usa",
    "ship to nigeria",
    "shipment to nigeria",
    "shipping from usa to nigeria",
    "ship to nigeria from usa",
    "send package to nigeria",
    "send package to nigeria from usa",
    "send parcel to nigeria"
  ],
  "supplementary_queries": [
    {
      "query": "shipping from usa to nigeria cost",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping cost from usa to nigeria",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "how much does it cost to ship to nigeria",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "how much to ship to nigeria",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "cost of shipping to nigeria",
      "micro_context_id": "cost",
      "sub_micro_context_id": null
    },
    {
      "query": "cheapest way to ship to nigeria",
      "micro_context_id": "cost",
      "sub_micro_context_id": "cheapest"
    },
    {
      "query": "cheapest shipping company from usa to nigeria",
      "micro_context_id": "cost",
      "sub_micro_context_id": "cheapest"
    },
    {
      "query": "shipping from usa to nigeria takes how many days",
      "micro_context_id": "time",
      "sub_micro_context_id": null
    },
    {
      "query": "dhl shipping to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "dhl"
    },
    {
      "query": "dhl shipping from usa to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "dhl"
    },
    {
      "query": "dhl shipping cost to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "dhl"
    },
    {
      "query": "dhl to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "dhl"
    },
    {
      "query": "ups shipping to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": "ups"
    },
    {
      "query": "best shipping company from usa to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping company to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping companies to nigeria",
      "micro_context_id": "carriers",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping to lagos nigeria",
      "micro_context_id": "destination",
      "sub_micro_context_id": "lagos"
    },
    {
      "query": "shipping to nigeria from houston",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping to nigeria from chicago",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping to nigeria from dallas",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "ship to nigeria from houston",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "ship to nigeria from atlanta",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping company to nigeria near me",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "shipping to nigeria near me",
      "micro_context_id": "origin_city",
      "sub_micro_context_id": null
    },
    {
      "query": "air freight to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "air"
    },
    {
      "query": "air cargo to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "air"
    },
    {
      "query": "container shipping to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "sea"
    },
    {
      "query": "shipping container to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "sea"
    },
    {
      "query": "shipping container to nigeria from usa",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "sea"
    },
    {
      "query": "barrel shipping to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "barrel"
    },
    {
      "query": "car shipping to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": "car"
    },
    {
      "query": "cargo to nigeria",
      "micro_context_id": "service_type",
      "sub_micro_context_id": null
    },
    {
      "query": "cargo to nigeria near me",
      "micro_context_id": "service_type",
      "sub_micro_context_id": null
    },
    {
      "query": "how to ship to nigeria",
      "micro_context_id": "howto",
      "sub_micro_context_id": null
    },
    {
      "query": "how to ship to nigeria from usa",
      "micro_context_id": "howto",
      "sub_micro_context_id": null
    },
    {
      "query": "how to send package to nigeria from usa",
      "micro_context_id": "howto",
      "sub_micro_context_id": null
    },
    {
      "query": "buy from us ship to nigeria",
      "micro_context_id": "howto",
      "sub_micro_context_id": null
    }
  ],
  "micro_contexts": [
    {
      "id": "cost",
      "h2_label": "How Much Does It Cost to Ship to Nigeria?",
      "sub_micro_contexts": [
        {
          "id": "cheapest",
          "h3_label": "Cheapest option"
        }
      ]
    },
    {
      "id": "time",
      "h2_label": "How Long Does Shipping to Nigeria Take?",
      "sub_micro_contexts": []
    },
    {
      "id": "customs",
      "h2_label": "Customs Requirements for Shipping to Nigeria",
      "sub_micro_contexts": [
        {
          "id": "documents",
          "h3_label": "Required documents"
        },
        {
          "id": "duties",
          "h3_label": "Duties and taxes overview"
        },
        {
          "id": "prohibited",
          "h3_label": "Restricted and prohibited goods"
        }
      ]
    },
    {
      "id": "howto",
      "h2_label": "How to Ship to Nigeria in 7 Steps",
      "sub_micro_contexts": []
    },
    {
      "id": "carriers",
      "h2_label": "Best Couriers for Shipping to Nigeria",
      "sub_micro_contexts": []
    }
  ],
  "contextual_borders": [
    {
      "between": [
        "cost",
        "time"
      ],
      "transition_query": "does shipping cost change with delivery speed",
      "suggested_h2_heading": "Does shipping cost change with delivery speed?"
    },
    {
      "between": [
        "time",
        "customs"
      ],
      "transition_query": "how do customs delays affect transit time",
      "suggested_h2_heading": "How do customs delays affect transit time?"
    },
    {
      "between": [
        "customs",
        "howto"
      ],
      "transition_query": "how do you complete customs paperwork to nigeria",
      "suggested_h2_heading": "How do you complete the customs paperwork for shipping to Nigeria?"
    },
    {
      "between": [
        "howto",
        "carriers"
      ],
      "transition_query": "which courier should you choose for shipping to nigeria",
      "suggested_h2_heading": "Which courier should you choose for shipping to Nigeria?"
    }
  ],
  "context_terms": [
    "shipping rates",
    "customs duties",
    "VAT",
    "de minimis",
    "CIF",
    "FOB",
    "DDP",
    "DDU",
    "NICIS II",
    "Form M",
    "PAAR",
    "SONCAP",
    "HS code",
    "commercial invoice",
    "packing list",
    "bill of lading",
    "air waybill",
    "dimensional weight",
    "chargeable weight",
    "transit time",
    "import duty",
    "prohibited goods",
    "branded tracking",
    "landed cost",
    "ecommerce",
    "flat rate",
    "express courier",
    "postal service"
  ],
  "topical_entries": [
    {
      "label": "Cost breakdown",
      "becomes_micro_context": "cost"
    },
    {
      "label": "Cheapest option",
      "becomes_micro_context": "cost"
    },
    {
      "label": "Transit time by service tier",
      "becomes_micro_context": "time"
    },
    {
      "label": "Customs requirements",
      "becomes_micro_context": "customs"
    },
    {
      "label": "Required documents",
      "becomes_micro_context": "customs"
    },
    {
      "label": "Prohibited goods",
      "becomes_micro_context": "customs"
    },
    {
      "label": "Duties and VAT rates",
      "becomes_micro_context": "customs"
    },
    {
      "label": "DDP vs DDU",
      "becomes_micro_context": "cost"
    },
    {
      "label": "Step-by-step how-to",
      "becomes_micro_context": "howto"
    },
    {
      "label": "Carrier comparison",
      "becomes_micro_context": "carriers"
    },
    {
      "label": "Best courier per shipment profile",
      "becomes_micro_context": "carriers"
    }
  ],
  "main_entities": [
    "USPS",
    "DHL",
    "FedEx",
    "UPS",
    "DHL Express",
    "DHL Express Worldwide",
    "FedEx International Priority",
    "FedEx International Economy",
    "USPS First-Class Package International",
    "USPS Priority Mail International",
    "USPS Priority Mail Express International",
    "UPS Worldwide Saver",
    "UPS Worldwide Expedited",
    "NIPOST",
    "Nigeria Customs Service",
    "NAFDAC",
    "Lagos",
    "Abuja",
    "Port Harcourt",
    "Easyship"
  ],
  "residual_queries": [
    "what is the cheapest way to ship to nigeria",
    "how long does it take to ship from the usa to nigeria",
    "do i need to pay customs duties to ship to nigeria",
    "what documents do i need to ship to nigeria",
    "can i ship pharmaceuticals to nigeria",
    "what is the cheapest courier from the us to nigeria for ecommerce",
    "how does ddp shipping work to nigeria",
    "can i ship to nigeria from countries other than the usa",
    "shipping from usa to nigeria takes how many days",
    "temu shipping to nigeria",
    "shein shipping to nigeria",
    "amazon shipping to nigeria"
  ]
}
```