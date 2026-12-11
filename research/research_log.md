# Research log — The Verifiability Gap

## 11 December 2026 — direction and first verification pass

The owner proposed a third monograph on open-weight versus closed-weight models,
asking whether the coming global regulation is more likely to benefit one side
at the expense of the other, and asking that the book also explain which
countries are regulating AI, to what degrees, and how much access is being taken
away from the public.

The owner then added three requirements: a chapter on **legitimate national
security concerns for both sides**; the **encryption debate** as the precedent and
its effect on society as a whole; the argument that **closed-weight models are
more dangerous precisely because nobody can inspect their weights to verify
their claims**; and that the book must **advocate for transparency towards the
people**.

The owner chose the verdict: *yes — the closed-weight labs benefit, because the
law must gate what it cannot recall.*

**What the first verification pass established.**

1. The thesis is stated by the draft legislation itself: SAFE AI Act Sec. 205(g)
   requires the rules to address "the release of the model weights of a frontier
   model", and to weigh "the fact that the covered developer cannot reverse
   it". Sec. 703 freezes weight release on a findings letter.
2. The EU is the only jurisdiction with binding duties on open-weight
   publication today: Art. 53(2)'s open-source exception is voided by
   systemic-risk classification, and the GPAI Code of Practice applies to open
   providers.
3. The US federal government is deregulating, not restricting: EO 14365 creates
   a task force to *challenge* state AI laws, and 91 FR 74970 revoked the
   model-weights controls.
4. **A correction to the author's own starting assumption.** The January 2025
   BIS controls on *closed* model weights were to be used as the principal
   counterexample showing the law is neutral. They were revoked on 19 November
   2026. Recorded in the ledger, section C.
5. The countervailing facts are stronger than expected: the US AI Action Plan
   carries a pillar entitled *Encourage Open-Source and Open-Weight AI*, and the
   EU has published an Open Source Strategy alongside its own compliance
   stack. The book must carry both.

**What the first pass did not establish.** Every row in the ledger's section B
is still open. The drafts of the *to verify* rows include the fine schedules
and thresholds in SAFE AI Act Sec. 702, for which only a secondary analysis was
found; the draft PDF itself is the primary source and has not yet been read in
full. The journal-of-record numbers for the AI Index series, the Korea and
Japan statutes, and the Chinese measures are all outstanding.

**Method note.** No identifier will be printed in the book until it resolves
against a primary record. Where only a secondary analysis exists, the row waits.
## 11 December 2026, later — the DOI, the scaffold, and the first documents read

**The owner supplied the DOI: 10.5281/zenodo.25107220.** Checked, and it is
reserved and not yet published: doi.org returns 404 and the Zenodo records API
returns no record for it. That is the correct state for a reservation, and it
is recorded in the ledger as such rather than as a resolved identifier.

**The title is locked** as *The Verifiability Gap: Open Weight, Closed Weight,
and Who the Coming Rules Will Serve*, the author's recommendation. It lives in
one macro, \bookTitle, in source/identity.tex, so it remains cheap to change.

**The house scaffold is cloned** from the second monograph: the build script, the
checkers and their test suite, build/verify.py, the fonts, the preamble and the
LaTeX documents. source/identity.tex is the single home of the DOI. The front
matter is written for this title, because the argument is settled; the back
matter's glossary, references, further reading, acknowledgments and colophon
are marked [TO BE WRITTEN], and the build refuses to run while any of them is
present.

**Fourteen documents have now been read from the file.** The ones that changed
the argument:

1. **AI Act Art. 53(2)**, quoted from the consolidated text: the open-source
   exception from the documentation duties "shall not apply to general-purpose
   AI models with systemic risks". The carve-out is conditional, and the
   condition is a classification test that carries no open-source exemption in
   it.
2. **91 FR 74970**, quoted from the Federal Register: the model-weights controls
   are revoked; ECCN 4E091 comes out of the Commerce Control List; Red Flag 28
   comes out of part 732; the model-weights foreign-direct-product rule comes
   out of section 734.9; and BIS "has determined that a more effective approach
   ... is through the use of specified destination-based or end-use license
   requirements", with comments due 19 January 2027 under RIN 0694-AK50. The US
   has said out loud that it no longer controls model weights in either
   direction.
