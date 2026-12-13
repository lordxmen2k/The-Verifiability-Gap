#!/usr/bin/env python3
"""
Tests for the access ledger.

The interesting test here is the last one: every quotation carried by the rule
set must appear, character for character, in a document held in
research/sources. A rule that asserts something the corpus does not contain is
a fabricated rule, whatever its citation says.

One exclusion, and it is deliberate: the quotations from the SAFE AI Act
discussion draft are not checked, because the PDF refuses this network and
those passages were read through the search index of that exact document. The
exclusion is named in the code below rather than left implicit.

Run:  python3 -m unittest discover -s code/tests -v
      python3 code/tests/test_access_ledger.py
"""

import os
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "code"))

import access_ledger as al  # noqa: E402

SOURCES = ROOT / "research" / "sources"

# The documents whose text was read through an index rather than held.
NOT_HELD = ("sarajacobs.house.gov",)


def corpus():
    """Every held document, as one normalised string."""
    parts = []
    for path in sorted(SOURCES.iterdir()):
        if not path.is_file() or path.name == "MANIFEST.md":
            continue
        try:
            if path.suffix.lower() == ".pdf":
                import pypdf
                reader = pypdf.PdfReader(str(path))
                parts.append("\n".join((page.extract_text() or "") for page in reader.pages))
            else:
                parts.append(path.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            pass
    return re.sub(r"\s+", " ", " ".join(parts))


def normalise(text):
    return re.sub(r"\s+", " ", text).strip()


class RuleSet(unittest.TestCase):
    def test_every_rule_is_well_formed(self):
        self.assertEqual(al.validate_rules(), [])

    def test_the_rule_set_is_the_size_it_claims(self):
        self.assertGreaterEqual(len(al.RULES), 50)

    def test_every_jurisdiction_carries_a_rule(self):
        for key in al.JURISDICTION_BY_KEY:
            self.assertTrue(any(r.jurisdiction == key for r in al.RULES), key)

    def test_every_rule_carries_a_citation(self):
        for rule in al.RULES:
            self.assertTrue(rule.locator.strip(), rule.rid)
            self.assertTrue(rule.holding.strip(), rule.rid)

    def test_every_quotation_is_in_the_corpus(self):
        """The quotations must be present in a held document, not merely cited."""
        held = corpus()
        checked = 0
        for rule in al.RULES:
            if not rule.quote:
                continue
            if any(marker in rule.locator for marker in NOT_HELD):
                continue
            quote = normalise(rule.quote)
            self.assertTrue(quote in held,
                            rule.rid + ": quotation not found in the corpus")
            checked += 1
        self.assertGreater(checked, 10)

    def test_no_rule_asserts_an_unverified_number(self):
        """The thresholds that refuse this network must not appear in the rules."""
        forbidden = ("10^26", "10²26")
        for rule in al.RULES:
            for token in forbidden:
                self.assertNotIn(token, rule.holding, rule.rid)
                if rule.quote:
                    self.assertNotIn(token, rule.quote, rule.rid)


class Scoring(unittest.TestCase):
    def test_the_tuple_has_six_layers_in_range(self):
        for jur in al.JURISDICTION_BY_KEY:
            for prof in ("frontier", "small"):
                for dist in al.DISTRIBUTION_FORMS:
                    res = al.access(jur, prof, dist)
                    self.assertEqual(len(res.layers), 6)
                    for value in res.layers:
                        self.assertTrue(0 <= value <= 5)

    def test_irreversibility_rises_with_the_distribution_form(self):
        self.assertLess(al.IRREVERSIBILITY["api"], al.IRREVERSIBILITY["api-and-weights"])
        self.assertLess(al.IRREVERSIBILITY["api-and-weights"], al.IRREVERSIBILITY["weights"])

    def test_the_union_threshold_is_read_from_the_training_figure(self):
        self.assertTrue(al.PROFILE_BY_KEY["frontier"].frontier)
        self.assertFalse(al.PROFILE_BY_KEY["mid"].frontier)
        self.assertFalse(al.PROFILE_BY_KEY["small"].frontier)

    def test_the_threshold_bites(self):
        big = al.access("EU", "frontier", "weights")
        small = al.access("EU", "small", "weights")
        self.assertGreater(big.layers[al.LAYERS.index("weights")],
                           small.layers[al.LAYERS.index("weights")])

    def test_the_open_source_exception_relieves_the_small_publisher(self):
        small = al.access("EU", "small", "weights")
        big = al.access("EU", "frontier", "weights")
        self.assertLess(small.layers[al.LAYERS.index("information")],
                        big.layers[al.LAYERS.index("information")])

    def test_the_withdrawn_control_is_not_counted(self):
        fed = al.access("US-FED", "frontier", "api")
        self.assertFalse(any(r.rid == "USFED-DIF" for r in fed.stack))
        self.assertTrue(any(r.rid == "USFED-DIF" for r in fed.withdrawn))

    def test_a_proposed_instrument_is_mentioned_and_not_scored(self):
        """The draft reaches the publisher of weights, and does not reach the hosted one."""
        fed = al.access("US-FED", "frontier", "weights")
        self.assertTrue(any(r.rid == "USFED-SAFE205g" for r in fed.mentioned))
        self.assertFalse(any(r.rid == "USFED-SAFE205g" for r in fed.stack))
        hosted = al.access("US-FED", "frontier", "api")
        self.assertFalse(any(r.rid == "USFED-SAFE205g" for r in hosted.mentioned))

    def test_the_gap_is_a_proportion(self):
        for jur in al.JURISDICTION_BY_KEY:
            value = al.regime_gap(jur, "frontier")
            self.assertTrue(0.0 <= value <= 1.0, jur)

    def test_the_union_speaks_to_the_regulator(self):
        self.assertGreater(al.regime_gap("EU", "frontier"), 0.5)

    def test_the_incidence_favours_the_weight_publisher_in_the_union(self):
        self.assertGreater(al.burden_asymmetry("EU", "frontier"), 1.0)

    def test_the_draft_would_fall_entirely_on_the_weight_publisher(self):
        self.assertGreater(al.burden_asymmetry("US-FED", "frontier", include_proposed=True), 5.0)

    def test_china_exempts_the_laboratory_that_only_releases_weights(self):
        """Article 2 of the Interim Measures says so in terms."""
        cn = al.access("CN", "frontier", "weights")
        self.assertLess(cn.burden, al.access("CN", "frontier", "api").burden)

    def test_a_jurisdiction_with_no_instrument_scores_zero(self):
        tw = al.access("TW", "small", "weights")
        self.assertEqual(tw.layers, (0, 0, 0, 0, 0, 0))
        self.assertEqual(tw.burden, 0)


class Openness(unittest.TestCase):
    def test_the_three_tests_disagree(self):
        loose = al.openness("weights-and-licence")
        self.assertTrue(loose.eu_satisfied)
        self.assertFalse(loose.osi_satisfied)
        self.assertTrue(loose.disagreement)

    def test_a_full_release_is_class_one(self):
        self.assertEqual(al.openness("full-open").mof_class, "I Open Science Model")

    def test_a_weights_only_release_is_not_open_to_the_law(self):
        self.assertFalse(al.openness("weights-only").eu_satisfied)

    def test_the_exception_is_voided_by_classification(self):
        self.assertTrue(al.openness("full-open", training_flops=3 * 10 ** 26).eu_voided)
        self.assertFalse(al.openness("full-open", training_flops=10 ** 22).eu_voided)

    def test_the_eu_test_does_not_require_the_code_or_the_data(self):
        """Which is the finding: the carve-out admits releases the definition does not."""
        release = al.RELEASES["weights-and-licence"]
        self.assertFalse(release["code"])
        self.assertFalse(release["data_information"])
        self.assertTrue(release["parameters"])


class Tamper(unittest.TestCase):
    """Every one of these must fail loudly."""

    def test_a_rule_without_a_locator_is_caught(self):
        saved = al.RULES
        try:
            al.RULES = [al.dataclasses.replace(al.RULES[0], locator="")] + list(al.RULES[1:])
            problems = al.validate_rules()
            self.assertTrue(any("no locator" in p for p in problems))
        finally:
            al.RULES = saved

    def test_a_rule_with_an_unknown_layer_is_caught(self):
        saved = al.RULES
        try:
            al.RULES = [al.dataclasses.replace(al.RULES[0], layer="vibes")] + list(al.RULES[1:])
            problems = al.validate_rules()
            self.assertTrue(any("unknown layer" in p for p in problems))
        finally:
            al.RULES = saved

    def test_a_quotation_that_is_not_in_the_corpus_is_caught(self):
        saved = al.RULES
        try:
            al.RULES = [al.dataclasses.replace(al.RULES[0], quote="a sentence nobody wrote")] + list(al.RULES[1:])
            held = corpus()
            missing = [r.rid for r in al.RULES
                       if r.quote and normalise(r.quote) not in held
                       and not any(m in r.locator for m in NOT_HELD)]
            self.assertTrue(missing)
        finally:
            al.RULES = saved

    def test_changing_a_control_changes_the_score(self):
        before = al.access("EU", "frontier", "weights").layers
        saved = al.RULES
        try:
            al.RULES = [al.dataclasses.replace(al.RULES[0], control=0)] + list(al.RULES[1:])
            after = al.access("EU", "frontier", "weights").layers
        finally:
            al.RULES = saved
        self.assertNotEqual(before, after)

    def test_the_selftest_passes_on_a_clean_rule_set(self):
        saved = sys.stdout
        try:
            sys.stdout = open(os.devnull, "w")
            code = al.selftest()
        finally:
            sys.stdout.close()
            sys.stdout = saved
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
