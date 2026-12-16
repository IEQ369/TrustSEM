"""PLANTILLA de candidato para el banco de pruebas trabajo-3.19/harness.py.

Copia este archivo a borradores/<tu_nombre>/candidato_<tu_nombre>.py y cambia solo lo que necesites.
Este ejemplo funciona tal cual: predice la fracción media de entrenamiento y acepta todo.

REGLAS (el harness las hace cumplir donde puede):
  * fit() solo puede leer imágenes y etiquetas de `entrenamiento` (otras regiones lanzan PermissionError).
  * decidir() solo recibe un Replay: pide vistas con replay.request("bse_low" | "bse_high" | "se_low" | "se_high").
    Cada vista pedida cuesta (dwell × píxeles) y queda registrada; no hay etiquetas ni nombre del espécimen.
  * Devuelve dict(fraction=float en [0,1], accept=bool, risk=float opcional).
  * Prohibido usar archivos del disco que no sean los que te da el harness, y ajustar nada con el espécimen retenido.
"""
import numpy as np


class Metodo:
    def fit(self, entrenamiento):
        # entrenamiento.regions: lista de dicts con 'roi', 'specimen', 'views', 'crop_yxhw'
        # entrenamiento.image(roi, vista) -> np.ndarray uint8 1024x1024
        # entrenamiento.label(roi)        -> np.ndarray bool 1024x1024
        # entrenamiento.pliegues_internos() -> (espécimen, entrenamiento_interno, validación_interna)
        self.media = float(np.mean([entrenamiento.label(r["roi"]).mean() for r in entrenamiento.regions]))

    def decidir(self, replay):
        # replay.available -> {'bse_low': dwell_s, ...}; replay.cost -> coste acumulado
        # obs = replay.request("bse_low"); obs.image -> np.ndarray uint8
        return {"fraction": self.media, "accept": True, "risk": 0.0}
