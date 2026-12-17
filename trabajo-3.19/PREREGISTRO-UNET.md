# Preregistro: U-Net pequeño con aumentos de apariencia (17 dic ~02:00, ANTES de ejecutar)

**Hipótesis:** el bosque por píxel falla al cambiar de muestra porque aprende "el nivel" de la muestra de entrenamiento. Un U-Net pequeño ve la FORMA (bloques grandes frente a motas finas)
y, entrenado con aumentos que cambian brillo, contraste y ruido, debería depender menos del nivel de gris de cada muestra. La literatura lo usa con pocos datos pero partiendo las
imágenes al azar (las teselas de prueba vienen de las mismas imágenes); aquí se prueba entre muestras.

**Una sola configuración (U1):** vista bse_low; imagen normalizada 1-99 (`normalize`); U-Net de 4 niveles (16-32-64-128 canales, bottleneck 128, norma por lotes);
recortes aleatorios de 192x192, lotes de 12, 1500 pasos, Adam lr 2e-3 con coseno, pérdida BCE + Dice; aumentos: giros y rotaciones de 90 grados, gamma [0,7-1,4],
contraste [0,8-1,25], brillo +-0,12, ruido gaussiano sigma 0,03. Semilla 12345. Fracción = media de (p > 0,5) sobre la imagen completa. Solo bse_low, solo banco interno.
**Cuenta como mejora** si MAE interno <= 12,96 (B = 13,96) y ninguna muestra empeora más de 2 pp respecto a B. Si cumple, se repite con semillas 1, 2 y 3.
No se ajustan pasos, tamaños ni aumentos después de ver el resultado. Sin datos de prueba en el entrenamiento. El método entregado sigue siendo B.

## Resultado (17 dic ~02:25): NO cumple la regla
MAE interno **12,95** (B 13,96; límite 12,96): cumple por 0,01. Por muestra: AsCast **21,31** (B 15,95: **+5,36**), Q980_0h 8,00 (B 10,53), Q980_9h 9,53 (B 15,41).
Falla el criterio "ninguna muestra peor que +2". 596 s, 0,61 GB de GPU. No se repite con otras semillas. El patrón coincide con el del filtro por objetos:
los métodos que miran forma arreglan las templadas (matriz con motas) y empeoran AsCast (carburos grises medios y surcos).
