# Portefeuille des bilans de société — feuille de route éditoriale

- **Mise à jour :** 15 décembre 2026
- **Statut :** document de pilotage éditorial ; les tâches opérationnelles restent dans les issues GitHub existantes.
- **Périmètre :** bilans documentaires, empiriques et contradictoires sur des enjeux de société.
- **Cadre :** [charte éditoriale](editorial-charter.md) · [méthodologie](../METHODOLOGY.md) · [audit transversal](audit-transversal-etat-des-connaissances.md).

## 1. Finalité

Society Lab doit produire des bilans objectifs au sens méthodologique : des synthèses non partisanes, traçables, révisables et proportionnées aux preuves disponibles. « Objectif » ne signifie ni absence de conclusions ni égalité artificielle entre arguments. Les conclusions doivent refléter la qualité des méthodes, la pertinence des données, leur convergence et leurs limites.

Le projet compile et examine les recherches et débats déjà existants. Il ne conduit pas ses propres expériences et ne se substitue pas aux organismes statistiques ou aux équipes de recherche.

Cette feuille de route organise un portefeuille éditorial. Elle ne crée ni second backlog, ni registre parallèle, ni nouveau modèle de données : les issues existantes restent la source de vérité opérationnelle ; les dossiers et synthèses restent les supports canoniques de connaissance et de publication.

## 2. Les sept bilans

### A. Parcoursup, orientation et égalité des chances

**Question directrice :** dans quelle mesure les procédures d'admission et l'organisation du système éducatif contribuent-elles à l'accès, à l'orientation et à la réussite dans l'enseignement supérieur, selon l'origine sociale et les trajectoires ?

**Socle existant**
- Dossier : `dossiers/parcoursup-education-equity.md`.
- Synthèse : `syntheses/parcoursup-education.md`.
- Analyse descriptive du millésime 2025 : `research/analysis/parcoursup-2025-results.md`.
- Protocole reproductible : `research/analysis/parcoursup-2025-protocol.md`.
- Analyse des rapports des commissions d'examen des vœux : `research/analysis/parcoursup-cev-2026-protocol.md`.
- Issue #2 clôturée après exécution de l'analyse descriptive le 20 novembre 2026 ; la [note de résultats](../research/analysis/parcoursup-2025-results.md) et son [manifeste](../data/derived/parcoursup-2025/manifest.json) sont versionnés sur `main`. Cette clôture couvre le livrable descriptif initial, pas les approfondissements du bilan (trajectoires, autocensure, inégalités et critères des commissions). Ne pas reprendre l'ancien état préparatoire de l'issue comme état courant.

**À approfondir**
1. Contrôler et interpréter les résultats descriptifs sans confondre comptes de vœux, candidats uniques, propositions, admissions et inscriptions.
2. Examiner les critères des commissions d'examen des vœux, leur hétérogénéité et leur transparence.
3. Étudier l'autocensure, les stratégies de vœux, la mobilité géographique et les coûts matériels.
4. Relier les admissions aux trajectoires post-admission : réorientation, réussite, abandon, diplomation et insertion.
5. Mesurer les écarts selon origine sociale, bourse, voie du bac, genre, territoire, handicap et sélectivité lorsque les données le permettent.

**Sortie attendue :** bilan séparant l'effet propre de la procédure Parcoursup des inégalités construites en amont et des conditions de réussite après admission.

### B. Augmentations du SMIC et effets socio-économiques

**Question directrice :** dans quelles conditions, pour quelles populations et à quels horizons les revalorisations du SMIC améliorent-elles les revenus et le niveau de vie, et quels ajustements ou transferts produisent-elles ?

**Socle existant**
- Dossier principal : `dossiers/smic-france-tradeoffs.md`.
- Matrice causale : `dossiers/smic-causal-evidence-matrix.md`.
- Dossiers quantitatif, historique, partenaires sociaux et scénarios.
- Séries de revalorisations et de pouvoir d'achat réel dans `data/`.
- Coordination du bilan net : issue #82.

**Répartition des responsabilités existantes**
- #25 : preuves causales et ajustements des entreprises.
- #26–#28 : ménages, coût employeur/finances publiques et exposition territoriale.
- #29 : scénarios et positions contradictoires.
- #36 : épisodes historiques et attribution.
- #84 : décomposition juridique et budgétaire de la revalorisation de décembre 2026.
- #82 : intégration des seuls résultats validés ; aucune nouvelle revue de littérature parallèle.

