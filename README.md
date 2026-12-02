# Partie 1 – Intégrité des visualisations

## Introduction

Pour cette première partie, j'ai étudié les règles 17 à 25 du support GoldenViz consacré à l'intégrité des visualisations.

L'objectif est de comprendre comment un graphique peut donner une mauvaise impression des données, même lorsque les chiffres sont corrects. Pour chaque règle, je présente le problème de représentation, ses conséquences sur la lecture et les corrections possibles.

## Règle 17 – Échelle appropriée

**Problème de représentation**

Un graphique en barres peut commencer à une valeur supérieure à zéro. Cela réduit artificiellement la longueur des barres et amplifie les différences entre les catégories.

**Conséquence sur la lecture**

Le lecteur peut avoir l'impression que les écarts entre les valeurs sont beaucoup plus importants qu'ils ne le sont réellement.

**Correction possible**

Pour un graphique en barres représentant des quantités, l'axe doit commencer à zéro. Il faut également conserver une échelle régulière et lisible.

## Règle 18 – Type de graphique

**Problème de représentation**

Le choix du graphique ne correspond pas toujours à la nature des données. Par exemple, utiliser un graphique circulaire pour suivre une évolution dans le temps rend la lecture moins évidente.

**Conséquence sur la lecture**

Les tendances et les comparaisons deviennent plus difficiles à comprendre. Le graphique peut également suggérer des relations qui n'existent pas.

**Correction possible**

Il faut choisir le graphique en fonction de la question étudiée. Une courbe convient à une évolution temporelle, des barres permettent de comparer des catégories, un nuage de points montre une relation et un histogramme représente une distribution.

## Règle 19 – Qualité de la palette continue

**Problème de représentation**

Une palette continue mal choisie, notamment une palette arc-en-ciel, peut créer des ruptures visuelles qui ne correspondent pas aux valeurs représentées.

**Conséquence sur la lecture**

Certaines zones peuvent sembler plus importantes ou plus différentes qu'elles ne le sont réellement. Le lecteur risque alors de mal interpréter les niveaux de valeurs.

**Correction possible**

Il est préférable d'utiliser une palette séquentielle pour représenter une progression ou une palette divergente lorsqu'une valeur centrale sépare deux directions. Les couleurs doivent évoluer de manière régulière.

## Règle 20 – Éviter les doubles axes

**Problème de représentation**

Un graphique peut présenter deux séries avec des unités ou des échelles différentes sur un même espace, chacune disposant de son propre axe vertical.

**Conséquence sur la lecture**

Le lecteur peut croire que les deux séries évoluent ensemble parce que leurs courbes se croisent ou présentent des formes similaires. Cette ressemblance peut simplement provenir du réglage des axes.

**Correction possible**

Il est préférable de séparer les graphiques lorsque les unités sont différentes. Si deux axes sont indispensables, leurs unités et leurs échelles doivent être clairement indiquées.

## Règle 21 – Base des aires

**Problème de représentation**

Un graphique en aires peut utiliser une base tronquée ou mal définie. La surface remplie donne alors une impression exagérée des variations.

**Conséquence sur la lecture**

Le lecteur peut surestimer l'importance des évolutions représentées à cause de la surface colorée.

**Correction possible**

Lorsqu'une aire représente une quantité, elle doit partir de zéro. Il faut éviter les bases tronquées et indiquer clairement toute autre référence utilisée.

## Règle 22 – Rapport hauteur/largeur cohérent

**Problème de représentation**

Un graphique peut être beaucoup trop large ou trop haut par rapport à son contenu.

**Conséquence sur la lecture**

Un graphique très large peut donner l'impression que les variations sont faibles. À l'inverse, un graphique trop haut peut rendre les pentes particulièrement fortes.

**Correction possible**

Il faut choisir des dimensions adaptées aux données, conserver des proportions raisonnables et vérifier que le graphique reste lisible sur différents écrans.

## Règle 23 – Qualité des classes d'histogramme

**Problème de représentation**

Le découpage d'un histogramme peut comporter trop peu ou trop de classes. La largeur des intervalles peut également être mal adaptée aux données.

**Conséquence sur la lecture**

Avec trop peu de classes, certaines informations disparaissent. Avec trop de classes, des variations aléatoires peuvent sembler former des groupes importants.

**Correction possible**

Il faut choisir un nombre de classes et une largeur d'intervalle adaptés à la distribution étudiée. Il est également nécessaire de vérifier que la forme générale reste compréhensible.

## Règle 24 – Cohérence des couleurs catégorielles

**Problème de représentation**

Une même catégorie peut changer de couleur d'un graphique à l'autre sans raison particulière.

**Conséquence sur la lecture**

Le lecteur peut penser qu'il s'agit de catégories différentes ou avoir du mal à reconnaître une catégorie déjà observée.

