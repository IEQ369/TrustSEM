"""Reconstrucción (Claude) de la ejecución 2 de MiMo (borradores/mimo_c_nosup), para verificar su 12,01 pp.
GMM K=2 por imagen sobre intensidad suavizada y varianza local en bruto; el bosque de B solo elige el grupo carburo.
SEED cambia bosque, muestreo y GMM.
"""
import os
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter
from sklearn.mixture import GaussianMixture

os.environ["EXTRA"] = "0"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import claude_code_r2 as b

SEMILLA = int(os.environ.get("SEED", "12345"))
b.SEMILLA = SEMILLA


def _brutos(a):
    fs = [gaussian_filter(a, s) for s in (1.0, 2.0, 4.0, 8.0)] + [b._var_local(a, 2.0), b._var_local(a, 4.0)]
    return np.stack(fs, axis=-1)


class Metodo(b.Metodo):
    def decidir(self, replay):
        a = b.normalize(replay.request("bse_low").image)
        fr = b._rasgos(a); fr = fr.reshape(-1, fr.shape[-1])
        fb = _brutos(a); fb = fb.reshape(-1, fb.shape[-1])
        rng = np.random.default_rng(SEMILLA + 1)
        i = rng.choice(fr.shape[0], size=100000, replace=False)
        ev_r, ev_b = np.ascontiguousarray(fr[i], float), np.ascontiguousarray(fb[i], float)
        g = rng.choice(100000, size=30000, replace=False)
        p = self.bosque.predict_proba(ev_r)[:, self.pos]
        gmm = GaussianMixture(2, covariance_type="diag", n_init=3, max_iter=200, reg_covar=1e-4,
                              random_state=SEMILLA).fit(ev_b[g])
        post = gmm.predict_proba(ev_b)
        k = int(np.argmax((post * p[:, None]).sum(0) / np.maximum(post.sum(0), 1e-9)))
        return {"fraction": float(np.clip(post[:, k].mean(), 0, 1)), "accept": True, "risk": 0.0}
