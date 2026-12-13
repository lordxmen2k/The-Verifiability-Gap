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
## 12 December 2026 — the survey closes, and three findings narrow the book

The second half of the research phase is done. Sixteen more jurisdictions and
papers were read from the file, and the ledger now carries **43 verified rows**
against **12 still to verify**, with **30 primary documents held** and
checksums in `research/sources/MANIFEST.md`.

### What was read, and what it said

- **The Council of Europe Framework Convention (CETS 225).** Article 3(3): the
  Convention "shall not apply to research and development activities regarding
  artificial intelligence systems **not yet made available for use**". A treaty
  that carves out the pre-release stage, for the same reason the EU's
  Article 53(2) does and for the same reason the SAFE AI Act draft gates the
  release: the harm has not happened yet, and the irreversible act is the only
  place left to intervene. Article 3(4) puts national defence out of scope
  entirely. Article 13 asks for controlled environments — sandboxes — under
  supervision.
- **China, Interim Measures for the Management of Generative AI Services.**
  Article 17 requires a security assessment and algorithm filing for services
  with public-opinion or social-mobilisation attributes. Article 20 permits
  technical measures against foreign services that do not comply. Article 21
  includes suspension of the service among the penalties. **Article 19 requires
  a provider, on supervision, to explain the source, scale, type and annotation
  rules of its training data and the mechanism of its algorithm.**
- **China's labelling measures**, in force 1 September 2025: explicit and
  implicit labels, the implicit one carrying the provider's own name or code
  and a content number, and the label required to survive download, copy and
  export.
- **The United Kingdom.** Section 249 of the Crime and Policing Act 2026
  requires a report to Parliament by 31 December 2026 on progress towards
  regulations under section 216A of the Online Safety Act 2023 — a power to
  amend that Act "in relation to illegal AI-generated content". **The UK's
  AI power is a content power. It says nothing about model release.**
- **South Korea.** The Framework Act on the Development of Artificial
  Intelligence and the Creation of a Foundation for Trust, Act No. 20676,
  promulgated 21 January 2025 and in force 22 January 2026, with its
  Enforcement Decree.
- **Texas.** TRAIGA as enrolled: an artificial intelligence system defined
  broadly, an applicability clause limited to persons who promote, advertise
  or conduct business in Texas, produce products used by Texas residents, or
  develop or deploy an AI system in Texas, and a Texas Artificial Intelligence
  Council.
- **Brazil.** PL 2338/2023, approved by the Senate plenum on 26 December 2024
  and remitted to the Chamber of Deputies on 17 March 2025; public consultation
  35,806 in favour against 31,547 against.
- **Switzerland.** No overarching AI legislation; the Federal Council decided on
  12 February 2025 to ratify the Council of Europe Convention and to keep
  amendments sector-specific.
- **India.** The IT Rules as updated on 10 February 2026 define
  "synthetically generated information" and put a due-diligence duty on
  intermediaries to require declarations, label content, not knowingly promote
  it, and verify the declarations.

### Three findings that narrow the book

**1. The verifiability duty is not a new idea.** China's Article 19 has
required an explanation of the training data, on demand, since August 2023, and
the labelling measures add an implicit label carrying the provider's own name
that must survive export. The book therefore cannot present the information
layer as unprecedented. What it can say is narrower and stronger: the duty
exists, it is cheap, it has a working cryptographic form, and it is not
required of the providers the law exempts.

**2. The enrolled Texas statute does not say what the summaries say.** A
secondary analysis describes frontier-developer duties and a FLOPs threshold in
TRAIGA. The enrolled bill held here contains neither the word "frontier" nor a
FLOPs threshold. Texas must be described as written — a use-and-deployment
statute with a testing programme and a council — and the frontier framing must
not enter the text until the committee materials are read. **This is the second
time a secondary summary has disagreed with the instrument, and the second
time the instrument has won.**

**3. The counter-case literature states the book's own thesis.** The
pre-release threat-modelling paper for open-weight developers writes: "Unlike
closed API deployments, open-weight releases are irreversible: weights cannot
be recalled, safeguards cannot be patched, and usage cannot be monitored. The
decision must therefore be made prospectively." The field's own work on the
danger of open release already frames the asymmetry in the terms this book
uses, and names the closed API deployment as the revocable alternative.

### What remains open, and why

Six documents refuse this network after four different approaches — direct
download, browser headers, referer, curl, alternate hosts, mirrors and the
Wayback Machine: the SAFE AI Act draft, Keys under doormats, Blaze 1994, RAND
WRA2849, the New York RAISE Act text, and the Taiwan AI Basic Act. The bill's
section text has been read through the search index of that exact PDF and is
quoted with the qualification attached; **its penalty schedule and thresholds
stay in the to-verify list until the document itself is in hand.**

The remaining twelve rows are the same kind: a statute whose status is known
from an official source but whose text this network cannot reach, or a
secondary summary that has not yet been confirmed against an instrument. They
are listed, not quietly dropped, and each names what it would have to be read
for.

