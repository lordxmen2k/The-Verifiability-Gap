# Figures — the computed figure plan

Twenty-two figures, every one computed by `build/make_figures.py`. No
screenshots, no hand-drawn artefacts, and no number in any of them that is not
read from the verified ledger in `research/`, computed from the rule set in
`code/access_ledger.py`, or computed from values that are stated on the figure
itself. The canvas is 4.6 inches wide, which is the text measure at this trim,
and each figure is included at `\textwidth` with no scaling.

- **fig_openness_ladder** (Part I) — the three openness tests side by side, and
  where they disagree
- **fig_duty_levels** (Part I) — the four levels of regulatory force, and which
  jurisdiction sits where
- **fig_access_layers** (Part I) — the six layers and the scale, with the mean
  control over each layer computed from the rule set
- **fig_revocability** (Part II) — a capability over time under a regulator's
  control, and a weight release over the same interval
- **fig_control_point** (Part II) — the chain from training to user, and the
  four points at which a law can attach
- **fig_chokepoint** (Part II) — the two mirror cases: crypto gated custody, AI
  gates publication
- **fig_duty_matrix** (Part III) — jurisdiction by the six access layers, as a
  heat map computed from the rule set. The book's central figure
- **fig_instrument_tree** (Part III) — the binding instruments, and where each
  one attaches
- **fig_world_map** (Part IV) — degree of regulation by jurisdiction
- **fig_access_loss** (Part IV) — the six-tuple for each jurisdiction
- **fig_bill_volume** (Part IV) — the AI Index series on bills passed
- **fig_layer_gap** (Part IV) — mean control per layer, four groups compared
- **fig_transparency_index** (Part I — Part V) — the Foundation Model
  Transparency Index series
- **fig_openness_index** (Part V) — where the openness scores fall
- **fig_comparison_contract** (Part V) — what a comparison must state to mean
  anything, and what a stale one omits
- **fig_compliance_cost** (Part V) — the modelled cost of a compliance stack
  by publisher size, with the assumptions on the figure
- **fig_encryption_arc** (Part VI) — the 1993 to 1998 arc, from dated
  instruments
- **fig_verifiability_tradeoff** (Part VI) — the two risks, against the
  capacity to verify each
- **fig_verifiability_duty** (Part VII) — the five elements of the duty, and
  what each of them does not require
- **fig_pipeline** (Part VII) — the reference implementation end to end
- **fig_rule_set** (Part VII) — the shape of the rule set: jurisdictions by
  instrument, and by moment
- **fig_gap_summary** (Part VII) — the three computed numbers, by jurisdiction

## Figures that are not made, and why

The brief for Part V asked for a capability comparison between open and closed
models, computed from published benchmark values with a date against each. No
such series is verified in the ledger, and a figure built on values that were
not read would be a figure of nothing. The chapter instead carries
**fig_comparison_contract**, which states what such a comparison must contain,
and the ledger names the series as to verify.

The brief for Part V also asked for an openness figure from the per-model
scores of the Openness Index. Only the range is verified, so the figure shows
the range: most models between two and sixteen out of a hundred, the two
models that scored any points at all for pre-training data transparency, and
the category in which every other model scores zero.
