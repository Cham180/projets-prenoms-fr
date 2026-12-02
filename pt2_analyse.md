# Partie 2 — Analyse du tableau de bord

## 1. Présentation du projet

Ce projet consiste à étudier l'évolution des prénoms attribués en France depuis 1900.

L'objectif est de comprendre comment les prénoms évoluent au fil des générations, en observant les périodes pendant lesquelles certains prénoms deviennent plus ou moins populaires.

La problématique retenue est la suivante :

**Comment la popularité des prénoms a-t-elle évolué au fil des générations ?**

Pour répondre à cette question, un tableau de bord interactif a été réalisé avec Python et Streamlit.

## 2. Présentation des données

Les données proviennent du fichier national des prénoms publié par l'INSEE.

Source :
https://www.insee.fr/fr/statistiques/8595130

Le fichier utilisé correspond au millésime 2025 et contient les prénoms attribués à la naissance entre 1900 et 2025.

Les données permettent notamment d'étudier :
- Le prénom attribué.
- L'année de naissance.
- Le sexe.
- Le nombre d'attributions du prénom.

Il est important de préciser que les effectifs correspondent aux naissances enregistrées et non au nombre de personnes portant actuellement un prénom.

Les effectifs sont également arrondis au multiple de 5 le plus proche. Le périmètre géographique des données évolue au cours du temps, notamment avant 2012 où les données nationales sont indiquées hors Mayotte.

## 3. Fonctionnalités du tableau de bord

Le tableau de bord permet de sélectionner différents paramètres afin d'explorer les données.

Les filtres disponibles permettent notamment de :
- Sélectionner le sexe.
- Choisir une période d'étude.
- Sélectionner les prénoms à comparer.
- Choisir une année pour consulter le classement des prénoms.

Deux représentations principales permettent d'explorer les résultats.

**Évolution des prénoms**

Le graphique en courbes permet de suivre le nombre d'attributions de plusieurs prénoms au fil des années. Il facilite l'identification des périodes de hausse et de baisse.

**Classement des prénoms**

Le graphique en barres permet de comparer les prénoms les plus attribués pour l'année sélectionnée.

## 4. Analyse de l'évolution des prénoms

Pour étudier les évolutions, trois prénoms ont été sélectionnés : Louise, Emma et Jade.

L'observation de leurs évolutions permet de constater que leurs périodes de popularité ne sont pas identiques.

### Louise

Le prénom Louise atteint son maximum en 1901 avec **7 195 attributions**.

Ce résultat montre que Louise était particulièrement attribué au début du XXe siècle.

### Emma

Le prénom Emma atteint son maximum en 2006 avec **7 080 attributions**.

Sa période de plus forte attribution est donc beaucoup plus récente que celle de Louise. Cela illustre le renouvellement des prénoms les plus attribués au fil des générations.

### Jade

Le prénom Jade atteint son maximum en 2009 avec **5 505 attributions**.

Son maximum intervient quelques années après celui d'Emma. Cela montre que les périodes de popularité peuvent être proches sans être identiques.

### Comparaison des trois prénoms

| Prénom | Année du maximum | Nombre d'attributions |
|---|---:|---:|
| Louise | 1901 | 7 195 |
| Emma | 2006 | 7 080 |
| Jade | 2009 | 5 505 |

Les trois prénoms présentent donc des périodes de popularité différentes. Louise atteint son maximum au début du XXe siècle, tandis qu'Emma et Jade connaissent leurs maxima au début du XXIe siècle.

Cette comparaison illustre le renouvellement des prénoms attribués au fil des générations.

## 5. Interprétation générale

L'analyse des données montre que la popularité des prénoms évolue au cours du temps.

Certains prénoms connaissent une forte popularité à une période donnée, puis leur nombre d'attributions diminue. D'autres deviennent plus présents plusieurs décennies plus tard.

La comparaison de Louise, Emma et Jade permet d'illustrer ces différences de périodes.

Le tableau de bord permet ainsi de visualiser les évolutions et de comparer les prénoms selon les années sélectionnées.

## 6. Choix de visualisation et intégrité graphique

Plusieurs règles GoldenViz ont été prises en compte lors de la conception du tableau de bord.

- **Règle 17 — Échelle appropriée** : les graphiques en barres utilisent une échelle adaptée afin de ne pas exagérer les différences entre les valeurs.
- **Règle 18 — Type de graphique** : les courbes permettent de suivre les évolutions dans le temps, tandis que les barres facilitent la comparaison des prénoms.
- **Règle 19 — Palette continue** : aucune palette continue n'est nécessaire dans les graphiques actuels. Les couleurs sont utilisées de manière sobre.
- **Règle 20 — Doubles axes** : les graphiques ne reposent pas sur deux axes verticaux, ce qui évite les comparaisons visuelles trompeuses.
- **Règle 22 — Rapport hauteur/largeur** : les dimensions des graphiques sont adaptées afin de préserver leur lisibilité.
- **Règle 24 — Cohérence des couleurs catégorielles** : les couleurs permettent de distinguer les prénoms dans le graphique d'évolution.

Les règles 21 et 23 ne sont pas directement concernées, car le tableau de bord ne contient ni graphique en aires ni histogramme.

La règle 25 n'est pas directement mobilisée non plus, car les graphiques représentent des effectifs positifs et non des variations positives et négatives.

## 7. Limites de l'analyse

Certaines précautions sont nécessaires pour interpréter les résultats.

Tout d'abord, le nombre d'attributions ne correspond pas à la proportion de naissances portant un prénom. Le nombre total de naissances varie également selon les années.

Ensuite, les effectifs publiés par l'INSEE sont arrondis au multiple de 5 le plus proche.

Enfin, le périmètre géographique des données évolue au cours du temps. Ces éléments doivent être pris en compte lors de la comparaison de périodes éloignées.

## 8. Conclusion

Ce tableau de bord permet d'explorer l'évolution des prénoms attribués en France entre 1900 et 2025.

La comparaison de Louise, Emma et Jade met en évidence des périodes de popularité différentes. Louise atteint son maximum en 1901, tandis qu'Emma et Jade atteignent les leurs respectivement en 2006 et 2009.

Les filtres et les graphiques interactifs facilitent l'exploration des données et permettent de comparer les prénoms selon différentes périodes.

Ce travail montre ainsi comment la visualisation de données peut aider à comprendre les évolutions et les tendances au fil des générations.