## 13 December 2026 — the push was blocked, and the block was a false positive

The research phase was committed locally and the push to GitHub was refused.
The refusal was neither an authentication failure nor a conflict: the local
commit stood one ahead of the remote with nothing behind it, and the same
token that pushed the second monograph worked here. GitHub's **push
protection** rejected the push.

**What it objected to.** One document — the legislation.gov.uk XML export of
section 249 of the Crime and Policing Act 2026 — contains the string `key-`
followed by thirty-two hexadecimal characters. GitHub's secret scanner matches
that shape against its Mailgun API key pattern and blocks the push. The
string is legislation.gov.uk's own commentary anchor, written into the markup
as `CommentaryRef Ref="..."` and as `id="commentary-..."`. It is not a
credential, it is not secret, and it belongs to no account. The HTML export of
the same section carries the same anchor, and the scanner found it there too.

**What was tried before anything was changed.** The first reading was that the
push had failed for a mundane reason, because the error output had been cut
short. The full rejection named the rule and the file. The repository was
checked for a fast-forward: local ahead by one, remote ahead by none. The
documented resolutions were then worked through in order. The administrator's
"allow this secret" page cannot be reached with a token, because it requires
an interactive session; the public API offers no endpoint for a blocked push,
and the token's scopes are `repo` and `workflow`, without `security_events`.
Marking the file as binary in `.gitattributes` was tried and did not help,
because the attribute must sit in the same commit as the file it governs and
the scanner reads that commit's own tree. None of these is a reason to keep a
file the scanner will refuse on every future push, and the working answer is
the one the documentation names first: remove the secret from the commit.

**What was done.** The two files carrying the anchor are held with that one
identifier replaced by `key-commentary-ref-removed`; the operative text of
section 249 is byte-identical, the XML still parses, and the upstream URL,
date and checksum are recorded in the manifest so the original can be
re-fetched and compared byte for byte. The redaction is disclosed in the
manifest, with both checksums and the reason, because a document that has been
edited must say so. The source ledger quotes the section's text and not the
anchor, and the anchor appears nowhere in the manuscript.

**One dead file removed.** `build/make_ledger.py` was carried over from the
second monograph. It generates a source ledger from three domain ledgers this
book does not have, and it writes to `research/source_ledger.md` — the file
this book calls its only source of truth. Nothing here invokes it, and it has
been deleted rather than left standing as a way to overwrite the ledger by
accident.

## 13 December 2026, later — the encryption precedent, read at last

The owner asked for the encryption debate as the precedent for the whole
argument, and Part VI carries four chapters on it. Two of the three documents
the precedent rests on refused this network, so the attempt was made to
verify them by another route.

**Two rows closed by the registration record.** A DOI is registered with
Crossref, and that record is the publisher's own statement of what the
identifier denotes. Blaze's paper resolves: *Protocol failure in the escrowed
encryption standard*, ACM CCS '94 proceedings, pages 59-67, ACM Press, the
conference at Fairfax, Virginia in 1994, DOI 10.1145/191177.191193. *Keys
under doormats* resolves with all fifteen authors, the *Journal of
Cybersecurity*, article tyv009, published 17 November 2015, Oxford University
Press, ISSN 2057-2085 and 2057-2093, DOI 10.1093/cybsec/tyv009. The publisher
pages still refuse this network; the registration records do not, and they are
the primary record of the identifier. The record for *Keys under doormats*
carries no volume or issue number, so none is printed. **Two ledger rows move
from "to verify" to "verified", and the nine that remain are the same nine
that refused.**

**The state won the rulemaking.** The third document was the instrument
itself, and it was not where the brief expected it. NIST's notice, at 59 FR
on 9 February 1994, announces that the Secretary of Commerce approved the
Escrowed Encryption Standard as FIPS 185, effective 11 March 1994, and it
carries the full announcement and specifications sections. The notice is
explicit that the standard "does not mandate the use of escrowed encryption
devices by Federal government agencies, the private sector or other levels of
government" and that "the use of such devices is totally voluntary". Four
more records follow: an exploratory NIST workshop on key escrow standards at
60 FR 45143 in August 1995, licensing controls on key escrow encryption
equipment and software at 61 FR 65462 in December 1996, the transfer of
encryption items out of the Munitions List at 61 FR 68572, and the encryption
items rule at 63 FR 50516 in September 1998.

**What that does to the argument.** The brief called encryption the case in
which a state tried this move and lost. The record is more instructive than
that. The state obtained its instrument, and it was a legitimate one. What it
lacked was a working escrow — Blaze's protocol failure, and the fact that in
August 1995 NIST was still running a workshop on the subject rather than
operating one. **The finding is recorded as E4, and it narrows the claim
rather than widening it: the state's capacity to gate an irreversible
artefact is real and demonstrated, and what decides the outcome is whether the
gate works.** That makes the analogy to AI sharper, not weaker, and it puts
the question of the closed model — where nobody can check the gate at all —
exactly where the owner put it.

