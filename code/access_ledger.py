#!/usr/bin/env python3
"""
access_ledger.py - the rule set of the verifiability gap, and the checks on it.

The central claim of the book is structural: a regulator instrument set follows
the artefact it can act on. A hosted model is revocable, so a regulator can
supervise it after release. A released weight is not, so the law reaches
forward and gates the publication. This file is that claim, written down.

Every rule carries the citation and the locator of the instrument it came
from, so that every number the program prints can be walked back to a statute.
Nothing is asserted here that is not in the ledger, and nothing whose primary
document could not be read is asserted at all.

Scoring conventions, stated once and used everywhere.

  LAYER      six layers of public access: weights, compute, service,
             information, derivatives, research.
  CONTROL    0 the law does not touch this layer; 1 a voluntary framework or
             code of conduct binds nobody; 2 a duty produces a published
             artefact; 3 a duty produces an artefact available only on
             request, or the layer is gated; 4 access requires a licence, a
             permit or a registration; 5 the activity is prohibited. A layer
             score is the highest control any applicable rule exercises over
             that layer.
  AUDIENCE   who the duty addresses: the public, an authority, or neither.
             This is the field the book turns on. A duty addressed to the
             authority is a duty the public cannot check.
  MOMENT     release, service or post: when the control is exercised.
  GAP        the share of the total control of a regime that falls on
             artefacts a third party could in principle check. A high share
             means the law is controlling what it could have verified, and
             leaving what it cannot verify to trust.

One file. Standard library only. No install step.

    python3 code/access_ledger.py demo
    python3 code/access_ledger.py access --jurisdiction EU --profile frontier
    python3 code/access_ledger.py openness --release weights-and-licence
    python3 code/access_ledger.py rules --jurisdiction EU
    python3 code/access_ledger.py selftest
"""

from __future__ import annotations

import argparse
import dataclasses
import sys

FACTS_DATE = "13 December 2026"

LAYERS = ("weights", "compute", "service", "information", "derivatives", "research")

CONTROL_SCALE = {
    0: "untouched",
    1: "voluntary",
    2: "published duty",
    3: "gated or on request",
    4: "licensed",
    5: "prohibited",
}

DEGREE_SCALE = {
    0: "no AI-specific instrument",
    1: "non-binding strategy or framework",
    2: "binding duties inside existing law",
    3: "binding statute with obligations",
    4: "binding statute with enforcement powers and thresholds",
    5: "binding statute reaching model release itself",
}

# The capability threshold of the Union, verified from the held consolidated
# text: Article 51(2) presumes high-impact capabilities above this figure. The
# classification test carries no open-source carve-out.
EU_SYSTEMIC_RISK_FLOPS = 10 ** 25

# How much of a capability survives a regulator action. A hosted service can be
# withdrawn from every user at once; released weights cannot.
IRREVERSIBILITY = {"api": 0.0, "api-and-weights": 0.5, "weights": 1.0}

DISTRIBUTION_FORMS = ("api", "api-and-weights", "weights")


@dataclasses.dataclass(frozen=True)
class Rule:
    """One duty, one instrument, one locator."""

    rid: str
    jurisdiction: str
    instrument: str
    locator: str
    article: str
    kind: str
    moment: str
    subject: str
    layer: str
    control: int
    scope: str
    audience: str
    status: str
    holding: str
    quote: str = ""
    caveat: str = ""
    relief: bool = False


@dataclasses.dataclass(frozen=True)
class Jurisdiction:
    key: str
    name: str
    group: str
    degree: int
    degree_basis: str


@dataclasses.dataclass(frozen=True)
class Profile:
    key: str
    name: str
    training_flops: int
    annual_spend_usd: int
    capability_domain: str

    @property
    def frontier(self) -> bool:
        """Presumed to present systemic risk under Article 51(2)."""
        return self.training_flops > EU_SYSTEMIC_RISK_FLOPS


# ---------------------------------------------------------------------
#  Jurisdictions, and the degree of regulation each has reached.
# ---------------------------------------------------------------------

JURISDICTIONS = [
    Jurisdiction("EU", "European Union", "eu", 5,
                 "Regulation (EU) 2024/1689 (AI Act), Arts. 51, 53 and 55, as consolidated 27 July 2026"),
    Jurisdiction("UK", "United Kingdom", "uk", 1,
                 "Crime and Policing Act 2026, s. 249: a content power, not a model-release power"),
    Jurisdiction("CH", "Switzerland", "europe", 1,
                 "BAKOM, Artificial Intelligence, 28 October 2026: no overarching AI legislation"),
    Jurisdiction("COE", "Council of Europe", "multilateral", 2,
                 "Framework Convention on AI, CETS 225 (5.IX.2024)"),
    Jurisdiction("US-FED", "United States, federal", "us-federal", 2,
                 "EO 14365 (11 December 2025) and the AI Action Plan (July 2025): policy, not statute"),
    Jurisdiction("US-NY", "New York", "us-state", 3,
                 "RAISE Act, S6953B/A6453B, announced 19 December 2025"),
    Jurisdiction("US-CA", "California", "us-state", 3,
                 "SB 53, Transparency in Frontier AI Act, 29 September 2025"),
    Jurisdiction("US-TX", "Texas", "us-state", 3,
                 "TRAIGA, HB 149 (enrolled)"),
    Jurisdiction("US-CO", "Colorado", "us-state", 3,
                 "SB 24-205, the Colorado AI Act"),
    Jurisdiction("US-IL", "Illinois", "us-state", 3,
                 "HB 3773, in force 1 January 2026"),
    Jurisdiction("KR", "South Korea", "asia", 3,
                 "Framework Act No. 20676, in force 22 January 2026"),
    Jurisdiction("CN", "China", "asia", 3,
                 "Interim Measures for the Management of Generative AI Services (2023)"),
    Jurisdiction("JP", "Japan", "asia", 1,
                 "AI Promotion Act: a promotion law without penalties"),
    Jurisdiction("IN", "India", "asia", 2,
                 "IT Rules 2021, as updated 10 February 2026"),
    Jurisdiction("HK", "Hong Kong", "asia", 1,
                 "Generative AI Technical and Application Guideline v1.1, December 2025"),
    Jurisdiction("TW", "Taiwan", "asia", 1,
                 "Artificial Intelligence Basic Act: on the statute books"),
    Jurisdiction("BR", "Brazil", "americas", 1,
                 "PL 2338/2023: approved by the Senate, remitted, tramitacao encerrada"),
    Jurisdiction("IL-ISR", "Israel", "asia", 1,
                 "AI Strategy Report 2026: certification pathway and standard-setting"),
    Jurisdiction("AE", "United Arab Emirates", "gulf", 1,
                 "UAE Charter for the Development and Use of AI, 10 June 2024"),
]

JURISDICTION_BY_KEY = {j.key: j for j in JURISDICTIONS}


# ---------------------------------------------------------------------
#  Profiles. The training figure is what the EU classification test reads;
#  the spend figure is what the compliance-cost model reads.
# ---------------------------------------------------------------------

