"""Ejemplo funcional con el predictor Otsu del starter (línea base). No es una solución, solo prueba el banco."""
from reliable_sem.core import ThresholdModel


class Metodo:
    def fit(self, entrenamiento):
        self.modelo = ThresholdModel("otsu").fit(entrenamiento.regions, entrenamiento.image, entrenamiento.label)

    def decidir(self, replay):
        obs = replay.request("bse_low")
        p = self.modelo.predict(obs.image, obs.view)
        return {"fraction": p.fraction, "accept": True, "risk": p.features[0]}
