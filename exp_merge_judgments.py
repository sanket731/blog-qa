#!/usr/bin/env python3
"""Merge LLM-as-judge verdicts for the expedited-shipping draft."""
import json
from pathlib import Path

# Module 1 — First Fold (no body paragraphs)
M1 = {
    "rule_1_intent_match": {
        "verdict": "PASS",
        "evidence": "Expedited shipping is a premium shipping service for offering faster product delivery compared to standard services.",
        "details": {
            "inferred_intent": "informational",
            "user_declared_intent": "explainer",
            "pattern_match": "definition pattern — correct for explainer intent",
            "word_count": 16,
            "contains_canonical_query": True,
        },
    },
    "rule_5_topic_sentence": {
        "verdict": "PASS",
        "evidence": "First fold body has no paragraphs — universal rule vacuously satisfied. Key Points block carries the substance.",
        "details": {"body_paragraphs": 0},
    },
    "rule_6_atomicity": {
        "verdict": "PASS",
        "evidence": "No body paragraphs to evaluate atomicity against.",
        "details": {"body_paragraphs": 0},
    },
    "rule_7_length_density": {
        "verdict": "PASS",
        "evidence": "No body paragraphs to evaluate length-vs-density against.",
        "details": {"body_paragraphs": 0},
    },
}

# Module 2 — Main Content "What is Expedited Shipping?"
M2 = {
    "rule_m2b_topical_entries_coverage": {
        "verdict": "FAIL",
        "evidence": "Main Content covers Definition + Service tiers well, but Cost, Carrier comparison, Comparison-vs-standard, Use cases, Setup process, Tracking-insurance, International — most are absent at summary level.",
        "details": {
            "covered_summary_level": ["Definition of expedited shipping", "Service tiers (same-day, next-day, 2-day, 3-day)"],
            "missing_or_inadequate": ["Cost ranges and factors", "Carrier-specific options (USPS, UPS, FedEx)", "Expedited vs standard vs express comparison", "When to use expedited (use cases)", "Setup process for ecommerce", "Tracking and insurance for expedited"]
        },
    },
    "rule_m3_summary_level": {
        "verdict": "FAIL",
        "evidence": "Service tiers sub-topic gets a 4-bullet expansion plus a 'key distinction' callout paragraph — that's deeper than a 1–3 sentence summary mention; tiers are the article's natural sub-topic and could become an H2/H3 instead.",
        "details": {"topics_exceeding_3_sentences": ["Service tiers (4 bullets + ‎explanation paragraph)"]},
    },
    "rule_m4_micro_context_preview": {
        "verdict": "FAIL",
        "evidence": "Main Content covers tiers (which previews 'speed'), but does NOT name or hint at the downstream sections: cost, carriers, comparison, use_cases, how_to.",
        "details": {
            "previewed": ["speed (via tiers)"],
            "missing_previews": ["cost", "carriers", "comparison", "use_cases", "how_to"],
        },
    },
    "rule_m5_internal_links": {
        "verdict": "PASS",
        "evidence": "0 internal links in Main Content. No banned anchors, no over-density. Discipline satisfied trivially.",
        "details": {"links_count": 0},
    },
    "rule_5_topic_sentence": {
        "verdict": "PASS",
        "evidence": "Paragraphs open with informative claims ('Expedited shipping is any service that delivers faster than…', 'What matters for you as a merchant is…', 'For international orders…', 'The key distinction: …').",
        "details": {},
    },
    "rule_6_atomicity": {
        "verdict": "PASS",
        "evidence": "Each paragraph develops one sub-idea (definition, what merchants need to know, tiers list, international expansion, key distinction).",
        "details": {},
    },
    "rule_7_length_density": {
        "verdict": "PASS",
        "evidence": "Lengths track content; no filler detected.",
        "details": {},
    },
}

# Module 3 per Supp H2
M3_PER_H2 = {
    "speed": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 and body both reference 'expedited shipping' / 'express shipping' / 'fast shipping' extensively.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (fast/express/priority/overnight/same-day), related entities (USPS Priority Express, USPS Priority Domestic, DHL Express, UPS, FedEx, Easyship).", "details": {"synonym_count": 5, "related_entity_count": 6}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "All speed-related supplementary queries (how long, how fast, time) answered with ranges (2-3 days, same-day, 1-2 international).", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "Opening 'Delivery times for fast shipping depend on the courier company's policy.' — informative.", "details": {}},
        "rule_6_atomicity": {"verdict": "FAIL", "evidence": "Section mixes a generic 'on average 2-3 days' paragraph, then domestic-specific, then international, then tracking-and-insurance promotion of Easyship — multiple sub-ideas in one section. The Easyship insurance pitch is off-topic for a speed section.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Length tracks information.", "details": {}},
    },
    "cost": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "References 'expedited shipping' / 'express shipping' multiple times.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (priority, urgent, express), entities (UPS Next Day Air, USPS Priority Mail Express, FedEx Priority Overnight, FedEx Standard Overnight).", "details": {"synonym_count": 3, "related_entity_count": 6}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "Answers cost queries with specific prices for a sample shipment.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "Opening 'Any urgent or priority service is understandably more expensive than a standard one…' — informative.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Section is atomic — pricing breakdown only.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Tight.", "details": {}},
    },
    "use_cases": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 itself + body references 'expedited shipping' / 'express shipping' throughout.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "FAIL", "evidence": "Section is heavy on 'express shipping' but light on related entities — no specific carriers/products/services named beyond a generic 'service'. Only 1-2 distinct related entities.", "details": {"synonym_count": 3, "related_entity_count": 1}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "Answers 'is expedited shipping worth it' indirectly via the 6 reasons.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "Opening 'The main reason for using expedited shipping services is to ensure your package is delivered very quickly.' — informative.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Each H3 is atomic (one reason per H3).", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Short H3 sub-sections appropriate to a list section.", "details": {}},
    },
    "how_to": {
        "rule_s2_macro_callback": {"verdict": "PASS", "evidence": "H2 + body explicitly about setting up expedited shipping.", "details": {}},
        "rule_s5a_synonym_entity_coverage": {"verdict": "PASS", "evidence": "Synonyms (2-day, overnight, expedited tier, rate, label), entities (USPS, UPS, FedEx, Easyship).", "details": {"synonym_count": 4, "related_entity_count": 4}},
        "rule_s6_supplementary_query_coverage": {"verdict": "PASS", "evidence": "Covers setup/options queries via 5 steps.", "details": {}},
        "rule_5_topic_sentence": {"verdict": "FAIL", "evidence": "Opening 'Knowing why to offer expedited shipping is one thing. Here's the practical how:' — meta-narrative transition.", "details": {}},
        "rule_6_atomicity": {"verdict": "PASS", "evidence": "Each step is atomic.", "details": {}},
        "rule_7_length_density": {"verdict": "PASS", "evidence": "Tight.", "details": {}},
    },
}