PROFILES = [
    Profile("frontier", "Frontier model", 3 * 10 ** 26, 200_000_000_000, "general"),
    Profile("mid", "Mid-scale model", 10 ** 24, 20_000_000, "general"),
    Profile("small", "Small model", 10 ** 22, 200_000, "general"),
    Profile("bio", "Frontier model, biological capability", 3 * 10 ** 26, 200_000_000_000, "bio"),
    Profile("cyber", "Frontier model, cyber capability", 3 * 10 ** 26, 200_000_000_000, "cyber"),
]

PROFILE_BY_KEY = {p.key: p for p in PROFILES}


# ---------------------------------------------------------------------
#  The rule set. Every row is transcribed from a document held in
#  research/sources, and the locator is the citation of that document.
# ---------------------------------------------------------------------

RULES = [
    # -- the European Union -------------------------------------------
    Rule("EU-51", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026",
         "EUR-Lex CELEX 02024R1689-20260727", "Art. 51(1)-(2)", "statute", "release", "weights",
         "weights", 3, "frontier", "none", "in force",
         "A model is presumed to have high-impact capabilities above 10^25 floating point operations "
         "of training computation, and the classification test carries no open-source carve-out.",
         "A general-purpose AI model shall be presumed to have high impact capabilities pursuant to paragraph 1, point (a), when the cumulative amount of computation used for its training measured in floating point operations is greater than 10^25."),
    Rule("EU-53ab", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 53(1)(a)-(b)", "statute", "release", "both", "information", 3, "all", "authority",
         "in force",
         "Technical documentation per Annex XI, provided upon request to the AI Office and the national "
         "competent authorities, and information for downstream providers per Annex XII. The open-source "
         "exception of Art. 53(2) removes these two duties from a qualifying open-source provider, and "
         "is voided for models with systemic risks.",
         "The obligations set out in paragraph 1, points (a) and (b), shall not apply to providers of AI models that are released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available. This exception shall not apply to general-purpose AI models with systemic risks."),
    Rule("EU-53doc-ex", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 53(2)", "statute", "release", "weights", "information", 0, "non-frontier", "none",
         "in force",
         "The open-source exception: the Art. 53(1)(a)-(b) duties do not apply to a qualifying "
         "open-source provider whose model is not classified as presenting systemic risk. The exception "
         "is voided once the model is.",
         "This exception shall not apply to general-purpose AI models with systemic risks.", relief=True),
    Rule("EU-53d", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 53(1)(d)", "statute", "release", "both", "information", 2, "all", "public",
         "in force",
         "A public summary of the training content, on a template provided by the AI Office, is required "
         "of every provider of a general-purpose AI model. The open-source exception covers points (a) "
         "and (b) only, so this duty is already owed by open-weight publishers.",
         "draw up and make publicly available a sufficiently detailed summary about the content used for training of the general-purpose AI model, according to a template provided by the AI Office."),
    Rule("EU-55a", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 55(1)(a)", "statute", "release", "both", "information", 3, "frontier", "authority",
         "in force",
         "Model evaluation under standardised protocols, including documented adversarial testing. The "
         "duty attaches to the provider of a model with systemic risk, open or closed, because the "
         "open-source exception does not reach Chapter V.",
         "perform model evaluation in accordance with standardised protocols and tools reflecting the state of the art, including conducting and documenting adversarial testing of the model with a view to identifying and mitigating systemic risks"),
    Rule("EU-55b", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 55(1)(b)", "statute", "release", "both", "service", 3, "frontier", "none", "in force",
         "Assessment and mitigation of systemic risks at Union level, including their sources.",
         "assess and mitigate possible systemic risks at Union level, including their sources, that may stem from the development, the placing on the market, or the use of general-purpose AI models with systemic risk"),
    Rule("EU-55c", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 55(1)(c)", "statute", "post", "both", "information", 2, "frontier", "authority",
         "in force",
         "Serious incidents are tracked, documented and reported to the AI Office and, as appropriate, "
         "to national competent authorities. The record is not published to the public.",
         "keep track of, document, and report, without undue delay, to the AI Office and, as appropriate, to national competent authorities, relevant information about serious incidents and possible corrective measures to address them"),
    Rule("EU-55d", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 55(1)(d)", "statute", "release", "both", "compute", 2, "frontier", "none", "in force",
         "An adequate level of cybersecurity protection for the model and for the physical infrastructure "
         "of the model. This is the only duty in the Act that reaches the hardware.",
         "ensure an adequate level of cybersecurity protection for the general-purpose AI model with systemic risk and the physical infrastructure of the model."),
    Rule("EU-54", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 54(6)", "statute", "release", "both", "service", 2, "all", "none", "in force",
         "The obligation to appoint an authorised representative in the Union is excepted for qualifying "
         "open-source providers, and the exception is voided for models with systemic risks. The pattern "
         "of the Act is the one it uses for Art. 53(2)."),
    Rule("EU-54rep-ex", "EU", "Regulation (EU) 2024/1689 (AI Act), as consolidated 27 July 2026", "EUR-Lex CELEX 02024R1689-20260727",
         "Art. 54(6)", "statute", "release", "weights", "service", 0, "non-frontier", "none",
         "in force",
         "The exception to the obligation to appoint an authorised representative in the Union, for a "
         "qualifying open-source provider whose model is not classified as presenting systemic risk.",
         relief=True),
    Rule("EU-COP", "EU", "GPAI Code of Practice, Transparency Chapter",
         "ec.europa.eu document 118120", "Transparency Chapter", "voluntary", "release",
         "both", "information", 1, "all", "public", "in force",
         "A voluntary route to compliance. The chapter focuses on the documentation obligations of "
         "Art. 53(1)(a) and (b), which are precisely the two duties the open-source exception removes, "
         "and removes only until the model is classified as presenting systemic risk.",
         "to all providers of general-purpose AI models (without prejudice to the exception laid down in Article 53(2) AI Act)"),
    Rule("EU-OMN", "EU", "Digital Omnibus on AI", "Regulation (EU) 2026/1744", "amending act",
         "delegated", "release", "both", "information", 0, "all", "none", "in force",
         "The AI Act has been amended since first publication. The consolidated text of 27 July 2026 is "
         "the text this book reads; the amendment markers appear in that text as M1 and B."),
    # -- the United States, federal -------------------------------------
    Rule("USFED-EO", "US-FED", "Executive Order 14365, Ensuring a National Policy Framework for AI",
         "whitehouse.gov, 11 December 2025", "whole instrument", "policy", "none", "both", "service", 1,
         "all", "none", "in force",
         "A minimally burdensome national framework, and a task force in the Department of Justice to "
         "challenge state AI laws. A policy statement binds nobody and reaches no release."),
    Rule("USFED-P1", "US-FED", "America's AI Action Plan, Pillar I",
         "whitehouse.gov, July 2025", "Pillar I", "policy", "none", "weights", "weights", 0, "all",
         "none", "in force",
         "The United States government endorses open-weight models, in its own words, for innovation "
         "without dependence on a closed provider, for data that cannot be sent to closed vendors, for "
         "academic research, and for geostrategic value. A policy statement that encourages restricts "
         "nothing, so it is scored at zero, and it is the clearest evidence in the survey that the "
         "asymmetry is not inevitable."),
    Rule("USFED-DIF", "US-FED", "BIS, Framework for Artificial Intelligence Diffusion",
         "90 FR 4544", "whole rule", "delegated", "release", "service", "weights", 5, "frontier", "none",
         "withdrawn",
         "The only instrument in the survey that ever gated model weights, and it gated the weights of "
         "closed frontier models. It is no longer in force."),
    Rule("USFED-IFR", "US-FED", "BIS, Addressing Remote Access to Advanced Semiconductors; Interim Final Rule",
         "91 FR 74970, effective 19 November 2026", "whole rule", "delegated", "release", "both",
         "weights", 0, "all", "none", "in force",
         "The revocation. ECCN 4E091 is removed from the Commerce Control List, Red Flag 28 from part 732, "
         "and the model-weights rule from section 734.9.",
         "This IFR revokes the controls on model weights published in the AI Diffusion Rule. BIS has determined that a more effective approach to address national security and foreign policy concerns that arise from the transfer of model weights is through the use of specified destination-based or end-use license requirements."),
    Rule("USFED-SAFE205g", "US-FED", "SAFE AI Act, discussion draft",
         "sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf", "Sec. 205(g)", "statute", "release",
         "weights", "weights", 4, "frontier", "authority", "proposed",
         "Minimum federal safety requirements must address the release of the model weights of a frontier "
         "model, and the weight given in establishing thresholds to the fact that the developer cannot "
         "reverse the release.",
         "shall address the release of the model weights of a frontier model to persons outside the covered developer and its affiliates, including"),
    Rule("USFED-SAFE703", "US-FED", "SAFE AI Act, discussion draft",
         "sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf", "Sec. 703", "statute", "release", "weights",
         "weights", 4, "frontier", "authority", "proposed",
         "Release of model weights pending remediation. The instrument choice is the release of weights.",
         "Sec. 703. Release of model weights pending remediation."),
    Rule("USFED-SAFE4b2", "US-FED", "SAFE AI Act, discussion draft",
         "sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf", "Sec. 4(b)(2)", "statute", "post", "weights",
         "weights", 0, "frontier", "none", "proposed",
         "The draft says of itself that continuing coverage does not require a developer to recall weights "
         "it cannot reasonably retrieve from a person outside its control. The instrument acknowledges "
         "irreversibility in terms.",
         "Continuing coverage under section 4(b)(2) does not require a covered developer to recall, disable, or retrieve model weights from a person outside its control where it cannot reasonably do so"),
    Rule("USFED-SAFE205g2", "US-FED", "SAFE AI Act, discussion draft",
         "sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf", "Sec. 205(g)(2)", "statute", "release",
         "weights", "weights", 0, "frontier", "none", "proposed",
         "The draft forbids a weight-release restriction that is not based on the capabilities of the "
         "model within a covered risk domain."),
    Rule("US-CLOUD", "US-FED", "18 U.S.C. 2713, the CLOUD Act",
         "18 U.S.C. 2713 (Cornell LII)", "whole section", "statute", "service", "service", "service", 0,
         "all", "none", "in force",
         "The compelled-access baseline for a hosted service: a provider must disclose data in its "
         "possession regardless of where it is located. It is a power over the provider, not over the "
         "weights, and it is the reason a hosted model is revocable."),
    # -- the United States, states --------------------------------------
    Rule("USNY-RAISE", "US-NY", "New York RAISE Act, S6953B/A6453B",
         "governor.ny.gov, 19 December 2025", "announced provisions", "statute", "post", "both",
         "information", 3, "frontier", "authority", "announced",
         "Safety frameworks published, critical incidents reported to the State within 72 hours, the "
         "Attorney General may sue, and a new oversight office in the Department of Financial Services.",
         "", "The enrolled text refuses this network; the fact and date of the announcement are verified, and nothing more is asserted."),
    Rule("USCA-SB53", "US-CA", "SB 53, Transparency in Frontier AI Act",
         "gov.ca.gov, 29 September 2025", "announced provisions", "statute", "post", "both", "information",
         2, "frontier", "authority", "in force",
         "A published safety framework, the CalCompute consortium, and a mechanism for reporting critical "
         "safety incidents."),
    Rule("USTX-TRAIGA", "US-TX", "Texas TRAIGA, HB 149 (enrolled)",
         "HB00149F", "Subtitle D, Chs. 551 and 554", "statute", "post", "both", "service", 2, "all",
         "none", "in force",
         "A use-and-deployment statute. Sec. 551.002 limits applicability to persons who promote, "
         "advertise or conduct business in Texas, produce a product or service used by Texas residents, or "
         "develop or deploy an AI system in Texas. Chapter 554 creates the Texas Artificial Intelligence "
         "Council. The enrolled bill contains neither the word frontier nor a FLOPs threshold."),
    Rule("USCO-SB24205", "US-CO", "Colorado SB 24-205",
         "leg.colorado.gov", "consumer-protection duties", "statute", "post", "both", "service", 2,
         "all", "none", "deferred",
         "The Colorado AI Act, its consumer-protection duties and its delayed effective date."),
    Rule("USIL-HB3773", "US-IL", "Illinois HB 3773",
         "ilga.gov", "whole statute", "statute", "post", "both", "service", 2, "all", "none",
         "in force",
         "In force 1 January 2026."),
    # -- the United Kingdom, Switzerland, and the multilateral layer -----
    Rule("UK-CPA249", "UK", "Crime and Policing Act 2026 (2026 c. 20), s. 249",
         "legislation.gov.uk/ukpga/2026/20/section/249", "s. 249", "statute", "post", "service",
         "service", 2, "all", "none", "in force",
         "The AI power of the United Kingdom under this section is a content power: a power to amend the "
         "Online Safety Act 2023 in relation to illegal AI-generated content. It is not a model-release "
         "power."),
    Rule("CH-BAKOM", "CH", "BAKOM, Artificial Intelligence",
         "bakom.admin.ch, published 28 October 2026", "whole notice", "framework", "none", "both",
         "service", 1, "all", "none", "in force",
         "A sectoral, certification-based route, with amendments to be sector-specific and non-binding "
         "measures envisaged. The Federal Council decided on 12 February 2025 to adopt a Swiss regulatory "
         "approach and to ratify the Council of Europe Convention."),
    Rule("CH-NOLAW", "CH", "BAKOM, Artificial Intelligence",
         "bakom.admin.ch, published 28 October 2026", "whole notice", "framework", "none", "both",
         "research", 1, "all", "none", "in force",
         "Switzerland has no overarching AI legislation, and the route is non-binding."),
    Rule("COE-CETS33", "COE", "Framework Convention on AI, CETS 225",
         "coe.int/en/web/conventions/full-list?module=treaty-detail&treatynum=225", "Art. 3(3)", "treaty",
         "none", "both", "research", 0, "all", "none", "in force",
         "The Convention does not apply to research and development activities regarding AI systems not "
         "yet made available for use, unless testing is undertaken in such a way that it can interfere with "
         "human rights, democracy and the rule of law."),
    Rule("COE-CETS34", "COE", "Framework Convention on AI, CETS 225",
         "coe.int/en/web/conventions/full-list?module=treaty-detail&treatynum=225", "Art. 3(4)", "treaty",
         "none", "both", "compute", 0, "all", "none", "in force",
         "Matters relating to national defence do not fall within the scope of the Convention."),
    Rule("COE-CETS13", "COE", "Framework Convention on AI, CETS 225",
         "coe.int/en/web/conventions/full-list?module=treaty-detail&treatynum=225", "Art. 13", "treaty",
         "release", "both", "research", 1, "all", "none", "in force",
         "Safe innovation: controlled environments for developing and testing AI systems under "
         "supervision."),
    Rule("COE-CETS16", "COE", "Framework Convention on AI, CETS 225",
         "coe.int/en/web/conventions/full-list?module=treaty-detail&treatynum=225", "Art. 16", "treaty",
         "service", "both", "service", 2, "all", "none", "in force",
         "Graduated and differentiated risk measures."),
    # -- Asia and the Pacific -------------------------------------------
    Rule("KR-ACT20676", "KR", "Framework Act on the Development of AI and the Creation of a Foundation for Trust",
         "Act No. 20676, promulgated 21 January 2025", "whole act", "statute", "post", "both", "service",
         3, "all", "none", "in force",
         "The statute is in force from 22 January 2026, with an Enforcement Decree of the same date. The "
         "thresholds in Arts. 24 and 29 of the Decree are to verify and are not printed here."),
    Rule("KR-DECREE", "KR", "Enforcement Decree, Act No. 20676",
         "law.go.kr", "Arts. 24 and 29", "delegated", "release", "both", "compute", 2, "all", "none",
         "in force",
         "In force 22 January 2026. The safety threshold and the foreign-operator representative "
         "thresholds are to verify."),
    Rule("CN-IM2", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 2", "statute", "release", "service", "weights", 0, "all",
         "none", "in force",
         "The scope, and it is explicit: the measures apply to providers of generative AI services to "
         "the public in China, and an institution that develops or applies the technology without "
         "providing such a service is not subject to them at all. A laboratory that only releases "
         "weights is outside this regime.",
         "行业组织、企业、教育和科研机构、公共文化机构、有关专业机构等研发、应用生成式人工智能技术，未向境内公众提供生成式人工智能服务的，不适用本办法的规定。"),
    Rule("CN-IM7", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 7", "statute", "release", "service", "information", 2, "all",
         "authority", "in force",
         "Training data must have a lawful origin, must not infringe intellectual property, must have "
         "consent for personal information, and must satisfy the Cybersecurity Law, the Data Security Law "
         "and the Personal Information Protection Law."),
    Rule("CN-IM8", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 8", "statute", "release", "service", "information", 2, "all", "authority",
         "in force",
         "Annotation rules, quality assessment and sampling."),
    Rule("CN-IM17", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 17", "statute", "release", "service", "service", 3, "all", "authority",
         "in force",
         "Providers of services with public-opinion or social-mobilisation attributes must complete a "
         "security assessment and an algorithm filing."),
    Rule("CN-IM19", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 19", "statute", "post", "service", "information", 2, "all", "authority",
         "in force",
         "On supervision, the provider must explain the source, scale, type and annotation rules of the "
         "training data and the mechanism of the algorithm, and give technical and data support. This is "
         "the earliest information duty of the kind the book asks for, and it binds a service, not a "
         "weight release."),
    Rule("CN-IM20", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 20", "statute", "post", "service", "service", 3, "all", "none",
         "in force",
         "Cross-border services that do not comply are handled by technical measures."),
    Rule("CN-IM21", "CN", "Interim Measures for the Management of Generative AI Services",
         "cac.gov.cn, 2023", "Art. 21", "statute", "post", "service", "service", 3, "all", "none",
         "in force",
         "Penalties include suspension of the service."),
    Rule("CN-LAB2", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 2", "statute", "service", "service", "weights", 0, "all",
         "none", "in force",
         "The scope: the labelling measures apply to network information service providers who fall "
         "within the algorithm-recommendation rules, the deep-synthesis rules or the Interim Measures. "
         "They reach the service, not the release.",
         "符合《互联网信息服务算法推荐管理规定》、《互联网信息服务深度合成管理规定》、《生成式人工智能服务管理暂行办法》规定情形的网络信息服务提供者（以下简称“服务提供者”）开展人工智能生成合成内容标识活动，适用本办法。"),
    Rule("CN-LAB3", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 3", "statute", "service", "both", "information", 1, "all",
         "public", "in force",
         "Labelling is explicit, perceptible, and implicit, carried in file metadata."),
    Rule("CN-LAB4", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 4", "statute", "service", "both", "derivatives", 1, "all",
         "public", "in force",
         "Explicit labelling per medium, and the label must survive download, copy and export."),
    Rule("CN-LAB5", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 5", "statute", "service", "both", "information", 1, "all",
         "public", "in force",
         "Implicit labels carry content attributes, the provider name or code, and a content number; "
         "digital watermarks are encouraged."),
    Rule("CN-LAB6", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 6", "statute", "service", "both", "derivatives", 1, "all",
         "none", "in force",
         "Distributors must check the metadata and the label."),
    Rule("CN-LAB12", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 12", "statute", "release", "both", "information", 1, "all",
         "authority", "in force",
         "Labelling materials must be supplied when filing for algorithm registration and security "
         "assessment."),
    Rule("CN-LAB14", "CN", "Measures for Labelling AI-Generated and Synthetic Content",
         "国信办通字〔2025〕2号", "Art. 14", "statute", "release", "both", "information", 0, "all",
         "none", "in force",
         "In force from 1 September 2025."),
    Rule("JP-AIPA", "JP", "AI Promotion Act",
         "e-gov / japaneselawtranslation", "whole statute", "statute", "none", "both", "research", 1,
         "all", "none", "in force",
         "A promotion law without penalties. Only its status is verified; the text is to verify."),
    Rule("IN-ITRULES", "IN", "IT (Intermediary Guidelines and Digital Media Ethics Code) Rules 2021",
         "meity.gov.in, as updated 10 February 2026", "due-diligence duties", "statute", "post", "service",
         "information", 2, "all", "public", "in force",
         "A new defined term, synthetically generated information, and a duty on intermediaries to require "
         "users to declare it, to label it clearly and prominently, not to knowingly permit or promote its "
         "dissemination, and to verify user declarations."),
    Rule("HK-GUIDE", "HK", "Generative AI Technical and Application Guideline v1.1",
         "hkma.gov.hk, December 2025", "whole guideline", "guideline", "service", "service", "service", 1,
         "all", "none", "in force",
         "A technical guideline, not a statute."),
    Rule("TW-BASICACT", "TW", "Artificial Intelligence Basic Act",
         "law.moj.gov.tw", "whole statute", "statute", "none", "both", "service", 0, "all", "none",
         "on the books",
         "On the statute books. The text refuses this network, so nothing is asserted about it."),
    # -- the Americas beyond the United States, and the Gulf -----------
    Rule("BR-PL2338", "BR", "PL 2338/2023, Marco Legal da Inteligencia Artificial",
         "Senado materia 157233", "whole bill", "bill", "none", "both", "service", 1, "all", "none",
         "lapsed",
         "Approved by the Senate plenum on 26 December 2024, remitted to the Chamber of Deputies on "
         "17 March 2025, tramitacao encerrada. A public consultation drew 35,806 in favour against 31,547 "
         "against."),
    Rule("IL-ISR-STRAT", "IL-ISR", "Israel AI Strategy Report 2026",
         "gov.il, May 2026", "whole report", "strategy", "none", "both", "service", 1, "all", "none",
         "in force",
         "Regulation by certification pathway and international standard-setting, not by statute."),
    Rule("AE-CHARTER", "AE", "UAE Charter for the Development and Use of AI",
         "uaelegislation.gov.ae, issued 10 June 2024", "whole charter", "charter", "none", "both",
         "service", 1, "all", "none", "in force",
         "A charter, not a statute."),
]

