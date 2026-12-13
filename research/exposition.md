# The Verifiability Gap — the exposition seed

Working notes for each chapter, written from `source_ledger.md`, which records
how each source was verified. Where a source could not be verified, the claim
it supports is marked and is not to be asserted in the manuscript until it has
been. Every quotation below is verbatim from a document held in
`research/sources/`, and the file that holds it is named.

---

## Part I — The Question

### 1. The question the book answers

- The title is a question. The answer, up front, in the first two pages: the
  closed-weight labs, because the law must gate what it cannot recall.
- Define the three terms the question needs before it can be asked: what is
  an open-weight release; what is a regulatory duty; what is the public's
  access. Each gets a chapter of its own in this part; this chapter states
  why they must be fixed first.
- The four senses of "benefit" and which one is used: (i) the public gains
  access; (ii) the public gains a counterweight to the closed labs; (iii)
  open-weight developers gain; (iv) closed-weight developers gain. The book
  measures (i) and (iv) together and refuses (ii) and (iii) as claims.
- The scope statement, in the author's own words: the claim is about
  verifiability and auditability, not about the unsafety of closed models and
  not about the safety of open ones.

### 2. Three things called open

- OSI's Open Source AI Definition 1.0: four freedoms (use, study, modify,
  share); the required elements are data information, code and parameters.
  A release can be free in the freedoms sense and still withhold every
  artefact needed to check it.
- The Model Openness Framework (arXiv:2403.13784): 17 components in three
  classes, "Class III being the least complete and Class I being the most
  complete". Weights are a Class III component; training code a Class II
  component; training data a Class I component.
- The EU's own test, Art. 53(2): a "free and open-source licence" whose
  parameters, architecture information and usage information "are made
  publicly available", with the exception voided for systemic-risk models.
  The EU's test is the law's test, and it is neither OSI's nor the MOF's.
- The disagreement is the point: the law's carve-out is defined by a
  licence and an availability statement, not by whether a third party can
  reproduce the result. *Figure: `fig_openness_ladder`.*

### 3. Four things called regulation

