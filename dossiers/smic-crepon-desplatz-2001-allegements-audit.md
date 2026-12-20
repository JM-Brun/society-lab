---
id: "DOSSIER-smic-crepon-desplatz-2001-allegements"
title: "Crépon & Desplatz (2001) — audit de l'évaluation des allègements de cotisations"
domain: "economy-employment"
status: "provisional"
last_reviewed: "2026-12-20"
geographic_scope: ["France"]
temporal_scope: "1993–1997"
confidence: "low-to-moderate"
---

# Fiche d'audit — Crépon & Desplatz (2001), allègements de cotisations sur les bas salaires

- **Référence :** Bruno Crépon et Rozenn Desplatz, « Une nouvelle évaluation des effets des allégements de charges sociales sur les bas salaires », *Économie et Statistique*, no 348, 2001-8, p. 3–34 (numéro paru en mars 2002).
- **Texte primaire et commentaires :** [PDF intégral de l'INSEE/BnF](https://www.bnsp.insee.fr/ark:/12148/bc6p070n3zr.pdf) ; [notice INSEE](https://www.insee.fr/fr/statistiques/1376044) ; [notice Persée](https://www.persee.fr/doc/estat_0336-1454_2001_num_348_1_7420).
- **Statut de lecture :** lecture de l'article, des annexes méthodologiques, du commentaire de Yannick L'Horty et du commentaire de Guy Lacroix. Les estimations n'ont pas été reproduites.
- **Question :** quel a été l'effet des extensions des allègements patronaux sur les bas salaires entre 1995 et 1997 sur l'emploi et les performances des entreprises ?
- **Avertissement central :** cette étude évalue une réduction du coût employeur par les cotisations, pas une hausse du SMIC légal. Elle ne permet pas d'estimer directement l'effet d'une revalorisation contemporaine du SMIC.

## 1. Dispositif réellement évalué

L'étude porte sur les extensions des allègements patronaux de 1995 et 1996, dans la continuité des dispositifs instaurés en 1993. Pour un salarié rémunéré au SMIC, la réduction des cotisations patronales passe de 5,4 % du salaire brut en 1993 à 18,2 % à partir de septembre 1995. Le dispositif est ensuite fusionné en une ristourne dégressive jusqu'à 1,33 SMIC en octobre 1996.

Le traitement n'est pas une hausse du salaire minimum. C'est la baisse ex ante du coût moyen du travail résultant de la modification des barèmes de cotisations, calculée entreprise par entreprise à partir de la distribution des rémunérations observée en 1994.

Pour chaque entreprise, les auteurs appliquent aux rémunérations de 1994 :
- le barème de cotisations effectivement applicable en 1994 ;
- le barème fictif qui aurait été applicable en 1997.

La différence donne une mesure d'exposition mécanique à la réforme, maintenue indépendante des changements ultérieurs de composition salariale. Elle varie fortement selon la proportion de salariés à bas salaire : de 0 % pour les entreprises sans salarié sous 1,33 SMIC à environ 9,6 % pour celles dont tous les salariés sont au SMIC. La baisse moyenne ex ante du coût du travail est de 1,7 % dans l'échantillon.

## 2. Données et sélection de l'échantillon

Les auteurs apparient deux sources :
- les **BRN** (bénéfices réels normaux), qui renseignent les comptes et les performances des entreprises ;
- les **DADS**, qui renseignent l'emploi et la structure de la main-d'œuvre.

L'échantillon final comprend **87 720 entreprises** et **3 772 941 salariés** :
- 34 371 entreprises industrielles ;
- 53 349 entreprises du tertiaire.

La sélection est importante :
- entreprises présentes dans les BRN de 1993 à 1997 ;
- chiffre d'affaires au-dessus du seuil BRN de 3,5 millions de francs ;
- secteurs agricole, énergétique et financier exclus ;
- valeurs positives et taux de croissance bornés pour plusieurs variables comptables ;
- appariement BRN-DADS puis nettoyages statistiques successifs.

Au total, 87 720 entreprises sont retenues parmi 295 118 présentes dans les BRN sur la période, soit environ 30 %. Les nettoyages éliminent près de la moitié des entreprises industrielles et un peu plus de 60 % des entreprises de services. L'échantillon reste très grand, mais il n'est pas représentatif de toutes les entreprises françaises, notamment des plus petites et des secteurs exclus.

Les auteurs imposent un **panel cylindré** : les entreprises doivent être présentes sur la période requise pour calculer les évolutions entre 1994 et 1997. Les entreprises créées ou détruites pendant la période sont donc exclues. L'échantillon reproduit assez bien certaines évolutions agrégées, mais sous-estime la baisse des effectifs industriels et la hausse des effectifs tertiaires par rapport à la comptabilité nationale.

## 3. Stratégie d'identification : traitement continu, pas groupe témoin classique

Les allègements sont généraux : presque toutes les entreprises en bénéficient, mais à des degrés différents selon leur structure salariale. Il ne s'agit donc pas d'une expérience contrôlée avec un groupe traité et un groupe non traité tiré au hasard.

Les auteurs étendent le cadre de Rubin et Heckman à un **traitement continu** :
1. une régression paramétrique linéaire de l'évolution des performances sur l'intensité de la réduction ex ante et les contrôles ;
2. une approche conditionnant sur un score synthétique construit à partir des caractéristiques des entreprises ;
3. une estimation semi-paramétrique plus flexible, qui relâche la forme fonctionnelle de la relation.

Les variables de contrôle couvrent notamment les caractéristiques passées de l'entreprise, les chocs de demande et de productivité, la taille, le secteur, l'exposition à la concurrence, la situation financière et la structure des qualifications.

L'identification repose sur l'hypothèse que, conditionnellement à ces variables, l'exposition ex ante aux baisses de cotisations n'est pas corrélée aux déterminants non observés de l'évolution des performances. Cette hypothèse n'est pas garantie par une assignation aléatoire. Elle est d'autant plus importante que l'exposition est mécaniquement liée à la part des bas salaires, à la taille et au secteur de l'entreprise.

**Il ne s'agit pas d'une différence-de-différences classique.** Les résultats ne reposent pas sur un groupe non traité ni sur un événement unique avec une étude de pré-tendances. L'exercice compare des entreprises dont l'intensité de traitement ex ante diffère, après conditionnement sur les caractéristiques observées.

## 4. Résultats : trois estimateurs et une forte sensibilité de l'ordre de grandeur

Les résultats vont qualitativement dans le même sens, mais leur ampleur dépend de l'estimateur :
- les premières estimations paramétriques conduisent à des effets agrégés d'environ **1,3 % dans l'industrie** et **2,4 % dans le tertiaire** ;
- l'estimation semi-paramétrique, privilégiée par les auteurs pour sa flexibilité, aboutit à **2,6 % dans l'industrie** et **3,4 % dans le tertiaire** ;
- les estimations paramétriques conduisent à environ **290 000 emplois** créés ou sauvegardés, contre **460 000** avec l'estimation semi-paramétrique.

Pour l'estimation semi-paramétrique, les intervalles de confiance à 5 % des taux de croissance sont :
- industrie : 1,5 % à 3,8 % ;
- tertiaire : 1,9 % à 5,0 %.

L'extrapolation à l'ensemble de l'économie conduit à **460 000 emplois créés ou sauvegardés** entre 1994 et 1997, avec une fourchette de **255 000 à 670 000**. Les auteurs ventilent ce total en environ 220 000 emplois non qualifiés et 240 000 emplois qualifiés.

Ces valeurs sont des estimations conditionnelles à la stratégie et à l'échantillon, extrapolées à la structure nationale de l'emploi. Elles ne sont ni un décompte observé d'emplois, ni une estimation du nombre d'emplois nets aujourd'hui, ni un effet du SMIC légal.

### Hétérogénéité et mécanismes

Les résultats suggèrent à la fois :
- un effet de substitution entre catégories de qualification, avec une hausse relative de la part des emplois non qualifiés ;
- un effet de volume, les baisses de coûts pouvant se transmettre aux prix, soutenir les débouchés et augmenter la production.

Les auteurs infèrent une partie de l'effet de volume à partir de la hausse de la valeur ajoutée et de l'absence d'augmentation notable du taux de marge. Les prix au niveau des entreprises ne sont toutefois pas observés directement ; leur évolution est déduite indirectement des coûts unitaires et des marges.

Les estimations de la part des jeunes et des jeunes non qualifiés varient selon les spécifications : les modèles paramétriques produisent des élasticités positives, les semi-paramétriques des élasticités négatives, et les résultats ne sont pas toujours significatifs. Il n'est donc pas possible de présenter cette étude comme une preuve homogène d'un bénéfice pour l'emploi des jeunes.

## 5. Commentaires contradictoires publiés avec l'article

### Yannick L'Horty — sélection et absence de véritable groupe de contrôle

L'Horty souligne que 92,8 % des entreprises de l'échantillon, représentant 99 % de l'emploi, bénéficient des allègements. Il n'existe donc pratiquement pas de groupe non traité. En outre, les entreprises les plus exposées ont des caractéristiques spécifiques : les petites entreprises et le tertiaire sont surreprésentés parmi les entreprises à bas salaires.

La méthode continue et le grand nombre de variables de contrôle constituent une réponse à ce problème, mais ne rendent pas l'exposition exogène. La validité causale dépend de la capacité des contrôles à neutraliser les facteurs qui déterminent à la fois la structure salariale initiale et l'évolution future de l'emploi.

### Guy Lacroix — sensibilité à l'estimateur et effets d'équilibre général

Lacroix relève que l'estimation semi-paramétrique, privilégiée par les auteurs, produit systématiquement des effets plus élevés que les autres estimateurs. Sa flexibilité fonctionnelle est utile, mais elle s'accompagne d'une moindre précision et d'un recours plus indirect aux variables de contrôle. Il demande que les écarts entre estimateurs soient davantage expliqués et que les formes fonctionnelles soient testées.

Il souligne également plusieurs limites d'agrégation :
- le panel cylindré exclut les créations et destructions d'entreprises ; si les destructions dominent les créations, l'effet agrégé peut être surestimé ;
- les gains de parts de marché des entreprises bénéficiaires peuvent se faire au détriment d'autres entreprises ;
- les effets de substitution entre salariés peu et plus qualifiés peuvent exercer une pression sur les salaires au-dessus de 1,2 SMIC ;
- les effets de financement et les rétroactions macroéconomiques ne sont pas intégrés.

Ces commentaires ne démontrent pas que l'estimation est nulle. Ils identifient les conditions et les canaux par lesquels l'estimation microéconomique peut différer de l'effet net macroéconomique.

## 6. Limites décisives pour l'interprétation

1. **Traitement différent du SMIC :** l'étude mesure une baisse des cotisations patronales, pas une hausse du minimum légal.
2. **Exposition non aléatoire :** presque toutes les entreprises sont traitées à des degrés divers ; l'identification dépend de l'hypothèse de sélection sur observables.
3. **Sélection de l'échantillon :** BRN, seuil de chiffre d'affaires, secteurs exclus et nettoyages écartent une part importante des entreprises.
4. **Panel cylindré :** les créations et destructions d'entreprises ne sont pas intégrées directement dans l'estimation ; la conversion en emploi agrégé dépend donc d'hypothèses supplémentaires.
5. **Sensibilité aux spécifications :** les résultats semi-paramétriques sont plus élevés que les résultats paramétriques et moins précis.
6. **Équilibre partiel :** le financement des allègements, les interactions entre entreprises, les déplacements de parts de marché et les rétroactions macroéconomiques ne sont pas estimés.
7. **Effets sur les jeunes :** les signes varient selon les estimateurs et ne sont pas toujours significatifs.
8. **Pas de transposition directe :** le contexte institutionnel 1994–1997 et la structure des allègements diffèrent de la situation contemporaine.

## 7. Verdict et niveau de preuve

**Résultat à conserver :** dans l'échantillon d'entreprises étudié, une exposition ex ante plus forte aux extensions d'allègements de 1995–1996 est associée, après conditionnement sur de nombreuses caractéristiques, à une progression relative plus élevée de l'emploi. Les estimations sont positives dans les trois familles de modèles.

**Niveau de confiance :**
- **modéré** pour l'existence d'une association conditionnelle entre intensité des allègements et évolution de l'emploi dans l'échantillon retenu ;
- **faible à modéré** pour l'interprétation causale, compte tenu de l'exposition non aléatoire, de la quasi-absence de groupe non traité, de la sensibilité à l'estimateur et des limites du panel ;
- **faible** pour l'estimation agrégée de 460 000 emplois comme effet net macroéconomique, compte tenu des entrées/sorties d'entreprises et des effets de financement et d'équilibre général non pris en compte ;
- **nul** pour en déduire une élasticité de l'emploi à une hausse du SMIC légal.

**Règle éditoriale :** présenter 460 000 comme une estimation historique des emplois « créés ou sauvegardés » selon le modèle semi-paramétrique des auteurs, avec sa fourchette et les limites associées. Ne pas l'utiliser comme chiffre incontestable, ni comme mesure nette de créations observées, ni comme preuve de l'effet des hausses du SMIC.

## 8. Sources et localisateurs

- Crépon & Desplatz, article principal, pp. 3–24 : [PDF intégral INSEE/BnF](https://www.bnsp.insee.fr/ark:/12148/bc6p070n3zr.pdf).
- Données et constitution de l'échantillon : encadré 3, pp. 13–14 ; échantillon de 87 720 entreprises et 3,77 millions de salariés.
- Méthode et estimations : sections sur l'identification et les trois estimations, notamment tableaux 3 et 4 ; extrapolation nationale, pp. 17–18.
- Commentaire de Yannick L'Horty : pp. 25–30.
- Commentaire de Guy Lacroix : pp. 31–34.
- [Notice INSEE](https://www.insee.fr/fr/statistiques/1376044).
- [Notice Persée](https://www.persee.fr/doc/estat_0336-1454_2001_num_348_1_7420).
