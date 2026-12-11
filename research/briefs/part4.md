# Part IV — The World Survey (7 chapters)

**What this part must establish.** The owner's third pillar: *which countries
are regulating AI, to what degree, and how much access is being taken away from
the public.* Not a list — a measurement.

## The survey design

Each jurisdiction is scored on two axes and six layers.

**Degree of regulation** (a single ordered scale, with the instrument named):

0 no AI-specific instrument · 1 non-binding strategy or framework ·
2 binding duties inside existing law · 3 binding statute with obligations ·
4 binding statute with enforcement powers and thresholds ·
5 binding statute reaching model release itself.

**Access removed** — the six-layer tuple of §7 of the design spec: weights,
compute, service, information, derivatives, research. Scored 0–5 per layer.

**Jurisdiction set.** The G20, plus the jurisdictions that actually regulate
models rather than applications: Singapore, Switzerland, Israel, the UAE,
Taiwan, Hong Kong. The owner may narrow this; the brief proposes the wider set
because the six-layer scoring is cheap once the rule set exists.

**Volume measure.** Stanford AI Index 2026 ch. 8 (with Digital Policy Alert):
AI-related bills passed into law, 2016–2025 — the United States 25, South Korea
17, Japan, France and Italy 9–10 each, Russia and Saudi Arabia few or none.
This is the *count* of instruments; it is not the same as the *degree* of
constraint, and the part must say so.

## Primary sources

The rule set built in Part III, plus each jurisdiction's own official source,
plus the AI Index for the volume series. Verify the AI Index figures against
the PDF chapter, not against a summary.

## Figures

- `fig_world_map` — degree of regulation by jurisdiction, computed.
- `fig_access_loss` — the six-tuple for each jurisdiction, as a stacked bar.
- `fig_bill_volume` — the AI Index series, computed from the published data.
- `fig_layer_gap` — mean access removed per layer, EU vs US federal vs US states
  vs rest of world. This is the figure that carries the survey's finding.
