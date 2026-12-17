# Flujo de trabajo (desde el 16 dic)
Un ciclo = una pregunta pequeña. No se empieza otro sin anotar el anterior.

1. **Pregunta** (coordinador, Claude Code): `CHALLENGE-3.19.md` (reto oficial completo, siempre) + `BIG-PROMPT.md` con mediciones y lo ya probado. Sin interpretaciones (efecto eco).
2. **Ideas** (consejo, `archive/ai-council/consejo.sh`): 5 roles, revisión anónima y presidente. No ejecutan código.
3. **Elegir** (Claude + el coordinador): máximo 2 ideas.
4. **Preregistrar** antes de medir: cómo se calcula y qué resultado la refuta.
5. **Medir** solo en interno. Señales de duda: abstención al 50 % (P2) y permutación dentro de la muestra (P5).
6. **Revisar**: Fable busca fugas y trampas estadísticas.
7. **Anotar**: preregistro, Obsidian (01, 02, 03), resumen de `submission/`. Subir al repo con OK de el coordinador.

## Exploración en árbol (aparte del consejo)
El consejo opina; el árbol **prueba**. Cada IA recibe `PROMPT-TREE.md` y una rama (A medir, B dudar, C pedir vista):
`benchmark/lanzar_arbol.sh <modelo> <nombre> <rama>`. No se ven entre sí. El coordinador verifica los hallazgos
(3 semillas), une lo nuevo en `TREE.md` y, si queda tiempo, lanza otra generación desde los mejores nodos.

| Rol del consejo | Modelo |
|---|---|
| Escéptico (contrario) | openai/gpt-6-astra |
| Raíz (principios) | deepseek/deepseek-v4-pro |
| Optimista (expansionista) | xiaomi-token-plan-sgp/mimo-v2.6-pro (caduca el 16 a medianoche) |
| De fuera | nvidia/nvidia/nemotron-3-ultra-550b-a55b |
| Práctico (ejecutor) | google/gemini-4-hydrogen; si no responde, anthropic/claude-sonnet-5-5 |
| Presidente y revisor final | anthropic/claude-fable-5-2 |

Límites: el externo ya se vio y no decide nada; n = 3 muestras; gasto de API solo con OK.
