# Know when to stop: what a cheap SEM view can and cannot tell you

**Challenge 3.19, Machine Learning for Microscopy Hackathon 3** · Code: https://github.com/IEQ369/TrustSEM

## Question
How large is the eutectic-carbide area fraction in high-chromium cast iron, and is it worth buying a second,
about 25× more expensive view? Data: 12 regions from 3 specimens (4 each), SEM crops of 1024 px with approximate
carbide masks. Error is the mean absolute error of the fraction in percentage points (pp). Cost is a proxy
(dwell × pixels), not measured time or dose.

## Method
A random forest classifies each pixel from 14 multiscale features (intensity, gradient, texture), each
rank-normalized within its own image so that brightness and contrast shifts between specimens matter less.
The fraction is the share of pixels predicted as carbide. It uses only the cheap back-scattered electron view.
Forest ambiguity is reported as a risk value. **Policy: stop after the cheap view and accept**, because no
acquisition or abstention rule we tested did better than random.

## Protocol
Leave one whole specimen out: train on two, test on the third. Methods, seeds and comparisons were fixed in
writing before the held-out run, which was executed once. During development we used an internal harness that
trains on one specimen and tests on the other two.

**Important:** the held-out result is **not independent**. Development rotated all three specimens, so their
labels had already influenced our choices. With 3 specimens there is no basis for significance tests.

## Results

| Method | AsCast | Q980 0h | Q980 9h | Mean error (pp) | Cost per region |
|---|---|---|---|---|---|
| Constant (training mean) | 17.91 | 8.33 | 16.53 | 14.26 | 0.42 M |
| **Our forest, cheap view** | 14.85 | 4.53 | 16.07 | **11.82** | 0.42 M |
| Our forest, expensive view | 17.04 | 3.74 | 12.61 | 11.13 | 10.49 M |
| Unsupervised clustering (secondary) | 19.38 | 10.42 | 6.21 | 12.01 | 0.42 M |

Starter baselines (Otsu threshold): always cheap 15.67, always expensive 14.41, random upgrade 14.43, quality
gate 15.09, quality gate with abstention 35.33 (accepts only 4 of 12 regions).

![Error against cost](error_vs_cost.png)

## What this shows
- The cheap view with a learned segmenter beats the training-mean constant (11.82 vs 14.26), slightly on one
  specimen (16.07 vs 16.53) and clearly on the other two.
- The expensive view costs 25× more and lowers the mean error by only 0.7 pp.

## What it does not show
- **The forest barely follows the true value from region to region** (Pearson −0.31 over 12 regions). Its
  predictions vary little, while the true specimen means range from 22 % to 45 %. Only 3 of 12 regions fall
  within 5 pp of the truth.
- Transfer across specimens is the main limit. In internal tests, pixel overlap (IoU) with the mask was 0.69
  within a specimen and 0.59 across specimens (error 7.2 vs 14.0 pp).

## Useful extra views and confident errors
- **Helpful:** Q980 9h, overview, Vilella etch: the expensive view cuts the error from 14.3 to 9.2 pp.
- **Harmful:** AsCast, overview, Nital etch: the error grows from 10.0 to 14.5 pp.
- Overall the expensive view helped by more than 1 pp in 6 regions and hurt by more than 1 pp in 3.
- **Confident error:** AsCast, detail, Nital etch: predicted 27.6 %, true 62.0 %, with a risk (0.39) no higher
  than the median.

## Can it abstain?
In internal tests, using the forest's ambiguity to reject the riskier half of the regions did nothing with the
cheap view (12.4 vs 14.0 pp for random rejection) but worked with the expensive view (8.2 vs 13.2 pp, stable over
four random seeds). A permutation test shows that this mostly picks the **easy specimen**: when risk is shuffled
among regions of the same specimen, the result is nearly as good (9.2 pp; p = 0.25). So the risk value changes
between specimens, but we cannot claim it tells which individual measurement is wrong. Our policy therefore still
accepts everything, and we report the risk value without acting on it.

## Ideas that failed
- Buying the expensive view with a quality rule: 13.44 pp vs 13.51 ± 0.21 for random choice at equal cost
  (internal).
- Adding the secondary-electron view as features: 14.81 pp vs 13.96 (internal).
- Correcting the carbide prevalence with EM: 17.46 pp (internal).
- Learning a fixed probability cut: 22.14 pp. The best cut depends on the specimen.

## Next steps
More specimens matter more than a more complex model. A real stop rule needs a risk value validated on
specimens never used during development.

## Reproduce
`python trabajo-3.19/reproducir.py` rebuilds the per-region table, the comparisons and the figure.

## Team and tools
IEQ369 (coordination, method, evaluation) and SaulCr0c0 (independent check of evaluation and plots).
Code and analysis were produced with AI assistants: Claude Code and Claude Fable (Anthropic), with candidate
methods or reviews from OpenAI, Xiaomi MiMo, DeepSeek, NVIDIA, Google Gemini and ChatGPT models.

**Data:** HCCI SEM dataset by Bachmann, Stiefel, Müller and Mücklich, Zenodo record 21931379, CC BY 4.0.
