"""B + las tres decisiones: aceptar, pedir otra vista, abstenerse. Regla: ../PREREGISTRO-DECISION.md.

La medida es la de B (mismos rasgos y bosque), con un bosque por vista. La decisión usa "dos tonos" (eta de Otsu),
que no necesita máscaras. ESTADO: ver el resultado al final del preregistro antes de fiarse de la decisión.
"""
import os
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter

os.environ["EXTRA"] = "0"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import claude_code_r2 as b


def dos_tonos(img):
    """eta de Otsu en [0, 1]: cuánto de la variación de grises explica separar la foto en dos tonos."""
    s = gaussian_filter(b.normalize(img), 1)
    h, e = np.histogram(s, bins=256)
    c = (e[:-1] + e[1:]) / 2
    w = np.cumsum(h) / h.sum()
    mu = np.cumsum(h * c) / h.sum()
    entre = (mu[-1] * w - mu) ** 2 / (w * (1 - w) + 1e-12)
    return float(entre.max() / max(s.var(), 1e-12))


class Metodo:
    def fit(self, ent):
        self.bosques, self.umbral = {}, {}
        for vista in ("bse_low", "bse_high"):
            b.VISTA = vista
            m = b.Metodo(); m.fit(ent)
            self.bosques[vista] = m
            self.umbral[vista] = float(np.median([dos_tonos(ent.image(r["roi"], vista)) for r in ent.regions]))

    def _medir(self, replay, vista):
        b.VISTA = vista
        out = self.bosques[vista].decidir(replay)
        eta = dos_tonos(replay.request(vista).image)          # la vista ya se pidió: no vuelve a costar
        return out["fraction"], eta

    def decidir(self, replay):
        frac, eta = self._medir(replay, "bse_low")
        if eta >= self.umbral["bse_low"]:
            return {"fraction": frac, "accept": True, "risk": 1 - eta}
        frac, eta_alta = self._medir(replay, "bse_high")
        return {"fraction": frac, "accept": bool(eta_alta >= self.umbral["bse_high"]), "risk": 1 - eta}
