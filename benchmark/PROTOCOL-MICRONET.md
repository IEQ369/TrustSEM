# Preregistro MicroNet (16 dic ~19:30, escrito ANTES de ejecutar)

**Hipótesis:** rasgos aprendidos en micrografías (MicroNet, ResNet18 congelado) pasan mejor de una muestra a otra que los
14 rasgos hechos a mano del método B.

**Una sola configuración (M1):** vista `bse_low`; `normalize` del starter (percentiles 1-99); gris repetido en 3 canales y
normalizado con media/desviación de ImageNet (las que usa el autor de los pesos); parches de 256 px con 32 px de margen;
rasgos de las capas conv1 (relu), layer1, layer2 y layer3, interpolados al tamaño de la imagen; SIN rango por imagen.
Clasificador: el mismo bosque que B (120 árboles, profundidad 16, hoja 30, balanceado, 8000 píxeles por foto, corte 0,5,
semilla 12345). Banco interno, sin datos extra, coste igual que B.

**Cuenta como mejora** solo si MAE interno <= 12,96 (B = 13,96) y ninguna muestra empeora más de 2 pp.
**Refutado** en cualquier otro caso. No se prueban capas, parches ni umbrales hasta que salga bien.
Si cumple: se repite con semillas 1, 2 y 3 y todas deben cumplir. Aun así es exploratorio: el método entregado sigue
siendo B y el externo no se vuelve a ejecutar. Tope: 3 horas (hasta ~22:30).

**Se informa siempre:** error por muestra, IoU no (el banco no lo da), dispersión, correlación, riesgo (P2 y P5), tiempo y
memoria de GPU.

## Resultado (16 dic ~19:40): REFUTADO
MAE interno **19,66** (B 13,96) · AsCast 23,74 · 0h 28,16 · 9h 7,09 · dispersión 1,04 · correlación -0,22 · P5 p=0,317.
74 s, 0,08 GB de GPU. Diagnóstico (`diagnostico_micronet.py`): dentro de la misma muestra IoU 0,635 (B 0,686), así que los
rasgos están bien conectados; al cambiar de muestra cae a 0,540 (B 0,586). No se prueban variantes.

Límite (consulta a Fable y MiMo): cambian a la vez los rasgos y la normalización por rango; el resultado vale para la
configuración entera, no para MicroNet en general. Consultas en ../notas/consultas/MICRONET-*.md.
