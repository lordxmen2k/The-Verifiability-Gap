# Zenodo deposit metadata — The Verifiability Gap

**This file is a draft. It is not a deposit.** The manuscript is finished and
the book builds; the deposit is the owner's action, because only the account
that holds the reservation can activate the DOI. The description below is the
argument of the book as it is written, not a marketing summary of it.

## Title

The Verifiability Gap: Open Weight, Closed Weight, and Who the Coming Rules Will Serve

## Description

**Is the coming global regulation more likely to benefit open-weight models or
closed-weight models, at the expense of the other?**

This book argues that it benefits the closed-weight labs — not because any
jurisdiction has decided to favour them, but because of a structural property
of the two artefacts and of the law's instruments.

A hosted model is revocable. A regulator can supervise it after release,
sancion the operator, change the terms, cut the endpoint. A released weight is
not. Once the bits are out they are out, and a regulator who wants to act has
exactly one place to stand, which is before the release. Every regime in the
survey follows that asymmetry: the law reaches forward and gates the
publication, and the compliance stack lands on whoever publishes weights —
which is mostly not the frontier labs, and never the closed ones, whose
capability sits in a revocable form they can gate per user and per jurisdiction.

The bill that says so in its own words is a discussion draft: the minimum
federal safety requirements must address "the release of the model weights of a
frontier model", and must weigh "the fact that the covered developer cannot
reverse it". The European Union arrives at the same place from the other end:
the open-source exception in Article 53(2) of the AI Act does not apply to a
general-purpose model classified as carrying systemic risk, and the
classification test has no open-source exemption in it.

The deeper consequence is the gap the book is named for. The law gates the
artefact that can be verified and leaves the unverifiable one as a matter of
trust. A safety report about a closed model is true of the model that was
evaluated; nobody outside the provider can check that the artefact actually
served is that artefact, that it was modified after evaluation, or that the
safeguards described are the safeguards deployed. The measure of how far that
has gone is measurable: transparency scores fell in 2025, leading models score
between 2 and 16 out of 100 on openness, and over 90% of notable industry
models were released without training code.

The book therefore does not ask for weights to be published. It asks for a duty
of verifiability — a commitment to the served weights, published evaluation
artefacts, the training-data summary already required of every provider, the
incident record, and an independent audit right that does not depend on
releasing anything — and it derives safeguards from the national
security case, in both directions, using the encryption debate as the
precedent: states manage irreversible artefacts by regulating the nearest
reversible chokepoint.

44 chapters in seven parts · Apache License 2.0.

## Creators

- **Name:** Nelson Mc Kenzie, Gerald Enrique
- **Affiliation:** Tico Internet LLC

## Fields

| Field | Value |
|---|---|
| Upload type | Publication → Book |
| Publication date | to be set on deposit |
| Publisher | Tico Internet LLC |
| Language | English |
| Version | v1 |
| Rights | Open access |
| Licence | Apache License 2.0 |

## Keywords

### Ten generic search terms

1. artificial intelligence
2. machine learning
3. foundation models
4. regulation
5. technology policy
6. model evaluation
7. reproducibility
8. auditing
9. open source software
10. national security

### Ten specific to this book

1. open-weight models
2. closed-weight models
3. verifiability gap
4. general-purpose AI model regulation
5. EU AI Act Article 53
6. model weights export control
7. irreversibility of model release
8. audit right
9. Open Source AI Definition
10. Model Openness Framework

## Related identifiers

- `github.com/lordxmen2k/The-Verifiability-Gap` — to be published with the
  book, as a related identifier of type Software with the GitHub scheme.

## Files to upload

| File | What it is |
|---|---|
| `output/The-Verifiability-Gap.pdf` | the book, covers included |
| `figures/cover_front.pdf` | the front cover, 6 × 9 in |
| `figures/cover_back.pdf` | the back cover, 6 × 9 in |

## Deposit

The DOI above, `10.5281/zenodo.25107220`, is the one reserved for this title and
the one printed in the book. At the time of writing it is **reserved and not yet
published**: a request to `https://doi.org/10.5281/zenodo.25107220` returns 404,
and the Zenodo records API returns no record for it.

Publishing it is the owner's action, because only the account that holds the
reservation can activate it. The route that keeps the DOI the book already
states is to open the reserved record, upload the three files, and publish with
the title, description, creators and keywords as written here. Enabling the
Zenodo GitHub integration instead mints a *different* DOI, which would require
the book, both covers and the repository tag to be rebuilt.