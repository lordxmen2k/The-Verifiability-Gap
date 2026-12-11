# Source ledger — The Verifiability Gap

**The book's only source of truth.** Prose is written from this file, not the
other way round. One row per source. A row is marked **verified** only when the
identifier resolves against a primary record that has been read; **to verify**
when the claim is known to be true but the primary document has not been read
in full.

**DOI:** `10.5281/zenodo.25107220` — the owner's reservation. At the time of
writing it is **reserved and not yet published**: `doi.org` returns 404 and the
Zenodo records API returns no record for it. It is printed in the book and must
be published before release.

Status at 11 December 2026: **26 verified**, **16 to verify**, **2 checked and
found wrong**. The book cannot be written until the *to verify* rows close.

---

## A. Verified

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 1 | Regulation (EU) 2024/1689 (AI Act), consolidated text as at 27 July 2026 | EUR-Lex CELEX 02024R1689-20260727; held at `research/sources/eu_ai_act_consolidated_2026.html` | Art. 51 classifies GPAI models with systemic risk by high-impact capabilities. **No open-source carve-out in the classification test** |
| 2 | AI Act Art. 53(2) | held at `research/sources/ai_act_article_53.html` | Quoted: "The obligations set out in paragraph 1, points (a) and (b), shall not apply to providers of AI models that are released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available. **This exception shall not apply to general-purpose AI models with systemic risks.**" |
| 3 | AI Act Rec. 12 | same consolidated text | The Regulation does not apply to AI *systems* released under free and open-source licences unless high-risk or under Arts. 5 or 50 — a carve-out for systems, not for models |
| 4 | AI Act Art. 55 | held at `research/sources/ai_act_article_55.html` | The Chapter V obligations that attach once a model is classified systemic risk — the stack that reaches the open-weight publisher |
| 5 | GPAI Code of Practice, Transparency Chapter | ec.europa.eu newsroom document 118120 | The Art. 53(1)(a)–(b) duties apply "to all providers of general-purpose AI models (without prejudice to the exception laid down in Article 53(2)" |
| 6 | Digital Omnibus on AI | Regulation (EU) 2026/1744, consolidated into the 27 July 2026 text | The AI Act has been amended since first publication; the consolidated text is the version to cite |
| 7 | COM(2026) 503 final, *Communication on European Tech Sovereignty, accompanied by an EU Open Source Strategy* | Council of State document ST-10220-2026-INIT; received 3 June 2026 | The EU is simultaneously running an open-source strategy for AI sovereignty and a Cloud and AI Development Act — the countervailing fact in the counter-case |
| 8 | Executive Order 14365, *Ensuring a National Policy Framework for Artificial Intelligence* | whitehouse.gov presidential actions, 11 December 2025 | US federal policy is a "minimally burdensome" framework; the AG's AI Litigation Task Force is to challenge state AI laws that burden development |
| 9 | *America's AI Action Plan*, Pillar I, *Encourage Open-Source and Open-Weight AI* | held at `research/sources/americas_ai_action_plan_2025.pdf` | Quoted: models "distributed this way have unique value for innovation because startups can use them flexibly **without being dependent on a closed model provider**"; "many businesses and governments have sensitive data that **they cannot send to closed model vendors**"; "essential for academic research"; "they also have **geostrategic value**"; "the decision of whether and how to release an open or closed model is fundamentally up to the developer" |
| 10 | BIS, *Framework for Artificial Intelligence Diffusion* | 90 FR 4544, 15 January 2025 | The US once controlled the weights of **closed** frontier models at 10^26 FLOPs — a regime since rescinded (row 11) |
| 11 | *Addressing Remote Access to Advanced Semiconductors; Interim Final Rule* | 91 FR 74970, 19 November 2026; held at `research/sources/fr_91_74970_model_weights_revocation.html`; RIN 0694-AK50; comments due 19 January 2027 | Quoted: "This IFR revokes the controls on model weights published in the AI Diffusion Rule. BIS has determined that a more effective approach to address national security and foreign policy concerns that arise from the transfer of model weights is through the use of specified destination-based or end-use license requirements." ECCN 4E091 removed from the CCL; Red Flag 28 removed; the AI model-weights FDP rule removed from §734.9. And: "The AI Diffusion Rule has never been enforced." |
| 12 | SAFE AI Act, discussion draft (Jacobs–Maloy–Beyer), Sec. 205(g) | `sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf` — text quoted from the search index of that PDF; **the PDF itself returns HTTP 403 from this network and must be confirmed against the document before publication** | Minimum federal safety requirements "shall address the release of the model weights of a frontier model to persons outside the covered developer and its affiliates, including—… (C) the weight to be given, in establishing capability thresholds and required actions for such a release, to the fact that the covered developer cannot reverse it" |
| 13 | SAFE AI Act, Sec. 702 | same document | Findings letters from CAISI and tiered civil penalties. **The penalty amounts and the covered-developer thresholds are still to be read from the document itself** — row 17 |
| 14 | SAFE AI Act, Sec. 703 | same document | "Sec. 703. Release of model weights pending remediation." The instrument choice: the release of weights is what gets gated |
| 15 | SAFE AI Act, Sec. 4(b)(2) | same document | "Continuing coverage under section 4(b)(2) does not require a covered developer to recall, disable, or retrieve model weights from a person outside its control where it cannot reasonably do so" — the draft concedes irreversibility in terms |
| 16 | SAFE AI Act, Sec. 205(g)(2) | same document | "Nothing in this subsection authorizes a restriction on the release of model weights that is not based on the capabilities of the model within a covered risk domain." — the draft's own limit on its own reach |
| 17 | *Bernstein v. USDOJ*, 177 F.3d 1139 (9th Cir. 6 May 1999) | held at `research/sources/bernstein_v_usdoj_9thcir_1999.html` | Quoted holding: the EAR regulations "(1) operate as a prepublication licensing scheme that burdens scientific expression, (2) vest boundless discretion in government officials, and (3) lack adequate procedural safeguards. Consequently, we hold that the challenged regulations constitute a prior restraint on speech that offends the First Amendment." |
| 18 | 18 U.S.C. § 2713 (CLOUD Act) | held at `research/sources/usc_18_2713_cloud_act.html` (Cornell LII) | "A provider of electronic communication service or remote computing service shall comply with the obligations of this chapter to preserve, backup, or disclose the contents of a wire or electronic communication and any record or other information pertaining to a customer or subscriber within such provider's possession, custody, or control, **regardless of whether such communication, record, or other information is located within or outside of the United States**." |
| 19 | *Latombe v. Commission*, Case T-553/23, judgment of 3 September 2025 | held at `research/sources/latombe_v_commission_t553_2023.pdf` (OJ C/2025/5446) | The action for annulment of Commission Implementing Decision (EU) 2023/1795 (the EU-US Data Privacy Framework) is **dismissed**. The operative part: the court dismisss the action, orders the applicant to bear his own costs and those of the Commission, and orders the United States to bear its own costs |
| 20 | New York RAISE Act, S6953B/A6453B | governor.ny.gov, 19 December 2025 | Large frontier developers must publish safety frameworks and report critical incidents to the State within 72 hours; the AG may sue for failure to report or false statements; a new oversight office in the Department of Financial Services |
| 21 | California SB 53, Transparency in Frontier AI Act | gov.ca.gov, 29 September 2025 | Large frontier developers publish a framework; the CalCompute consortium; a mechanism to report critical safety incidents |
| 22 | Stanford AI Index 2026, ch. 3 (Responsible AI) | held at `research/sources/ai_index_2026_ch3_responsible_ai.pdf` | Quoted: "After rising on the Foundation Model Transparency Index from 37 to 58 between 2023 and 2024, the average score dropped to 40 in 2025. Major gaps persist in disclosure around training data, compute resources, and post-deployment impact." |
| 23 | Stanford AI Index 2026, ch. 3, *The Openness Index* | same PDF | Quoted: "The Artificial Analysis Openness Index scores AI models on a 0 to 100 scale based on how freely weights can be accessed and licensed, as well as the level of transparency around training methodology and pre- and post-training data. **Scores are low across leading models, with most falling between 2 and 16 out of 100.** K2 Think and Olmo 3 32B Think scored the highest, and they are also the **only two models that scored any points for pre-training data transparency. Every other model in the index scores zero in that category.**" And: "**over 90% of notable industry models were released without training code in 2025.**" |
| 24 | Stanford AI Index 2026, ch. 8 (Policy and Governance) | held at `research/sources/ai_index_2026_ch8_policy_and_governance.pdf` | Quoted: "Between 2016 and 2025, the United States passed the most AI-related bills, 25 in total, followed by South Korea with 17. Japan, France, and Italy were also relatively active, with each passing 9 to 10 laws. Over the same period, other countries, such as Russia and Saudi Arabia, passed very few, if any, AI-specific legislation." And of the United States: "federal policy shifted toward deregulation even as state legislatures passed a record number of AI-related bills." |
| 25 | RAND, *The Artificial General Intelligence Race and International Security* | PEA4155-1, September 2025; held at `research/sources/rand_agi_race_and_international_security.pdf` | "Compute tracking, open hardware audits, and energy-use signatures can verify development activity and allow states or firms to signal capabilities and restraint without intrusive inspection." The paper reads the AI Action Plan's open-weight endorsement as exactly this kind of verifiability |
| 26 | *Toward a Threat Actor Profiling Taxonomy for Pre-Release Risk Management of Open-Weight Frontier Models* | arXiv:2608.25361; held at `research/sources/arxiv_2608.25361_open_weight_pre_release_threat_modelling.pdf` | "Because open-weight models are structurally afforded less protection, favor attackers in the offense-defense balance, and **cannot be recalled**, pre-release practices face considerable pressure to get it right." And: "once weights are released, they can be used and modified **without any authoritative oversight**" |

