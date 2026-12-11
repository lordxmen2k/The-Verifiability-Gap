# The Verifiability Gap — design specification

**Working title:** *The Verifiability Gap: Open Weight, Closed Weight, and Who the Coming Rules Will Serve*
**Repo:** `lordxmen2k/The-Verifiability-Gap` (created on approval; the name follows the title)
**Series:** third monograph, after *Quantum-Bound Attestation* and *The Bounded Loop*
**Status:** research design approved 11 December 2026; research not yet started

## 1. The question the book answers

The title of the book is a question and the book answers it:

> Is the upcoming global regulation more likely to benefit open-weight models or
> closed-weight models, at the expense of the other?

**The answer, as the evidence stands:** *the closed-weight labs.* Not because any
jurisdiction has decided to favour them, but because of a structural property of
the two artefacts and of the law's instruments.

## 2. The thesis

Open-weight models and closed-weight models are not two products of the same kind.
They are two kinds of **artefact**, and the law treats them differently for a
reason that has nothing to do with ideology:

- A **hosted model is revocable.** A regulator can supervise it after release,
  sanction the operator, change the terms, cut the endpoint.
- A **released weight is not revocable.** Once the bits are out they are out. A
  regulator who wants to act on an open-weight release has only one place to
  stand: *before* the release. So the law reaches forward and gates the
  publication — evaluations, frameworks, findings letters, freezes, daily fines.

Every regime in the survey follows that asymmetry, and it decides the title's
question. The compliance stack lands on whoever publishes weights; the people
who publish weights are mostly not the frontier labs; the frontier labs hold the
same capability in a revocable form they can gate per user and per jurisdiction.

## 3. The keystone: the verifiability gap

The thesis has a deeper consequence, and it is the part the book argues for.

Open weights carry a real and documented risk: irreversible proliferation of a
capability no one can recall. That risk is the reason the law gates them.

But closed weights carry a **different and larger** risk, which the law does not
touch at all: **their claims are unfalsifiable from outside.** A safety report
about model M is true of M. Nobody outside the provider can check whether the
thing actually served is M, whether it was modified after evaluation, whether
the evaluation was run on the deployed artefact, or whether the described
safeguards are the deployed ones. The entire accountability regime for the most
powerful systems in the world therefore rests on **trust where verification is
available**.

So the regime gates the one artefact that can be verified, and leaves the
unverifiable one as a matter of trust. That is the gap the book is named for.

**This is not an argument that closed models are unsafe.** It is an argument that
their safety is *unestablished*, which is a different and more tractable
problem, and it has a tractable remedy (§7).

## 4. The national security chapter, and the encryption precedent

Part VI carries a chapter on legitimate national security concerns **for both
sides**, built on the precedent the owner named: the encryption debate.

- **The precedent.** The Clipper Chip key-escrow scheme (announced April 1993,
  abandoned 1994) and Matt Blaze's *Protocol Failure in the Escrowed
  Encryption Standard* (ACM CCS 1994). *Bernstein v. USDOJ*, 177 F.3d 1139
  (9th Cir. 6 May 1999), holding the ITAR source-code export controls to be an
  unconstitutional prior restraint on speech. The *Keys Under Doormats* paper
  (Abelson, Diffie et al., *Journal of Cybersecurity* 1(1), 2015,
  doi:10.1093/cybsec/tyv009) and the post-2016 consensus: you cannot build
  exceptional access into a capability everybody holds without weakening it for
  the people who need it most.
- **The lesson, stated generally.** *States manage irreversible artefacts by
  regulating the nearest reversible chokepoint.* In crypto the irreversible
  artefact is the secret, and the state could not gate its publication, so it
  gated custody instead. In AI the irreversible artefact is the capability, and
  the state *can* gate its publication, so it does.
- **Security for open weights.** Independence from a single provider; resistance
  to compelled access (CLOUD Act, 18 U.S.C. § 2713); verifiability and
  signalling without intrusive inspection (RAND, *The Artificial General
  Intelligence Race and International Security*, Sept 2025, which reads the US
  AI Action Plan as endorsing open-weight models for exactly this reason);
  sovereignty.
- **Security against open weights.** Irreversible proliferation; CBRN and cyber
  uplift; the absence of post-deployment safeguards; adversary reasoning about
  the release decision itself (the open-weight pre-release threat-modelling
  literature).
- **The synthesis.** The same irreversibility that justifies gating weights is
  why *dependence on closed models is the larger structural exposure*: a state
  that compels a provider can withdraw your capability at will; a state that
  holds weights cannot be compelled to stop you running them. Run to the end,
  the national security argument favours **redundancy** over **gatekeeping**.

