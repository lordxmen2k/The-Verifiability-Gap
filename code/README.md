# access_ledger.py

The rule set of *The Verifiability Gap*, in one file, in the standard library,
with no install step.

    python3 code/access_ledger.py demo
    python3 code/access_ledger.py access --jurisdiction EU --profile frontier
    python3 code/access_ledger.py access --jurisdiction EU --distribution api
    python3 code/access_ledger.py openness --release weights-and-licence
    python3 code/access_ledger.py rules --jurisdiction CN
    python3 code/access_ledger.py selftest

## What it is for

The book claims that a regulator's instrument set follows the artefact it can
act on. A hosted model is revocable and can be supervised after release; a
released weight is not, so the law reaches forward and gates the publication.
This program is that claim, written down and computed, so that the numbers in
the chapters can be regenerated rather than asserted.

Every rule carries the citation and the locator of the instrument it came
from. Nothing in the rule set is asserted that is not in
`research/source_ledger.md`, and nothing whose primary document could not be
read is asserted at all. The quotations are checked against the held documents
by the test suite, so a rule cannot drift away from the corpus without the
tests failing.

## The conventions

- **Layers.** Six: weights, compute, service, information, derivatives,
  research. A jurisdiction is reported as a six-tuple and never as a total.
- **Control.** 0 the law does not touch the layer; 1 a voluntary framework or
  code of conduct binds nobody; 2 a duty produces a published artefact; 3 a
  duty produces an artefact available only on request, or the layer is gated;
  4 access requires a licence, a permit or a registration; 5 the activity is
  prohibited.
- **Audience.** Who the duty addresses: the public, an authority, or neither.
  A duty addressed to an authority is a duty the public cannot check, and the
  share of a regime's duties that run that way is the *verifiability gap*.
- **Moment.** When the control is exercised. The *gate index* is the share of
  the control that falls at the publication moment.
- **Families.** A family is one duty in one instrument. Where an exception
  applies, the family contributes no control at all, and the exception is
  carried in the rule set as a rule in its own right with the relief flag set.
- **Incidence.** The ratio of the control a regime exercises over an
  open-weight publisher to the control it exercises over a hosted provider of
  the same capability.
- **Irreversibility.** The share of a capability that survives a regulator's
  action: zero for a hosted service, which can be withdrawn from every user at
  once, and one for released weights, which cannot.

## The tests

    python3 -m unittest discover -s code/tests -v

The suite includes the check that matters most: every quotation carried by the
rule set must appear, character for character, in a document held in
`research/sources`. The quotations from the SAFE AI Act discussion draft are
excluded, because that PDF refuses this network and those passages were read
through the search index of that exact document; the exclusion is named in the
test rather than left implicit.

`code/tests/independent_reference.py` recomputes the European Union's tuple
by hand, from the articles, without using the rule set, and compares. Two
implementations that agree are worth more than one that is merely correct.
