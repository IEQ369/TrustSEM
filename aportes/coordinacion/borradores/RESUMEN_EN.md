# Challenge 3.19 "Know when to stop" — Final summary (EN)

## 1. Problem
Estimate the carbide area fraction (0–1) of a 1024×1024 SEM crop, and return a risk value and an `accept` flag.
Data: 12 regions (4 per specimen) x 3 specimens (`AsCast`, `Q980_0h_WC`, `Q980_9h_AC`); labels are approximate
masks (WEKA pixel classifier + expert correction). True fractions differ strongly by specimen (≈45 %, ≈32 %,
≈22 %). Views: `bse_low` (base), `bse_high` (≈25x cost), `se_low`, `se_high`. Metric: mean absolute error in
percentage points (pp), lower is better.

## 2. Method B (primary)
Pixel-wise random forest over multiscale intensity features (Gaussians, gradient, Hessian), each normalized
by the within-image range; pixels sampled from the training specimens; the fraction is the mean of pixel
predictions; risk = forest ambiguity (uncertainty). Implementation frozen as `trabajo-3.19/candidatos/claude_code_r2.py`
(sha256 `7723b0c2…`), `EXTRA=0`, seed 12345, pixel threshold 0.5. The within-image range normalization was the
decisive ingredient; without it the forest just reproduces the training specimen prior. [verified]

## 3. Protocol
- Internal harness (training only): train on 1 specimen, validate on another, rotating the 3 specimens;
  24 evaluations per run = 12 regions x 2 folds (n = 8 rows per specimen in `resumen.json`). [verified]
- Controls printed by each run: training_mean 15.36 · always_low 15.67 · always_high 14.41 · random ≈ 14.41–14.43 pp. [verified]
- Budget: max 5 internal runs per candidate, logged in `intentos.log`; B declared exactly 5. [verified]
- Preregistered entry rule for the external run (`PREREGISTRO-MIMO.md`): MAE ≤ 12.5 pp and better than B in
  ≥ 2 of 3 specimens. One unsupervised candidate (per-image GMM; B picks the group) barely meets it: 12.01 pp
  (seeds 12.02–12.22), 19.4 / 10.4 / 6.2 pp per specimen. It enters as secondary. [verified]
- Frozen external protocol (`CONGELADO.md`, pending coordinator OK): one pass each of the training-mean
  constant, B `bse_low` (PRIMARY) and B `bse_high` (secondary, 25x). No acceptance gate (all refuted vs random);
  `accept=True` fixed, risk reported; wrong-stop rate at 5 pp tolerance. [verified]

## 4. Results (internal)
| Method / variant | MAE all (pp) | AsCast | Q980_0h_WC | Q980_9h_AC | cov. | cost |
| --- | --- | --- | --- | --- | --- | --- |
| training_mean (control) | 15.36 | — | — | — | — | — |
| always_low / always_high / random | 15.67 / 14.41 / ≈14.4 | — | — | — | — | — |
| **B `bse_low` (primary)** | **13.96** | 15.95 | 10.53 | 15.41 | 1.00 | 0.42 M |
| B `bse_low`, 4 seeds | 14.00 ± 0.07 (13.92–14.09) | — | — | — | 1.00 | 0.42 M |
| B `bse_high` (25x cost) | 13.20 | 17.24 | 9.26 | 13.10 | 1.00 | 10.49 M |
| B + mean 50/50 | 14.66 | — | — | — | 1.00 | — |
| B with SE+BSE features | 14.81 | 20.39 | 9.90 | 14.14 | 1.00 | 0.84 M |
| B + EM prevalence correction | 17.46 | 25.40 | 11.59 | 15.39 | 1.00 | 0.42 M |
| E (image–mean mix + gate) | 12.79 | 14.76 | 11.13 | 12.49 | 0.17 | 10.0 M |
| A (Otsu + risk gate) | 14.38 | — | — | — | 0.08 | 10.4 M |
| C (shrinkage to mean) | 15.46 | — | — | — | 0.00 | 0.42 M |
| D (ridge risk model) | 15.69 | — | — | — | 1.00 | 1.8 M |