## 5. What the book advocates

**Not** "publish your weights." That is the wrong remedy: it asks the labs to
absorb the entire irreversibility cost of the public's safety, and it would
reproduce exactly the error the book diagnoses.

**A verifiability duty**: for any model above a stated capability threshold, the
provider owes the public the material needed to check what it has actually
deployed — a cryptographic commitment to the served weights, the evaluation
artefacts, the training-data summary, the incident record, and an independent
audit right that does not require weight release. That is the extension of what
Article 53 already asks of *open-source* providers, applied to the providers the
law currently exempts.

The technical apparatus exists: the attestation work of the first monograph,
zero-knowledge proof of fine-tuning integrity (succinct model difference proofs),
and the five-level weight-security benchmark (RAND, *Securing Artificial
Intelligence Model Weights*). The book does not have to invent it; it has to
show that it is cheap, that it is not weight release, and that the absence of a
duty requiring it is the policy hole.

## 6. Structure

44 chapters in seven parts (house template).

| Part | Title | Chapters |
|---|---|---|
| I | The Question | 6 |
| II | The Physics of Distribution | 6 |
| III | The Instruments | 7 |
| IV | The World Survey | 7 |
| V | The Evidence | 6 |
| VI | The Counter-Case | 7 |
| VII | The Instruments We Could Build | 6 |

Part VI carries the national security chapter (encryption precedent, both sides,
the synthesis). The chapter count per part is a target; the chapter structure is
fixed by the ledger, not by this table.

## 7. The measure

"How much access is taken away" is not one number, so the book measures six
layers, on a 0–5 scale (unrestricted / voluntary / conditioned / gated /
licensed / prohibited):

1. **Weights** — can you obtain and run the parameters?
2. **Compute** — can you obtain the hardware?
3. **Service** — can you reach the capability at all, and on what terms?
4. **Information** — training-data summary, model card, evaluations, incident
   reports.
5. **Derivatives** — can you fine-tune, distil, quantise, prune, merge and
   redistribute?
6. **Research** — safe harbours, research-asset protection, exemptions for
   small builders.

A jurisdiction gets a six-tuple, not a single score. The book reports the
partial order and refuses to collapse it, because collapsing it is how the
question gets mis-asked.

## 8. Reference implementation

`code/access_ledger.py` — one file, standard library only, no install step, as
the series requires.

- A **machine-readable rule set** transcribed from primary sources, each rule
  carrying its citation and its locator, so that every number the program
  prints can be walked back to a statute.
- `access` — given a jurisdiction, a model profile (training compute, spend,
  capability domain, distribution form) print the duty stack and the
  six-tuple, open-weight release and API-only side by side, and the
  **irreversibility coefficient** of the jurisdiction.
- `openness` — score a release against OSI's Open Source AI Definition and the
  Model Openness Framework, so "open" stops being a marketing word.
- `demo`, `selftest` — the tamper cases, as in the second monograph.

The book's central claim is computed by its own code, not asserted by it.

## 9. Method and rules

- **Research first.** The ledger is the only source of truth; prose is written
  from it. No chapter outline is fixed before the ledger is closed.
- **Every identifier verified against a primary record.** No identifier is
  printed until it resolves.
- **Primary sources only** for law and policy: the Official Journal, EUR-Lex,
  the Federal Register, statute text, official gazettes, the bill text itself,
  official regulator notices, the Court of Justice, and institutional reports
  (Stanford AI Index, RAND) for data.
- **Open models only** where the subject is auditability; the claim is never
  that closed models are unsafe, and never that open models are safe.
- **The national security argument runs in both directions**, and the book says
  so where a reader would expect it to say otherwise.
- **No build-pipeline prose, no production notes, no tool names in the book.**
- **A new cover picture for this title**, about this title, unrelated in
  geometry to the two earlier covers, per the standing house rule.

## 10. What is not yet decided

- The **exact title**. The recommendation above is the author's; the title lives
  in one macro (`\bookTitle`) and one macro (`\bookSubtitle`) in
  `source/identity.tex`, so changing it is cheap — but it also fixes the repo
  name and the DOI record, so the owner should confirm it before the repo is
  published.
- The **DOI**, which the owner reserves.
- The **jurisdiction set** for the survey: the brief proposes the G20 plus the
  jurisdictions that actually regulate models (Singapore, Switzerland, Israel,
  UAE, Taiwan, Hong Kong), and the owner may prefer a narrower set.
