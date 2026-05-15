#!/usr/bin/env python3
"""Merge LLM-as-judge verdicts into the deterministic module result JSONs.

I (Claude) evaluated each deferred rule against the parsed article content
and the rule definitions in the references. This script applies those
verdicts and saves merged module result files ready for score.py.
"""
import json
import sys
from pathlib import Path

# ------ Module 1 — First Fold (universal R5/R6/R7) ------
M1_OVERRIDES = {
    "rule_5_topic_sentence": {
        "verdict": "FAIL",
        "evidence": "First sentences of P5–P7 are meta-narrative: 'This guide walks through…', 'We'll also flag…', 'By the end, you'll know…'.",
        "details": {
            "flagged_paragraphs": [
                {"index": 5, "first_sentence": "This guide walks through the cheapest way to ship to Nigeria in 2026.", "classification": "meta-narrative"},
                {"index": 6, "first_sentence": "We'll also flag the recent 2026 changes you need to know — including the new $300 de minimis threshold, the 4% FOB levy that replaced CISS, and the expanded import prohibition list released in April 2026.", "classification": "meta-narrative"},
                {"index": 7, "first_sentence": "By the end, you'll know which courier fits your shipment profile, how to avoid surprise duties, and how to keep customers happy on delivery day.", "classification": "meta-narrative"}
            ]
        },
        "suggested_rewrite": "Replace meta-narrative openers with informative claims about shipping to Nigeria. e.g., 'Live cost ranges, transit times by courier, customs rules, and a step-by-step process follow.' becomes 'Cost ranges run $20 to $160 for a 1 kg parcel, transit times span 2 days to 4 weeks…'"
    },
    "rule_6_atomicity": {
        "verdict": "FAIL",
        "evidence": "Opening sentence packs at least 3 sub-ideas: cost, speed, and customs complexity, joined by 'balancing… to avoid delays, reduce fees, and deliver a seamless customer experience.'",
        "details": {
            "primary_offender": "Shipping to Nigeria in 2026 demands smart choices—balancing cost, speed, and complex customs rules to avoid delays, reduce fees, and deliver a seamless customer experience.",
            "sub_ideas_detected": ["cost balancing", "speed/transit", "customs complexity", "delays/fees/experience tradeoffs"]
        }
    },
    "rule_7_length_density": {
        "verdict": "PASS",
        "evidence": "Paragraphs are sized to content; no obvious padding or over-splits detected beyond the meta-narrative paragraphs already flagged in Rule 5.",
        "details": {"note": "Removing the meta-narrative paragraphs (Rule 5 fix) would tighten the section further."}
    },
}

# ------ Module 2 — Main Content ('Key Things to Know') ------
M2_OVERRIDES = {
    "rule_m2b_topical_entries_coverage": {
        "verdict": "FAIL",
        "evidence": "Only 1 short transition sentence + 6 bullets. Several topical entries (DDP vs DDU, Carrier comparison, Step-by-step how-to, Best courier per shipment profile) get zero treatment in this section.",
        "details": {
            "covered_summary_level": ["Cost breakdown (partial)", "Customs requirements (partial)", "Prohibited goods (partial)"],
            "missing_or_inadequate": ["DDP vs DDU", "Step-by-step how-to", "Best courier per shipment profile", "Cheapest option (qualifier)", "Carrier comparison detail"]
        },
        "suggested_rewrite": "Expand Main Content from 6 bullets to 2–3 prose paragraphs that touch every topical entry in 1–3 sentences each."
    },
    "rule_m3_summary_level": {
        "verdict": "PASS",
        "evidence": "Main Content stays at summary level — no topic is elaborated beyond 1 bullet; no H3 inside the section.",
        "details": {"h3_found_inside_section": False, "topics_exceeding_3_sentences": []}
    },
    "rule_m4_micro_context_preview": {
        "verdict": "FAIL",
        "evidence": "Main Content mentions costs, customs, prohibited goods via bullets, but does NOT explicitly preview the downstream H2s (Cost, Time, Customs, How-to, Couriers) in order. There is no 'we'll cover X, then Y, then Z' preview, nor are the H2 labels named or paraphrased in body prose.",
        "details": {
            "previewed_explicitly": [],
            "previewed_indirectly_via_bullets": ["cost", "customs (partial)"],
            "missing_previews": ["time", "howto", "carriers"]
        },
        "suggested_rewrite": "Add a 1–2 sentence preview that names each downstream H2 — e.g., 'Below, we break down what shipping actually costs, how long parcels take, the customs rules you can't skip, the 7-step process, and which couriers fit which profile.'"
    },
    "rule_m5_internal_links": {
        "verdict": "PASS",
        "evidence": "Main Content section contains 0 internal links — no banned anchors, no over-density, no off-topic links. Discipline satisfied trivially.",
        "details": {"links_count": 0}
    },
    "rule_5_topic_sentence": {
        "verdict": "FAIL",
        "evidence": "First sentence: 'Here's the snapshot before we dive in.' — meta-narrative (announces what's coming, not what's true).",
        "details": {"classification": "meta-narrative"}
    },
    "rule_6_atomicity": {
        "verdict": "PASS",
        "evidence": "Main Content body is one transitional sentence + bullets — atomic by structure.",
        "details": {}
    },
    "rule_7_length_density": {
        "verdict": "PASS",
        "evidence": "Section is short; no padding detected.",
        "details": {}
    },
}

