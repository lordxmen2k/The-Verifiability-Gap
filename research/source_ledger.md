# Source ledger — The Verifiability Gap

**The book's only source of truth.** Prose is written from this file, not the
other way round. One row per source. A row is marked **verified** only when the
identifier resolves against a primary record that has been read; **to verify**
when the claim is known to be true but the primary document has not been read in
full.

**DOI:** `10.5281/zenodo.25107220` — the owner's reservation. Reserved and not
yet published: doi.org returns 404 and the Zenodo records API returns no
record. It is printed in the book and must be published before release.

Status at 13 December 2026: **46 verified**, **9 to verify**, **2 checked and
found wrong**, and **three findings that narrow the book's claims** (section E).
**37 primary documents are held** in `research/sources/`, checksums in
`research/sources/MANIFEST.md`.

---

## A. Verified

### The EU

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 1 | Regulation (EU) 2024/1689 (AI Act), consolidated 27 July 2026 | EUR-Lex CELEX 02024R1689-20260727; held `eu_ai_act_consolidated_2026.html` | Art. 51 classifies GPAI models with systemic risk by high-impact capabilities; **no open-source carve-out in the classification test** |
| 2 | AI Act Art. 53(2) | held `ai_act_article_53.html` | Quoted: the Art. 53(1)(a)–(b) duties do not apply to providers of models "released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available. **This exception shall not apply to general-purpose AI models with systemic risks.**" |
| 3 | AI Act Art. 51 | held `ai_act_article_51.html` | The classification test the exception is voided by |
| 4 | AI Act Art. 55 | held `ai_act_article_55.html` | The Chapter V obligations that attach once a model is classified systemic risk — the stack that reaches the open-weight publisher |
| 5 | AI Act Rec. 12 | consolidated text | The Regulation does not apply to AI *systems* released under free and open-source licences unless high-risk or under Arts. 5 or 50 — a carve-out for systems, not for models |
| 6 | GPAI Code of Practice, Transparency Chapter | ec.europa.eu document 118120; held `gpai_code_of_practice_transparency.pdf` | The Art. 53(1)(a)–(b) duties apply "to all providers of general-purpose AI models (without prejudice to the exception laid down in Article 53(2) AI Act)". **The chapter focuses on the documentation obligations of Art. 53(1)(a) and (b) — the two duties that the open-source exception removes, and removes only until the model is classified as presenting systemic risk.** The separate Transparency Appendix for open-source models is not held and is not asserted |
| 7 | Digital Omnibus on AI | Regulation (EU) 2026/1744 | The AI Act has been amended since first publication |
| 8 | COM(2026) 503 final + EU Open Source Strategy + Cloud and AI Development Act | Council of State ST-10220-2026-INIT, received 3 June 2026 | The EU is running an open-source strategy for AI sovereignty **and** a compliance stack that reaches open-weight publishers at the top end |

### The United States, federal

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 9 | EO 14365, *Ensuring a National Policy Framework for Artificial Intelligence* | whitehouse.gov, 11 December 2025 | A "minimally burdensome" national framework; the AG's AI Litigation Task Force is to challenge state AI laws |
| 10 | *America's AI Action Plan*, Pillar I, *Encourage Open-Source and Open-Weight AI* | held `americas_ai_action_plan_2025.pdf` | Quoted: open-weight models have "unique value for innovation because startups can use them flexibly **without being dependent on a closed model provider**"; they serve "businesses and governments [with] sensitive data that **they cannot send to closed model vendors**"; they are "essential for academic research"; and "they also have **geostrategic value**" |
| 11 | BIS, *Framework for Artificial Intelligence Diffusion* | 90 FR 4544, 15 January 2025 | The US once controlled the weights of **closed** frontier models at 10^26 FLOPs — rescinded at row 12 |
| 12 | *Addressing Remote Access to Advanced Semiconductors; Interim Final Rule* | 91 FR 74970, effective 19 November 2026; held `fr_91_74970_model_weights_revocation.html`; RIN 0694-AK50; comments due 19 January 2027 | Quoted: "This IFR revokes the controls on model weights published in the AI Diffusion Rule. BIS has determined that a more effective approach to address national security and foreign policy concerns that arise from the transfer of model weights is through the use of specified destination-based or end-use license requirements." ECCN 4E091 removed from the CCL; Red Flag 28 removed from part 732; the model-weights FDP rule removed from § 734.9; and "The AI Diffusion Rule has never been enforced" |
| 13 | SAFE AI Act, discussion draft (Jacobs–Maloy–Beyer), Sec. 205(g) | `sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf` — text quoted from the search index of that PDF; **the PDF refuses this network (HTTP 403) and must be confirmed against the document before publication** | Minimum federal safety requirements "shall address the release of the model weights of a frontier model to persons outside the covered developer and its affiliates, including—… (C) the weight to be given, in establishing capability thresholds and required actions for such a release, to the fact that the covered developer cannot reverse it" |
| 14 | SAFE AI Act, Sec. 703 | same document | "Sec. 703. Release of model weights pending remediation." The instrument choice: the release of weights is what gets gated |
| 15 | SAFE AI Act, Sec. 4(b)(2) | same document | "Continuing coverage under section 4(b)(2) does not require a covered developer to recall, disable, or retrieve model weights from a person outside its control where it cannot reasonably do so" |
| 16 | SAFE AI Act, Sec. 205(g)(2) | same document | "Nothing in this subsection authorizes a restriction on the release of model weights that is not based on the capabilities of the model within a covered risk domain." |

