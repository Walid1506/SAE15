# SAE 15 : analyse de l'occupation des parkings de Montpellier

Projet universitaire (SAE 15, janvier 2023) consacré au traitement de **données ouvertes**. Il collecte en temps réel l'état des parkings de Montpellier Méditerranée Métropole, puis analyse leur taux d'occupation. Une page web présente la démarche.

## Contenu

| Fichier | Rôle |
|---|---|
| `parking.py` | Collecte : interroge le flux XML de chaque parking à intervalle régulier et ajoute le relevé au fichier `<IDENTIFIANT>0.txt` |
| `principal.py` | Analyse : taux d'occupation par parking (moyenne, écart type, min, max) |
| `moyenne.py` | Fonctions statistiques (moyenne, écart type) |
| `tests/` | Tests unitaires des statistiques |
| `FR_*0.txt` | Jeu de données collecté du 24 au 26 janvier 2023 (un relevé par heure, 24 parkings) |
| `SITE/` | Site de présentation de la SAE (HTML, CSS, JavaScript) |

Format d'un relevé :

```xml
<park>
  <DateTime>2023-01-24T21:17:55</DateTime>
  <Name>ANTI</Name>
  <Status>Open</Status>
  <Free>0144</Free>
  <Total>0239</Total>
</park>
```

## Utilisation

Prérequis : Python 3.8 ou plus.

```bash
pip install -r requirements.txt

python principal.py                                  # analyse du jeu de données fourni
python parking.py --releves 24 --intervalle 3600     # nouvelle collecte : 24 relevés, un par heure
python -m unittest discover -s tests -t .            # tests
```

Extrait de l'analyse du jeu de janvier 2023 :

```text
Parking        Places Relevés  Moyenne Écart type   Min   Max
ARCT              450      23    81.1%       7.1%   68%   90%
Triangle          436      23    56.0%      18.2%   32%   86%
OCCI              627      23    44.8%      22.3%   16%   76%
...
17 parkings aux données à jour, occupation moyenne : 41.0%
Exclus de la moyenne (relevé jamais mis à jour par la source) : COME, CIRC, GAUMONT-OUEST, GAUMONT-EST
```

## Remarques

- **Source.** Les données venaient de `data.montpellier3m.fr/sites/default/files/ressources/<ID>.xml`. En décembre 2026, cette adresse renvoie une erreur 404 pour 23 parkings sur 24 : la Métropole a fait évoluer son portail open data. Le script ignore désormais ces erreurs au lieu de les enregistrer. Pour collecter de nouveau, il faut adapter `URL_SOURCE` dans `parking.py`.
- **Données figées.** Certains flux renvoyaient le même relevé, parfois daté de 2018, à chaque interrogation. L'analyse les détecte et les exclut de la moyenne globale.

## Historique

- **Janvier 2023** : collecte des données, scripts et site, réalisés dans le cadre de la SAE.
- **Décembre 2026** : reprise du code.
  - Collecte corrigée : boucle infinie, double requête, fichiers non fermés, pages d'erreur enregistrées comme relevés.
  - Calcul de la moyenne et de l'écart type corrigé.
  - Analyse des taux d'occupation ajoutée : prévue dans la SAE, elle n'avait pas pu être terminée.
  - Tests et documentation.

## Auteur

Walid ALI ([@Walid1506](https://github.com/Walid1506))
