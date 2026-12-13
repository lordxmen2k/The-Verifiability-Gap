# House style for "The Verifiability Gap"

This file is the brief for every chapter of this book. Read it before writing.

## What the book is

A monograph on the coming global regulation of artificial intelligence, and
on the question the title asks: is that regulation more likely to benefit
open-weight developers or closed-weight developers, at the expense of the
other? The author is Gerald Enrique Nelson Mc Kenzie; the imprint is Tico
Internet LLC; the edition is 2026 First Edition; the licence is Apache
License 2.0.

The answer the book gives: the closed-weight labs, because the law must gate
what it cannot recall. A hosted model is revocable, so a regulator can
supervise it after release. A released weight is not, so the law reaches
forward and gates the publication. Every regime in the survey follows that
asymmetry.

## The scope, stated precisely, and never overstated

The book's claim is about **verifiability and auditability**, not about the
unsafety of closed models. A closed model may be perfectly well behaved.
The claim is that a safety claim which nobody outside the provider can check
has not been established. Write it that way every time. Never write that
closed models are unsafe, and never write that open weights are safe.

The claim is also not that any jurisdiction has set out to favour the labs.
It is that the instruments follow the artefact, and the artefact decides.

The national security argument runs **both ways, at full strength**. Part VI
must state the case for restriction as a person who believes it would state
it, and must then say where that case is strongest and where it is weakest.

## The register

Real mathematics inline where it earns its place, explained from first
principles. The reader is a competent engineer, a policy analyst or a
graduate student; not a specialist in AI regulation, and not a lawyer.
Every term is defined when it is used. Never assume the reader knows what
the systemic-risk classification is, what a duty stack is, what the Open
Source AI Definition says, what an irreversibility coefficient is, or why a
regulator cannot act on an artefact it cannot reach.

Write in the third person, in the present tense, and in the indicative.
Prefer the concrete noun to the abstract one. Prefer the quotation to the
paraphrase. Where the evidence does not settle a question, say so in the
text and do not smooth it over.

Length: **1,700 to 2,100 words** per chapter, not counting the equations and
the tables. That is roughly seven and a half pages at this trim.

## LaTeX: what is available

The preamble is `source/preamble.tex`. Read it. The macros you may use are
defined there. The important ones:

    \code{...}        text in the code face, breaking anywhere
    \RR \QQ \ZZ \NN \FF \CC      the usual number fields
    \norm{...}        double bars
    \Tr \tr \dd \eps \pp
    \Prob \Adv \negl \idx{...}
    \figref{...} \tabref{...}
    \qedsym           the end-of-proof square (use it in a proof)
    \setminusop \tboxplus \xorop

Do NOT use `\square`: the mathematics font does not carry it. Do NOT use
`\mathbb` for anything but the letters above. Do NOT use `amssymb`. Do NOT
use `\Re`, `\oplus`, `\setminus` or `\boxplus` in an equation: the
mathematics font does not carry them. Use `\operatorname{Tr}`, `\qedsym`,
`\tboxplus`, `\setminusop`, `\mathbf{1}` and `\two`.

Environments available: `takeaway`, `mythbox`, `deeper`, `seamnote`,
`notice`, `theorem`, `proof`, `keytakeaways`, `commonmyths`,
`codeblock`, `itemize`, `enumerate`, `description`, `table`, `figure`.

## Chapter files

One file per chapter: `source/chapters/chNN.tex`, where NN is the two-digit
number in the outline. The file begins with `\chapter{Title}` followed
immediately by `\label{ch:NN}`. The `\part{...}` command goes in the FIRST
chapter file of each part and nowhere else.

A chapter ends with either a `keytakeaways` block or a `commonmyths` block.
Use `keytakeaways` for a chapter that teaches something, and `commonmyths`
for a chapter that corrects something. A chapter that both teaches and
corrects may carry both.

## Figures and tables

Figures are supplied by the build. To place one, use exactly this form, with
the caption text given to you:

    \begin{figure}[H]
    \centering
    \includegraphics[width=\textwidth]{../figures/fig_NAME.pdf}
    \caption{CAPTION TEXT}
    \label{fig:NAME}
    \end{figure}