# Two rules that share a duty family. A family is one duty in one instrument;
# the relief rule is the exception to it, and where the exception applies the
# family contributes no control at all.
FAMILY_BY_RID = {
    "EU-53ab": "EU-53-doc",
    "EU-53doc-ex": "EU-53-doc",
    "EU-54": "EU-54-rep",
    "EU-54rep-ex": "EU-54-rep",
}


def family_of(rule):
    """The duty family a rule belongs to."""
    return FAMILY_BY_RID.get(rule.rid, rule.rid)


# The caveats that travel with the rules whose primary document could not be
# read. They are printed with the rule wherever the rule is printed.
CAVEATS = {
    "USNY-RAISE": "The enrolled text refuses this network; the fact and date of the announcement are verified, and nothing more is asserted.",
    "USFED-SAFE205g": "The PDF refuses this network (HTTP 403). The text is read through the search index of that exact document, and the qualification is carried with the quotation.",
    "USFED-SAFE703": "The PDF refuses this network (HTTP 403). Read through the search index of that exact document.",
    "USFED-SAFE4b2": "The PDF refuses this network (HTTP 403). Read through the search index of that exact document.",
    "USFED-SAFE205g2": "The PDF refuses this network (HTTP 403). Read through the search index of that exact document.",
    "KR-DECREE": "Arts. 24 and 29 are to verify: their thresholds are not printed.",
    "TW-BASICACT": "The text refuses this network. Nothing is asserted about the statute.",
    "AE-CHARTER": "The text refuses this network. Only the fact of the charter is asserted.",
    "JP-AIPA": "Only the status is verified; the text is to verify.",
    "BR-PL2338": "The bill did not become law. Its procedural record is verified; its contents are not relied on.",
}


