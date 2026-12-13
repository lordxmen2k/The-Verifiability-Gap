# Outline — The Verifiability Gap

**Working title:** *The Verifiability Gap: Open Weight, Closed Weight, and Who the Coming Rules Will Serve*
**DOI:** 10.5281/zenodo.25107220 (reserved; it does not yet resolve — see `research_log.md`).

**The book's main point.** The coming global regulation of artificial
intelligence is more likely to benefit the closed-weight labs, at the expense
of the open-weight ones, and it will do so for a structural reason rather than
a political one. A hosted model is revocable, so a regulator can supervise it
after release. A released weight is not, so the law reaches forward and gates
the publication. The compliance stack lands on whoever publishes weights; the
people who publish weights are mostly not the frontier labs; the frontier labs
hold the same capability in a revocable form they can gate per user and per
jurisdiction.

**The deeper claim.** The law gates the one artefact whose claims can be
checked, and leaves the unverifiable one as a matter of trust. A safety report
about a closed model is true only of the model that was evaluated. The gap
between what the law verifies and what it merely believes is the policy
problem, and it has a remedy that costs almost nothing: a verifiability duty.

**The scope.** The claim is about **verifiability and auditability**. It is not
that closed models are unsafe, and it is not that open weights are safe. It is
that a safety claim nobody outside the provider can check has not been
established.

**Shape.** Seven parts, forty-four chapters, real mathematics where it earns its
place, computed figures, one reference implementation in the repository, a
source ledger in `research/`. **Page budget: 330-360 pages**, PhD level, on
the same 6 x 9 in trim. The build settles the final count.

**Note on the chapter count.** The design specification's table sums to
forty-five; the house template is forty-four. Part VII takes five chapters,
because the access ladder and the code that computes it are one subject, and
the two closing chapters stand apart. The chapter structure is fixed by the
ledger, not by the table.

---

## Part I — The Question  (chapters 1-6, about 50 pages)

1. **The question the book answers.** The title is a question and the book
   answers it: the closed-weight labs, because the law must gate what it
   cannot recall. What "benefit" would have to mean for the question to be
   answerable at all, and the three things that must be fixed before it can be
   asked. Sets the book's terms of art and its method.
2. **Three things called open.** Weights published; code and data published;
   weights published under a licence that permits use, modification and
   redistribution. Three tests in the record, and they do not agree: the Open
   Source AI Definition 1.0, the Model Openness Framework's three classes,
   and the EU's own "free and open-source licence" test in Article 53(2).
   *Figure: `fig_openness_ladder`.*
3. **Four things called regulation.** Binding statute; binding delegated or
   implementing act; voluntary framework or code of conduct; strategy or
   policy statement. Where each jurisdiction sits, and why the difference
   decides everything: only the first two can gate a release at all.
   *Figure: `fig_duty_levels`.*
4. **What "benefit" must mean before it can be measured.** Benefiting
   open-weight developers is not the same as benefiting the public from open
   weights. Four candidate senses, the one the book uses, and the three it
   refuses. The refusal is the honest core of the thesis.
5. **The six access layers, and why the measure is a tuple.** Weights, compute,
   service, information, derivatives, research; each scored 0-5; the
   partial order; why a single collapsed score is refused. The measure the
   survey and the code both use. *Figure: `fig_access_layers`.*
6. **What would falsify this book, and the plan of the argument.** The
   falsifiers, stated in advance and precisely, so that the book can be wrong
   in public and the error can be located. Then the plan of the seven parts.

## Part II — The Physics of Distribution  (chapters 7-12, about 50 pages)

7. **Revocability and irreversibility.** Two properties of artefacts, defined;
   the two ways a capability reaches a user; what each permits a supervisor to
   do afterwards, and what it does not. The chapter the whole book rests on.
   *Figure: `fig_revocability`.*
8. **The instruments a regulator can actually use.** Sanction, licence,
   condition, injunction, recall, freeze, compelled access. Which of these can
   be applied to bits already in the wild, and which cannot.
9. **The moment of publication.** Why the law concentrates at the release
   rather than after it: the evaluation, the framework, the findings letter,
   the freeze, the daily fine. *Figure: `fig_control_point`.*
10. **Structural, not conspiracy.** Why the asymmetry is stable, and why
    goodwill does not fix it. Three reasons, each checkable against the
    instruments read in Part III.
11. **The falsification test: are closed providers treated alike?** The test
    stated, then run against every regime in the ledger. No regime in the
    survey applies a weight-release gate to a closed provider at the same
    intensity it applies to an open-weight publisher. Reported either way.
12. **The chokepoint principle.** States manage irreversible artefacts by
    regulating the nearest reversible chokepoint. Crypto gated custody; AI
    gates publication. What the principle predicts for the next regime.
    *Figure: `fig_chokepoint`.*

## Part III — The Instruments  (chapters 13-19, about 55 pages)

13. **The classification test and the open-source exception.** Articles 51 and
    53(2) read as they stand, with the exception and the sentence that voids
    it. Recital 12, and the difference between a carve-out for systems and one
    for models. No argument in this part; only the law.
14. **Article 55: the stack that reaches a publisher.** What attaches once a
    model is classified as presenting systemic risk, and what the publisher of
    an open weight must do.
