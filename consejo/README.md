# Consejo multi-IA
5 asesores (Contrario, Primeros principios, Expansionista, De fuera, Ejecutor), cada uno con un modelo distinto -> revisión anónima cruzada -> presidente.
Uso: poner la pregunta en `<sesion>/brief.md` (autocontenida, sin datos privados) y lanzar en terminales separadas:
`consejo/consejo.sh <sesion> asesor <contrario|principios|expansionista|fuera|ejecutor>`, `... revision`, `... presidente`.
Modelos en las primeras líneas de `consejo.sh`. Resultado: `<sesion>/VEREDICTO.md`.
Basado en la skill `council` de ECC (voces sin historial de la conversación, disidencia siempre visible, comprobación de premisa)
y en el formato de 5 asesores con revisión anónima cruzada.
Para usarlo, copia `consejero.md` a `.opencode/agent/`. En `general/` y `corte/` están las preguntas, respuestas, revisiones y veredictos del 16 dic.
Las respuestas son opiniones de modelos de IA, no resultados verificados.