# ------ Module 3 — Supplementary Content (per H2) ------
# Sections in article order (after Main Content):
# idx 1: cost — "How Much Does It Cost to Ship to Nigeria?"
# idx 2: time — "How Long Does Shipping to Nigeria Take?"
# idx 3: customs — "Customs Requirements for Shipping to Nigeria"
# idx 4: howto — "How to Ship to Nigeria in 7 Steps"
# idx 5: carriers — "Best Couriers for Shipping to Nigeria"
M3_PER_H2_OVERRIDES = {
    "cost": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 'How Much Does It Cost to Ship to Nigeria?' itself + body references 'shipping to Nigeria' multiple times.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (shipping/parcel/courier/freight/cost/rate/landed), related entities (USPS, DHL, FedEx, UPS, plus product variants and Easyship).", "details": {"synonym_count": 5, "related_entity_count": 8}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "Cost breakdown table + DDP/DDU + duties — answers 'how much', 'cost', 'cheapest', supplementary queries assigned to cost.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "First sentence: 'Costs depend on weight, dimensions, service level, and declared value.' — informative.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Each paragraph + H3 develops one sub-idea (factors, rate table, duties, DDP/DDU).", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Length tracks content; rate table and duty breakdown are dense.", "details": {}},
    },
    "time": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 and body both reference shipping/transit to Nigeria.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (shipping/transit/delivery/clear), entities (DHL, FedEx, USPS, NIPOST, UPS, Lagos).", "details": {"synonym_count": 4, "related_entity_count": 6}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "Express/economy/postal sub-clusters answer transit-time queries.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "First sentence: 'Transit time varies wildly — from 2 days to 4 weeks.' — informative claim with numeric range.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Atomic per H3.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Tight section; no padding.", "details": {}},
    },
    "customs": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "Section opens 'Nigeria's import process…' and references shipping to Nigeria throughout.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (shipment/import/parcel), entities (Nigeria Customs Service, NICIS II, NAFDAC, Form M, PAAR, SONCAP, NIPOST).", "details": {"synonym_count": 3, "related_entity_count": 7}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "Documents, duties, prohibited goods all covered with H3 sub-clusters.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "First sentence: 'Nigeria's import process is paperwork-heavy.' — informative claim.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Atomic per H3.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Dense and tight.", "details": {}},
    },
    "howto": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 and steps explicitly reference shipping to Nigeria.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "FAIL", "evidence": "Section uses 'shipping/ship' but few synonyms; related entities limited (Nigeria Customs Service, NICIS II); only 2 distinct synonym variants and 2 related entities.", "details": {"synonym_count": 2, "related_entity_count": 2}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "7-step process covers how-to-related supplementaries.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "FAIL", "evidence": "'Here's the full shipping process, start to finish.' — meta-narrative.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Each step is atomic.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Each step is single-sentence — appropriate.", "details": {}},
    },
    "carriers": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 and body discuss shipping to Nigeria via various couriers.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (couriers/carriers/services), entities (USPS, DHL, FedEx, UPS + product variants, Easyship, NIPOST).", "details": {"synonym_count": 3, "related_entity_count": 8}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "DHL/UPS/FedEx/USPS comparison covers carrier supplementaries.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "First sentence: 'No single courier wins on every metric.' — informative.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Paragraphs atomic.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Tight.", "details": {}},
    },
}

# ------ Module 4 — Contextual Border (universal R5/R6/R7) ------
# All borders missing from article — universal rules N/A (no body paragraphs to evaluate).
M4_UNIVERSAL_NA = {
    "rule_5_topic_sentence": {"verdict": "FAIL", "evidence": "Border missing from article.", "details": {}},
    "rule_6_atomicity": {"verdict": "FAIL", "evidence": "Border missing from article.", "details": {}},
    "rule_7_length_density": {"verdict": "FAIL", "evidence": "Border missing from article.", "details": {}},
}

