"""Candidato E (Claude Code): contracción hacia la media de entrenamiento + puerta de aceptación.

Idea (hipótesis, no resultado): la media de entrenamiento le gana a los umbrales sueltos, así que se
mezcla la estimación por imagen con esa media, con un peso w elegido por cross-fit ENTRE especímenes de
entrenamiento. El riesgo es la inestabilidad de la estimación: max(|f_Otsu - f_umbral_ajustado|,
sensibilidad a ±0,04 del umbral). Política secuencial: pide bse_low; si riesgo <= tau acepta; si no,
pide bse_high y vuelve a decidir; si aun así riesgo > tau, abstiene (accept=False) pero informa fracción.
Todo (w, tau) se fija solo con especímenes de entrenamiento. Sin usar SE (peor estimadora con umbral global).
"""
import numpy as np
from reliable_sem.core import ThresholdModel

VISTAS = ("bse_low", "bse_high")


def _estimar(mo, mf, imagen, vista):
    po, pf = mo.predict(imagen, vista), mf.predict(imagen, vista)
    riesgo = max(abs(po.fraction - pf.fraction), po.features[0])
    return po.fraction, riesgo


class Metodo:
    def fit(self, ent):
        regs = ent.regions
        self.media = float(np.mean([ent.label(r["roi"]).mean() for r in regs]))
        self.mo = ThresholdModel("otsu").fit(regs, ent.image, ent.label)
        self.mf = ThresholdModel("fitted").fit(regs, ent.image, ent.label)
        filas = {v: [] for v in VISTAS}  # (f_img, riesgo, verdad, media_del_resto)
        if len(ent.especimenes()) >= 2:
            for _s, tr, va in ent.pliegues_internos():
                mo = ThresholdModel("otsu").fit(tr, ent.image, ent.label)
                mf = ThresholdModel("fitted").fit(tr, ent.image, ent.label)
                m_tr = float(np.mean([ent.label(r["roi"]).mean() for r in tr]))
                for r in va:
                    verdad = float(ent.label(r["roi"]).mean())
                    for v in VISTAS:
                        f, k = _estimar(mo, mf, ent.image(r["roi"], v), v)
                        filas[v].append((f, k, verdad, m_tr))
        pesos = np.linspace(0, 1, 11)
        self.w = {}
        for v, rows in filas.items():
            if rows:
                err = [np.mean([abs(w * f + (1 - w) * m - t) for f, _k, t, m in rows]) for w in pesos]
                self.w[v] = float(pesos[int(np.argmin(err))])
            else:
                self.w[v] = 0.5  # sin cross-fit posible (un solo espécimen de entrenamiento)
        riesgos = [k for _f, k, _t, _m in filas["bse_low"]]
        self.tau = float(np.median(riesgos)) if riesgos else 0.05

    def _frac(self, f, vista):
        return float(np.clip(self.w[vista] * f + (1 - self.w[vista]) * self.media, 0, 1))

    def decidir(self, replay):
        obs = replay.request("bse_low")
        f, r = _estimar(self.mo, self.mf, obs.image, "bse_low")
        if r <= self.tau:
            return {"fraction": self._frac(f, "bse_low"), "accept": True, "risk": r}
        obs = replay.request("bse_high")
        f2, r2 = _estimar(self.mo, self.mf, obs.image, "bse_high")
        return {"fraction": self._frac(f2, "bse_high"), "accept": r2 <= self.tau, "risk": r2}