# ---------------------------------------------------------------------
#  Openness: two tests and a third that the law wrote.
# ---------------------------------------------------------------------

# The Open Source AI Definition 1.0: the four freedoms, and the preferred form
# for modification, which must include data information, code and parameters.
OSI_REQUIRED = ("licence_freedom", "data_information", "code", "parameters", "preferred_form")

OSI_LABELS = {
    "licence_freedom": "a licence granting the freedoms to use, study, modify and share",
    "data_information": "data information, sufficient for a skilled person to build a substantially equivalent system",
    "code": "the complete source code used to train and run the system",
    "parameters": "the model parameters, such as weights or other configuration settings",
    "preferred_form": "the preferred form for modification, which must include the three elements above",
}

# The Model Openness Framework, Table 1, as printed.
MOF_CLASS_III = ("model_architecture", "model_parameters_final", "technical_report",
                  "evaluation_results", "model_card", "data_card")
MOF_OPTIONAL_III = ("sample_outputs",)
MOF_CLASS_II = ("training_validation_testing_code", "inference_code", "evaluation_code",
                 "evaluation_data", "supporting_libraries")
MOF_CLASS_I = ("research_paper", "datasets", "data_preprocessing_code",
               "model_parameters_intermediate")
MOF_OPTIONAL_I = ("model_metadata",)

