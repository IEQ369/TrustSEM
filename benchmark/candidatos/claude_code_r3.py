"""Candidato R3 (Claude Code) — PREREGISTRADO en notas/STATE.md (2026-12-15 23:15) antes de implementarlo.

Hipótesis: el bosque B (rasgos multiescala por rango intra-imagen; ver borradores/mimo/candidato_mimo.py,
reutilizado con atribución) da más señal con `bse_high` (correlación intra-espécimen ~0,60 vs ~0,2), y su propia
ambigüedad en `bse_low` predice débilmente cuándo ayuda la vista cara. Política secuencial SIN otros ajustes:
  1. pedir bse_low; ambigüedad a = mean(4·p·(1−p)) del bosque de bse_low;
  2. si a <= tau: aceptar la fracción de bse_low;  si no: pedir bse_high y usar un segundo bosque (entrenado con vistas altas).
tau (solo entrenamiento): mediana de la ambigüedad predicha por validación cruzada ENTRE especímenes de entrenamiento
(si solo hay un espécimen, como en el banco interno: dejar una región fuera; subestima la ambigüedad; se declara).
Sin fuga: fit() usa solo `entrenamiento`; decidir() solo replay.request(...). Una sola ejecución interna.
"""
import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter, minimum_filter
from sklearn.ensemble import RandomForestClassifier

from reliable_sem.core import normalize

PIXELES_POR_REGION, SUBMUESTRA, SEMILLA, BINS = 8000, 100000, 12345, 256
VISTAS = ("bse_low", "bse_high")


def _rango01(ch):
    h, edges = np.histogram(ch, bins=BINS)
    cdf = np.cumsum(h).astype(np.float64)
    cdf /= max(cdf[-1], 1.0)
    return cdf[np.clip(np.searchsorted(edges, ch, side="right") - 1, 0, BINS - 1)].astype(np.float32)


def _var_local(a, s):
    m, m2 = gaussian_filter(a, s), gaussian_filter(a * a, s)
    return np.maximum(m2 - m * m, 0.0) ** 0.5


def _rasgos(a):
    fs = [a] + [gaussian_filter(a, s) for s in (1.0, 2.0, 4.0, 8.0)]
    for s in (1.0, 3.0):
        gy, gx = np.gradient(gaussian_filter(a, s))
        fs.append(np.hypot(gx, gy))
    fs += [gaussian_filter(a, 2.0, order=o) for o in ((2, 0), (1, 1), (0, 2))]
    fs += [a - gaussian_filter(a, 1.0), _var_local(a, 2.0), _var_local(a, 4.0),
           maximum_filter(a, size=5) - minimum_filter(a, size=5)]
    return np.stack([_rango01(c) for c in fs], axis=-1)


def _bosque(X, y, n=120):
    return RandomForestClassifier(n_estimators=n, max_depth=16, min_samples_leaf=30, class_weight="balanced",
                                  n_jobs=-1, random_state=SEMILLA).fit(X, y)


def _proba(b, X):
    if len(b.classes_) < 2:
        return np.full(X.shape[0], 1.0 if bool(b.classes_[0]) else 0.0)
    return b.predict_proba(X)[:, int(np.flatnonzero(b.classes_)[0])]


def _ambig(p):
    return float(np.mean(4.0 * p * (1.0 - p)))


class Metodo:
    def fit(self, ent):
        rng = np.random.default_rng(SEMILLA)
        self.mu = {}    # (roi, vista) -> (X de entrenamiento, y)
        self.pred = {}  # roi -> rasgos submuestreados de bse_low para medir ambigüedad
        for r in ent.regions:
            lab = np.asarray(ent.label(r["roi"])).reshape(-1)
            for v in VISTAS:
                f = _rasgos(normalize(ent.image(r["roi"], v)))
                flat = f.reshape(-1, f.shape[-1])
                idx = rng.choice(lab.size, size=min(PIXELES_POR_REGION, lab.size), replace=False)
                self.mu[(r["roi"], v)] = (flat[idx], lab[idx])
                if v == "bse_low":
                    j = rng.choice(lab.size, size=min(SUBMUESTRA, lab.size), replace=False)
                    self.pred[r["roi"]] = flat[j]
        todos = [r["roi"] for r in ent.regions]
        self.bosque = {v: _bosque(np.concatenate([self.mu[(q, v)][0] for q in todos]),
                                  np.concatenate([self.mu[(q, v)][1] for q in todos])) for v in VISTAS}
        # tau: ambigüedad predicha fuera de muestra (solo entrenamiento)
        amb = []
        esp = ent.especimenes()
        grupos = ([(s, [r["roi"] for r in ent.regions if r["specimen"] == s]) for s in esp] if len(esp) >= 2
                  else [(q, [q]) for q in todos])  # un espécimen: dejar una región fuera
        for _g, fuera in grupos:
            dentro = [q for q in todos if q not in fuera]
            if not dentro:
                continue
            b = _bosque(np.concatenate([self.mu[(q, "bse_low")][0] for q in dentro]),
                        np.concatenate([self.mu[(q, "bse_low")][1] for q in dentro]), n=60)
            amb += [_ambig(_proba(b, self.pred[q])) for q in fuera]
        self.tau = float(np.median(amb)) if amb else 1.0
        self.amb_cv = amb

    def _frac_amb(self, imagen, vista):
        f = _rasgos(normalize(imagen))
        flat = f.reshape(-1, f.shape[-1])
        if flat.shape[0] > SUBMUESTRA:
            flat = flat[np.random.default_rng(SEMILLA + 1).choice(flat.shape[0], size=SUBMUESTRA, replace=False)]
        p = _proba(self.bosque[vista], flat)
        return float(np.mean(p > 0.5)), _ambig(p)

    def decidir(self, replay):
        f_lo, a_lo = self._frac_amb(replay.request("bse_low").image, "bse_low")
        if a_lo <= self.tau:
            return {"fraction": f_lo, "accept": True, "risk": a_lo}
        f_hi, a_hi = self._frac_amb(replay.request("bse_high").image, "bse_high")
        return {"fraction": f_hi, "accept": True, "risk": a_hi}