**À approfondir**
1. Réconcilier les séries et les conventions comptables sans confondre salaire brut, net, revenu disponible et coût employeur.
2. Distinguer hausse du taux légal, variation du coût employeur, allègement de cotisations et simulation structurelle.
3. Examiner emploi, embauches, séparations, heures, prix, marges, productivité, investissement, mobilité et compression salariale.
4. Évaluer les effets distributifs par ménages, secteurs, tailles d'entreprise et territoires.
5. Décrire les conditions de validité externe et les résultats nuls ou contradictoires.

**Sortie attendue :** bilan conditionnel et distributif, sans fabriquer un effet net à partir d'estimations incompatibles.

### C. TIG — travail d'intérêt général

**Question directrice :** dans quelles conditions le TIG constitue-t-il une sanction exécutée, utile à la réinsertion et proportionnée, et quels facteurs expliquent les interruptions, délais et résultats ?

**Socle existant**
- Dossier : `dossiers/tig-peines-alternatives-incarceration.md`.
- Synthèse : `syntheses/tig-france.md`.
- Extraction pilote : `analysis/tig-execution-delay-extraction-pilot-2026-11-18.md`.
- Protocole territorial : `analysis/tig-territorial-inquiry-protocol.md`.
- Issue #21 : chaîne prononcé–achèvement, délais et cohortes.
- Issue #22 : enquête territoriale pilote en Loire-Atlantique.
- Le pilote méthodologique #219 a déjà servi à éprouver la comparaison binaire/n-aire ; ne pas le traiter comme une enquête d'efficacité achevée.

**À approfondir**
1. Séparer prononcé, transmission, évaluation, affectation, démarrage, achèvement, interruption et conversion.
2. Comparer les cohortes et dénominateurs avant de rapprocher Cour des comptes, Sénat et données ministérielles.
3. Examiner récidive et réinsertion en tenant compte de la sélection des personnes et des sanctions comparées.
4. Étudier capacité réelle des postes, tutorat, accessibilité territoriale et délais institutionnels.
5. Documenter les limites des comparaisons internationales.

**Sortie attendue :** bilan d'efficacité et de mise en œuvre, sans assimiler sanction prononcée et mesure effectivement achevée.

### D. Un Commun Accord — dossier de suivi, analyse provisoire et brouillon

**Statut éditorial :** initiative en cours ; le travail Society Lab reste un dossier de suivi et un brouillon interne. Aucun bilan final, aucune conclusion sur l'efficacité globale du dispositif et aucune présentation comme expérience achevée avant la clôture effective de l'initiative et la disponibilité des éléments de suivi.

**Question directrice :** comment le dispositif est-il conçu et mis en œuvre, quelles conditions rendent sa délibération plus ou moins inclusive et pluraliste, et quelles suites seront effectivement données à ses travaux ?

**Socle existant**
- Dossier : `dossiers/un-commun-accord-assemblee-citoyenne.md`.
- Synthèse provisoire : `syntheses/un-commun-accord-assemblee-citoyenne.md`, à maintenir explicitement comme brouillon non publiable en l'état.
- Issue #91 : ingestion, suivi documentaire et analyse du dispositif ; continuer dans cette issue, sans créer de suivi concurrent.
- Les six dilemmes sont identifiés : alimentation, IA, mobilités et fossiles, aménagement et biodiversité, eau, réindustrialisation.

**Pendant le déroulement**
1. Consigner les dates, sessions, documents, auditions et changements de protocole effectivement publiés.
2. Distinguer systématiquement faits vérifiés, déclarations de l'organisateur, observations partielles, hypothèses et questions ouvertes.
3. Documenter recrutement, refus, attrition, présence réelle et composition du panel au fil des informations disponibles.
4. Suivre pluralisme des intervenants, facilitation, accès aux documents, temps de parole et traitement des désaccords, sans conclure prématurément.
5. Archiver les propositions et contributions publiques sans les assimiler aux positions du panel tiré au sort.
6. Consigner les recommandations, réponses institutionnelles, engagements et mises en œuvre uniquement lorsqu'ils existent.

**Garde-fous et sortie**
- Le document courant porte visiblement la mention « BROUILLON — initiative en cours ».
- Les observations intermédiaires ne sont pas transformées en bilan de représentativité, de neutralité ou d'efficacité.
- La clôture des sessions ne suffit pas à elle seule : l'évaluation des suites et de la mise en œuvre peut nécessiter un suivi ultérieur.
- Le bilan final ne sera engagé qu'après vérification de la clôture, collecte des livrables finaux et définition d'une période raisonnable d'observation des suites.

