# The Verifiability Gap

**Open Weight, Closed Weight, and Who the Coming Rules Will Serve**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI `10.5281/zenodo.25107220`

> **Status: the manuscript is finished and the book builds. The book is not
> published.** The DOI above is reserved and does not yet resolve, and there is
> no release. The repository is public, and it is where the research, the
> ledger, the primary documents, the rule set and the build live. The book
> itself is not in it.

## The question

Is the upcoming global regulation more likely to benefit open-weight models or
closed-weight models, at the expense of the other?

**The answer this book gives: the closed-weight labs.** Not because any
jurisdiction has decided to favour them, but because of a structural property
of the two artefacts and of the law's instruments.

A **hosted model is revocable.** A regulator can supervise it after release,
sanction the operator, change the terms, cut the endpoint. A **released weight
is not.** Once the bits are out they are out, and a regulator who wants to act
has exactly one place to stand, which is before the release. So the law reaches
forward and gates the publication — evaluations, frameworks, findings letters,
freezes, daily fines — and the compliance stack lands on whoever publishes
weights. That is mostly not the frontier labs, and never the closed ones, whose
capability sits in a revocable form they can gate per user and per jurisdiction.

The draft legislation says so in its own words. Sec. 205(g) of the SAFE AI Act
discussion draft requires the rules to address "the release of the model weights
of a frontier model", including "the weight to be given ... to the fact that the
covered developer cannot reverse it". Sec. 703 freezes weight release on a
findings letter. The EU arrives at the same place from the other end: the
open-source exception in Article 53(2) of the AI Act "shall not apply to
general-purpose AI models with systemic risks".

## The deeper problem: the gap is in the wrong place

The law gates the artefact that can be verified, and leaves the unverifiable one
as a matter of trust. A safety report about a closed model is true of the model
that was evaluated. Nobody outside the provider can check that the artefact
actually served is that artefact, that it was not modified after evaluation, or
that the safeguards described are the safeguards deployed.

So the regime taxes the one property that makes a model checkable from outside.
The measure of how far that has gone is in the AI Index 2026: the Foundation
Model Transparency Index fell from 58 in 2024 to 40 in 2025; leading models
score between 2 and 16 out of 100 on the Openness Index; every model except two
scores zero for pre-training-data transparency; and over 90% of notable industry
models were released **without training code** in 2025.

The scope of the claim is narrow, and the book keeps it narrow. This is not a
claim that closed models are unsafe, and it is not a claim that open weights are
safe. It is a claim that a safety report nobody outside the provider can check
has not been established.

## What the book argues for

Not that anyone publish their weights. That hands the labs the whole
irreversibility cost of the public's safety and reproduces the error the book
diagnoses. It argues for a **verifiability duty**: for any model above a stated
capability threshold, a cryptographic commitment to the served weights, the
evaluation artefacts, the training-data summary the law already requires of
every provider, the incident record, and an independent audit right that does
not depend on releasing anything.

Most of that material already exists and already has to be produced; what is
missing is a second addressee for it. The information duties of the Union run
to the regulator, and a duty discharged by filing is a duty believed rather
than verified. The technical apparatus for the remedy already exists.

## What is in this repository

`
research/source_ledger.md    the only source of truth: 46 verified rows,
                             9 to verify, 2 checked and found wrong
research/research_log.md     what was verified, when, and what changed
research/HOUSE_STYLE.md      the brief every chapter was written to
research/IDENTIFIERS.md      the only identifiers a chapter may cite
research/outline.md          the forty-four chapters in seven parts
research/sources/            37 primary documents, with checksums, read
                             from the document rather than from a summary
code/access_ledger.py        the rule set: 56 rules from 19 jurisdictions,
                             each with its citation and its locator
code/tests/                  29 tests, including the check that every
                             quotation is present in the corpus character
                             for character
build/make_figures.py        the twenty-two figures, all computed
build/check_manuscript.py    the manuscript gate: labels, references,
                             word counts, quotations, identifiers, mathematics
source/chapters/             the manuscript: forty-four chapters
source/                      the LaTeX scaffold, front matter, back matter
docs/superpowers/specs/      the design specification
`

## The method

Research first. The ledger is the source of truth and the prose is written from
it. Every identifier is checked against a primary record — an Official Journal,
a Federal Register page, a statute, a bill text, a court judgment, an official
notice, an institutional report — and no identifier is printed until it resolves.
Where a source refused this network, the ledger says so instead of quietly
dropping it.

The same rule governs the manuscript. `build/check_manuscript.py` extracts every
quoted string from the forty-four chapters and requires it to appear, character
for character, in a document held in `research/sources`; it requires every
Federal Register citation, arXiv identifier, DOI, treaty number and case
citation to be on the verified list; and it requires every chapter to carry its
label, close every environment, resolve every cross-reference and fall inside
the word band. The checks are a program, not an intention.

## Licence

Apache License 2.0. See `LICENSE`.