### The United States, states

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 17 | New York RAISE Act, S6953B/A6453B | governor.ny.gov, 19 December 2025 | Large frontier developers must publish safety frameworks and report critical incidents to the State within 72 hours; the AG may sue; a new oversight office in the Department of Financial Services |
| 18 | California SB 53, Transparency in Frontier AI Act | gov.ca.gov, 29 September 2025 | Large frontier developers publish a framework; the CalCompute consortium; a mechanism to report critical safety incidents |
| 19 | Texas TRAIGA, HB 149 (enrolled) | held `tx_traiga_hb149.htm`, HB00149F | Title: the Texas Responsible Artificial Intelligence Governance Act; "relating to regulation of the use of artificial intelligence systems in this state; providing civil penalties". Subtitle D, *Artificial Intelligence Protection*, Chapter 551 General Provisions and Chapter 554, the Texas Artificial Intelligence Council. Sec. 551.002 applicability: only a person who promotes, advertises or conducts business in Texas, produces a product or service used by Texas residents, or develops or deploys an AI system in Texas |
| 20 | Colorado SB 24-205 | held `co_sb24_205.htm` | The Colorado AI Act, its consumer-protection duties and its delayed effective date |
| 21 | Illinois HB 3773 | held `il_hb3773.htm` | The Illinois statute, in force 1 January 2026 |

### The United Kingdom, Switzerland, and the multilateral layer

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 22 | UK Crime and Policing Act 2026 (2026 c. 20), s. 249 | held `uk_cpa2026_s249_data.xml`, `uk_crime_and_policing_act_2026_s249.html` and `uk_crime_and_policing_act_2026.html` (one commentary identifier redacted on ingest; the text is unchanged, see the manifest) | Quoted: "The Secretary of State must, no later than 31 December 2026, lay before Parliament a report about the progress that has been made towards making regulations under section 216A of the Online Safety Act 2023 (**power to amend Act in relation to illegal AI-generated content**)." In force at Royal Assent. **The UK's AI power is a content power, not a model-release power** |
| 23 | Council of Europe Framework Convention on AI, CETS 225 (5.IX.2024) | held `coe_cets225_convention.pdf` | Art. 3(3): the Convention "**shall not apply to research and development activities regarding artificial intelligence systems not yet made available for use**, unless testing or similar activities are undertaken in such a way that they have the potential to interfere with human rights, democracy and the rule of law." Art. 3(4): "Matters relating to national defence do not fall within the scope of this Convention." Art. 13 (safe innovation): controlled environments for developing and testing AI systems under supervision. Art. 16: graduated and differentiated risk measures |
| 24 | Swiss Federal Office of Communications (BAKOM), *Artificial Intelligence* | held `ch_ai_regulation_overview_2026.html`, published 28 October 2026 | "In Switzerland, **there is not yet any overarching legislation specifically on AI**." The Federal Council decided on 12 February 2025 to adopt a Swiss regulatory approach and to ratify the Council of Europe Convention; amendments to be sector-specific; non-binding measures envisaged |