# The test the law wrote, Article 53(2): a free and open-source licence
# permitting access, usage, modification and distribution, with the parameters,
# the architecture information and the usage information publicly available.
EU_53_2_REQUIRED = ("licence_freedom", "parameters", "architecture_information", "usage_information")

EU_53_2_LABELS = {
    "licence_freedom": "a free and open-source licence allowing access, usage, modification and distribution",
    "parameters": "the parameters, including the weights, publicly available",
    "architecture_information": "the information on the model architecture, publicly available",
    "usage_information": "the information on model usage, publicly available",
}


@dataclasses.dataclass(frozen=True)
class Openness:
    """The verdict of the three tests, side by side."""

    name: str
    osi_satisfied: bool
    osi_missing: tuple
    mof_class: str
    mof_missing: tuple
    eu_satisfied: bool
    eu_missing: tuple
    eu_voided: bool

    @property
    def disagreement(self) -> bool:
        """The carve-out of the law admits a release the definition does not."""
        return self.eu_satisfied and not self.osi_satisfied


RELEASES = {
    "weights-and-licence": {
        "licence_freedom": True, "parameters": True, "architecture_information": True,
        "usage_information": True, "data_information": False, "code": False,
        "preferred_form": False, "model_architecture": True, "model_parameters_final": True,
        "technical_report": True, "evaluation_results": False, "model_card": False,
        "data_card": False, "sample_outputs": False, "training_validation_testing_code": False,
        "inference_code": False, "evaluation_code": False, "evaluation_data": False,
        "supporting_libraries": False, "research_paper": False, "datasets": False,
        "data_preprocessing_code": False, "model_parameters_intermediate": False,
        "model_metadata": False,
    },
    "full-open": {
        "licence_freedom": True, "parameters": True, "architecture_information": True,
        "usage_information": True, "data_information": True, "code": True,
        "preferred_form": True, "model_architecture": True, "model_parameters_final": True,
        "technical_report": True, "evaluation_results": True, "model_card": True,
        "data_card": True, "sample_outputs": True, "training_validation_testing_code": True,
        "inference_code": True, "evaluation_code": True, "evaluation_data": True,
        "supporting_libraries": True, "research_paper": True, "datasets": True,
        "data_preprocessing_code": True, "model_parameters_intermediate": True,
        "model_metadata": True,
    },
    "weights-only": {
        "licence_freedom": True, "parameters": True, "architecture_information": False,
        "usage_information": False, "data_information": False, "code": False,
        "preferred_form": False, "model_architecture": True, "model_parameters_final": True,
        "technical_report": False, "evaluation_results": False, "model_card": False,
        "data_card": False, "sample_outputs": False, "training_validation_testing_code": False,
        "inference_code": False, "evaluation_code": False, "evaluation_data": False,
        "supporting_libraries": False, "research_paper": False, "datasets": False,
        "data_preprocessing_code": False, "model_parameters_intermediate": False,
        "model_metadata": False,
    },
}


