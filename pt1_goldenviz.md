# Partie 1 — Étude des règles GoldenViz 17 à 25

## Introduction

Les règles GoldenViz permettent de vérifier qu'une visualisation représente correctement les données et ne conduit pas le lecteur à une mauvaise interprétation.

Cette partie présente les règles 17 à 25. Pour chacune, je présente le problème qu'elle cherche à éviter, les conséquences possibles sur la lecture du graphique et les corrections à appliquer.

## Règle 17 — Échelle appropriée

**Problème**

Une échelle mal choisie peut déformer la perception des écarts. Dans un graphique en barres, commencer l'axe vertical au-dessus de zéro peut donner l'impression que les différences entre les valeurs sont beaucoup plus importantes qu'elles ne le sont réellement.

**Conséquences sur l'interprétation**

Le lecteur risque de surestimer les écarts entre les catégories et de tirer des conclusions exagérées.

**Corrections possibles**

Pour un graphique en barres représentant des quantités, l'axe doit généralement commencer à zéro. Il faut également indiquer clairement les unités et conserver une échelle adaptée aux données.

## Règle 18 — Type de graphique adapté

**Problème**

Un graphique peut être difficile à comprendre lorsque son type ne correspond pas à la nature des données ou à la question étudiée.

**Conséquences sur l'interprétation**

Une mauvaise représentation peut suggérer des relations ou des évolutions qui n'existent pas. Par exemple, une courbe reliant des catégories indépendantes peut laisser penser qu'elles suivent un ordre naturel.

**Corrections possibles**

Le choix du graphique doit dépendre de la question posée et des données :
- Une courbe pour représenter une évolution dans le temps.
- Un graphique en barres pour comparer des catégories.
- Un nuage de points pour étudier une relation entre deux variables.
- Un histogramme pour représenter une distribution.

## Règle 19 — Qualité de la palette continue

**Problème**

Une palette de couleurs continues mal choisie peut créer de fausses différences entre les valeurs. Certaines couleurs peuvent attirer davantage l'attention et donner une importance excessive à certaines zones.

**Conséquences sur l'interprétation**

Le lecteur peut croire qu'il existe des ruptures ou des différences importantes alors qu'elles ne sont pas réellement présentes dans les données.

**Corrections possibles**

Il faut privilégier des palettes adaptées à la nature des valeurs :
- Une palette séquentielle pour représenter des valeurs allant de faibles à fortes.
- Une palette divergente lorsque les valeurs sont organisées autour d'un point central.
- Éviter les palettes arc-en-ciel qui peuvent rendre la lecture trompeuse.

## Règle 20 — Éviter les doubles axes

**Problème**

Un graphique avec deux axes verticaux peut rapprocher visuellement deux variables qui utilisent des unités ou des échelles différentes.

**Conséquences sur l'interprétation**

Le lecteur peut croire que deux évolutions sont liées ou qu'elles évoluent de manière similaire, alors que cette impression peut simplement venir du choix des échelles.

**Corrections possibles**

Il est préférable de représenter les variables dans deux graphiques distincts. Cela permet de comparer leurs évolutions sans créer de rapprochement artificiel.

## Règle 21 — Base des aires

**Problème**

Un graphique en aires utilise une surface remplie pour représenter les valeurs. Si cette surface ne repose pas sur une base cohérente, l'importance des variations peut être exagérée.

**Conséquences sur l'interprétation**

Le lecteur peut surestimer les variations et avoir une perception incorrecte de l'ampleur des valeurs.

**Corrections possibles**

La base du graphique doit être définie de manière cohérente. Pour des valeurs positives, il faut généralement utiliser une base à zéro afin de ne pas exagérer les surfaces représentées.

## Règle 22 — Rapport hauteur/largeur cohérent

**Problème**

Les proportions d'un graphique peuvent modifier la perception des évolutions. Un graphique trop large peut aplatir les variations, tandis qu'un graphique trop haut peut rendre les pentes excessivement importantes.

**Conséquences sur l'interprétation**

Le lecteur peut avoir une impression exagérée ou au contraire minimisée des évolutions représentées.

**Corrections possibles**

Il faut choisir des dimensions équilibrées et adaptées au type de graphique. Les proportions doivent permettre de lire facilement les tendances et de comparer les valeurs.

## Règle 23 — Qualité des classes d'histogramme

**Problème**

Le choix du nombre de classes dans un histogramme influence fortement la représentation d'une distribution.

**Conséquences sur l'interprétation**

Un nombre trop faible de classes peut masquer certaines caractéristiques de la distribution. À l'inverse, un nombre trop élevé peut faire apparaître des variations artificielles et rendre le graphique difficile à lire.

**Corrections possibles**

Il faut choisir un nombre de classes adapté aux données. Des méthodes comme celle de Freedman-Diaconis peuvent aider à déterminer un découpage initial pertinent.

## Règle 24 — Cohérence des couleurs catégorielles

**Problème**

Lorsque les mêmes catégories changent de couleur d'un graphique à l'autre, le lecteur peut avoir du mal à les reconnaître.

**Conséquences sur l'interprétation**

Une utilisation incohérente des couleurs peut provoquer des confusions et donner l'impression que certaines catégories sont différentes alors qu'il s'agit des mêmes éléments.

**Corrections possibles**

Il faut conserver une couleur stable pour une même catégorie dans l'ensemble du tableau de bord. Les couleurs doivent être choisies de manière cohérente et rester facilement distinguables.

## Règle 25 — Référence zéro pour les valeurs divergentes

**Problème**

Lorsqu'un graphique représente des valeurs positives et négatives, l'absence de référence à zéro rend la lecture plus difficile.

**Conséquences sur l'interprétation**

Le lecteur peut avoir du mal à distinguer les augmentations des diminutions et à comprendre l'importance des écarts.

**Corrections possibles**

Il faut afficher une ligne de référence au niveau zéro. Elle permet de distinguer clairement les valeurs positives et négatives.

## Conclusion

Les règles 17 à 25 montrent que le choix des échelles, des graphiques, des couleurs et des proportions influence directement la manière dont les données sont comprises.

Elles permettent de limiter les déformations visuelles et de produire des représentations plus fiables. Leur application dépend toutefois du type de graphique utilisé et des informations que l'on souhaite représenter.