**Sortie attendue à ce stade :** journal documentaire et brouillon d'analyse évolutif, non présenté comme une évaluation définitive.

### E. The Shift Project — évaluation critique des travaux et scénarios

**Question directrice :** que montrent les travaux du Shift, avec quelles données, hypothèses et méthodes, et dans quelles conditions ses scénarios et propositions sont-ils robustes et applicables ?

**Socle existant**
- Dossier : `dossiers/the-shift-project-diagnostic-methodes-controverses.md`.
- Synthèse : `syntheses/the-shift-project.md`.
- Dossiers de comparaison des trajectoires PREF, RTE, ADEME, négaWatt et SNBC 3.
- Un claim existe sur les estimations énergétiques du streaming ; les controverses documentées ne doivent pas être généralisées à l'ensemble des travaux.

**À approfondir**
1. Établir un inventaire des rapports majeurs par secteur, version, période et statut.
2. Auditer séparément données d'entrée, facteurs d'émission, périmètres, hypothèses, modèles, code disponible et analyses de sensibilité.
3. Comparer les scénarios avec ceux d'autres organismes en harmonisant unités, horizons, périmètres et hypothèses.
4. Distinguer diagnostic physique, scénario conditionnel, recommandation normative et plaidoyer.
5. Examiner financement, gouvernance et conflits d'intérêts comme risques à documenter, non comme preuves automatiques d'influence.
6. Étudier faisabilité institutionnelle, économique, sociale et territoriale des propositions.

**Sortie attendue :** évaluation rapport par rapport, puis bilan transversal des forces, limites et domaines de validité du corpus.

### F. Jean-Luc Mélenchon et LFI — vérification finale du corpus existant

**Statut éditorial :** dossier déjà largement instruit. La priorité n'est pas de reconstruire les axes ni de produire un nouvel inventaire parallèle, mais de vérifier les pièces originales effectivement mobilisées dans le manuscrit et la matrice de synthèse, puis de corriger les formulations qui ne résistent pas à ce contrôle.

**Référence canonique :** `docs/lfi-melenchon-analysis-workplan.md`, qui décrit les dix axes, les travaux déjà intégrés, les PR antérieures, les éléments restant à contrôler et le chemin de clôture. Le manuscrit est `analysis/lfi-melenchon-synthesis-draft-2026-12-09.md` ; la matrice transversale et le corpus détaillé sont suivis dans Wiki Knowledge. Ces supports doivent être relus avant toute nouvelle recherche.

**État à respecter**
- Les axes 1 à 5 ont déjà fait l'objet d'évaluations contradictoires intégrées ; ne pas relancer de recherche générale sur le populisme, les médias, les conflits intragauche, la démocratie interne ou la responsabilité des dirigeants.
- Les recherches générales sur le front républicain et la politique Russie/Ukraine sont indiquées comme terminées dans le plan ; ne pas recréer de catalogues de déclarations ou de votes.
- Les axes antisémitisme/stéréotypes et Hamas/Gaza disposent déjà de dossiers et de synthèses substantielles ; les compléments doivent porter sur les citations et séquences originales réellement reprises dans le manuscrit, ainsi que sur les points explicitement laissés ouverts.
- Le programme économique est documenté au niveau du contre-budget annuel ; respecter le calendrier de mise à jour indiqué dans le plan pour le chiffrage pluriannuel annoncé.
- Les motifs de refus de vote restent un chantier distinct : ne les déduire ni du seul inventaire des controverses ni des résultats électoraux.

