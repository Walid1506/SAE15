"""Collecte périodique de l'occupation des parkings de Montpellier Méditerranée Métropole.

Chaque relevé XML est ajouté à la fin du fichier <IDENTIFIANT>0.txt
(par exemple FR_MTP_ANTI0.txt), qu'analyse ensuite principal.py.

Utilisation :
    python parking.py                 # 24 relevés, un par heure
    python parking.py --releves 2 --intervalle 60
"""

import argparse
import time

import requests

URL_SOURCE = "https://data.montpellier3m.fr/sites/default/files/ressources/{}.xml"

PARKINGS = [
    'FR_MTP_ANTI', 'FR_MTP_COME', 'FR_MTP_CORU', 'FR_MTP_EURO', 'FR_MTP_FOCH', 'FR_MTP_GAMB',
    'FR_MTP_GARE', 'FR_MTP_TRIA', 'FR_MTP_ARCT', 'FR_MTP_PITO', 'FR_MTP_CIRC', 'FR_MTP_SABI',
    'FR_MTP_GARC', 'FR_CAS_SABL', 'FR_MTP_MOSS', 'FR_STJ_SJLC', 'FR_MTP_MEDC', 'FR_MTP_OCCI',
    'FR_CAS_VICA', 'FR_MTP_GA109', 'FR_MTP_GA250', 'FR_CAS_CDGA', 'FR_MTP_ARCE', 'FR_MTP_POLY',
]


def recuperer_releve(identifiant, url_source=URL_SOURCE):
    """Télécharge le relevé XML d'un parking. Renvoie None en cas d'échec."""
    try:
        reponse = requests.get(url_source.format(identifiant), timeout=15)
    except requests.RequestException as erreur:
        print(f"[{identifiant}] erreur réseau : {erreur}")
        return None

    # Une page HTML d'erreur ne doit pas être enregistrée comme un relevé
    if reponse.status_code != 200 or "<park>" not in reponse.text:
        print(f"[{identifiant}] relevé indisponible (HTTP {reponse.status_code})")
        return None

    return reponse.text


def enregistrer_releve(identifiant, xml):
    """Ajoute le relevé à la fin du fichier de données du parking."""
    with open(f"{identifiant}0.txt", "a", encoding="utf8") as fichier:
        fichier.write(xml.strip() + "\n")


def collecter(nb_releves, intervalle):
    for numero in range(1, nb_releves + 1):
        print(f"--- Relevé {numero}/{nb_releves}")
        enregistres = 0
        for identifiant in PARKINGS:
            xml = recuperer_releve(identifiant)
            if xml is not None:
                enregistrer_releve(identifiant, xml)
                enregistres += 1
        print(f"{enregistres}/{len(PARKINGS)} parkings enregistrés")

        if numero < nb_releves:
            time.sleep(intervalle)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Collecte de l'occupation des parkings de Montpellier")
    parser.add_argument("--releves", type=int, default=24, help="nombre de relevés (défaut : 24)")
    parser.add_argument("--intervalle", type=int, default=3600, help="secondes entre deux relevés (défaut : 3600)")
    arguments = parser.parse_args()

    collecter(arguments.releves, arguments.intervalle)
