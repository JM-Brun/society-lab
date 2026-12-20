# Parcoursup — manuel de codage des rapports CEV

**Version :** 1.0 — 20 décembre 2026  
**Statut :** manuel opérationnel provisoire, dérivé du pilote de 13 rapports ; à tester avant codage élargi.  
**Unité :** rapport public d'examen des vœux d'une formation et d'une session.

## 1. Principe général

Coder ce que le rapport dit explicitement, pas ce que le lecteur suppose que la formation fait. Une absence d'information est un résultat documentaire (« non renseigné »), pas la preuve que la pratique correspondante n'existe pas.

Chaque valeur doit être accompagnée d'un extrait court ou d'un localisateur (page, rubrique, tableau). Les formulations institutionnelles doivent être conservées lorsqu'elles sont déterminantes. Ne pas transformer une catégorie qualitative en score numérique.

## 2. États communs

Pour chaque variable substantielle, utiliser l'un des états suivants :

- `EXPLICIT` : information directement et clairement déclarée.
- `AMBIGUOUS` : information présente mais formulation, portée ou opérationnalisation incertaine.
- `NOT_REPORTED` : le rapport ne renseigne pas l'information après examen de la rubrique pertinente.
- `NOT_APPLICABLE` : variable non pertinente au regard de la procédure décrite.
- `CONFLICTING` : deux passages du même rapport donnent des informations incompatibles.

Ne pas coder une rubrique non lue comme `NOT_REPORTED` : utiliser `NOT_ASSESSED` dans le journal de travail jusqu'à vérification.

## 3. Identification et qualité du document

| Variable | Définition / règle |
|---|---|
| `session` | Année de la campagne à laquelle se rapporte le rapport, pas l'année de consultation. |
| `formation_id` | Identifiant Parcoursup stable si accessible ; sinon identifiant provisoire explicitement marqué. |
| `formation_name` | Intitulé exact du rapport. |
| `institution` | Établissement responsable de la formation ; distinguer site, composante et établissement. |
| `family` | Licence, CPGE, BTS, BUT, DEUST, diplôme d'école, sanitaire/social, autre ; conserver aussi l'intitulé fin. |
| `sector` | Public, privé sous contrat, privé hors contrat, indéterminé ; ne pas déduire du seul nom. |
| `selectivity` | Sélectif / non sélectif / conditionnel ou sous tension / indéterminé, à partir de la qualification officielle applicable à la formation. |
| `territory` | Académie et région du site concerné ; les formations multi-sites sont codées par site lorsque le rapport le permet. |
| `document_date` | Date de production ou de mise à jour si visible. |
| `consulted_at` | Date de consultation du document. |
| `document_status` | Complet, incomplet, lien inaccessible, extraction partielle, texte non exploitable. |
| `page_locator` | Page, tableau, rubrique ou paragraphe justifiant chaque codage. |

## 4. Critères d'examen

Coder séparément les familles de critères suivantes. Une même formation peut en mobiliser plusieurs.

| Code | Famille | Exemples non exhaustifs |
|---|---|---|
| `ACADEMIC_RESULTS` | Résultats scolaires | Notes, moyennes, rang, progression, résultats au bac. |
| `SUBJECTS` | Disciplines et spécialités | EDS, matières requises ou valorisées, cohérence disciplinaire. |
| `WORK_METHOD` | Méthode de travail | Assiduité, autonomie, organisation, régularité. |
| `SKILLS` | Compétences | Compétences déclarées, numériques, linguistiques, techniques. |
| `MOTIVATION` | Projet et motivation | Projet motivé, intérêt pour la formation, connaissance des débouchés. |
| `EXPERIENCE` | Expériences et engagement | Activités, stages, bénévolat, responsabilités, réalisations. |
| `PERSONAL_QUALITIES` | Qualités personnelles | Savoir-être, comportement, capacité relationnelle. |
| `INTERVIEW_TEST` | Épreuves | Entretien, concours, test, épreuve écrite ou orale. |
| `CONTEXTUAL` | Contexte | Environnement scolaire, parcours antérieur, éléments de contexte explicitement cités. |
| `OTHER` | Autre | Décrire précisément, sans créer de catégorie ad hoc si une catégorie existante convient. |

