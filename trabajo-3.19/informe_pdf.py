"""Convierte entrega/SUMMARY_EN.md en un PDF de 2 páginas (Letter) con Firefox sin interfaz.
La marca <!-- pagebreak --> separa las páginas. Uso: python trabajo-3.19/informe_pdf.py"""
import html
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
ENTREGA = RAIZ / "entrega"
CSS = """
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box} html,body{margin:0;padding:0;background:#fff}
body{font-family:'Liberation Sans','DejaVu Sans',Arial,sans-serif;font-size:9.3pt;line-height:1.32;color:#1c1c1c}
.page{width:8.5in;height:11in;padding:0.5in 0.6in 0.45in;overflow:hidden;position:relative}
h1{font-size:14.5pt;margin:0 0 3pt;color:#12315a;line-height:1.15}
h2{font-size:11pt;margin:9pt 0 3pt;color:#12315a;border-bottom:1px solid #c9d3e0;padding-bottom:1.5pt}
p{margin:0 0 4pt} ul{margin:0 0 4pt;padding-left:15pt} li{margin:0 0 2pt}
code{font-family:'DejaVu Sans Mono',monospace;font-size:8pt;background:#f0f2f5;padding:0 2pt}
table{border-collapse:collapse;margin:3pt 0 5pt;width:100%;font-size:8.6pt}
td,th{border:1px solid #c4ccd8;padding:1.5pt 5pt;text-align:right} td:first-child,th:first-child{text-align:left}
tr:first-child td{background:#eaf0f8;font-weight:bold}
img{display:block;margin:3pt auto;max-width:100%}
.cap{font-size:8pt;color:#555;margin:0 0 5pt;text-align:center}
.page{transform:scale(2.2);transform-origin:0 0}html,body{width:1795px;height:2323px;overflow:hidden}
.pie{position:absolute;bottom:0.22in;left:0.6in;right:0.6in;font-size:7.5pt;color:#777;display:flex;justify-content:space-between}
"""


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def convertir(md):
    paginas, actual = [], []
    for bloque in re.split(r"\n\s*\n", md.strip()):
        if "<!-- pagebreak -->" in bloque:
            paginas.append(actual); actual = []
            bloque = bloque.replace("<!-- pagebreak -->", "").strip()
            if not bloque: continue
        L = bloque.split("\n")
        if L[0].startswith("#"):
            n = len(L[0]) - len(L[0].lstrip("#")); actual.append(f"<h{n}>{inline(L[0][n:].strip())}</h{n}>"); L = L[1:]
            if not L: continue
        m = re.match(r"!\[.*\]\((.+)\)", L[0])
        if m:
            ancho = "60%" if "pred_vs_true" in m[1] else "80%" if "physics" in m[1] else "100%"
            actual.append(f'<img style="width:{ancho}" src="{(ENTREGA / m[1]).resolve()}">'); L = L[1:]
            if not L: continue
        if L[0].startswith("|"):
            filas = [l for l in L if not l.startswith("|---")]
            actual.append("<table>" + "".join("<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in l.strip("|").split("|")) + "</tr>" for l in filas) + "</table>")
        elif L[0].startswith("- "):
            items = []
            for l in L:
                items.append(l[2:]) if l.startswith("- ") else items.__setitem__(-1, items[-1] + " " + l.strip())
            actual.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
        elif L[0].startswith("*") and L[0].endswith("*") and not L[0].startswith("**"):
            actual.append(f'<p class="cap">{inline(" ".join(L))}</p>')
        else:
            actual.append(f"<p>{inline(' '.join(L))}</p>")
    paginas.append(actual)
    return paginas


def main():
    paginas = convertir((ENTREGA / "SUMMARY_EN.md").read_text())
    tmp = Path(tempfile.mkdtemp())
    (tmp / "perfil").mkdir()
    (tmp / "perfil/user.js").write_text('user_pref("layout.css.devPixelsPerPx", "2.2");\n')
    imagenes = []
    for i, contenido in enumerate(paginas, 1):
        pie = f'<div class="pie"><span>TrustSEM · Challenge 3.19 · github.com/IEQ369/TrustSEM</span><span>{i} / {len(paginas)}</span></div>'
        (tmp / f"p{i}.html").write_text(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="page">{"".join(contenido)}{pie}</div></body></html>')
        png = tmp / f"p{i}.png"
        subprocess.run(["firefox", "--headless", "--no-remote", "--profile", str(tmp / "perfil"), "--window-size=1795,2323",
                        "--screenshot", str(png), f"file://{tmp / f'p{i}.html'}"], capture_output=True, timeout=120)
        imagenes.append(Image.open(png).convert("RGB"))
    destino = ENTREGA / "TrustSEM-summary.pdf"
    imagenes[0].save(destino, "PDF", resolution=imagenes[0].width / 8.5, save_all=True, append_images=imagenes[1:])
    for i, im in enumerate(imagenes, 1):
        im.save(tmp / f"vista{i}.png")
    print("PDF:", destino, f"{destino.stat().st_size / 1e6:.2f} MB", "| páginas:", len(imagenes), "| tamaño por página:", imagenes[0].size, "| vistas en", tmp)


if __name__ == "__main__":
    main()
