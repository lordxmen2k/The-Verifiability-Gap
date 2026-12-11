# The Verifiability Gap

**Open Weight, Closed Weight, and Who the Coming Rules Will Serve**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI `10.5281/zenodo.25107220`

> **Status: in research. The book is not published, and is not ready to be.** The
> DOI above is reserved and does not yet resolve, the manuscript does not exist,
> and there is no release. The repository is public, and it is where the research
> lives: the design, the ledger, the primary documents read so far, and the build
> scaffold. Nothing in it is a finished book.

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
score between 2 and 16 out of 100 on the Artificial Analysis Openness Index;
every model except two scores zero for pre-training-data transparency; and over
90% of notable industry models were released **without training code** in 2025.

## What the book argues for

Not that anyone publish their weights. That hands the labs the whole
irreversibility cost of the public's safety and reproduces the error the book
diagnoses. It argues for a **verifiability duty**: for any model above a stated
capability threshold, a cryptographic commitment to the served weights, the
evaluation artefacts, the training-data summary the law already requires of
open-source providers, the incident record, and an independent audit right that
does not depend on releasing anything.

That is an extension of an existing duty to the side of the line the law has not
reached, and the technical apparatus for it already exists.

## What is in this repository right now

```
research/source_ledger.md    the only source of truth: 26 verified rows,
                             16 to verify, 2 checked and found wrong
research/research_log.md     what was verified, when, and what changed
research/briefs/part1..7.md  the research plan, one brief per part
research/sources/            14 primary documents, with checksums, read
                             from the file rather than from a summary
source/                      the LaTeX scaffold and the written front matter
docs/superpowers/specs/      the design specification
```

## The method

Research first. The ledger is the source of truth and the prose is written from
it. Every identifier is checked against a primary record — an Official Journal,
a Federal Register page, a statute, a bill text, a court judgment, an official
notice, an institutional report — and no identifier is printed until it resolves.
Where a source refused this network, the ledger says so instead of quietly
dropping it.

## Licence

Apache License 2.0. See `LICENSE`.