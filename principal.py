"""Analyse des relevés collectés par parking.py.

Pour chaque fichier <IDENTIFIANT>0.txt, calcule le taux d'occupation
((places totales - places libres) / places totales) à chaque relevé,
puis sa moyenne et son écart type sur la période.

Utilisation :
    python principal.py
"""

import glob
import re
import xml.etree.ElementTree as ET

from moyenne import ecarType, moyenneL

# Chaque relevé ajouté par parking.py commence par sa propre déclaration XML
SEPARATEUR_RELEVES = re.compile(r"<\?xml[^>]*\?>")


def lire_releves(chemin):
    """Renvoie la liste des relevés valides d'un fichier : (date, nom, libres, total)."""
    with open(chemin, encoding="utf8") as fichier:
        contenu = fichier.read()

    releves = []
    for bloc in SEPARATEUR_RELEVES.split(contenu):
        bloc = bloc.strip()
        if not bloc.startswith("<park>"):
            continue  # bloc vide ou page d'erreur HTML
        try:
            park = ET.fromstring(bloc)
            libres = int(park.findtext("Free"))
            total = int(park.findtext("Total"))
        except (ET.ParseError, TypeError, ValueError):
            continue
        if total > 0:
            releves.append((park.findtext("DateTime"), park.findtext("Name"), libres, total))
    return releves


def analyser(chemin):
    releves = lire_releves(chemin)
    if not releves:
        return None
    taux = [(total - libres) / total for _, _, libres, total in releves]
    dates = {date for date, _, _, _ in releves}
    return {
        "parking": releves[0][1],
        "releves": len(releves),
        "debut": releves[0][0],
        "fin": releves[-1][0],
        "capacite": releves[-1][3],
        "moyenne": moyenneL(taux),
        "ecart_type": ecarType(taux),
        "min": min(taux),
        "max": max(taux),
        # La source renvoie parfois indéfiniment le même relevé : données non mises à jour
        "fige": len(releves) > 1 and len(dates) == 1,
    }


def main():
    resultats, ignores = [], []
    for chemin in sorted(glob.glob("FR_*0.txt")):
        resultat = analyser(chemin)
        (resultats if resultat else ignores).append(resultat or chemin)

    resultats.sort(key=lambda r: r["moyenne"], reverse=True)

    print(f"{'Parking':<14} {'Places':>6} {'Relevés':>7} {'Moyenne':>8} {'Écart type':>10} {'Min':>5} {'Max':>5}")
    for r in resultats:
        print(f"{r['parking']:<14} {r['capacite']:>6} {r['releves']:>7} "
              f"{r['moyenne']:>8.1%} {r['ecart_type']:>10.1%} {r['min']:>5.0%} {r['max']:>5.0%}"
              + ("  (données figées)" if r["fige"] else ""))

    fiables = [r for r in resultats if not r["fige"]]
    if fiables:
        moyenne_globale = moyenneL([r["moyenne"] for r in fiables])
        print(f"\n{len(fiables)} parkings aux données à jour, occupation moyenne : {moyenne_globale:.1%}")
        print(f"Période : {min(r['debut'] for r in fiables)} → {max(r['fin'] for r in fiables)}")
    figes = [r["parking"] for r in resultats if r["fige"]]
    if figes:
        print(f"Exclus de la moyenne (relevé jamais mis à jour par la source) : {', '.join(figes)}")
    if ignores:
        print(f"Fichiers sans relevé exploitable : {', '.join(ignores)}")


if __name__ == "__main__":
    main()