Only use figure names that are given to you in your brief. Never invent a
figure name.

For a table, use the pattern below and keep the column count small. Use `P`
columns (a ragged-right prose column) so that narrow columns do not break
words, and set `\hyphenpenalty=10000` inside every cell.

    \begin{table}[H]
    \centering
    \caption{CAPTION TEXT}
    \label{tab:NAME}
    \begin{tabularx}{\textwidth}{@{}l P{3.0in}@{}}
    \toprule
    HEAD & HEAD \\
    \midrule
    a & b \\
    \bottomrule
    \end{tabularx}
    \end{table}

If a table has more than four columns, it will not fit. Use two or three.

## Citations

Cite by identifier in the running text, for example "90 FR 4544" or
"arXiv:2508.03153". Never write a citation you have not verified. The
verified identifiers are in `research/IDENTIFIERS.md`, and each one is
traced to a primary record in `research/source_ledger.md`. If you need an
identifier that is not in the list, mark it **UNVERIFIED** in the text and
move on; do not guess a number, a date, or a DOI.

Facts are current as of 13 December 2026. Date-stamp anything that moves.

## The corrections below are verified. Do not write the superseded version.

1. **The BIS model-weights export control is gone.** The Framework for
   Artificial Intelligence Diffusion, 90 FR 4544 (15 January 2025), placed
   controls on the weights of closed frontier models at 10^26 FLOPs. The
   interim final rule at 91 FR 74970 (effective 19 November 2026) revoked
   them, removed ECCN 4E091 from the Commerce Control List and Red Flag 28
   from part 732, and recorded that "The AI Diffusion Rule has never been
   enforced". Write the revocation, never the control.
2. **AI Index 2026, chapter 1: the openness statistic runs the other way.**
   The chapter says over 90% of notable industry models were released
   **without training code** in 2025. It does not say that 90% were released
   with some openness.
3. **Texas TRAIGA, as enrolled, contains neither the word "frontier" nor a
   FLOPs threshold.** Describe it as a use-and-deployment statute with a
   testing programme and the Texas Artificial Intelligence Council.
4. **The verifiability duty is not unprecedented.** China's Interim
   Measures, Article 19, have required since August 2023 that a provider of
   generative AI services explain, on supervision, the source, scale, type
   and annotation rules of its training data and the mechanism of its
   algorithm, and give technical and data support. The claim this book
   makes is narrower: the duty exists, it is cheap, it has a working
   cryptographic form, and it is not required of the providers the law
   exempts.
5. **The state won the key-escrow rulemaking and lost the capability.** NIST
   recommended and the Secretary of Commerce approved the Escrowed
   Encryption Standard as FIPS 185, effective 11 March 1994. What failed
   was the escrow, not the instrument.
6. **Keys under doormats carries no volume or issue number** in its
   registration record. Cite it as "The Journal of Cybersecurity, article
   tyv009, 2015".
7. **The AI Action Plan's own words** are that open-weight models have
   "unique value for innovation because startups can use them flexibly
   without being dependent on a closed model provider", and that they serve
   businesses and governments with sensitive data "that they cannot send
   to closed model vendors". Quote them; do not paraphrase them into
   something stronger.

## Things not to do

- Do not write production notes about how the book was built. The reader is
  not interested.
- Do not mention any AI system, model, or tool by the name of the product
  that ships it.
- Do not say "obviously", "clearly", or "it is easy to see".
- Do not claim that open weights are safe, or that closed models are unsafe.
- Do not claim that the reference implementation is production-ready. It is
  written in interpreted Python so that it can be read against the standard
  line by line.
- Do not reference another chapter with `\ref` unless the label is given to
  you in your brief. Every `\ref` you write must resolve, or the build fails
  the undefined-reference check.
- Do not write the words "this chapter has not been written yet". You are
  writing the chapter.
- Do not print an identifier for a source that refused this network. The
  ledger names them; the book does not cite them.