3. **The AI Action Plan**, quoted from the PDF: open-weight models have
   "unique value for innovation because startups can use them flexibly without
   being dependent on a closed model provider", they serve "businesses and
   governments [with] sensitive data that they cannot send to closed model
   vendors", they are "essential for academic research", and "they also have
   geostrategic value". The government's own argument for openness, in its own
   words, and it includes a national-security argument.
4. **AI Index 2026 chapter 3**, quoted: the Foundation Model Transparency Index
   fell from 58 in 2024 to 40 in 2025; on the Artificial Analysis Openness Index,
   leading models score between 2 and 16 out of 100, and **every model except
   K2 Think and Olmo 3 32B Think scores zero for pre-training-data
   transparency**; and over 90% of notable industry models were released
   **without training code** in 2025. The last of these is the single most
   quotable fact in the book: the artefact is code-closed almost always, even
   where the weights are open.
5. **AI Index 2026 chapter 8**, quoted: the United States passed 25 AI-related
   bills between 2016 and 2025, South Korea 17, Japan, France and Italy 9 to 10
   each, and "federal policy shifted toward deregulation even as state
   legislatures passed a record number of AI-related bills".
6. **Bernstein**, quoted from the judgment: the export controls were a
   "prepublication licensing scheme" and a "prior restraint on speech".
7. **18 U.S.C. 2713**, quoted from the statute: a provider must disclose data in
   its possession "regardless of whether such communication, record, or other
   information is located within or outside of the United States". The
   compelled-access baseline for a hosted service.
8. **Latombe v. Commission (T-553/23, 3 September 2025)**: the action against
   the EU-US Data Privacy Framework is dismissed. The framework that carries EU
   personal data to US providers survives, which is the concrete form of the
   dependency the AI Action Plan argues against.

**Two documents refused this network** and are named in the ledger rather than
skipped: the SAFE AI Act draft (sarajacobs.house.gov, HTTP 403) and Keys under
doormats (Oxford Academic, HTTP 403). The bill's section text has been read
through the search index of that exact PDF and is quoted in the ledger with that
qualification attached, and **its penalty schedule and thresholds stay in the
to-verify list until the document itself is in hand.**

**One error of my own, caught and corrected.** The first ledger draft recorded
the AI Index finding as "over 90% of notable industry models were released with
some openness", taken from a search snippet. The chapter says the opposite:
over 90% were released **without training code**. The corrected fact is
stronger for the book's argument, not weaker, and the correction is logged in
the ledger's section C.
## 11 December 2026, late — the repository is published, the book is not

The owner confirmed the ISBN placeholder on the copyright page is to stand as it
is, which is what it already does: the line is identical to the one in the
second monograph, `ISBN: 978-1-0000-0000-0 (placeholder; to be assigned on
publication)`, and it is flagged in both books' release notes as an owner item.

The owner also directed that the same GitHub credential be used for this
repository. The repository was created with it: **public**, Apache-2.0, default
branch `main`, at `github.com/lordxmen2k/The-Verifiability-Gap`, with the
topics `ai-regulation`, `artificial-intelligence`, `auditability`,
`model-openness`, `open-weights`, `reproducible-research` and
`technology-policy`. GitHub created its own initial commit for the licence
template, and the branch was force-pushed over it, exactly as in the second
monograph, so that the repository carries the real `LICENSE` from its first
commit rather than a generated one.

**What is published is the research, not the book.** Two commits, fifty-seven
files: the design specification, the seven research briefs, the ledger, the
research log, the fourteen primary documents with their checksums, and the
build scaffold with the written front matter. There is **no tag and no
release**, because there is no book to release and the DOI is not yet live. The
guard in `build.sh` refuses to build while the back matter holds a placeholder,
so the repository cannot accidentally present itself as a finished manuscript.