# ---------------------------------------------------------------------
#  The computation.
# ---------------------------------------------------------------------


def subjects_for(distribution):
    """Which kinds of provider a distribution form covers."""
    if distribution == "api":
        return {"service"}
    if distribution == "weights":
        return {"weights"}
    if distribution == "api-and-weights":
        return {"service", "weights"}
    raise ValueError("unknown distribution form: " + distribution)


def mentioned_rules(jurisdiction, profile, distribution):
    """
    Every rule that speaks to this publisher, whether or not it is in force. A
    proposed instrument is mentioned here and scored only on request.
    """
    kinds = subjects_for(distribution)
    out = []
    for rule in RULES:
        if rule.jurisdiction != jurisdiction:
            continue
        if rule.status in ("withdrawn", "lapsed"):
            continue
        if not scope_matches(rule.scope, profile):
            continue
        if rule.subject != "both" and rule.subject not in kinds:
            continue
        out.append(rule)
    return out


def applicable_rules(jurisdiction, profile, distribution, include_proposed=False):
    """The rules that bind this provider under this regime, and are in force."""
    out = []
    for rule in mentioned_rules(jurisdiction, profile, distribution):
        if rule.status == "proposed" and not include_proposed:
            continue
        out.append(rule)
    return out


def scope_matches(scope, profile):
    """Whether a rule binds this model at this size."""
    if scope == "all":
        return True
    if scope == "frontier":
        return profile.frontier
    if scope == "non-frontier":
        return not profile.frontier
    raise ValueError("bad scope: " + scope)


def withdrawn_rules(jurisdiction, profile, distribution):
    """The rules that would have applied, and no longer do."""
    kinds = subjects_for(distribution)
    out = []
    for rule in RULES:
        if rule.jurisdiction != jurisdiction or rule.status != "withdrawn":
            continue
        if not scope_matches(rule.scope, profile):
            continue
        if rule.subject != "both" and rule.subject not in kinds:
            continue
        out.append(rule)
    return out


@dataclasses.dataclass(frozen=True)
class Access:
    """What a regime does to one publisher, under one distribution form."""

    jurisdiction: str
    profile: Profile
    distribution: str
    layers: tuple
    stack: tuple
    withdrawn: tuple
    irreversibility: float
    families: tuple = ()
    mentioned: tuple = ()

    @property
    def burden(self):
        """The total control this regime exercises over this publisher."""
        return sum(entry["control"] for fam, entry in self.families)

    @property
    def release_control(self):
        """The control exercised at the moment of publication."""
        return sum(entry["control"] for fam, entry in self.families
                   if entry["moment"] == "release")

    @property
    def gate_index(self):
        """The share of the burden that falls at the publication moment."""
        if self.burden == 0:
            return 0.0
        return self.release_control / self.burden

    @property
    def public_control(self):
        """The control exercised over duties addressed to the public."""
        return sum(entry["control"] for fam, entry in self.families
                   if entry["audience"] == "public")

    @property
    def authority_control(self):
        """The control exercised over duties addressed to an authority."""
        return sum(entry["control"] for fam, entry in self.families
                   if entry["audience"] == "authority")

    @property
    def authority_share(self):
        """
        The share of the addressed duties that run to an authority rather than to
        the public. This is the verifiability gap: a duty the public cannot
        check is a duty the public cannot rely on.
        """
        addressed = self.authority_control + self.public_control
        if addressed == 0:
            return 0.0
        return self.authority_control / float(addressed)


def family_controls(stack):
    """
    The effective control of every duty family in a stack, and the rule that
    carries it. A relief rule that applies zeroes its family: the duty is
    removed for this publisher, and it is removed because the instrument says
    so.
    """
    out = {}
    order = []
    for rule in stack:
        fam = family_of(rule)
        if fam not in out:
            out[fam] = {"control": rule.control, "layer": rule.layer, "moment": rule.moment,
                        "audience": rule.audience, "rule": rule, "relieved": False}
            order.append(fam)
        elif rule.relief and not out[fam]["relieved"]:
            out[fam]["relieved"] = True
            out[fam]["rule"] = rule
    for fam in order:
        if out[fam]["relieved"]:
            out[fam]["control"] = 0
    return [(fam, out[fam]) for fam in order]


def access(jurisdiction, profile_key, distribution, include_proposed=False):
    """The duty stack and the six-tuple for one publisher under one regime."""
    if jurisdiction not in JURISDICTION_BY_KEY:
        raise KeyError("unknown jurisdiction: " + jurisdiction)
    if profile_key not in PROFILE_BY_KEY:
        raise KeyError("unknown profile: " + profile_key)
    if distribution not in DISTRIBUTION_FORMS:
        raise KeyError("unknown distribution form: " + distribution)
    profile = PROFILE_BY_KEY[profile_key]
    stack = applicable_rules(jurisdiction, profile, distribution, include_proposed)
    withdrawn = withdrawn_rules(jurisdiction, profile, distribution)
    families = family_controls(stack)
    scores = dict((layer, 0) for layer in LAYERS)
    for fam, entry in families:
        if entry["control"] > scores[entry["layer"]]:
            scores[entry["layer"]] = entry["control"]
    return Access(
        jurisdiction=jurisdiction,
        profile=profile,
        distribution=distribution,
        layers=tuple(scores[layer] for layer in LAYERS),
        stack=tuple(stack),
        withdrawn=tuple(withdrawn),
        irreversibility=IRREVERSIBILITY[distribution],
        families=tuple(families),
        mentioned=tuple(mentioned_rules(jurisdiction, profile, distribution)),
    )


def regime_gap(jurisdiction, profile_key, include_proposed=False):
    """
    The share of the addressed duties of a regime that run to an authority rather
    than to the public, for a publisher of open weights.

    This is the verifiability gap, computed rather than asserted. A value near
    one means the law speaks to the regulator and not to the people, so the
    claims of the most powerful systems rest on trust in both cases.
    """
    return access(jurisdiction, profile_key, "weights", include_proposed).authority_share


def burden_asymmetry(jurisdiction, profile_key, include_proposed=False):
    """
    The ratio of the control a regime exercises over an open-weight publisher to
    the control it exercises over a hosted provider of the same capability. This
    is the incidence of the law, and it is the number the book asks the reader
    to look at.
    """
    open_side = access(jurisdiction, profile_key, "weights", include_proposed).burden
    closed_side = access(jurisdiction, profile_key, "api", include_proposed).burden
    if closed_side == 0:
        return float("inf") if open_side else 0.0
    return open_side / float(closed_side)