# ------ Module 5 — FAQ (per-entry universal + section-level F3 dynamic part) ------
# All 8 FAQ Qs have clean informative topic sentences, single sub-idea, appropriate length within 36–44 word band.
M5_PER_ENTRY_UNIVERSAL = {
    "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "Answer opens with a direct informative claim.", "details": {}},
    "rule_6_atomicity": {"verdict": "PASS", "evidence": "Answer develops one claim.", "details": {}},
    "rule_7_length_density": {"verdict": "PASS", "evidence": "Length fits the 36–44 word band; no filler.", "details": {}},
}

# ------ Module 6 — Closing ------
M6_OVERRIDES = {
    "rule_cl3_summary_semantics": {
        "verdict": "FAIL",
        "evidence": "Closing summary expands into 4 paragraphs and 8 sentences, repeating customs detail + product pitch — not a tight rephrased restatement of the canonical answer.",
        "details": {
            "answers_canonical_query": "partial",
            "is_rephrased": True,
            "note": "The first paragraph alone could pass CL3 if extracted; the full Closing block exceeds the 1–3 sentence cap (Rule CL2 fail) AND drifts into CTA territory."
        },
        "suggested_rewrite": "Reduce to 1–3 sentences. E.g., 'The cheapest way to ship to Nigeria depends on the shipment profile: postal services for small low-value parcels, express couriers for time-sensitive orders, and sea or container freight for bulk above 100 kg.'"
    },
    "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "Opens with 'The cheapest way to ship to Nigeria depends on what you're shipping…' — informative.", "details": {}},
    "rule_6_atomicity": {"verdict": "FAIL", "evidence": "Closing block is 4 paragraphs covering: profile-based answer, 2026 customs reminder, Easyship product pitch, CTA. That's multiple sub-ideas — fails atomicity for a closing summary.", "details": {}},
    "rule_7_length_density": {"verdict": "FAIL", "evidence": "Last paragraph is a CTA ('Use Easyship to compare rates… Sign up today!') — that's filler relative to the summary's purpose and triggers Rule CL5 too.", "details": {}},
}


def apply_overrides(d: dict, overrides: dict) -> dict:
    for k, v in overrides.items():
        d[k] = v
    return d


def main():
    base = "/tmp/shipnigeria_m{}.json"

    # M1
    m1 = json.loads(Path(base.format(1)).read_text())
    apply_overrides(m1, M1_OVERRIDES)
    Path("/tmp/shipnigeria_m1_final.json").write_text(json.dumps(m1, indent=2))

    # M2
    m2 = json.loads(Path(base.format(2)).read_text())
    apply_overrides(m2, M2_OVERRIDES)
    Path("/tmp/shipnigeria_m2_final.json").write_text(json.dumps(m2, indent=2))

    # M3 — per micro context
    m3 = json.loads(Path(base.format(3)).read_text())
    for entry in m3.get("per_micro_context", []):
        mc_id = entry.get("micro_context_id")
        if mc_id in M3_PER_H2_OVERRIDES:
            apply_overrides(entry, M3_PER_H2_OVERRIDES[mc_id])
    Path("/tmp/shipnigeria_m3_final.json").write_text(json.dumps(m3, indent=2))

    # M4 — universal rules on missing borders all FAIL (set to FAIL not DEFERRED)
    m4 = json.loads(Path(base.format(4)).read_text())
    for entry in m4.get("per_contextual_border", []):
        apply_overrides(entry, M4_UNIVERSAL_NA)
    Path("/tmp/shipnigeria_m4_final.json").write_text(json.dumps(m4, indent=2))

    # M5 — universal rules per FAQ entry (all PASS)
    m5 = json.loads(Path(base.format(5)).read_text())
    for entry in m5.get("per_faq_entry", []):
        apply_overrides(entry, M5_PER_ENTRY_UNIVERSAL)
    Path("/tmp/shipnigeria_m5_final.json").write_text(json.dumps(m5, indent=2))

    # M6
    m6 = json.loads(Path(base.format(6)).read_text())
    apply_overrides(m6, M6_OVERRIDES)
    Path("/tmp/shipnigeria_m6_final.json").write_text(json.dumps(m6, indent=2))

    print("Wrote merged module result files: /tmp/shipnigeria_m{1..6}_final.json")


if __name__ == "__main__":
    main()