### Asia and the Pacific

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 25 | South Korea AI Basic Act | law.go.kr English search, held `kr_ai_basic_act_en_law.html` | "FRAMEWORK ACT ON THE DEVELOPMENT OF ARTIFICIAL INTELLIGENCE AND THE CREATION OF A FOUNDATION FOR TRUST", Act No. 20676, promulgated 21 January 2025, **in force 22 January 2026**, Ministry of Science and ICT; Enforcement Decree in force the same day |
| 26 | China, Interim Measures for the Management of Generative AI Services (2023) | held `cn_interim_measures_generative_ai.htm` | Art. 7: lawful training data (lawful origin, no IP infringement, consent for personal information, quality, and the Cybersecurity / Data Security / PIPL requirements). Art. 8: annotation rules, quality assessment and sampling. Art. 17: providers of services **with public-opinion or social-mobilisation attributes** must complete a **security assessment** and **algorithm filing**. Art. 19: on supervision, providers must explain "训练数据来源、规模、类型、标注规则、算法机制机理" — the source, scale, type and annotation rules of the training data and the mechanism of the algorithm — and give technical and data support. Art. 20: cross-border services that do not comply are handled by technical measures. Art. 21: penalties including **suspension of the service** |
| 27 | China, Measures for Labelling AI-Generated and Synthetic Content | held `cn_ai_content_labelling_measures_2025.html`; 国信办通字〔2025〕2号, issued 14 March 2025 | Art. 3: labelling is **explicit** (perceptible) and **implicit** (in file metadata). Art. 4: explicit labelling requirements per medium, and the labelling must survive download, copy and export. Art. 5: implicit labels carry content attributes, the provider's name or code and a content number; digital watermarks encouraged. Art. 6: distributors must check the metadata and label. Art. 12: labelling materials must be supplied when filing for algorithm registration and security assessment. Art. 14: **in force from 1 September 2025** |
| 28 | India, IT (Intermediary Guidelines and Digital Media Ethics Code) Rules 2021, as updated 10 February 2026 | held `in_it_rules_2021_updated_2026_02_10.pdf` | A new defined term, "**synthetically generated information**" (audio, visual or audio-visual information), with a due-diligence duty on intermediaries: require users to declare whether information is synthetically generated; label it clearly and prominently; not knowingly permit or promote its dissemination; and verify user declarations |
| 29 | Japan AI Promotion Act | e-gov / japaneselawtranslation | In force; a promotion law without penalties |
| 30 | Hong Kong Generative AI Technical and Application Guideline v1.1 | held `hk_generative_ai_guideline_v1_1.pdf`, December 2025 | A technical guideline, not a statute |
| 31 | Taiwan Artificial Intelligence Basic Act | law.moj.gov.tw | On the statute's books |

### The Americas beyond the United States, and the Gulf

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 32 | Brazil PL 2338/2023 | Senado materia 157233, held `br_pl_2338_2023_senado.htm` | "Marco Legal da Inteligência Artificial"; author Sen. Rodrigo Pacheco (PSD/MG); approved by the Senate plenum 26 December 2024; **remitted to the Chamber of Deputies 17 March 2025**; tramitação encerrada; public consultation 35,806 in favour against 31,547 against |
| 33 | Israel AI Strategy Report 2026 | held `il_ai_strategy_report_2026.pdf`, May 2026 | Regulation by certification pathway and international standard-setting, not by statute |
| 34 | UAE Charter for the Development and Use of AI | uaelegislation.gov.ae, issued 10 June 2024 | A charter, not a statute |