# Module 4 — all borders missing, universal rules also fail (no body to evaluate)
M4_UNIVERSAL = {
    "rule_5_topic_sentence": {"verdict": "FAIL", "evidence": "Border missing from article.", "details": {}},
    "rule_6_atomicity": {"verdict": "FAIL", "evidence": "Border missing from article.", "details": {}},
    "rule_7_length_density": {"verdict": "FAIL", "evidence": "Border missing from article.", "details": {}},
}

# Module 5 — per FAQ entry universal rules
M5_PER_ENTRY_UNIVERSAL = {
    "rule_5_topic_sentence": {"verdict": "PASS", "evidence": "Answer opens with a direct informative claim.", "details": {}},
    "rule_6_atomicity": {"verdict": "PASS", "evidence": "Answer develops one claim.", "details": {}},
    "rule_7_length_density": {"verdict": "FAIL", "evidence": "Answers are 15-21 words — below the 36-44 band. The under-length pulls Rule 7 toward 'over-tight'; per F4 the answers are already FAIL on word count.", "details": {}},
}

# Module 6 — Closing "How Easyship Can Help"
M6 = {
    "rule_cl3_summary_semantics": {
        "verdict": "FAIL",
        "evidence": "Closing pivots to an Easyship product pitch rather than restating the canonical answer about what expedited shipping is. Three paragraphs talking about customer preferences, carriers, and Easyship sign-up — not a tight rephrased restatement of the page's macro answer.",
        "details": {"answers_canonical_query": "no", "is_rephrased": True, "drifts_to_product_pitch": True},
    },
    "rule_cl5_strict_scope": {
        "verdict": "FAIL",
        "evidence": "Contains a CTA: 'Sign up for free to see how we can help…' — CTAs are explicitly disallowed in Closing per Rule CL5.",
        "details": {"links_found": 0, "has_lists": False, "has_images": False, "has_cta": True},
    },
    "rule_5_topic_sentence": {
        "verdict": "FAIL",
        "evidence": "Opening 'Today, most online shoppers prefer to have their orders delivered as soon as possible.' is informative but generic — doesn't restate the canonical answer. Subsequent paragraphs open with carrier facts and an Easyship pitch — not a summary topic sentence.",
        "details": {},
    },
    "rule_6_atomicity": {
        "verdict": "FAIL",
        "evidence": "Three paragraphs covering customer behavior, carrier landscape, and Easyship product pitch — multiple sub-ideas. Closing should be one atomic summary.",
        "details": {},
    },
    "rule_7_length_density": {
        "verdict": "FAIL",
        "evidence": "Section runs 7 sentences across 3 paragraphs with promotional padding ('Sign up for free…'). Significantly over the 1–3 sentence band imposed by Rule CL2.",
        "details": {},
    },
}


def apply(d, overrides):
    for k, v in overrides.items():
        d[k] = v
    return d


def main():
    base = "/tmp/exp_m{}.json"

    m1 = json.loads(Path(base.format(1)).read_text()); apply(m1, M1)
    Path("/tmp/exp_m1_final.json").write_text(json.dumps(m1, indent=2))

    m2 = json.loads(Path(base.format(2)).read_text()); apply(m2, M2)
    Path("/tmp/exp_m2_final.json").write_text(json.dumps(m2, indent=2))

    m3 = json.loads(Path(base.format(3)).read_text())
    for entry in m3.get("per_micro_context", []):
        mc_id = entry.get("micro_context_id")
        if mc_id in M3_PER_H2:
            apply(entry, M3_PER_H2[mc_id])
    Path("/tmp/exp_m3_final.json").write_text(json.dumps(m3, indent=2))

    m4 = json.loads(Path(base.format(4)).read_text())
    for entry in m4.get("per_contextual_border", []):
        apply(entry, M4_UNIVERSAL)
    Path("/tmp/exp_m4_final.json").write_text(json.dumps(m4, indent=2))

    m5 = json.loads(Path(base.format(5)).read_text())
    for entry in m5.get("per_faq_entry", []):
        apply(entry, M5_PER_ENTRY_UNIVERSAL)
    Path("/tmp/exp_m5_final.json").write_text(json.dumps(m5, indent=2))

    m6 = json.loads(Path(base.format(6)).read_text()); apply(m6, M6)
    Path("/tmp/exp_m6_final.json").write_text(json.dumps(m6, indent=2))

    print("Wrote /tmp/exp_m{1..6}_final.json")


if __name__ == "__main__":
    main()