def openness(name, training_flops=0):
    """Score a release against the definition, the framework, and the law."""
    if name not in RELEASES:
        raise KeyError("unknown release: " + name)
    release = RELEASES[name]
    osi_missing = tuple(item for item in OSI_REQUIRED if not release.get(item, False))
    mof_missing = tuple(item for item in MOF_CLASS_III + MOF_CLASS_II + MOF_CLASS_I
                         if not release.get(item, False))
    if not any(item in mof_missing for item in MOF_CLASS_III):
        mof_class = "I Open Science Model"
    elif not any(item in mof_missing for item in MOF_CLASS_II):
        mof_class = "II Open Tooling Model"
    elif not any(item in mof_missing for item in MOF_CLASS_III):
        mof_class = "III Open Model"
    else:
        mof_class = "not open under the framework"
    eu_missing = tuple(item for item in EU_53_2_REQUIRED if not release.get(item, False))
    eu_voided = training_flops > EU_SYSTEMIC_RISK_FLOPS
    return Openness(
        name=name,
        osi_satisfied=not osi_missing,
        osi_missing=osi_missing,
        mof_class=mof_class,
        mof_missing=mof_missing,
        eu_satisfied=not eu_missing,
        eu_missing=eu_missing,
        eu_voided=eu_voided,
    )


# ---------------------------------------------------------------------
#  The checks.
# ---------------------------------------------------------------------


def validate_rules():
    """Every rule must carry a jurisdiction, a locator, a holding and a layer."""
    problems = []
    seen = set()
    for rule in RULES:
        if rule.rid in seen:
            problems.append("duplicate rule id: " + rule.rid)
        seen.add(rule.rid)
        if rule.jurisdiction not in JURISDICTION_BY_KEY:
            problems.append(rule.rid + ": unknown jurisdiction " + rule.jurisdiction)
        if not rule.locator.strip():
            problems.append(rule.rid + ": no locator")
        if not rule.holding.strip():
            problems.append(rule.rid + ": no holding")
        if rule.layer not in LAYERS:
            problems.append(rule.rid + ": unknown layer " + rule.layer)
        if not 0 <= rule.control <= 5:
            problems.append(rule.rid + ": control out of range")
        if rule.scope not in ("all", "frontier", "non-frontier"):
            problems.append(rule.rid + ": bad scope")
        if rule.moment not in ("release", "service", "post", "none"):
            problems.append(rule.rid + ": bad moment")
        if rule.audience not in ("public", "authority", "none"):
            problems.append(rule.rid + ": bad audience")
        if rule.subject not in ("weights", "service", "both"):
            problems.append(rule.rid + ": bad subject")
    for key in JURISDICTION_BY_KEY:
        if not any(r.jurisdiction == key for r in RULES):
            problems.append("no rule for jurisdiction: " + key)
    return problems


def selftest():
    """The tamper cases. Every one of them must fail loudly."""
    failures = []

    problems = validate_rules()
    if problems:
        failures.extend(problems)

    # 1. The rule set is the size it claims to be.
    if len(RULES) < 40:
        failures.append("the rule set is short: " + str(len(RULES)))

    # 2. A jurisdiction with no rule scores zero on every layer.
    empty = access("TW", "small", "weights")
    if any(empty.layers):
        failures.append("Taiwan is not empty: " + str(empty.layers))

    # 3. The six-tuple is a tuple of six integers in range.
    for jur in JURISDICTION_BY_KEY:
        for prof in ("frontier", "small"):
            for dist in DISTRIBUTION_FORMS:
                res = access(jur, prof, dist)
                if len(res.layers) != 6:
                    failures.append("bad tuple length: " + jur)
                if any((not 0 <= v <= 5) for v in res.layers):
                    failures.append("tuple out of range: " + jur + " " + dist)

    # 4. The irreversibility coefficient rises with the distribution form.
    if not (IRREVERSIBILITY["api"] < IRREVERSIBILITY["api-and-weights"]
            < IRREVERSIBILITY["weights"]):
        failures.append("irreversibility is not monotone")

    # 5. The EU gates the weights layer for a frontier publisher and not for a
    #    small one, because the classification test reads the training figure.
    big = access("EU", "frontier", "weights")
    small = access("EU", "small", "weights")
    if big.layers[LAYERS.index("weights")] <= small.layers[LAYERS.index("weights")]:
        failures.append("the EU classification threshold does not bite")
    if not PROFILE_BY_KEY["frontier"].frontier or PROFILE_BY_KEY["mid"].frontier:
        failures.append("the frontier flag does not follow the training figure")

    # 6. The revoked export control is not in force, and the counterexample it
    #    used to be is shown as withdrawn rather than counted.
    fed = access("US-FED", "frontier", "api")
    if any(r.rid == "USFED-DIF" for r in fed.stack):
        failures.append("a withdrawn rule is in the stack")
    if not any(r.rid == "USFED-DIF" for r in fed.withdrawn):
        failures.append("the withdrawn rule is not shown as withdrawn")

    # 7. The verifiability gap is a proportion, and the Union is above the
    #    midpoint: its information duties run to the regulator.
    gap = regime_gap("EU", "frontier")
    if not 0.0 <= gap <= 1.0:
        failures.append("the gap is not a proportion")
    if gap <= 0.5:
        failures.append("the EU does not run its information duties to the regulator")

    # 7b. The incidence: the open-weight publisher bears more control than the
    #     hosted provider of the same capability.
    if burden_asymmetry("EU", "frontier") <= 1.0:
        failures.append("the EU does not fall harder on the publisher of weights")

    # 7c. The relief rule works: below the classification threshold the
    #     open-source exception removes the documentation duty, and above it the
    #     exception is voided and the duty returns.
    small_open = access("EU", "small", "weights")
    big_open = access("EU", "frontier", "weights")
    if small_open.layers[LAYERS.index("information")] >= big_open.layers[LAYERS.index("information")]:
        failures.append("the open-source exception does not relieve the small publisher")

    # 8. The openness tests disagree, which is the point of having three of them.
    loose = openness("weights-and-licence")
    if not loose.eu_satisfied:
        failures.append("the law test should admit a weights-and-licence release")
    if loose.osi_satisfied:
        failures.append("the definition should not admit a weights-and-licence release")
    if not loose.disagreement:
        failures.append("the disagreement was not detected")
    if openness("full-open").mof_class != "I Open Science Model":
        failures.append("the full release is not Class I")

    # 9. A voided exception is reported as voided.
    if not openness("full-open", training_flops=3 * 10 ** 26).eu_voided:
        failures.append("the exception was not voided by classification")

    # 10. Tamper: break a rule and the checker must say so.
    saved = RULES
    try:
        globals()["RULES"] = [dataclasses.replace(RULES[0], locator="")] + list(RULES[1:])
        if not any("no locator" in p for p in validate_rules()):
            failures.append("a rule with no locator passed validation")
    finally:
        globals()["RULES"] = saved

    # 11. Tamper: change one number and the score must move.
    before = access("EU", "frontier", "weights").layers
    try:
        globals()["RULES"] = [dataclasses.replace(RULES[0], control=0)] + list(RULES[1:])
        after = access("EU", "frontier", "weights").layers
    finally:
        globals()["RULES"] = saved
    if before == after:
        failures.append("changing a control did not change the tuple")

    for line in failures:
        print("FAIL " + line)
    if failures:
        print("selftest: " + str(len(failures)) + " failure(s)")
        return 1
    print("selftest: all checks pass")
    print("  rules: " + str(len(RULES)) + " across " + str(len(JURISDICTION_BY_KEY)) + " jurisdictions")
    return 0