**Contrôles originaux résiduels**
1. Pour chaque citation directe conservée dans le manuscrit, retrouver et consulter la vidéo, l'enregistrement, la transcription ou le document original ; vérifier le verbatim, la date, le contexte et la séquence complète. Si l'original n'est pas accessible ou n'a pas été écouté, remplacer la citation directe par un discours indirect correctement attribué, ou retirer le passage.
2. Contrôler les sources primaires précises des exemples des axes 6 et 7 déjà retenus : formulations de 2023, séquences relatives au 7 octobre, communication Hanouna et enregistrements ciblés mentionnés dans le plan. Ne pas étendre le corpus sans lacune démontrée.
3. Vérifier les pièces judiciaires et institutionnelles citées, leur portée procédurale exacte et leur état à la date de publication ; distinguer décision provisoire, mesure d'exécution, mandat, accusation et condamnation.
4. Mettre à jour une seule fois les éléments explicitement datés ou en attente dans le plan (notamment le vote écologiste du 13 décembre 2026 et le chiffrage annoncé pour début 2027), sans rouvrir les axes clos.
5. Effectuer une relecture du manuscrit contre la matrice : attribution personnelle/organisationnelle, meilleure défense, contre-exemples, absence de double comptage, niveau de confiance et proportionnalité des conclusions.
6. Pour chaque affirmation décisive, vérifier que le lien adjacent mène bien à la pièce qui l'établit et non à un simple commentaire secondaire ; conserver les sources secondaires pour la contextualisation et les réactions.

**Règle d'admission d'une nouvelle recherche :** elle n'est justifiée que si elle peut modifier un fait décisif, une attribution, une qualification, une défense majeure ou le niveau de confiance d'une proposition déjà présente dans le manuscrit ou la matrice. Une nouvelle controverse ne doit pas être ajoutée simplement parce qu'elle est disponible ou médiatisée.

**Sortie attendue :** une synthèse contradictoire fiable, datée et publiable à partir du travail existant, accompagnée d'un relevé concis des vérifications effectuées et des limites qui subsistent. Aucun nouvel axe, répertoire ou backlog parallèle.

### G. Inégalités, ultra-richesse et contribution fiscale effective

**Question directrice :** comment se distribuent les revenus et les patrimoines, comment se concentrent-ils au sommet et quelle contribution fiscale peut être mesurée selon les niveaux de richesse ?

**Socle existant**
- Note sur les inégalités plurielles, la reconnaissance et la solidarité : `research/analysis/inegalites-plurielles-reconnaissance-solidarite.md`.
- PR #242 : étude documentaire sur philanthropie et pouvoir privé, encore ouverte et non fusionnée au dernier contrôle.
- Issue #243 créée pour construire le dossier empirique sur patrimoine, ultra-richesse et fiscalité effective.

**À construire**
1. Cartographier revenus primaires, revenus disponibles, patrimoine brut/net et patrimoine professionnel.
2. Examiner les distributions par décile, centile et fractile supérieur, avec limites des enquêtes et estimations.
3. Étudier héritage, donations, plus-values, revenus distribués, actifs non cotés et détention d'entreprises.
4. Comparer les prélèvements effectivement supportés selon les niveaux de revenu et de patrimoine, lorsque les données le permettent.
5. Distinguer taux légal, taux moyen, taux marginal, taux effectif et incidence économique finale.
6. Séparer impôts des personnes, prélèvements des entreprises, fiscalité indirecte, cotisations et transferts.
7. Distinguer optimisation légale, abus de droit et fraude établie.
8. Relier redistribution salariale, fiscalité et patrimoine sans confondre leurs mécanismes.

**Sortie attendue :** bilan empirique sur la distribution et la contribution fiscale, sans généralisation à partir d'un cas philanthropique ou d'une estimation isolée.

## 3. Contrat commun d'un bilan publié

Chaque synthèse publique doit rendre visibles les éléments suivants, en adaptant la profondeur au sujet :

1. **Question et périmètre** : population, unité, territoire, période et indicateurs.
2. **Résumé exécutif** : principaux constats et niveau de maturité.
3. **État des sources** : corpus, critères de sélection, provenance et lacunes.
4. **Résultats** : données observées, estimations, résultats qualitatifs et comparaisons.
5. **Méthodes** : descriptif, longitudinal, causal, qualitatif, simulation ou scénario.
6. **Confrontation contradictoire** : meilleurs arguments concurrents, réponses et contre-exemples.
7. **Lecture systémique** : mécanismes, interactions, effets de second ordre et distribution des coûts/bénéfices.
8. **Incertitudes** : ce qui est établi, conditionnel, débattu, plausible ou inconnu.
9. **Bilan provisoire** : conclusions proportionnées aux preuves, sans score global artificiel.
10. **Suivi** : date de revue, déclencheurs d'actualisation et historique des changements.

### Règles transversales