- Binding statute (the EU AI Act; Korea's Act No. 20676; Illinois HB 3773);
  binding delegated or implementing act (the AI Act's delegated acts, the
  Korean Enforcement Decree); voluntary framework or code of conduct (the
  GPAI Code of Practice; Switzerland's non-binding measures; Hong Kong's
  guideline; Israel's certification pathway); strategy or policy statement
  (the AI Action Plan; EO 14365; the UAE charter; Brazil's bill in the
  Senate).
- Only the first two can gate a release. A code of conduct binds by consent
  and a strategy binds by nothing at all.
- The four levels are not a ranking of ambition; they are a ranking of
  capacity. *Figure: `fig_duty_levels`.*

### 4. What "benefit" must mean before it can be measured

- The two false friends: a regime may make open-weight developers worse off
  while making the public better off, and it may make the public better off
  by making open weights impossible.
- The book's measure of benefit: the change in what the public can obtain,
  do, and check, per layer, per jurisdiction, and the change in who bears
  the compliance cost.
- The principle that follows from it: a rule set that leaves the public
  holding nothing in the weights layer and everything in the service layer
  has not reduced risk. It has moved it, and moved it to whoever serves the
  service.

### 5. The six access layers, and why the measure is a tuple

- The six layers: weights, compute, service, information, derivatives,
  research. Each is a different question to the law, and each can be
  restricted independently of the others.
- The scale: 0 unrestricted, 1 voluntary, 2 conditioned, 3 gated, 4 licensed,
  5 prohibited.
- Why a tuple and not a score: the layers are not commensurable, and a
  collapsed number hides the one thing the survey is looking for — the layer
  where access was removed.
- The partial order, and the rule the book follows: a jurisdiction is
  reported as a six-tuple and never as a total.

### 6. What would falsify this book, and the plan of the argument

- The falsifiers, stated now and restated at the end: a regime that applies
  a weight-release gate to closed providers at the same intensity as to
  open ones; a survey that shows access removed in the weights layer
  anywhere without an offsetting gain elsewhere; a closed provider that
  permits independent verification today.
- The plan of the seven parts.

## Part II — The Physics of Distribution

### 7. Revocability and irreversibility

- Define both, as properties of an artefact and not of a policy.
  Revocability: the capability can be withdrawn from the users who hold it.
  Irreversibility: it cannot.
- The two distributions: a hosted endpoint, and a released weight. The
  second distribution has an owner but no operator, and no endpoint to
  close.
- The consequence: a supervisor of a hosted service acts after the fact; a
  supervisor of a released weight can only act before. The rest of the
  argument is the working out of that one sentence.
  *Figure: `fig_revocability`.*

### 8. The instruments a regulator can actually use

- The instrument set: sanction, licence, condition of service, injunction,
  recall, freeze, compelled access, export control.
- Which of these survive contact with bits in the wild: a recall does not
  recall; a freeze on a provider's service freezes the provider's service,
  not the copies; an export control is a jurisdictional instrument and stops
  at the border.
- The one instrument that reaches a released weight is the one that
  operates before the release.

### 9. The moment of publication

- The compliance stack, in the order the law builds it: an evaluation
  before release; a framework of commitments before release; a findings
  letter after a failure; a freeze on the release; a daily fine.
- Art. 55 and Sec. 703 are the two clearest instances: one attaches the
  obligations before publication, the other freezes the publication itself.
  *Figure: `fig_control_point`.*

### 10. Structural, not conspiracy

- Three reasons the asymmetry will not fix itself: the instruments are
  drafted against the artefact; the constituency that bears the cost is
  not the constituency that benefits; and the remedy the law has chosen is
  the one that is cheapest to write.
- The book's claim is therefore about the instruments and not about anybody's
  intentions, and the test of the claim is behavioural: if a regime had
  chosen the closed model, the closed model would have found itself
  gated too.

### 11. The falsification test: are closed providers treated alike?

- The test, stated precisely: for each regime in the survey, is there a
  duty that binds a provider of a hosted frontier model at the moment of
  publication, of comparable intensity to the duty that binds a publisher
  of open weights?
- Run it against each instrument read in Part III, and report the result.
- Report honestly either way, and say plainly that the test is run on the
  instruments as they stand on 13 December 2026.

### 12. The chokepoint principle

- The principle: a state that cannot act on an irreversible artefact will
  act on the nearest reversible one.
- The two mirror cases: crypto gated custody, because the state could not
  gate the secret; AI gates publication, because it can.
- What the principle predicts for the next regime, and the cost of the
  prediction being wrong. *Figure: `fig_chokepoint`.*

## Part III — The Instruments

### 13. The classification test and the open-source exception

- Art. 51: classification by high-impact capabilities, with no carve-out in
  the test itself for an open release.
- Art. 53(2): the exception, and the closing sentence that voids it for
  systemic-risk models. Quote both.
- Rec. 12: the carve-out is for *systems* released under a free and
  open-source licence, and it is not a carve-out for models.

### 14. Article 55: the stack that reaches a publisher

- What attaches on classification: the duties that fall on the provider of
  a model with systemic risk, read as they stand.
- The point of the chapter: these are the duties that an open-weight
  publisher must satisfy and that a hosted frontier provider is not
  required to satisfy in the same form.

### 15. The Code of Practice, the Omnibus, and the open-source strategy

- The GPAI Code of Practice Transparency Chapter: the Art. 53(1)(a)-(b)
  duties apply "to all providers of general-purpose AI models (without
  prejudice to the exception laid down in Article 53(2))", and the
  Transparency Appendix for open-source models.
- Regulation (EU) 2026/1744, the Digital Omnibus: the Act has been amended
  since first publication.
- COM(2026) 503, the EU Open Source Strategy, and the Cloud and AI
  Development Act: a sovereignty argument running at the same time as a
  compliance stack that reaches the open-weight publisher.

### 16. The federal turn

- EO 14365 (11 December 2025): a "minimally burdensome" national framework,
  and a litigation task force to challenge state AI laws.
- Pillar I of the AI Action Plan: the open-weight language, quoted.
- 91 FR 74970 (effective 19 November 2026): the revocation of the
  model-weights controls, with ECCN 4E091 removed and the sentence that
  "The AI Diffusion Rule has never been enforced".
- The significance: the only instrument in the survey that ever gated
  weights gated *closed* ones, and it was withdrawn four months before
  this book was written.

### 17. The state layer

- New York RAISE Act (19 December 2025): frameworks, 72-hour incident
  reporting, the Attorney General, an oversight office. The enrolled text
  refuses this network; cite the announcement and say so.
- California SB 53 (29 September 2025): a framework, the CalCompute
  consortium, a critical-incident mechanism.
- Texas TRAIGA as enrolled: a use-and-deployment statute. Sec. 551.002
  applicability; Subtitle D; Chapter 554; the Texas Artificial
  Intelligence Council. **No "frontier", no FLOPs threshold.**
- Colorado SB 24-205 and its delayed effective date; Illinois HB 3773, in
  force 1 January 2026.

### 18. The instruments that reach the model

- The SAFE AI Act draft: Sec. 205(g) (the rules "shall address the release
  of the model weights of a frontier model" and weigh "the fact that the
  covered developer cannot reverse it"); Sec. 703 ("Release of model
  weights pending remediation"); Sec. 4(b)(2) (continuing coverage does
  not require a developer to recall weights it cannot reasonably retrieve
  from a person outside its control); Sec. 205(g)(2) (no restriction on a
  weight release not based on the capabilities of the model within a
  covered risk domain). **Attach the qualification: the PDF refuses this
  network and the text is read through the search index of that document.**
- 18 U.S.C. § 2713: the compelled-access baseline for a hosted service.

### 19. What none of the instruments says

- The absences, collected: no instrument in the survey requires a closed
  provider to let a third party check that the artefact served is the
  artefact evaluated; no instrument requires the evaluation artefacts
  themselves; none requires a training-data summary from a closed
  provider; none creates an audit right that survives the provider's
  choice of auditor.
- This is the gap, and it is where the book's demand comes from.
  *Figure: `fig_duty_matrix`.*

## Part IV — The World Survey

### 20. The survey method, and what it cannot see

- The degree scale 0-5 with the instrument named at each level; the six
  layers at 0-5 each; the jurisdiction set; the scoring rules.
- What the survey cannot see: the nine ledger rows whose primary documents
  this network could not read (SAFE AI Act numbers, Blaze's text at the
  publisher, the New York text, Japan's text, Singapore's framework,
  Taiwan's text, the UAE charter, the Korean Decree's Arts. 24 and 29, and
  RAND WRA2849), and the four jurisdictions carried on the secondary
  record alone. Name them.
- The rule for the survey: a jurisdiction is scored on what its
  instruments say, not on what a summary says about them.

### 21-25. The jurisdictions

- Each chapter: the instruments, the degree, the six-tuple, and the one
  sentence that says what the regime does to an open-weight publisher and
  to a hosted provider.
- European Union: the only regime with binding duties on open-weight
  publication today; the exception voided by classification; the
  sovereignty strategy running alongside.
- United Kingdom: a content power, not a model-release power, under
  s. 249 of the Crime and Policing Act 2026.
- Switzerland: "there is not yet any overarching legislation
  specifically on AI"; a sectoral and certification route.
- The multilateral layer: CETS 225, with its research and development
  carve-out and its national-defence carve-out.
- The United States federal: deregulatory, and the export controls revoked.
- The United States states: the most binding layer in the survey, and the
  clearest statements of the incident-reporting duty.
- Asia, the Pacific and the Gulf: Korea's Act in force; China's
  Interim Measures and labelling measures, with Article 19; Japan's
  promotion law; India's due-diligence duty on synthetically generated
  information; Hong Kong's guideline; Brazil's bill, remitted; Israel's
  certification strategy; the UAE charter.

### 26. The volume of instruments, and the layer gap

- The AI Index series: 25 United States bills, 17 in South Korea, 9 to 10
  each in Japan, France and Italy, 2016-2025. The count is not the degree,
  and the United States figure is a record of state legislation against a
  federal policy shift toward deregulation.
- The layer gap: mean access removed per layer across the four groups.
  This is the figure that carries the survey's finding.
  *Figures: `fig_world_map`, `fig_access_loss`, `fig_bill_volume`,
  `fig_layer_gap`.*

## Part V — The Evidence

### 27. The Foundation Model Transparency Index

- The series: 37 (2023), 58 (2024), 40 (2025). "After rising on the
  Foundation Model Transparency Index from 37 to 58 between 2023 and 2024,
  the average score dropped to 40 in 2025."
- What the fall means and what it does not mean: it is a fall in
  disclosure, not a proof that disclosure was ever adequate.
  *Figure: `fig_transparency_index`.*

### 28. The Openness Index

- "Scores are low across leading models, with most falling between 2 and
  16 out of 100." "K2 Think and Olmo 3 32B Think scored the highest, and
  they are also the only two models that scored any points for
  pre-training data transparency. Every other model in the index scores
  zero in that category."
- And the statistic that runs the other way: "over 90% of notable industry
  models were released without training code in 2025".
- The point: "open" is a distribution of partial disclosures, not a
  category. *Figure: `fig_openness_index`.*

### 29. Capability, and the stale-comparison discipline

- Any open-versus-closed capability series must state the benchmark, the
  date, and the date of the closed model it is compared against.
- The three failure modes: the moving baseline, the incomparable
  quantisation, and the promotional selection.
- Where the evidence does not settle the question, say so.
  *Figure: `fig_capability_gap`.*

### 30. Diffusion and uplift

- arXiv:2508.03153: malicious fine-tuning of an open weight for maximum
  biology and cybersecurity capability — the counter-case, measured.
- arXiv:2608.25361: "Unlike closed API deployments, open-weight releases
  are irreversible: weights cannot be recalled, safeguards cannot be
  patched, and usage cannot be monitored. The decision must therefore be
  made prospectively."
- The finding that this is a gift and a warning: the field's own work
  states the book's thesis.

### 31. The compliance cost

- What Article 55 and the SAFE AI Act stack cost a publisher with no
  revenue, no compliance staff and no laboratory, against what they cost
  a frontier lab with all three. The asymmetry's price, in money and in
  who can afford to publish at all.
- The point that follows: the burden falls hardest on the small open
  publisher, and hardest exactly where the law already is.
  *Figure: `fig_compliance_cost`.*

### 32. What the evidence settles, and what it does not

- Settles: the direction of transparency (down); the narrowness of
  openness (2 to 16 of 100); the irreducibility of a weight release; the
  existence of a measurable capability-cost asymmetry.
- Does not settle: which artefact is safer; whether a closed model is
  safe; the effect of any of this on a real release decision.

## Part VI — The Counter-Case

### 33. The strongest argument for restriction

- Written at full strength, in the register of the literature that makes
  it: irreversible proliferation; a capability no one can recall; the loss
  of post-deployment safeguards; the asymmetry; and the reasonable
  presumption that a regulator should act on the artefact it cannot
  supervise afterwards.
- Then the three things the counter-case cannot answer: the assumption
  that the closed alternative is trustworthy, which is a claim about trust
  and not about evidence; the cost to the public of the gate; and the
  absence of any instrument that would catch a closed provider.

### 34. Clipper: the escrow that was approved

- 58 FR 40791 (30 July 1993): the proposal. 59 FR, 9 February 1994: the
  Secretary of Commerce approves FIPS 185, effective 11 March 1994. The
  notice is explicit that the standard "does not mandate the use of
  escrowed encryption devices" and that the use of them "is totally
  voluntary".
- 60 FR 45143 (30 August 1995): an exploratory workshop on key escrow
  standards, two and a half years after the standard took effect.
- The lesson, stated carefully: the state obtained its instrument; what it
  lacked was a working escrow. *Figure: `fig_encryption_arc`.*

### 35. Bernstein: prior restraint

- 177 F.3d 1139 (9th Cir. 6 May 1999), and the holding quoted.
- Software is protected expression; a licensing scheme that burdens
  scientific expression and vests boundless discretion is a prior restraint.
- What it decides for AI: the First Amendment argument is available to the
  publisher of weights, and it has never been tested there.

### 36. Keys under doormats, and the going-dark evidence

- The paper, its fifteen authors, and the argument: exceptional access to a
  capability everybody holds destroys the property everybody needs.
- The post-2016 consensus, and the going-dark claim that was found
  overstated.
- What survives for the argument: a capability that everybody holds cannot
  carry a back door, because the back door is available to everybody.

### 37. National security for open weights

- Independence from a single provider, in the Action Plan's own words.
- Resistance to compelled access: 18 U.S.C. § 2713, and the general
  principle that a state which can compel a provider can withdraw your
  capability.
- Verifiability and signalling without intrusive inspection: RAND,
  "Compute tracking, open hardware audits, and energy-use signatures can
  verify development activity and allow states or firms to signal
  capabilities and restraint without intrusive inspection".
- Sovereignty, and weights as the thing worth stealing.

### 38. National security against open weights

- Irreversible proliferation; CBRN and offensive-cyber uplift; no
  post-deployment safeguards; and the adversary who reasons about the
  release decision itself.
- The honest point the counter-case makes best: open-weight publishers are
  usually small and cannot buy the compliance stack that would answer these
  concerns.

### 39. The synthesis: redundancy, not gatekeeping

- Run the argument to the end: the same irreversibility that justifies
  gating weights is why dependence on a closed model is the larger
  structural exposure.
- The national security argument favours redundancy over gatekeeping.
- Where the counter-case is strongest (irreversible diffusion; the genuine
  absence of post-deployment controls for weights) and where it is weakest
  (it assumes the closed alternative is trustworthy).
  *Figure: `fig_verifiability_tradeoff`.*

## Part VII — The Instruments We Could Build

### 40. The demand: a verifiability duty

- The five elements, each with the reason it is not weight release: a
  cryptographic commitment to the served weights; the evaluation artefacts
  published rather than filed "upon request" with the AI Office; the serious
  incident record published rather than reported to the AI Office; the
  training-data summary Art. 53(1)(d) already requires of every provider, with
  the addition that a third party be able to check it; and the independent
  audit right. **Note finding E5: the Union already requires the summary of
  every provider, so the demand is not the extension of that duty. It is the
  difference between an information layer addressed to the regulator and one
  addressed to the public.**
- The threshold: above a stated capability threshold, and the threshold
  has to be written in terms of capability, not of size.
- It is not unprecedented: China's Article 19 has required a training-data
  explanation on supervision since August 2023, and the labelling measures
  have required labels that survive download, copy and export. The Union's own
  Article 53(1)(d) requires a public training-content summary of every
  general-purpose AI model, open or closed.
  *Figure: `fig_verifiability_duty`.*

### 41. Why it is affordable: the apparatus that already exists

- The attestation work of the first monograph in this series.
- Succinct model difference proofs: arXiv:2604.04738 — 1.7 MB against 216
  MB, a 127× reduction, 10.5 ms to verify, about 6.2 minutes to prove on one
  core.
- The audit right exercised by an auditor the provider does not control —
  the condition the second monograph showed is necessary.
- The point: none of this requires disclosure of the weights.

### 42. The access ladder as a drafting instrument, and the code that computes it

- The rule set, transcribed with citations and locators, so that every
  number the program prints can be walked back to a statute.
- The six-tuple; the duty stack; the irreversibility coefficient; the
  openness score against OSI and against the Model Openness Framework.
- The only question worth asking of a draft law: what does the public still
  hold after this law? *Figure: `fig_pipeline`.*

### 43. What a reader does on Monday

- A checklist for four readers: a developer, a policy analyst, a journalist,
  a legislator. Each with three or four concrete actions and the source they
  would act on.

### 44. What would change the verdict

- The falsifiers, restated, so that the book can be wrong in public and the
  error can be located.
- The closing statement: the law is not obliged to choose, and the choice it
  has made so far was not made by anybody.
