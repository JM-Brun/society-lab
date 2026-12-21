# Parcoursup 2026 — protocole d'audit documentaire des rapports CEV

**Statut :** protocole testé sur un pilote raisonné de 13 rapports accessibles ; manuel de codage opérationnel ajouté ; inventaire national et codage principal non réalisés.  
**Version :** 1.2 — 20 décembre 2026.

## 1. Objet et limites de l'audit

Les commissions d'examen des vœux (CEV) des formations examinent les candidatures et établissent les classements selon les modalités propres aux formations, dans le cadre juridique national. Les rapports publics d'analyse des candidatures constituent une trace documentaire utile pour comprendre les critères déclarés et les modalités d'examen.

L'objectif est de décrire :
- quels critères sont annoncés et comment ils sont formulés ;
- quelles informations du dossier sont déclarées comme prises en compte ;
- si des pondérations, seuils ou règles de départage sont explicités ;
- comment les rapports documentent les procédures, les outils et les interventions humaines ;
- dans quelle mesure les informations publiées sont comparables et auditables.

**Ce protocole ne permet pas**, à lui seul, de reconstituer les décisions individuelles, d'évaluer la qualité prédictive du classement, d'établir une discrimination ou de mesurer un effet causal. Un rapport public est une déclaration institutionnelle sur un processus, pas un échantillon des dossiers candidats ni une observation directe de toutes les délibérations.

