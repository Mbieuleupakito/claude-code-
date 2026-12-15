"""Génère la checklist imprimable (PDF) depuis checklist_pleiades_RE2020.md.

Format du .md : sections « ## titre », lignes « - point | où dans Pléiades ».
Usage : python docs/guides/checklist_render.py
"""
from html import escape
from pathlib import Path
import re

ICI = Path(__file__).parent
SRC = ICI / "checklist_pleiades_RE2020.md"

CSS = """
@page { size: A4; margin: 12mm 12mm 14mm 12mm;
  @bottom-left { content: "Checklist RE2020 — Pléiades — DEEP-WATT"; font-size: 7.5pt; }
  @bottom-right { content: "page " counter(page) " / " counter(pages); font-size: 7.5pt; } }
html { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 8.6pt; color: #000; }
h1 { font-size: 14pt; margin: 0 0 2mm; border-bottom: 1.5pt solid #000; padding-bottom: 1mm; }
p { margin: 1.2mm 0; }
.entete p { font-size: 9.5pt; margin: 2.2mm 0; }
h2 { font-size: 10pt; margin: 3.5mm 0 1mm; background: #e6e6e6; border: 0.6pt solid #000;
  padding: 1mm 2mm; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; }
tr { page-break-inside: avoid; }
td { border: 0.5pt solid #000; padding: 1mm 1.6mm; vertical-align: middle; }
td.c { width: 6mm; text-align: center; }
td.c span { display: inline-block; width: 3.4mm; height: 3.4mm; border: 0.9pt solid #000; }
td.o { width: 52mm; font-size: 7.6pt; color: #222; }
.sign { margin-top: 5mm; border: 0.8pt solid #000; padding: 2mm 3mm; font-size: 9pt; page-break-inside: avoid; }
"""


def md_inline(t: str) -> str:
    t = escape(t)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)


def construire() -> str:
    lignes = SRC.read_text(encoding="utf-8").splitlines()
    titre, corps, table_ouverte, n = "", [], False, 0
    dans_entete = True
    for l in lignes:
        if l.startswith("title:"):
            titre = l.split(":", 1)[1].strip().strip('"')
            continue
        if l.strip() in ("---", "") or l.startswith("<!--"):
            continue
        if l.startswith("## "):
            if dans_entete:
                corps.append("</div>")
                dans_entete = False
            if table_ouverte:
                corps.append("</table>")
            corps.append(f"<h2>{md_inline(l[3:])}</h2><table>")
            table_ouverte = True
        elif l.startswith("- "):
            point, _, ou = l[2:].partition("|")
            n += 1
            corps.append(f'<tr><td class="c"><span></span></td><td>{md_inline(point.strip())}</td>'
                         f'<td class="o">{md_inline(ou.strip())}</td></tr>')
        else:
            corps.append(f"<p>{md_inline(l)}</p>")
    if table_ouverte:
        corps.append("</table>")
    corps.append('<div class="sign">Toutes les cases sont cochées : calcul lancé le ___ / ___ / ______'
                 ' &nbsp; Visa : ____________________</div>')
    html = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{escape(titre)}</title>'
            f"<style>{CSS}</style></head><body><h1>{escape(titre)}</h1><div class=\"entete\">"
            + "\n".join(corps) + "</body></html>")
    print(f"{n} points de contrôle")
    return html


if __name__ == "__main__":
    html = construire()
    from weasyprint import HTML
    HTML(string=html).write_pdf(ICI / "Checklist_Pleiades_RE2020.pdf")
