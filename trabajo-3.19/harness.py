#!/usr/bin/env python3
"""Banco de pruebas COMÚN para candidatos del reto 3.19 "Know when to stop".

Mismo protocolo para todos (Claude Code, MiMo, ChatGPT, Claude API...):
  * validación dejando fuera UN espécimen completo (3 pliegues);
  * `fit` solo ve regiones de entrenamiento (VistaEntrenamiento bloquea el resto);
  * `decidir` recibe un Replay: solo ve lo que pide con replay.request(vista), sin etiquetas
    y sin el nombre del espécimen;
  * controles con el MISMO número de mejoras a alta dwell: media de entrenamiento, siempre bajo,
    siempre alto y mejora aleatoria con 20 semillas;
  * modo --interno: puntúa solo con especímenes de ENTRENAMIENTO (para elegir sin mirar el externo).

Uso (desde la raíz del proyecto):
  .venvs/sem319/bin/python trabajo-3.19/harness.py trabajo-3.19/candidatos/claude_code.py --interno
  .venvs/sem319/bin/python trabajo-3.19/harness.py trabajo-3.19/candidatos/claude_code.py   # externo, UNA vez al final

Contrato de un candidato (ver trabajo-3.19/candidatos/PLANTILLA.py):
  class Metodo:
      def fit(self, entrenamiento): ...
      def decidir(self, replay) -> dict(fraction=float en [0,1], accept=bool, risk=float opcional)
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "repos" / "michack3-reliable-sem" / "src"))
from reliable_sem.core import Dataset, Replay, ThresholdModel  # noqa: E402

TOLERANCIA_PP = 5.0
SEMILLAS = range(20)
VISTAS = ("bse_low", "bse_high", "se_low", "se_high")


class VistaEntrenamiento:
    """Acceso a imágenes y etiquetas SOLO de las regiones de entrenamiento."""

    def __init__(self, ds: Dataset, regiones):
        self._ds = ds
        self.regions = [dict(r) for r in regiones]
        self._ok = {r["roi"] for r in self.regions}
        # Datos extra del dataset completo: SOLO de los especímenes de entrenamiento de este pliegue.
        self.extra = None
        try:
            import datos_extra
            if datos_extra.disponible():
                self.extra = datos_extra.DatosExtra({r["specimen"] for r in self.regions})
        except ImportError:
            pass

    def _revisar(self, roi):
        if roi not in self._ok:
            raise PermissionError(f"región fuera del entrenamiento: {roi}")

    def image(self, roi, view):
        self._revisar(roi)
        return self._ds.image(roi, view)

    def label(self, roi):
        self._revisar(roi)
        return self._ds.label(roi)

    def especimenes(self):
        return sorted({r["specimen"] for r in self.regions})

    def pliegues_internos(self):
        """(espécimen, entrenamiento_interno, validación_interna) dentro del entrenamiento."""
        for s in self.especimenes():
            yield (s, [r for r in self.regions if r["specimen"] != s],
                   [r for r in self.regions if r["specimen"] == s])


def cargar_candidato(ruta: Path):
    spec = importlib.util.spec_from_file_location("candidato", ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Metodo


def region_anonima(region):
    return {"roi": "anon", "views": region["views"], "crop_yxhw": region["crop_yxhw"]}


def correr_candidato(Metodo, ds, entrenamiento, prueba):
    """Ajusta con `entrenamiento` y decide sobre `prueba`. Devuelve filas por región."""
    vista = VistaEntrenamiento(ds, entrenamiento)
    metodo = Metodo()
    metodo.fit(vista)
    filas = []
    for r in prueba:
        replay = Replay(region_anonima(r), lambda _roi, view, real=r["roi"]: ds.image(real, view))
        d = metodo.decidir(replay)
        fr = float(d["fraction"])
        if not (0.0 <= fr <= 1.0) or not np.isfinite(fr):
            raise ValueError("fraction fuera de [0,1]")
        verdad = float(ds.label(r["roi"]).mean())  # solo el evaluador, DESPUÉS de decidir
        filas.append({"specimen": r["specimen"], "roi": r["roi"], "fraction": fr, "verdad": verdad,
                      "error_pp": abs(fr - verdad) * 100, "accept": bool(d["accept"]),
                      "risk": float(d.get("risk", float("nan"))), "cost": replay.cost,
                      "vistas": ";".join(replay.requested)})
    return filas


def controles(ds, entrenamiento, prueba, k_mejoras, tipo_otsu="otsu"):
    """Controles con las mismas regiones; la mejora aleatoria usa k_mejoras a bse_high."""
    modelo = ThresholdModel(tipo_otsu).fit(entrenamiento, ds.image, ds.label)
    media = float(np.mean([ds.label(r["roi"]).mean() for r in entrenamiento]))
    pred = {v: [modelo.predict(ds.image(r["roi"], v), v).fraction for r in prueba] for v in ("bse_low", "bse_high")}
    verdad = np.array([ds.label(r["roi"]).mean() for r in prueba])
    out = {"training_mean": np.abs(media - verdad).mean() * 100,
           "always_low": np.abs(np.array(pred["bse_low"]) - verdad).mean() * 100,
           "always_high": np.abs(np.array(pred["bse_high"]) - verdad).mean() * 100}
    aleatorios = []
    for s in SEMILLAS:
        rng = np.random.default_rng(s)
        idx = set(rng.choice(len(prueba), size=min(k_mejoras, len(prueba)), replace=False).tolist())
        p = np.array([pred["bse_high"][i] if i in idx else pred["bse_low"][i] for i in range(len(prueba))])
        aleatorios.append(np.abs(p - verdad).mean() * 100)
    out["random_upgrade_media"] = float(np.mean(aleatorios))
    out["random_upgrade_sd"] = float(np.std(aleatorios))
    return out


def resumir(filas, tolerancia=TOLERANCIA_PP):
    por_esp = []
    for s in sorted({f["specimen"] for f in filas}):
        g = [f for f in filas if f["specimen"] == s]
        ac = [f for f in g if f["accept"]]
        por_esp.append({
            "specimen": s, "n": len(g), "cobertura": len(ac) / len(g),
            "mae_todas_pp": float(np.mean([f["error_pp"] for f in g])),
            "mae_aceptadas_pp": float(np.mean([f["error_pp"] for f in ac])) if ac else None,
            "paradas_erroneas_de_todas": sum(f["error_pp"] > tolerancia for f in ac) / len(g),
            "paradas_erroneas_de_aceptadas": (sum(f["error_pp"] > tolerancia for f in ac) / len(ac)) if ac else None,
            "coste_medio": float(np.mean([f["cost"] for f in g])),
            "mejoras_bse_high": sum("bse_high" in f["vistas"] for f in g)})

    def m(k):
        v = [p[k] for p in por_esp if p[k] is not None]
        return float(np.mean(v)) if v else None
    return {"por_espécimen": por_esp, **{k: m(k) for k in
            ("cobertura", "mae_todas_pp", "mae_aceptadas_pp", "paradas_erroneas_de_todas", "coste_medio")}}


def evaluar(Metodo, ds, interno: bool):
    filas, ctrl, total_k = [], [], 0
    for out, train, test in ds.folds():
        if interno:
            # SOLO especímenes de entrenamiento: entrenar con uno y validar en el otro.
            vista = VistaEntrenamiento(ds, train)
            for s, tr, va in vista.pliegues_internos():
                f = correr_candidato(Metodo, ds, tr, va)
                k = sum("bse_high" in x["vistas"] for x in f)
                ctrl.append(controles(ds, tr, va, k)); filas += f
        else:
            f = correr_candidato(Metodo, ds, train, test)
            k = sum("bse_high" in x["vistas"] for x in f)
            ctrl.append(controles(ds, train, test, k)); filas += f
    claves = ctrl[0].keys()
    return filas, {k: float(np.mean([c[k] for c in ctrl])) for k in claves}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("candidato", type=Path)
    ap.add_argument("--datos", type=Path, default=RAIZ / "repos/michack3-reliable-sem/data/processed")
    ap.add_argument("--interno", action="store_true", help="puntuar solo con especímenes de entrenamiento")
    ap.add_argument("--salida", type=Path, default=None)
    a = ap.parse_args(argv)
    ds = Dataset(a.datos)
    Metodo = cargar_candidato(a.candidato.resolve())
    filas, ctrl = evaluar(Metodo, ds, a.interno)
    res = resumir(filas)
    modo = "INTERNO (solo entrenamiento)" if a.interno else "EXTERNO (espécimen retenido: usar UNA vez al final)"
    print(f"== {a.candidato.name} | {modo}")
    mae_ac = res["mae_aceptadas_pp"]
    mae_ac_txt = "—" if mae_ac is None else f"{mae_ac:.2f}"
    print(f"candidato: MAE(todas)={res['mae_todas_pp']:.2f} pp | cobertura={res['cobertura']:.2f} | "
          f"MAE(aceptadas)={mae_ac_txt} pp | "
          f"paradas erróneas/todas={res['paradas_erroneas_de_todas']:.2f} | coste medio={res['coste_medio']:.0f}")
    print("controles (MAE, pp): " + " | ".join(f"{k}={v:.2f}" for k, v in ctrl.items()))
    for p in res["por_espécimen"]:
        print(f"  {p['specimen']:12s} n={p['n']} cobertura={p['cobertura']:.2f} MAE(todas)={p['mae_todas_pp']:.2f} "
              f"mejoras={p['mejoras_bse_high']}")
    if a.interno:  # solo informa; no cambia ningún resultado (ver senal.py)
        import senal
        print(senal.movimiento(filas))
        print(senal.informe(filas))
    salida = (a.salida or (RAIZ / "trabajo-3.19" / "resultados" / (a.candidato.stem + ("_interno" if a.interno else "_externo")))).resolve()
    salida.mkdir(parents=True, exist_ok=True)
    with (salida / "filas.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)
    (salida / "resumen.json").write_text(json.dumps({"modo": modo, "candidato": res, "controles": ctrl}, indent=2, ensure_ascii=False))
    print("guardado en", salida.relative_to(RAIZ) if RAIZ in salida.parents else salida)
    # Registro de intentos (lo escribe el banco, no los modelos): permite verificar el máximo de 5.
    import datetime
    reg = RAIZ / "trabajo-3.19" / "resultados" / "intentos.log"
    reg.parent.mkdir(parents=True, exist_ok=True)
    with reg.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{a.candidato.resolve().relative_to(RAIZ) if RAIZ in a.candidato.resolve().parents else a.candidato}\t{'interno' if a.interno else 'EXTERNO'}\tMAE={res['mae_todas_pp']:.2f}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
