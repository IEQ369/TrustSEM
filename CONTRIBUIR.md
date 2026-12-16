# Cómo subir tus avances
**Regla principal:** trabaja dentro de tu carpeta en `aportes/` (`persona-1`, `persona-2` o `coordinacion`). Así nadie pisa el trabajo de otro.
Si quieres, renombra tu carpeta con tu nombre o apodo (recuerda que el repositorio es **público**).

## Opción fácil (sin usar la terminal)
1. Acepta la invitación que te llega de GitHub (o por correo).
2. Entra a tu carpeta en la web → **Add file → Upload files** → arrastra tus archivos.
3. Abajo escribe qué subiste y pulsa **Commit changes**.

## Con git
```bash
git clone https://github.com/IEQ369/mh3-know-when-to-stop.git
cd mh3-know-when-to-stop
# ...trabaja en tu carpeta...
git pull --rebase
git add aportes/persona-1
git commit -m "persona-1: hoja de imágenes"
git push
```

## En cada entrega, anota en un `NOTAS.md`
- Qué hiciste y qué encontraste.
- Qué dudas te quedan.
- Qué herramientas de IA usaste.

## No subas
Claves o contraseñas, chats privados, datos personales, ni el dataset completo de 4 GB.