Supporting measurements (verified): B `bse_low` beats the fold constant in 14/24 rows (`bse_high`: 18/24);
within-specimen correlation with the true fraction is ≈0.2–0.23 for `bse_low` and 0.60 for `bse_high`;
B departs from its training-specimen constant by only 3.2 pp on average. Pixel IoU of B: intra-specimen 0.69
(7.2 pp error) vs cross-specimen 0.59 (14.0 pp) — with `bse_high` 0.73 (5.5) vs 0.62 (13.2). Wrong-stop rate
(5 pp tolerance): B `bse_low` 0.875, B `bse_high` 0.708, E 0.125 (at 0.17 coverage; accepted-rows MAE 18.32).

External results: MAE constant [EXTERNO] · MAE B `bse_low` [EXTERNO] · MAE B `bse_high` [EXTERNO] ·
per-specimen [EXTERNO] · wrong-stop rates [EXTERNO] · coverage [EXTERNO].

## 5. Negative results (refuted; do not repeat)
- Global thresholds (Otsu and variants) do not beat the training mean; SE views are far worse
  (22.9–30.8 pp with thresholds). [verified]
- Risk from threshold stability / Otsu-vs-fitted disagreement / noise / contrast: Spearman −0.34 to +0.24;
  ridge risk models do not work either (D, 15.69 pp, 13 runs over the 5-run budget). [verified]
- Acceptance gates: R3 reached 13.44 pp at ≈16x cost, indistinguishable from random upgrades at the same cost
  (13.51 ± 0.21). No gate survived. [verified]
- More data from other microscope conditions: 14.53–15.01 pp (worse than 13.96). Mixing B with the training
  mean: 14.66. SE+BSE concatenated features: 14.81 (preregistered refutation threshold 13.5). EM prevalence
  correction: 17.46; prior correction by EM: 22.4 pp. [verified]
- Forest ambiguity as a gate for selectively buying `bse_high`: 13.24 vs 13.52 for random selection at the
  same cost — small, exploratory (Spearman +0.30), not adopted. [verified]

## 6. Limits
- The external evaluation is NOT independent: the internal harness rotated all 3 specimens, so their labels
  already influenced the choice of B and every lesson above. It is a non-independent confirmation; n effective = 3,
  no significance testing is possible. [verified, declared in `CONGELADO.md`]
- The external run has not been executed yet (pending OK) → all [EXTERNO] fields are blank. [verified]
- Labels are approximate (WEKA + expert correction); one extreme-fraction region dominates the MAE (34–51 pp
  error in all methods). Differences of ~0.5 pp are within seed noise (≈0.07 pp) and unmeasured region variance.
  [verified / unknown respectively]
- The sign flip of the bias across specimens is mostly arithmetic of leaving one specimen out (a constant
  predictor already gives −17.9 / +1.4 / +16.5 pp); image-level signal at `bse_low` is weak. [verified]
- Unknown: whether B+E combine, whether any texture/morphology feature reduces cross-specimen drift, and the
  true external performance.

## 7. Credits and AI tools
- AI tools used in the challenge (as assigned in `PROMPTAZO.md`): Claude Code (Anthropic; coordinator,
  candidate E, harness audits) · MiMo Pro `xiaomi-token-plan-sgp/mimo-v2.6-pro` (Xiaomi; candidate B = method B,
  B2 variants, and this summary) · GPT Astra 6.3 (candidates A/F) · Claude Fable 5.2 `anthropic/claude-fable-5-2`
  (candidate C, scientific review) · Nemotron 3 Ultra `nvidia/nvidia/nemotron-3-ultra-550b-a55b` (candidate D,
  diagnostics) · Gemini 4 Hydrogen (candidate G) · DeepSeek V4 Pro (candidate H).
- Software stack: Python, numpy, scipy, scikit-learn (no scikit-image, no PyTorch).