**Correction possible**

Il faut attribuer une couleur stable à chaque catégorie et conserver cette correspondance dans l'ensemble du tableau de bord.

## Règle 25 – Référence zéro pour les valeurs divergentes

**Problème de représentation**

Un graphique qui représente des valeurs positives et négatives peut ne pas afficher clairement la référence zéro.

**Conséquence sur la lecture**

Il devient plus difficile de distinguer les valeurs situées au-dessus de zéro de celles situées en dessous. Le sens des variations peut être mal interprété.

**Correction possible**

Il faut ajouter une ligne horizontale visible au niveau zéro et conserver une échelle qui permet de distinguer les deux côtés de cette référence.

## Conclusion et lien avec le tableau de bord

Ces neuf règles montrent qu'une visualisation ne doit pas seulement être esthétique. Elle doit également représenter les données de manière fidèle pour éviter les mauvaises interprétations.

Dans mon tableau de bord sur les prénoms en France, plusieurs règles sont directement appliquées :

- La règle 17 est respectée grâce à des axes qui commencent à zéro pour les graphiques représentant des effectifs.
- La règle 18 est appliquée avec une courbe pour suivre l'évolution des prénoms et un graphique en barres pour comparer les prénoms les plus attribués.
- La règle 20 est respectée car les deux graphiques sont séparés et n'utilisent pas de doubles axes.
- La règle 22 est prise en compte grâce à une hauteur définie et une largeur adaptée à l'écran.
- La règle 24 est appliquée en conservant une couleur stable pour chaque prénom.

Les règles 19, 21, 23 et 25 sont étudiées mais ne sont pas directement utilisées dans l'application. Les graphiques retenus ne nécessitent pas de palette continue, de graphique en aires, d'histogramme ou de représentation de valeurs positives et négatives.

Il n'était donc pas nécessaire d'ajouter artificiellement des graphiques uniquement pour appliquer ces règles.

## Source

- GoldenViz – Les 25 règles d'or de la visualisation de données, partie Intégrité.
  https://goldenviz.org/fr/integrity.html
# Partie 2 – Tableau de bord interactif sur les prénoms en France

## 1. Présentation du sujet

Pour cette deuxième partie, j'ai choisi d'étudier l'évolution des prénoms donnés aux enfants nés en France depuis 1900.

La question à laquelle je souhaite répondre est la suivante :

**Comment la popularité des prénoms a-t-elle évolué au fil des générations ?**

L'objectif est de comparer plusieurs prénoms sur une longue période et d'observer les changements de tendances. Le tableau de bord permet également de consulter les prénoms les plus attribués pour une année donnée.

## 2. Source des données

Les données proviennent du fichier national des prénoms publié par l'INSEE.

Les principales variables utilisées sont :

- Le sexe de l'enfant.
- Le prénom attribué.
- L'année de naissance.
- Le nombre d'attributions du prénom.

Le jeu de données couvre les naissances de 1900 à 2025 dans l'édition utilisée.

Les effectifs sont arrondis au multiple de 5. Les données antérieures à 2012 ne couvrent pas Mayotte. Le fichier recense les naissances et non les personnes vivant actuellement en France.

Source : https://www.insee.fr/fr/statistiques/8595130

## 3. Technologies utilisées

L'application a été développée avec Python et Streamlit.

Les principales bibliothèques utilisées sont :

- Pandas pour le traitement et la préparation des données.
- Plotly pour la création des graphiques interactifs.
- Streamlit pour construire l'interface et gérer les filtres.

Les données sont téléchargées automatiquement depuis le site de l'INSEE au lancement de l'application. Un import manuel du fichier CSV est également possible.

## 4. Présentation des fonctionnalités

Le tableau de bord contient plusieurs filtres dans le panneau latéral.

- Le sexe permet de sélectionner les filles, les garçons ou l'ensemble des naissances.
- La période permet de choisir les années étudiées.
- L'année du classement permet de consulter les prénoms les plus attribués pour une année précise.
- La sélection des prénoms permet de comparer plusieurs prénoms sur la période choisie.

Trois indicateurs sont également affichés :

- Le prénom le plus donné pour l'année du classement.
- L'effectif correspondant à ce prénom.
- Le nombre total d'attributions des prénoms sélectionnés sur la période étudiée.

## 5. Analyse des visualisations

### Graphique 1 – Évolution des prénoms sélectionnés

Le premier graphique représente l'évolution du nombre d'attributions de chaque prénom au fil des années.

Il permet de repérer les périodes pendant lesquelles un prénom devient plus ou moins fréquent.

Avec les paramètres utilisés lors de la consultation de l'application, trois prénoms sont comparés : Emma, Jade et Louise.

