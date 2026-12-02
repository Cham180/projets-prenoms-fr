# Les prénoms en France depuis 1900

## Présentation

Ce projet explore l'évolution des prénoms donnés aux enfants nés en France depuis 1900. L'idée est de regarder comment certains prénoms gagnent ou perdent en popularité et de comparer les prénoms les plus attribués selon l'année et le sexe.

**Question étudiée :** comment la popularité des prénoms a-t-elle évolué au fil des générations ?

L'application a été réalisée avec Python et Streamlit. Elle utilise Pandas pour préparer les données et Plotly pour les graphiques.

## Données

La source utilisée est le fichier national des prénoms publié par l'INSEE.

- [Page officielle et téléchargements INSEE](https://www.insee.fr/fr/statistiques/8595130)
- Période couverte par l'édition utilisée : 1900 à 2025.
- Variables principales : sexe, prénom, période (année de naissance) et valeur (effectif).

Le tableau de bord télécharge le fichier national depuis le site de l'INSEE au premier lancement. Une option permet aussi d'importer manuellement le CSV national si le téléchargement automatique ne fonctionne pas.

**Précautions :** les effectifs sont arrondis au multiple de 5. Les données antérieures à 2012 ne couvrent pas Mayotte. Le fichier recense les naissances, pas les personnes vivant actuellement en France. Ces éléments doivent être pris en compte dans les comparaisons.

## Contenu du tableau de bord

Deux graphiques ont été retenus pour répondre directement à la question :

1. **Évolution des prénoms sélectionnés** : une courbe par prénom permet de suivre les variations au fil des années.
2. **Top 10 d'une année** : un graphique en barres permet de comparer les prénoms les plus attribués pour l'année choisie.

Des filtres permettent de choisir le sexe, la période et les prénoms à comparer. Les indicateurs affichés sont recalculés à partir de ces sélections.

## Règles d'intégrité graphique retenues

Les règles ci-dessous sont celles du support [GoldenViz – Intégrité](https://goldenviz.org/fr/integrity.html).

| Règle | Application dans le tableau de bord |
|---|---|
| 17 – Échelle appropriée | L'axe des valeurs du graphique en barres commence à zéro pour ne pas exagérer les écarts. |
| 18 – Type de graphique | Une courbe est utilisée pour l'évolution temporelle et des barres pour comparer des catégories. |
| 20 – Éviter les doubles axes | Aucun double axe n'est utilisé : les deux graphiques sont séparés et gardent chacun leur échelle. |
| 22 – Rapport hauteur/largeur | Les deux graphiques ont une hauteur définie et une largeur adaptée à l'écran pour garder une lecture confortable. |
| 24 – Cohérence des couleurs catégorielles | Un même prénom conserve la même couleur dans les visualisations où il apparaît. |

Les règles 19, 21, 23 et 25 sont également étudiées dans la première partie du travail, mais ne sont pas forcées dans le tableau de bord : il n'y a pas de palette continue, de graphique en aires, d'histogramme ni de valeurs positives et négatives à représenter. Les appliquer artificiellement n'aurait pas de sens ici.

La synthèse détaillée des neuf règles, avec les problèmes, les conséquences et les corrections possibles, se trouve dans [`PARTIE1_GOLDENVIZ.md`](PARTIE1_GOLDENVIZ.md).

## Installation et lancement

Il faut avoir Python 3.10 ou une version plus récente installé sur l'ordinateur.

Ouvrir un terminal dans le dossier du projet, puis exécuter les commandes suivantes.

```bash
# Créer un environnement virtuel
python3 -m venv .venv

# Activer l'environnement sur macOS / Linux
source .venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Lancer le tableau de bord
python3 -m streamlit run app.py
```

L'application s'ouvre ensuite dans le navigateur. Une connexion Internet est nécessaire pour télécharger automatiquement les données de l'INSEE. Il est également possible d'importer manuellement le fichier CSV depuis le panneau latéral.

L'application s'ouvre ensuite dans le navigateur. Une connexion Internet est nécessaire pour le téléchargement automatique des données. Sinon, télécharger le CSV national sur le site de l'INSEE et l'importer depuis le panneau latéral.

## Résultats et interprétation

Les résultats chiffrés doivent être relevés après exécution de l'application et choix des filtres. Ils ne sont pas inscrits à l'avance dans ce README afin de ne pas présenter des chiffres non vérifiés.

Pour commenter les résultats, on peut notamment relever :

- les prénoms dont le nombre d'attributions augmente ou diminue sur la période choisie ;
- l'année où un prénom sélectionné atteint son maximum dans la période étudiée ;
- les différences entre le classement d'une année ancienne et celui d'une année récente.

Les interprétations doivent toujours préciser les années, le sexe et les prénoms sélectionnés. Une hausse du nombre d'attributions ne signifie pas nécessairement que le prénom est devenu plus populaire relativement aux autres prénoms : il faut aussi tenir compte du nombre total de naissances et de la concentration des choix.

## Organisation du dépôt

```text
projet-prenoms-streamlit/
├── app.py
├── requirements.txt
├── README.md
├── PARTIE1_GOLDENVIZ.md
├── .gitignore
└── data/
    └── (facultatif : fichier CSV local)
```

## Technologies

- Python
- Streamlit
- Pandas
- Plotly

## Références

- [INSEE – Fichier des prénoms](https://www.insee.fr/fr/statistiques/8595130)
- [GoldenViz – Règles d'intégrité 17 à 25](https://goldenviz.org/fr/integrity.html)
