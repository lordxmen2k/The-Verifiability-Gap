#!/usr/bin/env python3
"""
An independent recomputation of the European Union's six-tuple.

This file does not import the rule set. It reads the articles of Regulation
(EU) 2024/1689 as consolidated on 27 July 2026 and writes down, by hand, what
each layer of public access costs a frontier publisher of open weights. It then
compares its answer with the answer the rule set computes.

Two implementations that agree are worth more than one that is merely correct,
and a disagreement is a bug in one of them.

Run:  python3 code/tests/independent_reference.py
"""

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "code"))

import access_ledger as al  # noqa: E402

# The six layers, and what the Union does to each of them for a frontier
# publisher that releases weights.
#
# weights       The classification test of Article 51 presumes high-impact
#               capabilities above 10^25 floating point operations of training
#               computation, and it carries no open-source carve-out, so a
#               frontier publisher of open weights is caught by the Chapter V
#               stack before the release.                        -> gated (3)
# compute       Article 55(1)(d) requires an adequate level of cybersecurity
#               protection for the model and for the physical infrastructure of
#               the model.                                       -> duty (2)
# service       Article 55(1)(b) requires the assessment and mitigation of
#               systemic risks at Union level.                  -> gated (3)
# information   Article 53(1)(a)-(b) and Article 55(1)(a) and 55(1)(c): the
#               technical documentation is provided upon request to the AI
#               Office, the evaluation is documented, and the serious incidents
#               are reported to the AI Office. The open-source exception of
#               Article 53(2) is voided for a model with systemic risks.
#                                                                  -> gated (3)
# derivatives   Nothing in the Union's general-purpose obligations reaches
#               fine-tuning, distillation or redistribution.     -> untouched (0)
# research      The Article 13 of the Council of Europe Convention is not an
#               instrument of the Union, and the Union's own research carve-out
#               is in the sectoral chapters.                    -> untouched (0)
EXPECTED = (3, 2, 3, 3, 0, 0)

# The two numbers the book quotes for the Union.
EXPECTED_GAP = 0.73
EXPECTED_INCIDENCE = 21.0 / 18.0


def main():
    computed = al.access("EU", "frontier", "weights")
    failures = []

    if computed.layers != EXPECTED:
        failures.append("tuple: computed " + str(computed.layers)
                        + ", independent " + str(EXPECTED))

    gap = al.regime_gap("EU", "frontier")
    if abs(gap - EXPECTED_GAP) > 0.005:
        failures.append("gap: computed " + str(round(gap, 4))
                        + ", independent " + str(EXPECTED_GAP))

    incidence = al.burden_asymmetry("EU", "frontier")
    if abs(incidence - EXPECTED_INCIDENCE) > 0.005:
        failures.append("incidence: computed " + str(round(incidence, 4))
                        + ", independent " + str(round(EXPECTED_INCIDENCE, 4)))

    for line in failures:
        print("FAIL " + line)
    if failures:
        print("independent reference: " + str(len(failures)) + " disagreement(s)")
        return 1
    print("independent reference: the two implementations agree")
    print("  tuple     " + str(computed.layers))
    print("  gap       " + str(round(gap, 2)))
    print("  incidence " + str(round(incidence, 2)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