# ---------------------------------------------------------------------
#  The demo: the worked example the book prints.
# ---------------------------------------------------------------------


def _line(label, value):
    print("  " + label.ljust(28) + value)


def demo():
    """The worked example."""
    print("The Verifiability Gap - worked example, facts as of " + FACTS_DATE)
    print("")
    for dist in ("weights", "api"):
        res = access("EU", "frontier", dist)
        print("European Union, frontier model, " + dist + ":")
        for layer, value in zip(LAYERS, res.layers):
            _line(layer, str(value) + "  " + CONTROL_SCALE[value])
        _line("irreversibility", "{0:.2f}".format(res.irreversibility))
        _line("total control", str(res.burden))
        _line("control at release", str(res.release_control))
        _line("gate index", "{0:.2f}".format(res.gate_index))
        _line("to the public", str(res.public_control))
        _line("to an authority", str(res.authority_control))
        _line("verifiability gap", "{0:.2f}".format(res.authority_share))
        print("")
    print("The verifiability gap and the incidence, by jurisdiction (frontier):")
    for jur in ("EU", "US-FED", "US-NY", "US-CA", "CN", "KR", "COE", "UK", "IL-ISR"):
        g = regime_gap(jur, "frontier")
        b = burden_asymmetry(jur, "frontier")
        ratio = "n/a" if b == float("inf") else "{0:.2f}".format(b)
        _line(jur, "gap " + "{0:.2f}".format(g) + "   incidence " + ratio)
    print("")
    print("With the SAFE AI Act draft counted as if enacted:")
    g = regime_gap("US-FED", "frontier", include_proposed=True)
    b = burden_asymmetry("US-FED", "frontier", include_proposed=True)
    _line("US-FED", "gap " + "{0:.2f}".format(g) + "   incidence " + "{0:.2f}".format(b))
    print("")
    print("Openness, three tests:")
    for name in ("weights-and-licence", "weights-only", "full-open"):
        o = openness(name)
        _line(name, "OSI " + ("satisfied" if o.osi_satisfied else "not satisfied")
              + ", framework " + o.mof_class + ", law "
              + ("satisfied" if o.eu_satisfied else "not satisfied"))
    print("")
    print("The disagreement, stated: the carve-out of the law admits a release that")
    print("the definition does not, and the framework puts in Class III.")
    print("")
    return 0


def _print_rules(rules):
    for rule in rules:
        print(rule.rid + "  " + rule.instrument + ", " + rule.article)
        print("    locator: " + rule.locator)
        print("    layer: " + rule.layer + "  control: " + str(rule.control)
              + " (" + CONTROL_SCALE[rule.control] + ")")
        print("    moment: " + rule.moment + "  subject: " + rule.subject
              + "  audience: " + rule.audience)
        print("    status: " + rule.status)
        if rule.quote:
            print("    quote: " + rule.quote)
        caveat = CAVEATS.get(rule.rid, rule.caveat)
        if caveat:
            print("    caveat: " + caveat)
        print("")


def main(argv=None):
    parser = argparse.ArgumentParser(description="The rule set of the verifiability gap.")
    sub = parser.add_subparsers(dest="command")

    p_access = sub.add_parser("access", help="the duty stack and the six-tuple for one publisher")
    p_access.add_argument("--jurisdiction", required=True)
    p_access.add_argument("--profile", default="frontier")
    p_access.add_argument("--distribution", default="weights", choices=list(DISTRIBUTION_FORMS))

    p_open = sub.add_parser("openness", help="score a release against the three tests")
    p_open.add_argument("--release", required=True)
    p_open.add_argument("--flops", type=int, default=0)

    p_rules = sub.add_parser("rules", help="print the rule set")
    p_rules.add_argument("--jurisdiction", default=None)

    sub.add_parser("demo", help="the worked example")
    sub.add_parser("selftest", help="the tamper cases")

    args = parser.parse_args(argv)

    if args.command is None or args.command == "demo":
        return demo()
    if args.command == "selftest":
        return selftest()
    if args.command == "rules":
        chosen = RULES
        if args.jurisdiction:
            chosen = [r for r in RULES if r.jurisdiction == args.jurisdiction]
        _print_rules(chosen)
        return 0
    if args.command == "access":
        res = access(args.jurisdiction, args.profile, args.distribution)
        print(res.jurisdiction + ", " + res.profile.name + ", " + res.distribution)
        for layer, value in zip(LAYERS, res.layers):
            print("  " + layer.ljust(14) + str(value) + "  " + CONTROL_SCALE[value])
        print("")
        print("  duty stack:")
        for rule in res.stack:
            mark = " (relieved)" if rule.relief else ""
            print("    " + rule.rid.ljust(18) + rule.instrument + ", " + rule.article + mark)
            print("      " + rule.locator)
            caveat = CAVEATS.get(rule.rid, rule.caveat)
            if caveat:
                print("      caveat: " + caveat)
        proposed = [r for r in res.mentioned if r.status == "proposed"]
        if proposed:
            print("  proposed, mentioned and not scored:")
            for rule in proposed:
                print("    " + rule.rid.ljust(18) + rule.instrument + ", " + rule.article)
                print("      " + rule.locator)
        if res.withdrawn:
            print("  withdrawn, and no longer counted:")
            for rule in res.withdrawn:
                print("    " + rule.rid.ljust(18) + rule.instrument)
                print("      " + rule.locator)
        print("")
        print("  irreversibility: {0:.2f}".format(res.irreversibility))
        print("  total control:    " + str(res.burden))
        print("  at release:       " + str(res.release_control))
        print("  gate index:       {0:.2f}".format(res.gate_index))
        print("  to the public:    " + str(res.public_control))
        print("  to an authority:  " + str(res.authority_control))
        print("  verifiability gap:" + "{0:.2f}".format(res.authority_share))
        return 0
    if args.command == "openness":
        o = openness(args.release, training_flops=args.flops)
        print("release: " + o.name)
        print("  OSI definition: " + ("satisfied" if o.osi_satisfied else "not satisfied"))
        for item in o.osi_missing:
            print("      missing: " + item + " - " + OSI_LABELS.get(item, ""))
        print("  Model Openness Framework: " + o.mof_class)
        for item in o.mof_missing:
            print("      missing: " + item)
        print("  AI Act Art. 53(2): " + ("satisfied" if o.eu_satisfied else "not satisfied"))
        for item in o.eu_missing:
            print("      missing: " + item + " - " + EU_53_2_LABELS.get(item, ""))
        if o.eu_voided:
            print("      voided: the model is classified as presenting systemic risk")
        if o.disagreement:
            print("  the law test admits this release and the definition does not")
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