Pour chaque critère : relever le libellé original, la famille normalisée, l'état commun, la source dans le rapport et la population concernée. Ne jamais inférer un critère à partir d'une simple description générale de la formation.

## 5. Pondérations, seuils et règles de décision

Ces dimensions sont indépendantes ; plusieurs peuvent coexister.

| Variable | Valeurs / règle |
|---|---|
| `numeric_weight` | `EXPLICIT` uniquement si un coefficient, pourcentage, barème ou formule chiffrée est publié ; enregistrer la valeur et son dénominateur. |
| `qualitative_priority` | Relever exactement « essentiel », « très important », « important », « complémentaire », etc. ; ne jamais convertir ces libellés en poids. |
| `threshold` | Seuil numérique (ex. note minimale), seuil qualitatif, règle d'admissibilité ou non renseigné ; distinguer seuil de présélection et seuil final. |
| `eliminatory_rule` | Règle explicitement présentée comme éliminatoire ou motif de non-classement ; distinguer règle opérationnelle et simple critère défavorable. |
| `tie_break` | Règle explicite de départage des ex æquo ; enregistrer l'ordre exact des critères. |
| `bonus_penalty` | Bonus, malus ou points additionnels explicites ; ne pas assimiler à une pondération générale. |
| `formula_completeness` | Formule reproductible / partielle / absente ; reproductible signifie qu'un lecteur peut recalculer le score avec les variables, coefficients et transformations publiés. |

**Règle de décision :** la mention « très important » n'est jamais un coefficient numérique. Une moyenne pondérée sans liste exhaustive des variables et coefficients est codée comme pondération numérique partielle, pas comme formule reproductible. Un seuil d'admissibilité ne doit pas être interprété comme le seuil du classement final.

## 6. Traitements algorithmiques et outils

Coder séparément l'existence déclarée d'un traitement et sa fonction.

| Variable | Valeurs / règle |
|---|---|
| `algorithm_declared` | Oui explicite / non explicite / ambigu / non renseigné. |
| `algorithm_function` | Calcul de notes ; agrégation ; pondération ; préclassement ; classement ; départage ; contrôle de cohérence ; autre ; fonction non précisée. Plusieurs valeurs autorisées. |
| `algorithm_inputs` | Variables déclarées comme entrées ; conserver les noms et la granularité du rapport. |
| `algorithm_output` | Note, score, ordre, groupe, alerte ou sortie non précisée. |
| `parameter_disclosure` | Paramètres publiés intégralement / partiellement / non publiés. |
| `tool_type` | Outil interne, tableur, logiciel, outil externe, non précisé ; ne pas deviner le fournisseur. |
| `automation_scope` | Étape automatisée explicitement circonscrite / portée ambiguë / non renseignée. |

Ne pas appeler « algorithme » toute utilisation d'un tableur sans déclaration ou description d'un traitement calculatoire. À l'inverse, un calcul automatisé de moyenne ou un préclassement paramétré est codé comme traitement algorithmique si le rapport le décrit explicitement. Ne pas confondre outil d'aide, classement produit par un outil et décision finale.

## 7. Intervention humaine

| Variable | Valeurs / règle |
|---|---|
| `human_review` | Lecture individuelle, double lecture, examen collectif, contrôle d'erreur, révision du score, commission plénière, entretien, validation hiérarchique, autre. |
| `human_stage` | Avant calcul, après préclassement, avant classement final, après classement, étape non précisée. |
| `human_authority` | Capacité de modifier les notes, critères, scores ou ordre explicitement décrite / limitée / non renseignée. |
| `review_coverage` | Tous les dossiers, dossiers présélectionnés, cas litigieux, échantillon, non renseigné. |
| `human_influence` | Influence quantifiée / illustrée par des exemples / seulement affirmée / non renseignée. |

