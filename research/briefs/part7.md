# Part VII — The Instruments We Could Build (6 chapters)

**What this part must establish.** The positive programme. The book ends with
a demand, a design and a checklist, and it is the first in the series to end
that way.

## The demand

**A verifiability duty.** For any model above a stated capability threshold,
the provider owes the public the material needed to check what it has actually
deployed:

1. a **cryptographic commitment** to the served weights, so that the
   artefact evaluated and the artefact served can be shown to be the same;
2. the **evaluation artefacts**, not a summary of them;
3. the **training-data summary** already required of open-source providers by
   Article 53, extended to the providers the law exempts;
4. the **incident record**;
5. an **independent audit right** that does not require weight release.

This is *not* a demand to publish weights. It is the extension of an existing
duty to the side of the line the law has not reached.

## Why it is affordable

The technical apparatus already exists and does not require disclosure:

- the **attestation** work of the first monograph;
- **zero-knowledge proof of fine-tuning integrity** — succinct model difference
  proofs that certify structured parameter drift without revealing parameters
  (the FTI work);
- the **five security levels** of RAND's weight-security benchmark, and the
  finding that frontier labs face roughly forty distinct attack vectors against
  weights — a problem that a verifiability duty makes *harder*, not easier;
- the audit right can be exercised by an auditor the provider does not control,
  which is the condition book two of this series proved necessary.

## The access ladder as a design tool

The six-layer measure of Part IV turned around becomes a drafting instrument:
a rule set that states, for each layer, what the public keeps. A jurisdiction
can then be asked the only question that matters, which is not *is this law
strict enough* but *what does the public still hold after this law*. A law that
leaves the public holding nothing in the weights layer and everything in the
service layer has not reduced risk; it has moved it.

## The reference implementation

`code/access_ledger.py` (one file, standard library only): the rule set;
`access`, `openness`, `demo`, `selftest`. The book's claims are computed by its
own code.

## The closing chapters

- What a reader should do on Monday: a checklist for a developer, a policy
  analyst, a journalist and a legislator.
- What would change the verdict: the falsifiers, stated so that the book can be
  wrong in public and the error can be located.
