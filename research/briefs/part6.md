# Part VI — The Counter-Case (7 chapters)

**What this part must establish.** The strongest case against the book's own
conclusion, stated at full strength by a reader who has the counter-case at
heart. This is where the national security chapter the owner asked for lives.

## The national security chapter — both sides

**The precedent: the encryption debate.** The state tried exactly this move —
mandate access into an irreversible capability — and lost, over thirty years:

- Clipper Chip key escrow, announced April 1993; **Matt Blaze, *Protocol
  Failure in the Escrowed Encryption Standard*, ACM CCS 1994** — the LEAF could
  be transmitted without a valid key, so the escrow was not escrow.
- The scheme was abandoned in 1994.
- **Bernstein v. USDOJ**, 177 F.3d 1139 (9th Cir. 6 May 1999): the ITAR
  source-code export controls were an unconstitutional prior restraint on
  speech. Software is protected expression.
- **Abelson, Diffie, et al., *Keys under doormats*, *Journal of Cybersecurity*
  1(1), 2015, doi:10.1093/cybsec/tyv009** — twenty years of the same proposal,
  and why exceptional access to a capability everybody holds destroys the
  property everybody needs.
- The post-2016 consensus, after the FBI's *going dark* claim was found
  overstated; Apple v. FBI; the eventual non-adoption of UK and Australian
  access mandates.

**The lesson.** *States manage irreversible artefacts by regulating the nearest
reversible chokepoint.* Crypto's irreversible artefact is the secret, which the
state could not gate and eventually was not allowed to; so it gated custody.
AI's irreversible artefact is the capability, which the state *can* gate, so it
does. The consequence is that the state's regulatory capacity goes to whichever
artefact it can reach, and in AI that is the one that is already verifiable.

**Security for open weights.** Independence from a single provider (the AI
Action Plan's own words: startups can use them "without being dependent on a
closed model provider"; businesses and governments with sensitive data "that
they cannot send to closed model vendors"); resistance to compelled access
(CLOUD Act, 18 U.S.C. § 2713; FISA); verifiability and signalling without
intrusive inspection (RAND, Sept 2025); allied and sovereign capability; the
national-security asset that weights themselves have become (RAND, *Securing
Artificial Intelligence Model Weights* — weights are the thing worth stealing,
and the US export controls on closed weights, revoked 19 November 2026, were an
admission of exactly that).

**Security against open weights.** Irreversible proliferation of a capability
that no one can recall; CBRN and offensive-cyber uplift; the loss of
post-deployment safeguards; adversary reasoning about the release decision
itself; and the honest point that open-weight publishers are usually small and
cannot buy the compliance stack that would answer these concerns.

**The synthesis.** The same irreversibility that justifies gating weights is why
dependence on a closed model is the larger structural exposure: a state that
compels a provider can withdraw your capability; a state that holds weights
cannot be compelled to stop you running them. Run to the end, the national
security argument favours **redundancy** over **gatekeeping**.

**What this chapter must not do.** It must not dismiss either side. It must
state the case for restriction as a person who believes it would state it, and
then say where that case is strongest (irreversible diffusion, and the genuine
absence of post-deployment controls for weights) and where it is weakest (it
assumes the closed alternative is trustworthy, which is a claim about trust, not
evidence).

## The remaining chapters

- The other counter-case chapters: the strongest argument for restriction;
  the countervailing policy facts (the AI Action Plan endorsing open weights;
  the EU's own Open Source Strategy, COM(2026) 503, and the Cloud and AI
  Development Act; the US deregulatory turn in EO 14365 and 91 FR 74970);
  when restriction *is* justified — a capability threshold, an irreversibility
  test, an affordable evaluation regime; the going-dark evidence, assessed.

## Figures

- `fig_encryption_arc` — the 1993–2016 arc, computed from dated instruments.
- `fig_chokepoint` — the two mirror cases: crypto gated custody, AI gates
  publication. Computed from the rule set.
- `fig_verifiability_tradeoff` — the two risks, plotted against the capacity to
  verify each. The book's central trade-off diagram, computed.
