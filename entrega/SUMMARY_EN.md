# Know when to stop: what a cheap SEM view can and cannot tell you

**Challenge 3.19, Machine Learning for Microscopy Hackathon 3** · Code: https://github.com/IEQ369/TrustSEM

## Question and method
How large is the eutectic-carbide area fraction in high-chromium cast iron, and is a 25× more expensive view worth
buying? Data: 12 regions from 3 specimens, with approximate carbide masks. In back-scattered electron (BSE) images the
Cr-rich carbides look darker than the iron matrix (lower mean atomic number), but grey levels differ between regions.
A random forest classifies each pixel of the cheap BSE view from 14 multiscale features, each rank-normalized within
its image. **Policy: stop after the cheap view and accept.** We train on two specimens and test on the third; fixed in
writing, run once. It is **not independent**: development had already rotated all three specimens.

## Results (fraction error in percentage points, pp; cost is a proxy, dwell × pixels)

| Method (100% coverage) | AsCast | Q980 0h | Q980 9h | Mean | Cost |
|---|---|---|---|---|---|
| Constant (training mean) | 17.91 | 8.33 | 16.53 | 14.26 | 0.42 M |
| **Our forest, cheap view** | 14.85 | 4.53 | 16.07 | **11.82** | 0.42 M |
| Our forest, expensive view | 17.04 | 3.74 | 12.61 | 11.13 | 10.49 M |
| Unsupervised clustering (secondary) | 19.38 | 10.42 | 6.21 | 12.01 | 0.42 M |

Starter baselines (Otsu): always cheap 15.67, always expensive 14.41, random upgrade 14.43, quality gate 15.09,
with abstention 35.33 (accepts 4 of 12). The expensive view costs 25× more for 0.7 pp.

![Figure 1: error, cost and coverage](fig1_error_cost_coverage.png)
*Figure 1. A: held-out error against cost with the starter controls. B, C: internal tests; the grey band is random abstention.*

## Main finding: the number follows the training data more than the image
![Predicted against true carbide fraction](pred_vs_true.png)
*Figure 2. Predicted against true carbide fraction. A: held-out; B: internal; C: with non-rank features (not delivered).*

- Training on one specimen and testing on the others, predictions within a specimen vary only 0.2 times as much as
  the truth (B; 0.5 held-out, A). Held-out Pearson is −0.31 and only 3 of 12 regions are within 5 pp.
- **Why:** rank-normalizing inside each image also removes part of what separates a carbide-rich region from a poor
  one. Removing it makes predictions move, often the wrong way (error 14.0 → 19.1 pp).
- **Adding** non-rank features tracks regions better (C, one seed; over 4 seeds correlation 0.62 instead of 0.25,
  error 12.7) but makes AsCast worse (16.0 → 19.8), so it missed our adoption rule.
- Pixel overlap with the mask (IoU): 0.69 within a specimen, 0.59 across specimens.

<!-- pagebreak -->
## Extra views and confident errors
- **Helpful:** Q980 9h overview, Vilella etch: 14.3 → 9.2 pp. **Harmful:** AsCast overview, Nital etch: 10.0 → 14.5.
- **Confident error:** AsCast detail, Nital etch: predicted 27.6 %, true 62.0 %, risk no higher than the median.

## Can it know when to stop? Not with what we tested
- Rejecting the riskier half: cheap view 12.4 vs 14.0 pp at random (not distinguishable); expensive view 8.2 vs 13.2,
  but mostly by picking the **easy specimen**.
- Two signals looked real inside the internal bench: the ambiguity of model C and, later, the disagreement among the 120 trees (3 of 4 seeds, p < 0.05). Each was preregistered and tried on the same 24 images that played no part in choosing it (same specimens, 5 and 20 kV): gains 0.9 pp (**p = 0.22**) and −0.02 pp (**p = 0.53**). **Neither confirmed.** More than 45 signals were tried in total.
- Disagreement between views or models, perturbations, predicted shapes and edges, and a quality rule for buying the
  expensive view gave no stable signal.
- Nital images were taken at 0.3 µs dwell and Vilella at 0.5 µs: rejecting Nital gives 11.7 pp (p = 0.11), but etching
  and dwell are confounded.

- **The three decisions, implemented** (`claude_code_decide.py`, preregistered): accept if the image separates into two
  grey tones, otherwise buy the expensive view, otherwise abstain. Internal: 54 % coverage, accepted error 14.3 vs
  14.0 accepting everything and 13.8 deciding at random (**p = 0.67**). It runs, but it is **experimental, not validated**.

So our reported measurement accepts everything (9 of 12 held-out answers are off by more than 5 pp) and report the risk **without claiming it
means confidence**. A real stop rule needs validation on specimens never used in development.

## Exploratory physics of the imaging conditions (dark-pixel threshold, not our forest)
The full dataset is the **same 12 fields** imaged many times. Mean fraction error of counting dark pixels: BSE 10.7,
SE 28.4, InLens 32.1 pp. BSE by voltage: 5 kV 18.9, 10 kV 12.4, **20 kV 5.0** (same field and settings: 20 kV beats 10 kV
in 68% of 92 pairs, only 50% for AsCast). Two different failure modes: etch grooves around carbides (AsCast) and a rough
dark matrix (quenched specimens). **Our forest does not share that gain:** applied to all 277 BSE images of each held-out specimen (trained on 10 kV crops), its error is flat across voltage (5 / 10 / 20 kV: 12.1 / 11.5 / 12.7 pp). Specimen bias dominates (median signed error: AsCast −12, Q980 0h +4, Q980 9h +15 pp; predictions span 24–48 % against a true 19–62 %). Voltage helps a threshold, not this classifier; a classifier trained at higher voltage is untested.

![Exploratory physics](fig3_physics.png)
*Figure 3 (exploratory, reference masks used to look). Left: darker tiles hold more carbide, but each image needs its own starting offset (right). Hollow markers: etch grooves (AsCast) and a dark mottled matrix (Q980 0h).*

## Effort, reproduction, credits
85 logged test-bench runs (82 internal, 3 held-out) plus extra checks; the delivered method had 10 internal runs, above
our own limit of 5. With 12 regions, an isolated good result may be luck. Reproduce: `trabajo-3.19/reproducir.py`
(table, error–cost plot), `trabajo-3.19/figura_prediccion.py` and `trabajo-3.19/diagnostico_decide.py` (decisions).
**Team:** IEQ369 (coordination, method, evaluation), SaulCr0c0 (check of evaluation and plots), ErikaCA99 (data and image inspection). Built with AI
assistants: Claude Code and Claude Fable; candidates or reviews from OpenAI, Xiaomi MiMo, DeepSeek, NVIDIA and Google
models. **Data:** HCCI SEM dataset, Bachmann, Stiefel, Müller and Mücklich, Zenodo 21931379, CC BY 4.0.
