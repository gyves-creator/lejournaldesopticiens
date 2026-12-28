"""Diagnostic temporaire : à quelle étape les dépêches sont-elles écartées ?"""
import re, sys
sys.path.insert(0, ".")
from datetime import timedelta
from pipeline.util import charger_config, maintenant
from pipeline.sources import lire_flux
cfg = charger_config(); P = cfg["publication"]
commun = re.compile(P["exclure_partout"], re.I)
limite = maintenant() - timedelta(hours=P["fenetre_heures"])
for rub in cfg["rubriques"]:
    f = re.compile(rub["filtre"], re.I); ex = re.compile(rub["exclure"], re.I) if rub.get("exclure") else None
    tot = rec = fil = 0; exemples = []
    for url in rub["flux"]:
        try: deps = lire_flux(url)
        except Exception as e: print("  flux en erreur", e); continue
        for d in deps:
            tot += 1
            t = d["titre"] + " " + d["resume"]
            recent = d["date"] is None or d["date"] >= limite
            ok_f = bool(f.search(t)); ok_ex = not (ex and ex.search(t)); ok_c = not commun.search(t)
            if recent: rec += 1
            if recent and ok_f and ok_ex and ok_c: fil += 1
            if len(exemples) < 6: exemples.append((d["date"].strftime("%d/%m") if d["date"] else "?", "R" if recent else "-", "F" if ok_f else "-", "E" if ok_ex else "x", "C" if ok_c else "x", d["titre"][:90]))
    print(f"[{rub['nom']}] total {tot} · récentes {rec} · gardées {fil}")
    for e in exemples: print("   ", *e)