La courbe de Louise montre une forte présence au début de la période étudiée, suivie d'une diminution importante au fil des décennies.

Emma connaît une progression marquée à partir de la fin du XXe siècle. Sa courbe atteint un niveau élevé avant de diminuer sur les années suivantes.

Jade connaît également une progression importante, mais son évolution intervient plus tardivement. Sa courbe augmente fortement avant de redescendre.

Ces trois trajectoires montrent que les prénoms ne suivent pas tous la même évolution. Certains sont davantage attribués à une période donnée, puis deviennent moins fréquents lorsque les générations changent.

### Graphique 2 – Les dix prénoms les plus donnés

Le deuxième graphique présente les dix prénoms les plus attribués pour l'année sélectionnée.

Il permet de comparer directement les prénoms les plus fréquents et de voir lesquels occupent les premières places du classement.

Avec le filtre réglé sur l'année 2025 et le sexe « Tous », l'application affiche Gabriel comme prénom le plus attribué, avec un effectif de 4 625.

Ce graphique complète le premier. Alors que la courbe permet d'observer les évolutions sur une longue période, le classement donne une photographie des prénoms les plus attribués pour une année précise.

## 6. Analyse des indicateurs

Lors de la consultation avec les filtres suivants :

- Sexe : Tous.
- Période : 1900 à 2025.
- Prénoms sélectionnés : Emma, Jade et Louise.
- Année du classement : 2025.

L'application affiche les résultats suivants :

| Indicateur | Résultat |
|---|---:|
| Prénom le plus donné en 2025 | Gabriel |
| Effectif de ce prénom | 4 625 |
| Naissances des prénoms sélectionnés sur la période | 574 610 |

Le total de 574 610 correspond à la somme des effectifs d'Emma, Jade et Louise sur la période sélectionnée. Il ne représente pas le nombre de naissances d'une seule année.

Ces indicateurs permettent de compléter la lecture des graphiques et de donner des repères chiffrés à l'analyse.

## 7. Interprétation générale

L'observation des courbes met en évidence des changements dans les choix de prénoms au fil des générations.

Louise est particulièrement présente au début de la période étudiée, tandis qu'Emma et Jade connaissent une progression plus tardive.

Ces évolutions montrent que les prénoms peuvent connaître des périodes de forte popularité, puis perdre progressivement leur place dans les choix des parents.

Le classement de 2025 apporte un autre point de vue. Gabriel apparaît comme le prénom le plus attribué lorsque les deux sexes sont regroupés. Cela permet de constater que les prénoms les plus fréquents aujourd'hui ne sont pas nécessairement ceux qui dominaient au début du XXe siècle.

Il faut toutefois rester prudent dans l'interprétation. Les effectifs représentent des nombres d'attributions et non une proportion parmi l'ensemble des naissances. Le nombre total de naissances varie selon les années. Une hausse des effectifs ne signifie donc pas automatiquement que la popularité relative d'un prénom a augmenté dans les mêmes proportions.

## 8. Intégrité graphique

Plusieurs règles de GoldenViz ont été prises en compte dans la conception du tableau de bord.

- Les axes des graphiques représentant des effectifs commencent à zéro.
- Les courbes sont utilisées pour représenter les évolutions temporelles.
- Les barres sont utilisées pour comparer les catégories.
- Les deux visualisations sont séparées et ne reposent pas sur des doubles axes.
- Les couleurs associées aux prénoms sont conservées d'un graphique à l'autre.
- Les dimensions des graphiques sont adaptées à leur contenu et à la largeur de l'écran.

Ces choix permettent de faciliter la lecture et de limiter les risques d'interprétation trompeuse.

## 9. Limites de l'analyse

Cette étude présente plusieurs limites.

Tout d'abord, les effectifs sont arrondis au multiple de 5 par l'INSEE. Les valeurs ne sont donc pas toujours exactes.

Ensuite, les données antérieures à 2012 ne couvrent pas Mayotte. Il faut en tenir compte lors des comparaisons historiques.

Enfin, l'analyse repose sur le nombre d'attributions des prénoms. Elle ne permet pas à elle seule de mesurer leur popularité relative sans tenir compte du nombre total de naissances chaque année.

## 10. Conclusion

Ce tableau de bord permet de visualiser les changements de popularité des prénoms en France sur une période de plus d'un siècle.

La comparaison des courbes montre que les choix évoluent selon les générations. Certains prénoms connaissent une forte popularité pendant une période donnée, tandis que d'autres deviennent plus fréquents plusieurs décennies plus tard.

Le classement annuel permet de compléter cette analyse en identifiant les prénoms les plus attribués pour une année précise.

L'utilisation de filtres rend l'application interactive et permet à chacun de réaliser ses propres comparaisons selon le sexe, la période et les prénoms choisis.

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