15. **The Code of Practice, the Omnibus, and the open-source strategy.** How
    the Union makes the carve-out workable, the amending act, and the open
    source strategy it is running at the same time.
16. **The federal turn.** Executive Order 14365, Pillar I of the Action Plan,
    and the revocation of the model-weights controls at 91 FR 74970 — the one
    instrument that ever put a gate on weights, and it applied to the closed
    labs and was then withdrawn.
17. **The state layer.** New York, California, Texas, Colorado and Illinois,
    each described as written. Texas as a use-and-deployment statute, because
    that is what the enrolled bill is.
18. **The instruments that reach the model.** The four sections of the SAFE
    AI Act draft that can be cited, and the compelled-access baseline of
    18 U.S.C. § 2713 as the contrast: the law reaches the holder of the
    weights and stops there.
19. **What none of the instruments says.** The absences. Not one regime in the
    survey requires a closed provider to let anybody check what it serves.
    *Figure: `fig_duty_matrix`.*

## Part IV — The World Survey  (chapters 20-26, about 55 pages)

20. **The survey method, and what it cannot see.** The degree scale from 0 to
    5, the six layers, the jurisdiction set, and the exclusions named: the
    nine ledger rows whose primary documents this network could not read,
    and the four jurisdictions carried on the secondary record alone.
21. **The European Union.**
22. **The United Kingdom, Switzerland, and the multilateral layer.**
23. **The United States: the federal layer.**
24. **The United States: the state layer.**
25. **Asia, the Pacific, and the Gulf.**
26. **The volume of instruments, and the layer gap.** The count of bills is
    not the degree of constraint, and the survey says so. The layer gap: mean
    access removed per layer, the European Union against the United States
    federal, the United States states, and the rest of the world.
    *Figures: `fig_world_map`, `fig_access_loss`, `fig_bill_volume`,
    `fig_layer_gap`.*

## Part V — The Evidence  (chapters 27-32, about 50 pages)

27. **The Foundation Model Transparency Index.** Thirty-seven to fifty-eight to
    forty, and what the fall says about the claim that disclosure is
    increasing. *Figure: `fig_transparency_index`.*
28. **The Openness Index.** Most leading models between two and sixteen out of
    a hundred; two models with any points at all for pre-training data
    transparency; and the statistic that runs the other way, that over ninety
    per cent of notable industry models were released without training code.
    *Figure: `fig_openness_index`.*
29. **Capability, and the stale-comparison discipline.** What a comparison
    between an open and a closed model must state to mean anything: the
    benchmark, the date, and the date of the closed model it is compared
    against. *Figure: `fig_capability_gap`.*
30. **Diffusion and uplift.** The measured worst case for a maliciously
    fine-tuned open weight, and the pre-release threat-modelling literature
    that names the asymmetry this book uses — against itself.
31. **The compliance cost.** What the Article 55 and SAFE AI Act stacks cost
    a small publisher and what they cost a frontier lab. The price of the
    asymmetry. *Figure: `fig_compliance_cost`.*
32. **What the evidence settles, and what it does not.**

## Part VI — The Counter-Case  (chapters 33-39, about 55 pages)

33. **The strongest argument for restriction.** Stated at full strength, by
    someone who believes it. Irreversibility, proliferation, the absence of
    post-deployment safeguards, and the asymmetry itself.
34. **Clipper: the escrow that was approved.** The record: the proposal at
    58 FR 40791, the approval as FIPS 185 at 59 FR on 9 February 1994,
    effective 11 March 1994, and the exploratory workshop of August 1995.
    The state got its instrument and did not get an escrow.
    *Figure: `fig_encryption_arc`.*
35. **Bernstein: prior restraint.** 177 F.3d 1139, and the holding that
    software is protected expression.
36. **Keys under doormats, and the going-dark evidence.** Twenty years of the
    same proposal, and the property it destroys.
37. **National security for open weights.** Independence from a single
    provider; resistance to compelled access; verifiability without intrusive
    inspection; sovereignty.
38. **National security against open weights.**
39. **The synthesis: redundancy, not gatekeeping.** Where the counter-case is
    strongest and where it is weakest, and the claim it forces the book to
    restate. *Figure: `fig_verifiability_tradeoff`.*

## Part VII — The Instruments We Could Build  (chapters 40-44, about 45 pages)

40. **The demand: a verifiability duty.** The five elements: a cryptographic
    commitment to the served weights; the evaluation artefacts themselves; the
    training-data summary Article 53 already requires of open providers; the
    incident record; and an audit right that does not require weight release.
    *Figure: `fig_verifiability_duty`.*
41. **Why it is affordable: the apparatus that already exists.** Succinct
    model difference proofs; the weight-security benchmark; the audit right
    exercised by an auditor the provider does not control.
42. **The access ladder as a drafting instrument, and the code that computes
    it.** The rule set, transcribed with citations; the six-tuple; the duty
    stack; the irreversibility coefficient; the openness score against both
    tests. *Figure: `fig_pipeline`.*
43. **What a reader does on Monday.** A checklist for a developer, a policy
    analyst, a journalist and a legislator.
44. **What would change the verdict.** The falsifiers, restated, so that the
    book can be wrong in public and the error can be located.
