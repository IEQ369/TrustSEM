# Código y resultados
Desde la raíz del repositorio (Python 3.10+):
```bash
git clone https://github.com/DL4EM/michack3-reliable-sem repos/michack3-reliable-sem
git -C repos/michack3-reliable-sem checkout 9521d94c5ecef9b7bf823643dae11a317b577593
python -m venv venv && source venv/bin/activate
pip install -e repos/michack3-reliable-sem scikit-learn scipy
unzip datos/datos_procesados.zip -d repos/michack3-reliable-sem/data/
EXTRA=0 python trabajo-3.19/harness.py trabajo-3.19/candidatos/claude_code_r2.py --interno   # B, ≈13,96
```
- Todo lo final de una vez: `python trabajo-3.19/reproducir.py` (tabla por región, comparadores oficiales y gráfico).
- Usa siempre `--interno`. **Sin esa opción corre la evaluación externa, que es de una sola vez.**
- `claude_code_r2.py` reutiliza los rasgos del candidato B propuesto con MiMo (`otros-candidatos/mimo/`).
- `EXTRA=1` necesita además el dataset completo (ver `datos_extra.py`).
- `CONTEXTO.md` es el resumen compacto para dar contexto a un asistente de IA.