### The measurement and the counter-case literature

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 35 | Stanford AI Index 2026, ch. 3 | held `ai_index_2026_ch3_responsible_ai.pdf` | "After rising on the Foundation Model Transparency Index from 37 to 58 between 2023 and 2024, the average score dropped to 40 in 2025." |
| 36 | Stanford AI Index 2026, ch. 3, *The Openness Index* | same PDF | "Scores are low across leading models, with **most falling between 2 and 16 out of 100**. K2 Think and Olmo 3 32B Think scored the highest, and they are also the **only two models that scored any points for pre-training data transparency. Every other model in the index scores zero in that category**." And: "**over 90% of notable industry models were released without training code in 2025**" |
| 37 | Stanford AI Index 2026, ch. 8 | held `ai_index_2026_ch8_policy_and_governance.pdf` | "Between 2016 and 2025, the United States passed the most AI-related bills, 25 in total, followed by South Korea with 17. Japan, France, and Italy were also relatively active, with each passing 9 to 10 laws." And of the US: "federal policy shifted toward deregulation even as state legislatures passed a record number of AI-related bills" |
| 38 | RAND, *The Artificial General Intelligence Race and International Security* | PEA4155-1, September 2025; held `rand_agi_race_and_international_security.pdf` | "Compute tracking, open hardware audits, and energy-use signatures can verify development activity and allow states or firms to signal capabilities and restraint without intrusive inspection" |
| 39 | *Estimating Worst-Case Frontier Risks of Open-Weight LLMs* | Wallace et al., arXiv:2508.03153, 5 August 2025; held | Malicious fine-tuning of gpt-oss for maximum biology and cybersecurity capability — the counter-case, measured |
| 40 | *Toward a Threat Actor Profiling Taxonomy for Pre-Release Risk Management of Open-Weight Frontier Models* | arXiv:2608.25361; held | "**Unlike closed API deployments, open-weight releases are irreversible: weights cannot be recalled, safeguards cannot be patched, and usage cannot be monitored.** The decision must therefore be made prospectively." And: open-weight models are "structurally afforded less protection, favor attackers in the offense-defense balance, and cannot be recalled" |
| 56 | White, M. et al. *The Model Openness Framework* | arXiv:2403.13784; held `arxiv_2403.13784_model_openness_framework.pdf` | Quoted: the framework "has 17 components to fulfil completeness of model artifacts, which cover the code, data, and documentation that are part of the model development lifecycle"; the components "are categorized into three distinct classes. Each class builds upon the previous one, with Class III being the least complete and Class I being the most complete". **The measure this book scores a release against** |
| 57 | Open Source Initiative, *The Open Source AI Definition 1.0* | opensource.org/ai/open-source-ai-definition; held `osi_osaid_1.0.html` | The four freedoms — use, study, modify, share — and the required elements: data information, code and parameters. **The other of the two openness tests this book measures against, and the one the law's own carve-out does not use** |
| 41 | *Fine-Tuning Integrity: Verifiable Constraints on Model Updates with Zero-Knowledge Proofs* | Shang, Yu & Chen (HKUST), arXiv:2604.04738v2, 7 July 2026; held | Succinct model difference proofs certify structured parameter drift without revealing weights. **Measured: the aggregated proof is 1.7 MB against 216 MB for the raw parameter difference, a 127× reduction; total verification takes 10.5 ms; prover time about 6.2 minutes on one CPU core, under 30 seconds with block-level parallelism.** Supports norm-bounded, low-rank and sparse drift — regularised training, LoRA and prefix tuning |

### The historical precedent

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 42 | *Bernstein v. USDOJ*, 177 F.3d 1139 (9th Cir. 6 May 1999) | held `bernstein_v_usdoj_9thcir_1999.html` | Quoted holding: the EAR regulations "(1) operate as a prepublication licensing scheme that burdens scientific expression, (2) vest boundless discretion in government officials, and (3) lack adequate procedural safeguards. Consequently, we hold that the challenged regulations constitute a prior restraint on speech that offends the First Amendment." |
| 43 | 18 U.S.C. § 2713 (CLOUD Act) | held `usc_18_2713_cloud_act.html` (Cornell LII) | A provider must disclose data in its possession "regardless of whether such communication, record, or other information is located within or outside of the United States" |
| 46 | Blaze, M. *Protocol failure in the escrowed encryption standard* | ACM CCS '94 proceedings, pp. 59-67; DOI 10.1145/191177.191193; verified against the Crossref registration record (author, title, venue, pages, publisher ACM Press, conference at Fairfax, Virginia, 1994). **The ACM page itself refuses this network (HTTP 403)**, so the registration record is what is cited | The Clipper Chip's LEAF could be transmitted without a valid key, so the escrow was not escrow |
| 47 | The escrowed encryption standard itself | Proposed at 58 FR 40791 (30 July 1993); approved as FIPS 185 at 59 FR, 9 February 1994, FR Doc. 94-2919, RIN 0693-AB19, Docket No. 930659-4017, **effective 11 March 1994**; held `fr_1994_ees_fips185_approval.txt`, which carries the full announcement and specifications sections. Later records: 60 FR 45143 (30 August 1995), an exploratory NIST workshop on key escrow standards; 61 FR 65462 (13 December 1996), licensing controls on key escrow encryption equipment and software; 61 FR 68572 (30 December 1996), encryption items transferred from the U.S. Munitions List to the Commerce Control List; 63 FR 50516 (22 September 1998), the encryption items rule that followed | The state obtained its instrument. Quoted from the notice: the standard "does not mandate the use of escrowed encryption devices by Federal government agencies, the private sector or other levels of government" and "the use of such devices is totally voluntary" |
| 48 | Abelson, H., Anderson, R., Bellovin, S. M., Benaloh, J., Blaze, M., Diffie, W., Gilmore, J., Green, M., Landau, S., Neumann, P. G., Rivest, R. L., Schiller, J. I., Schneier, B., Specter, M. A. and Weitzner, D. J. *Keys under doormats: mandating insecurity by requiring government access to all data and communications* | *The Journal of Cybersecurity*, article tyv009, published 17 November 2015; DOI 10.1093/cybsec/tyv009; verified against the Crossref registration record (fifteen authors, venue, publisher Oxford University Press, ISSN 2057-2085 and 2057-2093). **The publisher's page refuses this network (HTTP 403)**, so the registration record is what is cited. **The record carries no volume or issue number** | Twenty years of the same exceptional-access proposal, and why it destroys the property everybody needs |

