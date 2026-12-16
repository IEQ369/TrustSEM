# Árbol completo (ronda 4): regla escrita ANTES de lanzar (16 dic ~18:05)
El árbol está completo cuando las TRES ramas (A medir, B dudar, C pedir) terminan por su regla de parada de PROMPT-ARBOL.md
(2 hijos sin avance, 10 ejecuciones, 60 min o un hallazgo). Una IA bloqueada o caída con 0 nodos NO cuenta: se relanza con otra.
Reparto: A = MiMo v2.6 pro · C = DeepSeek v4 pro · B = NVIDIA (continúa lo de DeepSeek).
Un hallazgo solo cuenta si Claude lo repite con 4 semillas. El método entregado no cambia sin eso; el externo no se vuelve a correr.
Después: consultar a Fable y a MiMo, y resumir a el coordinador (el consejo NO: el coordinador quiere hablarlo antes).

## Cola (añadida a pedido de el coordinador, 16 dic): de 2 en 2 por la memoria; cada una debe TERMINAR (si se corta, se reanuda o relanza)
1. MiMo (A) y DeepSeek (C) · 2. NVIDIA (B) y GPT (A, segunda mirada) · 3. Sonnet (C, segunda mirada)
Gemini queda fuera mientras no tenga cuota. Fable y MiMo se consultan al final. El consejo, no.