---

## B. To verify

| # | Source | Identifier / locator | Claim it must support |
|---|---|---|---|
| 27 | SAFE AI Act: Sec. 702 penalty schedule; Sec. 4 thresholds; Sec. 905 effective dates | the draft PDF, which must be obtained and read | The daily fine ceilings, the $100M and $10M thresholds, the 10^26 FLOPs floor, and the 18-month phase-in. **Nothing about the numbers goes in the book until the document itself is read** |
| 28 | SAFE AI Act: sponsors, release date, phase-in, and the section-by-section summary | `sarajacobs.house.gov/imo/media/doc/safe_ai_act_section_by_section.docx` | The draft's provenance. The summary is a **secondary** document and may not be cited |
| 29 | Matt Blaze, *Protocol Failure in the Escrowed Encryption Standard* | ACM CCS 1994, doi:10.1145/191177.191193 | The Clipper Chip's LEAF could be transmitted without a valid key: the escrow was not escrow |
| 30 | Clipper Chip announcement and abandonment, 1993–94 | NBER, GAO or contemporaneous official record | The key-escrow proposal was made and then withdrawn |
| 31 | Abelson, Diffie et al., *Keys under doormats* | doi:10.1093/cybsec/tyv009 | Twenty years of the same exceptional-access proposal, and why it destroys the property everybody needs. **Open access at the publisher, but the host refused this network** |
| 32 | RAND, *Securing Artificial Intelligence Model Weights* (interim report) | rand.org WRA2849-1; DTIC AD1214173 | Frontier labs face roughly forty distinct attack vectors against weights; five security levels proposed |
| 33 | Nevo, Lahav, Karpur, Alstott, Matheny, *Securing AI Model Weights* | referenced in the RAND 2025 paper | The weights-securing literature the national security chapter leans on |
| 34 | Wallace et al. 2025, on CBRN and offensive-cyber uplift | citation to be established | The dual-use capability claims the counter-case must weigh |
| 35 | *Fine-Tuning Integrity: Verifiable Constraints on Model Updates with Zero-Knowledge Proofs* | arXiv:2604.04738; held at `research/sources/arxiv_2604.04738_fine_tuning_integrity.pdf` | Succinct model difference proofs: certified parameter drift without revealing weights — the technical basis of the verifiability duty. **Held, but not yet read through** |
| 36 | UK: Crime and Policing Act 2026; the regulation-making powers it confers | legislation.gov.uk | The UK has no AI statute but has new, unused regulation-making powers |
| 37 | UK: the AI Security Institute and its testing role; the summer 2026 agentic incidents | gov.uk; the House of Commons Library briefing of 7 December 2026 | The UK's approach is institutional rather than legislative |
| 38 | South Korea AI Basic Act and Enforcement Decree | law.go.kr; MSIT notice, 22 January 2026 | In force 22 January 2026; transparency and high-impact duties; at least a one-year grace on fines |
| 39 | Japan AI Promotion Act | e-gov.go.jp | In force; a promotion law without penalties |
| 40 | China: Interim Measures for the Management of Generative AI Services (2023) | cac.gov.cn; the official English translation | Binding targeted measures from 15 August 2023; filing and security review |
| 41 | China: AI-generated content labelling measures (1 September 2025); Cybersecurity Law amendment | cac.gov.cn | Mandatory labelling; amended Cybersecurity Law from 1 January 2026 |
| 42 | India: IT Rules amendment, February 2026 | meity.gov.in | Binding, inside a platform law rather than a standalone AI act |
| 43 | Brazil PL 2338/2023 | senate.br | Pending in the Senate; the Chamber's position |
| 44 | Texas TRAIGA (HB 149) | capitol.texas.gov | In force 1 January 2026; frontier-developer duties; prohibitions on deliberate development for mass-casualty harm |
| 45 | Illinois HB 3773 | ilga.gov | In force 1 January 2026 |
| 46 | Colorado AI Act; New York RAISE effective dates | Colorado General Assembly; NY Senate | Both deferred into 2027 |
| 47 | Singapore, Switzerland, Israel, the UAE, Taiwan, Hong Kong | each jurisdiction's own official source | The jurisdictions that regulate models rather than applications |
| 48 | Council of Europe Framework Convention CETS 225 | coe.int treaty office | Signed by twenty parties, ratified by the EU, not yet in force |

---

## C. Checked and found wrong, or superseded

| Identifier | What it was | What actually happened |
|---|---|---|
| BIS model-weights export controls, 10^26 FLOPs (90 FR 4544) | The US controlled the weights of **closed** frontier models and left open weights alone — the obvious counterexample to the book's thesis | **Revoked.** The interim final rule at 91 FR 74970 (19 November 2026) revokes the model-weights controls in full, removes ECCN 4E091 from the CCL, and removes Red Flag 28. The counterexample no longer exists, and the asymmetry is sharper than it was in January 2025 |
| AI Index 2026, ch. 1: "over 90% of notable industry models were released with some openness" | Taken from a search snippet and entered in the ledger as the openness finding | **Wrong, and backwards.** The chapter says "over 90% of notable industry models were released **without training code** in 2025". The finding is not that openness is common but that the training code is almost always withheld, even where weights are open — which is a stronger statement of the book's thesis, not a weaker one. Corrected at row 23 |

---

## D. Primary documents held

`research/sources/` carries the documents read so far, with their checksums in
`research/sources/MANIFEST.md`. A document is held only if it was actually
downloaded and read; the sources that refused this network are named in the
ledger rows above rather than being silently skipped.