La page Parcoursup mise à jour le 20 octobre 2026 annonce près de 19 000 rapports d'analyse des candidatures de la session 2026. Le communiqué ministériel du 16 décembre 2026 évoque 10 000 rapports publics d'examen des vœux de la session précédente, donc 2026 dans le calendrier de la campagne 2027. À titre historique, le ministère avait annoncé près de 14 000 rapports publics pour la session 2025 en décembre 2025. Les annonces de 19 000 et 10 000 portent apparemment sur la session 2026 mais emploient des formulations et périmètres qui ne sont pas explicités de manière identique ; leur divergence n'est pas résolue. Le chiffre de 14 000 concerne la session 2025 et ne doit pas être utilisé pour expliquer mécaniquement l'écart de 2026. Aucun chiffre annoncé ne constitue le dénominateur du pilote. Le corpus effectivement accessible doit être inventorié ou le périmètre des annonces réconcilié avant tout calcul de couverture.  
Sources : [modalités d'examen et rapports CEV 2026](https://www.parcoursup.gouv.fr/candidater-sur-parcoursup/comment-les-formations-examinent-les-candidatures-1357) ; [communiqué ministériel du 16 décembre 2026](https://www.enseignementsup-recherche.gouv.fr/fr/parcoursup-2027-une-session-plus-transparente-et-plus-lisible-s-ouvre-le-17-decembre-104856) ; [annonce des près de 14 000 rapports 2025](https://www.enseignementsup-recherche.gouv.fr/fr/parcoursup-2026-les-candidats-peuvent-consulter-loffre-de-formation-2026-100586).

## 2. Unités et périmètre

- **Unité documentaire primaire :** rapport public rattaché à une formation / procédure d'admission telle qu'identifiée sur Parcoursup.
- **Unité d'analyse :** une modalité d'examen ou un critère explicitement décrit dans un rapport.
- **Unité secondaire :** formation, établissement, famille de formation et session.
- **Population cible :** rapports publics accessibles pour la session 2026, sous réserve de vérifier le périmètre réel de publication.
- **Comparaison temporelle :** rapports 2025 uniquement si les champs, définitions et règles de publication sont suffisamment comparables avec 2026.

Ne pas assimiler automatiquement une fiche formation, une formation multi-campus, un groupe d'appel et une commission à une unité statistique indépendante. Documenter les regroupements et doublons éventuels.

## 3. Constitution du corpus

Le [plan de constitution du cadre d'échantillonnage](parcoursup-cev-2026-sampling-frame.md) précise la source cartographique ministérielle, l'unité, le dédoublonnage, l'inventaire des rapports accessibles, les strates, l'allocation cible et les règles de tirage. Il s'agit d'un plan : aucun export 2026 complet ni taux de disponibilité n'a encore été calculé.

### 3.1 Inventaire préalable

Le jeu ministériel [Cartographie des formations Parcoursup](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-cartographie_formations_parcoursup/information/) constitue un cadre potentiel des formations, pas un registre de rapports CEV. Filtrer la session par le champ `annee` et vérifier chaque fiche et son rapport. Le volume de 157 497 enregistrements affiché sur une vue du portail agrège plusieurs sessions et ne doit pas être interprété comme un nombre de formations en 2026.

Avant tout échantillonnage :
1. relever les rapports accessibles et la date de collecte ;
2. conserver l'identifiant public de la formation, l'établissement, la filière, la région, le secteur public/privé et le caractère sélectif/non sélectif lorsqu'ils sont documentés ;
3. enregistrer le statut d'accès (accessible, absent, lien brisé, contenu incomplet) ;
4. relever la version, la date de mise à jour et l'URL publique ;
5. dédupliquer les rapports sans fusionner des documents distincts.

Le nombre de rapports annoncés ne doit jamais être utilisé comme dénominateur tant que le nombre effectivement inventorié n'a pas été établi.

### 3.2 Échantillonnage

Un audit exhaustif peut être envisagé si le corpus réel est techniquement accessible et si les coûts de codage sont maîtrisés. À défaut, construire un échantillon stratifié et documenter le plan avant lecture détaillée.

Strates prioritaires :
- grandes familles de formation (licence, CPGE, BTS, BUT, écoles, formations sanitaires et sociales, autres) ;
- formation sélective / non sélective ;
- établissement public / privé lorsque l'information est fiable ;
- grandes régions ou académies ;
- taille/capacité de la formation, en classes définies à partir de la distribution observée.

Procédure recommandée :
1. produire le tableau de couverture du cadre d'échantillonnage ;
2. repérer les croisements vides ou trop rares ;
3. fixer une allocation par strate, avec sur-échantillonnage explicite des catégories rares pertinentes ;
4. tirer aléatoirement les unités à l'intérieur des strates lorsque le cadre le permet ;
5. conserver la graine, la liste des unités sélectionnées et les remplacements ;
6. constituer une réserve de rapports de remplacement dans chaque strate.

Un échantillon raisonné ou stratifié non proportionnel sert à comparer des pratiques documentaires ; il ne produit pas automatiquement des estimations représentatives de l'ensemble des formations. Le nouveau format annoncé pour la campagne 2027 prévoit notamment la publication du poids des critères et des doublettes de spécialités les plus représentées parmi les admis sur trois ans ; cette évolution constitue une rupture documentaire potentielle à isoler dans toute comparaison temporelle. Toute pondération descriptive exige des probabilités d'inclusion connues et un cadre suffisamment complet.

## 4. Grille de codage

Chaque champ doit distinguer trois états : **explicite**, **implicite / ambigu**, **non renseigné**. L'absence d'information dans le rapport ne signifie pas que le critère ou la pratique n'existe pas.

| Dimension | Éléments à relever |
|---|---|
| Identification | session, identifiant formation, établissement, famille, région, secteur, sélectivité, capacité si disponible |
| Nature du rapport | date, version, complétude, champs présents, lien et statut d'accès |
| Critères scolaires | notes, moyennes, progression, appréciations, classement, résultats par matière |
| Parcours et spécialités | voie du bac, spécialités, cohérence du parcours, attendus disciplinaires |
| Compétences et motivation | projet motivé, activités, expériences, engagement, compétences déclarées |
| Contexte du candidat | éléments de contexte explicitement mentionnés ; ne pas inférer des variables individuelles absentes |
| Pondération | coefficients numériques, hiérarchie qualitative, seuils, bonus/malus, règles de départage |
| Traitement des dossiers | présélection, classement, traitement des dossiers incomplets, ex æquo, pièces facultatives |
| Outils | traitement automatisé, aide au classement, critères paramétrés, outils déclarés et rôle exact |
| Intervention humaine | rôle attribué à la commission, examen individuel/collectif, possibilité de révision |
| Équité et obligations | quotas/priorités légales explicitement mentionnés, aménagements, prise en compte des situations particulières |
| Transparence | exemples, explications compréhensibles, précision des pondérations, limites et voies de recours |
| Qualité documentaire | précision, cohérence interne, vocabulaire opérationnel, ambiguïtés et contradictions |

Ne pas déduire qu'un critère est pondéré parce qu'il est mentionné. Distinguer pondération chiffrée, ordre de priorité, seuil éliminatoire et simple description. Distinguer également outil d'aide, classement automatisé et décision finale.

## 5. Fiabilité du codage

Le pilote de 13 rapports a testé la grille et conduit à distinguer explicitement pondération numérique, hiérarchie qualitative, seuil, critère éliminatoire, fonction algorithmique et contrôle humain. Le [manuel de codage opérationnel](parcoursup-cev-2026-codebook.md) fixe les états communs, les variables, les règles de décision, les localisateurs et les contrôles de fiabilité. Il reste provisoire : il doit être testé par un second codeur ou par recodage différé avant le codage principal. Le pilote initial a été réalisé par un seul codeur ; aucun accord inter-codeurs n'a été calculé.
- Piloter la grille sur 10 à 15 rapports diversifiés, puis réviser le manuel avant codage principal.
- Faire coder indépendamment au moins 20 % du corpus par deux personnes lorsque les ressources le permettent.
- Calculer l'accord brut ; utiliser un coefficient adapté (par exemple kappa de Cohen pour des catégories nominales à deux codeurs) lorsque les hypothèses et distributions le permettent.
- Documenter les désaccords, arbitrages et modifications du manuel.
- Ne pas masquer les catégories rares ou les désaccords en les regroupant après observation sans justification.

Si un seul codeur est disponible, effectuer un recodage différé d'un sous-échantillon et signaler que cela ne remplace pas une mesure inter-codeurs.

## 6. Analyse

Analyses descriptives possibles :
- fréquence des critères explicitement déclarés par famille de formation ;
- fréquence des pondérations chiffrées, seuils et règles de départage publiés ;
- proportion de rapports présentant des informations absentes ou ambiguës ;
- variation documentaire selon sélectivité, secteur, territoire et taille ;
- comparaison 2025/2026 limitée aux champs réellement comparables.

Présenter systématiquement les effectifs et dénominateurs, les données manquantes, les tailles de strate et la composition du corpus. Pour un échantillon non probabiliste, parler de **corpus audité** et non de représentativité nationale.

Les différences entre rapports peuvent refléter des pratiques différentes, mais aussi des formats de publication, des degrés de détail ou des obligations de déclaration variables.

## 7. Interprétations interdites sans données supplémentaires

Les rapports seuls ne permettent pas de conclure :
- que les critères annoncés sont ceux effectivement appliqués à chaque dossier ;
- que les pondérations déclarées correspondent exactement au calcul final du classement ;
- qu'un outil automatisé décide seul ou, inversement, qu'une intervention humaine garantit l'absence de biais ;
- qu'une différence de critères entre formations constitue une inégalité illégale ;
- qu'une absence de mention d'un critère prouve son absence d'utilisation ;
- qu'une différence de taux d'admission entre groupes démontre une discrimination ;
- qu'une bonne qualité rédactionnelle garantit une pratique équitable.

Pour étudier les effets sur les candidats, il faudrait des données adaptées sur les candidatures, les classements, les propositions, les inscriptions et les trajectoires, avec des variables pertinentes, des autorisations et des garanties de confidentialité. Les rapports publics ne remplacent pas ces données.

## 8. Éthique, droit et conservation

- Utiliser prioritairement les documents publics et respecter les conditions d'accès et de réutilisation.
- Ne pas collecter, publier ou inférer de données personnelles sur des candidats ou membres de commissions.
- Ne pas chercher à réidentifier des personnes ou des petits groupes.
- Conserver les URL, dates, versions et empreintes des fichiers ; séparer les documents bruts des extractions et codages.
- Vérifier les licences et droits de réutilisation avant redistribution des documents ou de larges extraits.
- Publier les résultats agrégés et les limites, pas des classements accusatoires d'établissements sur la base de documents incomplets.

## 9. Livrables attendus

1. Inventaire documenté du cadre de rapports accessibles.
2. Plan d'échantillonnage reproductible et liste des unités sélectionnées.
3. [Manuel de codage versionné](parcoursup-cev-2026-codebook.md), testé et révisé après les désaccords du pilote.
4. Corpus codé avec provenance, états de complétude et journal des arbitrages.
5. Rapport descriptif avec dénominateurs, incertitudes et limites.
6. Liste des questions non résolues nécessitant des données ou entretiens complémentaires.

**Critère de sortie :** aucun résultat sur les pratiques nationales n'est publié avant que le cadre d'échantillonnage, la grille, la fiabilité du codage et les limites d'inférence soient explicités.
