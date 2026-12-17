"""R1: raíz "incertidumbre de forma" — riesgo = entropía por objeto sobre la segmentación U-Net U1.

Ver ../PREREGISTRO.md (Nodo 1). Mismo modelo y entrenamiento que unet_u1.py (semilla por SEED),
pero el riesgo no es la ambigüedad media por píxel sino la ambigüedad 4p(1-p) PROMEDIADA DENTRO
de los objetos conectados de la máscara predicha (ponderada por área). La fracción es la misma que U1.

Sin fuga: fit() solo usa `entrenamiento`; decidir() solo usa replay.request("bse_low").
"""
import os
import sys
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from scipy.ndimage import label

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reliable_sem.core import normalize

import unet_u1 as u


def entropia_por_objeto(p):
    amb = 4 * p * (1 - p)
    mascara = p > 0.5
    et, n = label(mascara)
    tam = np.bincount(et.ravel(), minlength=n + 1)
    if n >= 1:
        pesos = np.bincount(et.ravel(), weights=amb.ravel(), minlength=n + 1)
        area = tam[1:]
        pesos = pesos[1:]
        if area.size and area.sum() > 0:
            return float(np.sum(pesos) / np.sum(area))
    return float(amb.mean())


class Metodo(u.Metodo):
    @torch.inference_mode()
    def decidir(self, replay):
        img = replay.request(u.VISTA).image
        x = torch.from_numpy(normalize(img).astype(np.float32)).to(u.DISP)[None, None]
        alto, ancho = x.shape[-2:]
        x = F.pad(x, (0, (-ancho) % 16, 0, (-alto) % 16), mode="reflect")
        p = torch.sigmoid(self.red(x))[..., :alto, :ancho][0, 0].cpu().numpy()
        return {"fraction": float((p > 0.5).mean()), "accept": True, "risk": entropia_por_objeto(p)}
