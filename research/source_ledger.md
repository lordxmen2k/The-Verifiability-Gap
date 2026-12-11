# Source ledger — The Verifiability Gap

**The book's only source of truth.** Prose is written from this file, not the
other way round. One row per source. A row is marked **verified** only when the
identifier resolves against a primary record; **to verify** when the claim is
known to be true but the primary document has not yet been read in full.

Status at 11 December 2026: **14 verified**, **22 to verify**, **1 checked and
found superseded**. The book cannot be written until the *to verify* rows are
either closed or dropped.

---

## A. Verified

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 1 | Regulation (EU) 2024/1689 (AI Act), consolidated text as at 27 July 2026 | EUR-Lex CELEX 02024R1689-20260727 | Art. 51 classifies GPAI models with systemic risk by high-impact capabilities, with no open-source carve-out in the classification test |
| 2 | AI Act, Art. 53(1)(a)–(b) and Art. 53(2) | same consolidated text | Providers of open-source GPAI models are exempt from the Art. 53(1)(a)–(b) documentation duties **only** where the model is not classified as systemic risk; "This exception shall not apply to general-purpose AI models with systemic risks" |
| 3 | AI Act, Rec. 12 | same consolidated text | The Regulation does not apply to AI *systems* released under free and open-source licences unless high-risk or under Arts. 5 or 50 — a carve-out for systems, not for models |
| 4 | GPAI Code of Practice, Transparency Chapter | ec.europa.eu newsroom document 118120 | The documentation duties in Art. 53(1)(a)–(b) apply "to all providers of general-purpose AI models (without prejudice to the exception laid down in Article 53(2))" — open-source providers are inside the regime |
| 5 | Digital Omnibus on AI | Regulation (EU) 2026/1744 — amendments consolidated into the 27 July 2026 text; AI Act Service Desk marks NEW/AMENDED passages | The AI Act has been amended since first publication; the consolidated text is the version to cite |
| 6 | COM(2026) 503 final, *Communication on European Tech Sovereignty, accompanied by an EU Open Source Strategy* | Council of State document ST-10220-2026-INIT; received 3 June 2026 | The EU is simultaneously running an open-source strategy for AI sovereignty and a Cloud and AI Development Act — the countervailing fact in the counter-case |
| 7 | Executive Order 14365, *Ensuring a National Policy Framework for Artificial Intelligence* | whitehouse.gov presidential actions, 11 December 2025 | US federal policy is a "minimally burdensome" framework; the AG's AI Litigation Task Force is to challenge state AI laws that burden development |
| 8 | BIS, *Framework for Artificial Intelligence Diffusion* | 90 FR 4544, 15 January 2025; bis.gov press release of 13 January 2025 | The US once controlled the weights of **closed** frontier models at 10^26 FLOPs — a regime since rescinded (row 15) |
| 9 | *Addressing Remote Access to Advanced Semiconductors; Interim Final Rule* | 91 FR 74970, 19 November 2026 | The AI Diffusion Rule is formally rescinded; **its model-weights controls are revoked**; BIS prefers "a more effective approach" still to be determined |
| 10 | SAFE AI Act, discussion draft (Jacobs–Maloy–Beyer), Sec. 205(g) | sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf | Minimum federal safety requirements "shall address the release of the model weights of a frontier model to persons outside the covered developer", including "the weight to be given… to the fact that the covered developer cannot reverse it" |
| 11 | SAFE AI Act, Sec. 702 and Sec. 703 | same PDF | Sec. 703: release of model weights pending remediation; Sec. 702: findings letters and civil penalties. The bill's own instrument choice — gate the irreversible act |
| 12 | SAFE AI Act, Sec. 4(b)(2) | same PDF | Duties after irreversible distribution do not require a covered developer to recall or retrieve weights from a person outside its control — the draft acknowledges irreversibility in terms |
| 13 | New York RAISE Act, S6953B/A6453B | governor.ny.gov, 19 December 2025 | Large frontier developers must publish safety frameworks and report critical incidents to the State within 72 hours; the AG may sue. Provider-side, not release-side |
| 14 | California SB 53, Transparency in Frontier AI Act | gov.ca.gov, 29 September 2025 | Large frontier developers publish a framework; CalCompute consortium; incident reporting. Provider-side |

---

## B. To verify