- Une source institutionnelle établit ce qu'une institution publie ; elle ne valide pas automatiquement l'interprétation de ses données.
- Une position d'acteur documente sa position ; elle ne prouve pas l'effet de la politique défendue.
- Un résultat descriptif n'est pas une preuve causale.
- Une simulation dépend de ses hypothèses et n'est pas une observation.
- Les unités, dénominateurs, cohortes, périodes et périmètres comptables doivent être explicites.
- Les résultats nuls, contradictoires et défavorables à l'hypothèse principale sont conservés.
- Les conclusions normatives indiquent les valeurs et arbitrages qu'elles mobilisent.
- Les extractions IA restent à vérifier dans les sources originales.

## 4. Pilotage et dépendances

Le portefeuille est un document de lecture et d'orientation, pas une liste de tâches bis.

- Les issues GitHub restent le backlog opérationnel unique.
- Les dossiers détaillés et registres du dépôt restent les références documentaires canoniques.
- Wiki Knowledge conserve les sources et l'investigation structurée selon les conventions inter-projets existantes ; Society Lab en exploite les résultats pour ses analyses et synthèses.
- Une issue existante est réutilisée lorsqu'elle couvre déjà le travail ; une nouvelle issue n'est créée qu'en présence d'un périmètre réellement absent.
- Une PR ouverte, un brouillon ou une CI verte ne valent pas intégration ni validation scientifique.
- L'état d'un dossier est réévalué à partir des fichiers et résultats présents sur main, et non recopié depuis une ancienne checklist.

## 5. Séquence de travail recommandée

Cette séquence tient compte de la maturité documentaire et des échéances ; elle ne classe pas l'importance sociale des sujets.

1. **Maintenir Un Commun Accord à jour** pendant le déroulement du dispositif, avec une revue à chaque session et une synthèse finale après les conclusions.
2. **Achever les dépendances SMIC déjà engagées** et ne mettre à jour le bilan net #82 qu'avec des résultats validés.
3. **Terminer la revue contradictoire LFI/Mélenchon**, puis traiter explicitement les motifs de défiance électorale avec des sources adaptées.
4. **Lancer l'investigation empirique inégalités/ultra-richesse/fiscalité** via l'issue #243 ; réutiliser la PR #242 seulement après revue et intégration.
5. **Approfondir The Shift Project** par audits de rapports et comparaisons de scénarios plutôt que par une critique générale du think tank.
6. **Poursuivre Parcoursup** au-delà des agrégats 2025, notamment les critères CEV et les trajectoires après admission.
7. **Poursuivre le TIG** en priorité sur les délais, la chaîne d'exécution et les capacités territoriales, puis consolider l'évaluation des effets sur la récidive et la réinsertion.

## 6. Définition de maturité éditoriale

| État | Signification | Ce qu'il autorise |
|---|---|---|
| Cadré | Question, périmètre et méthode définis | Lancer ou poursuivre la recherche documentaire |
| Documenté | Sources et résultats structurants présents | Décrire l'état des connaissances avec réserves |
| Analysé | Méthodes, explications concurrentes et limites examinées | Formuler un bilan provisoire |
| Contradictoirement relu | Objections et contre-exemples traités | Préparer une synthèse publique |
| Publié | Synthèse accessible, sourcée et datée | Diffusion, sans présumer de clôture scientifique |
| À actualiser | Nouvelles données ou événements pertinents | Révision ciblée et traçable |

Un dossier peut rester publié et nécessiter une actualisation ; la maturité n'est pas une note de qualité ni une progression automatique.

## 7. Première photographie au 15 décembre 2026

- **Parcoursup :** analyse descriptive 2025 présente ; les limites de l'unité formation et des agrégats restent structurantes.
- **SMIC :** corpus empirique et séries historiques avancés ; bilan net dépendant de plusieurs modules et contrôles encore ouverts.
- **TIG :** dossier et synthèse existants ; les mesures de délais et l'enquête territoriale restent incomplètes.
- **Un Commun Accord :** synthèse provisoire ; le dispositif n'est pas terminé et ses effets ne sont pas encore évaluables.
- **The Shift Project :** dossier et synthèse existants ; l'évaluation doit rester spécifique aux rapports et modèles.
- **Mélenchon/LFI :** neuf axes et manuscrit de synthèse en place ; revue contradictoire et motifs de refus de vote à compléter.
- **Inégalités/ultra-richesse :** note conceptuelle existante ; dossier empirique dédié désormais suivi par #243.

Cette photographie est un état documentaire, pas une validation scientifique exhaustive des conclusions contenues dans chaque dossier.
