# Writing brief — The Verifiability Gap

This file is the short form of `research/HOUSE_STYLE.md`. Read `research/HOUSE_STYLE.md`
in full before writing anything; it is binding. Read `research/IDENTIFIERS.md`
in full; it lists the only identifiers a chapter may cite. Read
`research/exposition.md` for your own chapter's seed notes and read the
chapter's entry in `research/outline.md`.

## The deliverable

One LaTeX file per chapter, `source/chapters/chNN.tex`, with `NN` the
two-digit chapter number. The file:

- begins with `\chapter{Title}` on its own line, and `\label{ch:NN}`
  immediately after it;
- carries the `\part{...}` command **only** if it is the first chapter of a
  part (chapters 1, 7, 13, 20, 27, 33, 40), and carries it **before** the
  `\chapter{}` command;
- is between 1,700 and 2,100 words of prose, not counting equations, tables
  and figure captions;
- ends with a `keytakeaways` block or a `commonmyths` block (or both).

Everything is plain LaTeX. No Markdown, no code fences around the file
content, no commentary outside the LaTeX.

## The argument of the book

The coming global regulation of AI is more likely to benefit closed-weight
labs, at the expense of open-weight ones, because the law must gate what it
cannot recall. A hosted model is revocable, so a regulator supervises it
after release. A released weight is not, so the law reaches forward and gates
the publication. The deeper claim: the law gates the one artefact whose
claims can be checked and leaves the unverifiable one as a matter of trust,
and the remedy is a verifiability duty, not a duty to publish weights.

## Hard rules

1. **The claim is about verifiability and auditability.** Never write that
   closed models are unsafe. Never write that open weights are safe. Write
   that a safety claim nobody outside the provider can check has not been
   established.
2. **Never print an identifier that is not in `research/IDENTIFIERS.md`.**
   If a chapter needs an identifier that is not there, mark it
   `**UNVERIFIED**` in the text and move on. Do not guess a number, a date,
   a section number, or a DOI.
3. **Every quotation must be verbatim** from the list in
   `research/IDENTIFIERS.md` or from the seed notes in
   `research/exposition.md`. Do not construct a quotation. Do not quote
   something that is not quoted in those files. When you quote, quote
   exactly, including the punctuation inside the quotation marks.
4. **Facts are current as of 13 December 2026.** Date-stamp anything that
   moves.
5. **Do not mention** any AI system, model, or tool by the name of the
   product that ships it.
6. **Do not write** "obviously", "clearly", or "it is easy to see".
7. **Do not reference another chapter with `\ref{}`** unless the label is
   given to you in your brief. Every `\ref{}` must resolve. Chapter labels
   are `ch:01` through `ch:44`; use only ones you are told.
8. **Do not** write production notes about how the book was built. No tool
   names, no pipeline, no "in this repository" unless the brief says so.
9. **Do not** print the SAFE AI Act's penalty schedule, thresholds or
   effective dates; the `10^{26}` FLOPs figure is not to be printed
   anywhere. The EU's `10^{25}` threshold is verified and may be printed.
10. **Do not** name an unverified work. Where an argument is standard in the
    literature, attribute it to the verified work that carries it.

## LaTeX you may use

Read `source/preamble.tex`. Available macros: `\code{}`, `\RR`, `\QQ`,
`\ZZ`, `\NN`, `\FF`, `\CC`, `\norm{}`, `\Tr`, `\tr`, `\dd`,
`\eps`, `\pp`, `\Prob`, `\Adv`, `\negl`, `\idx{}`, `\figref{}`,
`\tabref{}`, `\qedsym`, `\setminusop`, `\tboxplus`, `\xorop`.

**Not available:** `\square`, `\mathbb` (except `\RR `\QQ `\ZZ `\NN `\FF `\CC`),
`\Re`, `\oplus`, `\setminus`, `\boxplus`, `amssymb`. Use
`\operatorname{Tr}`, `\mathbf{1}`, `\qedsym`.

Environments: `takeaway`, `mythbox`, `deeper`, `seamnote`, `notice`,
`theorem`, `proof`, `keytakeaways`, `commonmyths`, `codeblock`,
`itemize`, `enumerate`, `description`, `table`, `figure`.

Do not use `\begin{table}` with more than four columns. Prefer the
pattern:

    \begin{table}[H]
    \centering
    \caption{CAPTION}
    \label{tab:NAME}
    \begin{tabularx}{\textwidth}{@{}l P{3.0in}@{}}
    \toprule
    HEAD & HEAD \\
    \midrule
    a & b \\
    \bottomrule
    \end{tabularx}
    \end{table}

Set `\hyphenpenalty=10000` inside table cells.

## Figures

A figure is placed exactly like this, with the caption and the label you are
given:

    \begin{figure}[H]
    \centering
    \includegraphics[width=\textwidth]{../figures/fig_NAME.pdf}
    \caption{CAPTION TEXT}
    \label{fig:NAME}
    \end{figure}

Only use a figure name your brief gives you. Never invent one. A chapter
without a figure is acceptable; a chapter with a figure that does not exist
is not.

## The register

Third person, present tense, indicative. Concrete nouns over abstract ones.
The quotation over the paraphrase. Every term defined at first use. The
reader is a competent engineer, a policy analyst or a graduate student, not
a lawyer and not an AI-regulation specialist. Where the evidence does not
settle a question, say so in the text.

Do not write a chapter that is a list of facts with no argument. Each chapter
has one claim, the claim is stated early, and the evidence is brought to
it.
