#!/usr/bin/env bash
# Caja cerrada (bubblewrap) para que las IAs ejecuten Python sin red, sin tu carpeta personal y con límites.
#   trabajo-3.19/caja.sh <nombre> borradores/<nombre>/analisis.py         análisis libre (SIN máscaras)
#   trabajo-3.19/caja.sh <nombre> banco borradores/<nombre>/candidato.py  banco interno (nunca el externo)
set -o pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"
uso(){ echo "uso: trabajo-3.19/caja.sh <nombre> [banco] borradores/<nombre>/<archivo>.py"; exit 2; }
N="$1"; shift
[[ "$N" =~ ^[a-z0-9_]{1,30}$ ]] || uso
MODO=libre; [ "$1" = banco ] && { MODO=banco; shift; }
S="$1"; [ $# -eq 1 ] || uso
[[ "$S" =~ ^borradores/$N/[A-Za-z0-9_-]+\.py$ ]] || uso
B="$R/borradores/$N"
mkdir -p "$B"
[ ! -L "$B" ] && [ ! -L "$R/$S" ] && [ -f "$R/$S" ] || { echo "caja: no existe o es un enlace: $S"; exit 2; }

T="$R/trabajo-3.19"; D="$R/repos/michack3-reliable-sem"
a=(--unshare-all --die-with-parent --new-session --clearenv
   --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64
   --ro-bind-try /etc/ld.so.cache /etc/ld.so.cache --ro-bind-try /etc/alternatives /etc/alternatives
   --proc /proc --dev /dev --tmpfs /tmp
   --ro-bind "$R/.venvs/sem319" "$R/.venvs/sem319" --ro-bind "$T" "$T"
   --ro-bind "$D/src" "$D/src" --ro-bind "$D/data/processed" "$D/data/processed"
   --bind "$B" "$B" --chdir "$R"
   --setenv PATH /usr/bin --setenv HOME /tmp --setenv PYTHONDONTWRITEBYTECODE 1 --setenv MPLBACKEND Agg --setenv EXTRA 0
   --setenv OMP_NUM_THREADS 4 --setenv OPENBLAS_NUM_THREADS 4 --setenv LOKY_MAX_CPU_COUNT 4)
[[ "$SEED" =~ ^[0-9]+$ ]] && a+=(--setenv SEED "$SEED")
# Lo que ya vio la prueba externa no entra en la caja.
for x in "$T"/resultados/externo_B_* "$T"/resultados/externo_mimo_nosup "$T"/resultados/reproduccion; do [ -d "$x" ] && a+=(--tmpfs "$x"); done
for x in "$T"/RESULTADOS-EXTERNOS.md "$T"/HALLAZGOS.md "$T"/CONTEXTO.md "$T"/resultados/externo_resumen.txt; do [ -f "$x" ] && a+=(--ro-bind /dev/null "$x"); done

if [ "$MODO" = libre ]; then
  a+=(--tmpfs "$D/data/processed/labels")
  cmd=("$R/.venvs/sem319/bin/python" "$S")
else
  a+=(--bind "$T/resultados/intentos.log" "$T/resultados/intentos.log")
  nombre="${S##*/}"
  cmd=("$R/.venvs/sem319/bin/python" trabajo-3.19/harness.py "$S" --interno --salida "borradores/$N/${nombre%.py}")
fi
# Límites para esta laptop (16 hilos, 15 GB, sin swap): pensados para 2 o 3 cajas a la vez.
systemd-run --user --scope -q -p MemoryMax=3500M -p MemorySwapMax=0 -p CPUQuota=400% -- \
  nice -n 5 timeout 900 bwrap "${a[@]}" "${cmd[@]}" 2>&1 | tail -c 6000
rc=${PIPESTATUS[0]}
[ "$rc" -ne 0 ] && echo "caja: terminó con código $rc (124 = más de 15 min; 137 o 143 = sin memoria)"
exit "$rc"