La présence d'une commission ou d'une validation hiérarchique ne prouve pas qu'elle a modifié les résultats. Coder séparément la possibilité de révision et la preuve d'une révision effective.

## 8. Égalité de traitement et transparence

- `legal_priority` : taux de boursiers, priorité géographique, priorités BTS/BUT, autres priorités explicitement décrites.
- `accessibility_adjustment` : aménagements ou dispositions particulières explicitement mentionnés.
- `anonymization` : éléments déclarés anonymisés ou non ; ne pas extrapoler au-delà du rapport.
- `criterion_explanation` : critères explicités avec exemples / liste seule / formulations vagues.
- `weight_explanation` : poids publiés / hiérarchie qualitative / absence de poids / ambigu.
- `appeal_information` : information sur voies de recours ou demandes d'explication.
- `ai_generated_content_rule` : règle déclarée concernant les contenus générés par IA ; distinguer interdiction, signalement, contrôle et méthode de vérification. Si la méthode n'est pas décrite, coder « contrôle non documenté ».

La mention d'une priorité légale ne permet pas à elle seule de savoir comment elle a été appliquée dans les classements individuels. Une déclaration de détection de contenus générés par IA ne prouve pas la fiabilité d'un détecteur.

## 9. Données de résultats et dénominateurs

Pour chaque statistique du rapport, relever séparément :
- valeur et unité ;
- numérateur et dénominateur explicites ;
- population (candidats, vœux, dossiers classés, propositions, admis, inscrits) ;
- phase et date de calcul ;
- traitement des sous-vœux, apprentissage, démissions et listes d'attente ;
- données masquées ou cellules supprimées ;
- définition officielle si elle est fournie.

Ne jamais assimiler candidats, candidatures, vœux, propositions, admissions et inscriptions. Ne pas comparer des taux sans vérifier les populations, périodes et règles de calcul.

## 10. Niveau de précision et traçabilité

Pour chaque champ codé, stocker :

1. `value` : catégorie ou valeur brute ;
2. `status` : état commun ;
3. `verbatim` : extrait court fidèle ;
4. `locator` : page/rubrique/tableau ;
5. `coder_note` : ambiguïté ou décision ;
6. `coder_id` et `coded_at` ;
7. `codebook_version`.

Les extraits ne doivent pas remplacer la conservation du document source. Éviter les citations longues ; enregistrer le localisateur et une reformulation analytique.

## 11. Contrôle qualité et fiabilité

- Coder en double au moins 20 % du corpus élargi, avec sélection couvrant plusieurs familles et secteurs.
- Calculer l'accord brut par variable ; pour les variables nominales à deux codeurs, envisager le kappa de Cohen, en signalant les effets de prévalence et les catégories rares. Pour plus de deux codeurs ou des données manquantes, choisir une mesure adaptée et documenter le choix.
- Ne pas agréger les catégories pour améliorer artificiellement l'accord.
- Arbitrer les désaccords après calcul de l'accord initial ; conserver la valeur de chaque codeur et la valeur arbitrée.
- Si un seul codeur est disponible, recoder à l'aveugle un sous-échantillon après un délai et mesurer la stabilité intra-codeur. Ce contrôle ne remplace pas l'accord inter-codeurs.
- Revoir le manuel si des cas récurrents ne peuvent pas être codés sans interprétation subjective.

## 12. Interprétations proscrites

Le codage documentaire ne permet pas à lui seul d'affirmer :
- que les critères déclarés ont été appliqués à chaque dossier ;
- qu'un algorithme a décidé seul ou qu'une commission a réellement corrigé ses résultats ;
- que la procédure est équitable ou discriminatoire ;
- qu'un critère est prédictif de la réussite ;
- qu'une différence entre établissements constitue une inégalité illégale ;
- qu'une absence de mention prouve l'absence de pratique.

**Critère de qualité :** un autre codeur doit pouvoir retrouver le passage, comprendre la règle appliquée et reproduire le codage sans devoir deviner l'intention de la formation.
