# Élections Présidentielles Françaises (2002–2022) — Analyse Longitudinale & Géospatiale

Étude statistique et cartographique couvrant **20 ans d'élections présidentielles françaises (1er tour : 2002, 2007, 2012, 2017, 2022)** à l'échelle départementale.

## Objectifs & Analyses

1. **Standardisation multi-décennale (`data_exploration.ipynb`)** :
   - Harmonisation des formats numériques hétérogènes (séparateurs décimaux, codes départements, unification des votes blancs et nuls).
   - Extraction des résultats par candidat à partir des structures CSV larges.
2. **Cartographie animée de l'abstention (Plotly + GeoJSON)** :
   - Jointure spatiale avec `data/departements.geojson` et carte choroplèthe animée département par département de 2002 à 2022.
3. **Recomposition du paysage politique (`Stacked Area`)** :
   - Évolution des grandes familles politiques et recul des partis traditionnels sur 20 ans.
4. **Décomposition hiérarchique du corps électoral (`Sunburst`)** :
   - Répartition détaillée entre inscrits, abstention, votes blancs/nuls et suffrages exprimés pour chaque scrutin.

## Structure du dépôt

```text
project-election/
├── data_exploration.ipynb                                          # Notebook principal d'analyse et visualisations Plotly
├── explore_data.py                                                 # Script rapide d'inspection des schémas CSV
└── data/
    ├── departements.geojson                                        # Contours géographiques des départements français
    ├── Presidentielle_2017_Resultats_Tour_1.csv                    # Résultats T1 2017
    ├── b5de8c5118fab4c029f7289c6a46fcf3ebfa0936d93d43805a734479294899.csv  # Données T1 2007
    ├── e9c9483d39e00030815089aca1e2939f9cb99a84b0136e43056790e47bb4f0.csv  # Données T1 2012
    ├── ca642c03c03b775fa08c48d200702048e9c68631e6851ffa34014af8195991.csv  # Données T1 2017
    └── resultats-par-niveau-dpt-t1-france-entiere.csv              # Résultats T1 2022
```

## Démarrage rapide

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas plotly ipywidgets jupyter
jupyter notebook data_exploration.ipynb
```