---

## B. To verify

| # | Source | Identifier / locator | Claim it must support |
|---|---|---|---|
| 44 | SAFE AI Act: Sec. 702 penalty schedule; Sec. 4 thresholds; Sec. 905 effective dates | the draft PDF, which this network cannot fetch | The daily fine ceilings, the $100M and $10M thresholds, the 10^26 FLOPs floor, the 18-month phase-in. **Nothing about the numbers goes in the book until the document itself is read** |
| 45 | SAFE AI Act sponsors, release date, and the section-by-section summary | `sarajacobs.house.gov` (403) | The draft's provenance. The summary is a **secondary** document and may not be cited |
| 49 | RAND, *Securing Artificial Intelligence Model Weights* | rand.org WRA2849-1; DTIC AD1214173 | Roughly forty distinct attack vectors against weights; five security levels |
| 50 | New York RAISE Act, the enrolled text | nysenate.gov (403) | The text behind the press release |
| 51 | Japan AI Promotion Act, the text | e-gov / japaneselawtranslation | The statute; only its status is held |
| 52 | Singapore Model AI Governance Framework | imda.gov.sg | The framework text |
| 53 | Taiwan Artificial Intelligence Basic Act, the text | law.moj.gov.tw (TLS refused) | The statute |
| 54 | UAE AI Charter, the text | uaelegislation.gov.ae (403) | The charter |
| 55 | Korea Enforcement Decree Arts. 24 and 29 | the Decree itself | The 10^26 FLOPs safety threshold and the foreign-operator representative thresholds, presently known only from a secondary summary |

---

## C. Checked and found wrong, or superseded

| Identifier | What it was | What actually happened |
|---|---|---|
| BIS model-weights export controls, 10^26 FLOPs (90 FR 4544) | The US controlled the weights of **closed** frontier models and left open weights alone — the obvious counterexample to the book's thesis | **Revoked** by the interim final rule at 91 FR 74970 (19 November 2026), which removes ECCN 4E091 from the CCL and Red Flag 28 from part 732. The counterexample no longer exists |
| AI Index 2026 ch. 1: "over 90% of notable industry models were released with some openness" | Entered in the ledger as the openness finding, from a search snippet | **Wrong, and backwards.** The chapter says over 90% were released **without training code**. The corrected fact is stronger for the thesis, not weaker. Corrected at row 36 |

---

### E5. The information layer runs to the authorities, and the threshold is verified

Two things the manuscript must not get wrong, both read from the held text of
the AI Act as consolidated on 27 July 2026.

**The training-content summary is not the open-source exception.** Article
53(1)(d) requires a provider of a general-purpose AI model to "draw up and make
publicly available a sufficiently detailed summary about the content used for
training of the general-purpose AI model, according to a template provided by
the AI Office". Article 53(2) excepts points (a) and (b) only: the technical
documentation and the downstream information. The summary is therefore already
owed by every provider, open or closed. **The book's demand cannot be the
extension of the training-data summary, because the Union has already required
it of everybody.** What is missing is different and sharper. The summary is
addressed to the public; the technical documentation of point (a) is provided
"upon request" to the AI Office and the national competent authorities; and
the serious-incident information under Article 55(1)(c) is reported "to the AI
Office and, as appropriate, to national competent authorities". The
information layer of the law runs to the regulator. The book's demand is that
part of it run to the public as well.