| # | Source | Identifier / locator | Claim it must support |
|---|---|---|---|
| 15 | US AI Action Plan, Pillar I, *Encourage Open-Source and Open-Weight AI* | whitehouse.gov PDF, July 2025 | The US government's own pro-open-weights argument: independence from a closed provider; sensitive data that "cannot send to closed model vendors"; research access to weights |
| 16 | AI Action Plan / EO 14179 | whitehouse.gov | The instruction that produced the Action Plan |
| 17 | *Bernstein v. USDOJ*, 177 F.3d 1139 (9th Cir. 6 May 1999) | archive.epic.org copy; citation to be confirmed against the reporter | Software is protected expression; the ITAR source-code controls were an unconstitutional prior restraint |
| 18 | Matt Blaze, *Protocol Failure in the Escrowed Encryption Standard* | ACM CCS 1994, doi:10.1145/191177.191193 | The Clipper Chip's LEAF could be transmitted without a valid key: the escrow was not escrow |
| 19 | Clipper Chip announcement and abandonment | NBER / GAO / contemporaneous official record, 1993–94 | The key-escrow proposal was made and then withdrawn |
| 20 | Abelson, Diffie et al., *Keys under doormats* | doi:10.1093/cybsec/tyv009 | Twenty years of the same exceptional-access proposal, and why it destroys the property everybody needs |
| 21 | 18 U.S.C. § 2713 (CLOUD Act) | uscode.house.gov | A provider must disclose data in its possession regardless of where it is located — the compelled-access baseline for a hosted service |
| 22 | FISA and the going-dark record | CRS IF13315; the 2016 counter-report | FISA § 702 was repealed in April 2026 with certain authorities surviving into early 2027; the 2016 going-dark claim was overstated |
| 23 | UK: Crime and Policing Act 2026; AISI/AI Security Institute; Commons Library briefing of 7 Dec 2026 | legislation.gov.uk; commonslibrary.parliament.uk | The UK has no AI statute; it has new regulation-making powers, unused; the business secretary rejected calls for a new law in December 2026 |
| 24 | South Korea AI Basic Act and Enforcement Decree | law.go.kr; MSIT notice, 22 January 2026 | In force 22 January 2026; transparency and high-impact duties; at least a one-year grace on fines |
| 25 | Japan AI Promotion Act | e-gov.go.jp | In force; a promotion law without penalties |
| 26 | China: Interim Measures for the Management of Generative AI Services (2023) | cac.gov.cn; official English translation | Binding targeted measures from 15 August 2023; filing and security review |
| 27 | China: AI-generated content labelling measures (1 September 2025); Cybersecurity Law amendment | cac.gov.cn | Mandatory labelling; amended Cybersecurity Law from 1 January 2026 |
| 28 | India: IT Rules amendment, February 2026 | meity.gov.in | Binding, inside a platform law rather than a standalone AI act |
| 29 | Brazil PL 2338/2023 | senate.br | Pending in the Senate; the Chamber's position |
| 30 | Texas TRAIGA (HB 149) | capitol.texas.gov | In force 1 January 2026; frontier-developer duties; prohibitions on deliberate development for mass-casualty harm |
| 31 | Illinois HB 3773 | ilga.gov | In force 1 January 2026 |
| 32 | Colorado AI Act; New York RAISE effective dates | Colorado General Assembly; NY Senate | Both deferred into 2027 |
| 33 | Council of Europe Framework Convention CETS 225 | coe.int treaty office | Signed by twenty parties, ratified by the EU, not yet in force |
| 34 | Stanford AI Index 2026, ch. 8 (Policy and Governance) | hai.stanford.edu PDF | US federal policy shifted toward deregulation while states passed a record number of AI bills; 2016–25 bill counts (US 25, South Korea 17, Japan/France/Italy 9–10) |
| 35 | Stanford AI Index 2026, ch. 3 (Responsible AI) | hai.stanford.edu PDF | Foundation Model Transparency Index fell from 58 (2024) to 40 (2025); Artificial Analysis Openness Index: leading models score 2–16 of 100; only two models score any points for pre-training-data transparency |
| 36 | AI Index 2026, ch. 1 | hai.stanford.edu PDF | The claim that over 90% of notable industry models were released with some openness — check the exact denominator before use |
| 37 | RAND, *The Artificial General Intelligence Race and International Security* | rand.org PEA4155-1, September 2025 | Verifiability and signalling without intrusive inspection; the AI Action Plan's open-weight endorsement read as a restraint mechanism |
| 38 | RAND, *Securing Artificial Intelligence Model Weights* (interim report) | rand.org WRA2849-1; DTIC AD1214173 | Frontier labs face roughly forty distinct attack vectors against weights; five security levels proposed |
| 39 | Nevo, Lahav, Karpur, Alstott, Matheny, *Securing AI Model Weights: Preventing Theft and Misuse of Frontier Model Weights* | referenced in the RAND 2025 paper | The weights-securing literature the national security chapter leans on |
| 40 | *Toward a Threat Actor Profiling Taxonomy for Pre-Release Risk Management of Open-Weight Frontier Models* | arXiv:2608.25361 | Open-weight release is irreversible with no post-deployment safeguards; adversary reasoning about the release decision |
| 41 | Wallace et al. 2025, on CBRN and offensive-cyber uplift | citation to be established | The dual-use capability claims the counter-case must weigh |
| 42 | *Fine-Tuning Integrity: Verifiable Constraints on Model Updates with Zero-Knowledge Proofs* | arXiv:2604.04738 | Succinct model difference proofs: certified parameter drift without revealing weights — the technical basis of the verifiability duty |

---

## C. Checked and found superseded

| Identifier | What it was | What actually happened |
|---|---|---|
| BIS model-weights export controls, 10^26 FLOPs (90 FR 4544) | The US controlled the weights of **closed** frontier models, and open weights were exempt — the obvious counterexample to the book's thesis | **Revoked.** The interim final rule at 91 FR 74970 (19 November 2026) revokes the model-weights controls in full. The counterexample no longer exists, and the asymmetry is sharper than it was in January 2025 |
