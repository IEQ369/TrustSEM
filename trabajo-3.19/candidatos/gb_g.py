"""A13: HistGradientBoosting (MODE=G1) o media bosque+boosting (MODE=G2) sobre los 14 rasgos por rango de B. Ver ../PREREGISTRO-CAMINOS.md."""
import os
import sys
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

os.environ["EXTRA"] = "0"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import claude_code_r2 as b

MODO = os.environ.get("MODO", "G1")


class Metodo(b.Metodo):
    def fit(self, ent):
        super().fit(ent)                                   # bosque B (mismo muestreo y semilla)
        rng = np.random.default_rng(b.SEMILLA)
        xs, ys = [], []
        for r in ent.regions:
            x, y = b._muestrear(ent.image(r["roi"], b.VISTA), ent.label(r["roi"]), rng)
            xs.append(x); ys.append(y)
        self.hgb = HistGradientBoostingClassifier(max_iter=150, learning_rate=0.1, max_leaf_nodes=31, class_weight="balanced",
                                                  random_state=b.SEMILLA).fit(np.concatenate(xs), np.concatenate(ys))

    def decidir(self, replay):
        feats = b._rasgos(b.normalize(replay.request(b.VISTA).image))
        f = feats.reshape(-1, feats.shape[-1])
        if f.shape[0] > b.SUBMUESTRA_PREDICCION:
            f = f[np.random.default_rng(b.SEMILLA + 1).choice(f.shape[0], size=b.SUBMUESTRA_PREDICCION, replace=False)]
        p_g = self.hgb.predict_proba(f)[:, 1]
        p = p_g if MODO == "G1" else 0.5 * (p_g + self.bosque.predict_proba(f)[:, self.pos])
        return {"fraction": float(np.mean(p > 0.5)), "accept": True, "risk": float(np.mean(4 * p * (1 - p)))}