**The threshold is a verified number.** Article 51(2): a general-purpose AI
model "shall be presumed to have high impact capabilities pursuant to paragraph
1, point (a), when the cumulative amount of computation used for its training
measured in floating point operations is greater than 10^25". The
classification test carries no open-source carve-out. The Union therefore has a
stated capability threshold at which the Chapter V stack attaches to whoever
published the model, open or closed. The book's example of a workable
threshold can cite it. The SAFE AI Act's own threshold is not printed, because
that document refuses this network.

## D. Primary documents held

`research/sources/` carries every document read so far, with checksums in
`research/sources/MANIFEST.md`. A document is held only if it was actually
downloaded and read; the sources that refuse this network are named in the
ledger rows above rather than being silently skipped.

## E. Findings that narrow the book's claims

These are not corrections of fact but corrections of *reach*. Each was found by reading
a document, and each constrains what the book may assert.

### E1. The verifiability duty is not unprecedented

**China's Interim Measures, Article 19**, have required since August 2023 that a
provider of generative AI services, on supervision, explain the source, scale,
type and annotation rules of its training data and the mechanism of its
algorithm, and provide technical and data support. The labelling measures add
explicit and implicit labels that survive download, copy and export, and the
implied metadata carries the provider's own name or code.

The book therefore cannot claim that the information layer of a verifiability duty
is a new idea, and it must not present it as one. What it may claim is narrower
and sharper: **the duty exists, it is cheap, it has a working cryptographic
form, and it is not required of the providers the law exempts.** The closed
frontier labs answer to none of it, while the open-weight publishers answer to
the training-data summary and the documentation duties of Article 53.

### E2. The enrolled Texas statute does not say what the summaries say

A secondary analysis of TRAIGA describes frontier-developer duties, a $100M
threshold and a 10^26 FLOPs floor. **The enrolled bill held here contains
neither the word "frontier" nor a FLOPs threshold.** It defines an
"artificial intelligence system" broadly, limits its own applicability to
persons who promote, advertise or conduct business in Texas, produce products
used by Texas residents, or develop or deploy an AI system in Texas, and creates
the Texas Artificial Intelligence Council.

The book must therefore describe Texas as it is written — a use-and-deployment
statute with a testing programme and a council — and must not carry the
frontier-developer framing into the text until the committee materials that
produced it are read. **This is the second time a secondary summary has
disagreed with the instrument, and the second time the instrument has won.**

### E3. The counter-case literature states the book's own thesis

The pre-release threat-modelling literature for open-weight developers writes:
"**Unlike closed API deployments, open-weight releases are irreversible:
weights cannot be recalled, safeguards cannot be patched, and usage cannot be
monitored.** The decision must therefore be made prospectively."

The field's own work on the danger of open release already frames the asymmetry
in exactly the terms this book uses, and in the same breath names the closed API
deployment as the revocable, supervisable alternative. That is a gift to the
argument and a warning to the tone: the counter-case is strong, it is held by
serious people, and Part VI must present it at full strength.

---

### E4. The state won the rulemaking on key escrow and lost the capability

The design brief treats encryption as the case in which a state tried this move
and lost. The primary record is more complicated, and more instructive.

NIST reviewed the comments on the 30 July 1993 proposal and recommended
approval; the Secretary of Commerce approved the standard as FIPS 185, and it
took effect on 11 March 1994. The state had its instrument, and it was a
legitimate one. What it did not have was a working escrow: Blaze showed the
LEAF could be transmitted without a valid key, so the escrow was not escrow;
and in August 1995, two and a half years after the standard took effect, NIST
was still convening an *exploratory* workshop on key escrow standards rather
than operating an escrow.

The book's claim must therefore be stated as it is. The state's capacity to
gate an irreversible artefact is real, and it was demonstrated. What decides
the outcome is not the law but whether the gate is technically sound and
politically sustainable. The analogy to AI is sharper for it: the state will
reach the publication moment, and the open question is whether the gate it
builds is worth anything — which is the question the verifiability duty
answers, and which the law's present answer to the closed model does not
answer at all.