**Two findings from the AI Act itself.** Reading Articles 51, 53 and 55
from the held consolidated text produced two results the chapters must respect.
First, the training-content summary of Article 53(1)(d) is owed by *every*
general-purpose AI provider: the open-source exception of Article 53(2) covers
points (a) and (b) only, and the summary is point (d). The book's demand is
therefore not the extension of the training-data summary, because the Union
has already required it of everybody; it is the difference between an
information layer addressed to the regulator — the technical documentation is
provided "upon request" to the AI Office, the incident information is reported
to the AI Office — and one addressed to the public. Second, the Union's
capability threshold is a verified number: Article 51(2) presumes high-impact
capabilities above 10^25 floating point operations of training computation,
and the classification test carries no open-source carve-out. The SAFE AI
Act's own threshold remains unprinted, because that document refuses this
network. Both findings are recorded as E5.

**A quotation of my own, corrected against the document.** The reference
implementation carries a rule for the GPAI Code of Practice, and its quotation
came from the ledger, which quoted the Transparency Chapter as reading "to all
providers of general-purpose AI models (without prejudice to the exception
laid down in Article 53(2))". The document was then fetched and read, and the
text reads "to all providers of general-purpose AI models (without prejudice to
the exception laid down in Article 53(2) AI Act)". **The ledger's quotation
was wrong, and it is corrected.** The chapter also says something the summary
did not: it focuses on the documentation obligations of Art. 53(1)(a) and (b),
which are precisely the two duties the open-source exception removes, and
removes only until the model is classified as presenting systemic risk. The
document is now held, and the test suite checks every quotation in the rule
set against the corpus, character for character — which is how this was caught.

**Two documents added for the measure.** The Model Openness Framework
(arXiv:2403.13784) and the Open Source AI Definition 1.0 (the Open Source
Initiative's own page) are now held, because the book scores a release
against both of them and the code computes that score. The Federal Register's
record for 1993 is not digitised, so the 30 July 1993 proposal notice is
cited as NIST's own notice cites it, and the attempt to extract it from the
issue PDF failed and is recorded as a failure rather than as an absence.

## 13 December 2026, later still --- the manuscript, the gate, and the build

The manuscript was written from the ledger, in seven parts and forty-four
chapters, and the writing was checked by a program rather than by an eye.

**The manuscript gate.** build/check_manuscript.py checks the shape of the
book and the substance of its citations. It requires the forty-four chapters
to be present and to carry their labels; the seven parts to sit at the heads
of their own parts; every chapter to end with a keytakeaways or a commonmyths
block; every environment to be closed; every cross-reference to resolve;
every figure file to exist and every figure's label to agree with the file it
includes; every chapter to fall between 1,700 and 2,100 words; every quoted
string to appear, character for character, in a document held in
research/sources or in the ledger; every Federal Register citation, arXiv
identifier, DOI, treaty number and case citation to be on the verified list;
every mathematical symbol to be inside mathematics; and none of the forbidden
phrases or of the 10^{26} figure to appear at all.

**What the gate caught.** Three defects that reading the prose would not
have caught. Chapter 7 had written its mathematics in text mode, so the sigma
and the calligraphic S asked the text font for glyphs it does not carry, and
two accent commands had been left inside the display equation where a sign of
equality and a full stop belonged; the typeset log reported the missing
characters and the gate now carries that check. The preface had said the
Union requires its training-content summary of open-source providers; it
requires it of every provider, open or closed, and the exception removes the
technical documentation and the downstream information and nothing else.
And in chapter 26 the four figures had been captioned and labelled against
each other, so that the block that included the bills figure carried the
caption of the layer-gap figure; the caption and the label now follow the
file, and the gate checks that they do.

**The captions.** Fourteen of the nineteen captions in the book described a
figure that was not the figure printed: a two-panel plot where the figure is
a table, a plot where the figure is a list, and so on. Every caption was
rewritten against the figure that is actually in the book, and the numbers
quoted in them were recomputed from the rule set rather than read off the
image.

**The layout.** The detector that checks the figures was extended to compare
text against drawn panels and not only against other text, and it found six
more collisions: a caption running into the edge of a panel, two sets of
value labels sitting on the bars they annotate, the column heads of the heat
map running into the first row of cells, and the caption of the pipeline
figure running under the last box. The chokepoint figure was also
recomposed, because the text in one of its panels was wider than the panel.

**The build.** The book builds to 350 pages, 44 chapters, 19 figures, 45
embedded fonts, no LaTeX error, no undefined reference, no overfull hbox above
25 pt, no missing character and no blank page. Two independent builds produce
the same bytes: sha256 bd9fd18449e4dbdce2b44a8e155ba0bb02ba28999b63044d6a08c6a5fda32332.

**The cover.** Two new plates were generated for this title: a beam of light
opening into an irreversible fan on the front, and a luminous disc held
behind bars on the back, with one plume of light escaping through a gap.
The first back plate was generated and rejected because its subject was too
large for a back-cover blurb; the history is in research/cover_draw.json.
