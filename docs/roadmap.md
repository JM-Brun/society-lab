# Roadmap

## M0 — Fondations
- [x] Dépôt public créé.
- [x] README, charte, méthodologie, architecture et contribution intégrés.
- [x] Politique initiale des sources, licences et publication documentée.

**Sortie :** mission, périmètre, principes et architecture documentés.

## M1 — Modèle de connaissance
- [x] Taxonomie européenne initiale.
- [x] Référentiel territorial multiscalaire initial France–Europe–monde et Pays de la Loire–Île de Nantes ; validation approfondie des périmètres et métadonnées à poursuivre.
- [x] Conventions d'identifiants et de nomenclature.
- [x] Schémas Source, Study, Dataset, Claim, Hypothesis et Dossier (première version).
- [x] Registres initiaux pour sources, études, datasets, claims, hypothèses et dossiers.
- [x] Vocabulaire contrôlé de tags.
- [x] Ontologie légère des relations et registre initial du graphe.
- [x] Validation automatisée des schémas, identifiants, domaines, tags, références et types de relations (première version ; CI vérifiée sur la PR Éducation).
- [x] Premier cas réel initial reliant sources, études, données, affirmations, hypothèses et dossier (éducation / Parcoursup ; revue approfondie à poursuivre).
- [x] Page thématique Éducation reliant les objets et priorités de recherche.
- [x] Graphe enrichi pour relier les sources, études, jeux de données, affirmations et dossier au domaine Éducation.
- [ ] Ajouter progressivement les concepts et mécanismes réutilisables du domaine.

**Sortie :** un exemple relie les objets et passe les contrôles automatisés.

## M2 — Méthodes opérationnelles
- [x] Protocole initial d'ingestion des sources.
- [ ] Protocole de revue de littérature.
- [ ] Grille d'examen des études.
- [ ] Protocoles quantitatif, qualitatif et comparatif (généraux et réutilisables entre domaines).
- [x] Ajout des exigences de steelman, provenance des énoncés, vérification des passages et reproductibilité quantitative à la méthodologie.
- [x] Première extension rétrocompatible du schéma Claim (steelman, confiance argumentée, vérification des sources, provenance et historique de révision) ; validation complète sur les claims existants à confirmer par CI.
- [x] Registre Forecast initial et intégration de son schéma dans le validateur commun.
- [ ] Formaliser un registre structuré des incertitudes avec schéma dédié ; le modèle documentaire actuel reste non automatisé.
- [x] Première revue structurelle des 20 Claims existants sur les dossiers TIG et Parcoursup ; priorisation des vérifications, des contre-arguments et des scissions d'affirmations documentée dans [le rapport de revue pilote](../analysis/claim-review-pilot-tig-parcoursup-2026-11-13.md).
- [ ] Vérifier individuellement les sources primaires, localisateurs, dénominateurs et résultats économétriques prioritaires ; ne faire évoluer les statuts qu'après contrôle effectif.

**Sortie :** les méthodes réellement appliquées sont décrites et reproductibles autant que possible.

## M3 — Dossier pilote : Parcoursup et égalité des chances dans l'éducation
- [x] Question et périmètre initiaux.
- [x] Sources institutionnelles initiales et références comparatives.
- [x] Premiers jeux de données identifiés.
- [x] Premières affirmations et hypothèses enregistrées.
- [x] Télécharger et analyser le CSV Parcoursup 2025 ; contrôler les dénominateurs et publier les sorties reproductibles ([résultats descriptifs](../research/analysis/parcoursup-2025-results.md), [manifeste d'exécution](../data/derived/parcoursup-2025/manifest.json), issue #2 clôturée).
- [ ] Constituer un corpus stratifié et coder les rapports CEV 2026.
- [ ] Études indépendantes et données de trajectoires post-admission.
- [ ] Comparaisons européennes approfondies.
- [ ] Synthèse contradictoire et recommandations.

## M4 — Dossier pilote : transition énergétique européenne
- [ ] Question et périmètre.
- [ ] Concepts et mécanismes.
- [ ] Sources institutionnelles et scientifiques.
- [ ] Jeux de données.
- [ ] Affirmations et hypothèses.
- [ ] Comparaisons européennes.
- [ ] Scénarios, arbitrages et synthèse contradictoire.

**Sortie :** dossier traçable, documenté et révisable.

## M5 — Validation inter-domaines

Les dossiers Parcoursup, TIG, SMIC et cordon sanitaire constituent déjà plusieurs cas d'application dans les domaines éducation, sécurité/justice, économie et politique. Ils permettent de tester le caractère générique de la taxonomie et des schémas ; cette validation reste à formaliser par une comparaison explicite des objets, relations et méthodes réutilisables.

Le bilan transversal et les lacunes à traiter sont suivis dans [l'audit de l'état des connaissances](audit-transversal-etat-des-connaissances.md).
- [ ] Finances publiques et dette.
- [ ] Immigration et intégration.
- [ ] IA et transformations du travail.

**Sortie :** modèles réutilisables entre domaines.

## M6 — Publication
- [x] Configuration Quarto initiale : projet isolé dans `site/`, sortie `site/_site/`, cinq pages explicitement rendues dans `site/_quarto.yml`.
- [ ] Navigation par domaines : la navigation actuelle ne comporte encore qu'un accès « Synthèses » ; structuration par domaines à réaliser.
- [ ] Pages de méthode et dossiers : les cinq synthèses de lecture sont publiées dans le périmètre Quarto ; les pages de méthode et les dossiers de recherche ne sont pas encore intégrés au site.
- [x] Bibliographies et visualisations pertinentes dans les pages de synthèse pilotes ; leur harmonisation et leur revue éditoriale restent à poursuivre.
- [x] Workflow GitHub Pages présent dans `.github/workflows/pages.yml` : rendu Quarto, validation du périmètre/liens et déploiement depuis `main`. L'exécution effective et le statut des permissions Pages doivent être vérifiés dans GitHub avant de considérer la publication opérationnelle comme validée.

**Sortie :** site accessible, compréhensible et aligné sur les contenus validés.

**État vérifié le 20 décembre 2026 :** la configuration et le workflow existent ; la navigation par domaines et les pages de méthode/dossiers restent à construire. La présence du workflow ne prouve pas qu'une exécution récente a réussi.

## M7 — Automatisation
- [ ] Ingestion assistée.
- [ ] Détection de doublons.
- [ ] Contrôle des références et du graphe.
- [ ] Extraction assistée des affirmations.
- [ ] Détection de contradictions potentielles.
- [ ] Exports de graphe et rapports de maintenance.
- [ ] Validation d'exemples Forecast et contrôle des règles de résolution.

**Sortie :** tâches répétitives assistées sans déléguer la validation intellectuelle à l'IA.

## M8 — Prévisions et évaluation rétrospective
- [x] Définition méthodologique d'une prévision probabiliste et du score de Brier.
- [x] Première version du schéma Forecast et registre YAML central contrôlé par la validation commune.
- [ ] Constituer un petit ensemble de prévisions datées, résolubles et non redondantes.
- [ ] Définir les règles de résolution et les cas indéterminés.
- [ ] Construire un bilan de calibration avec nombre de prévisions, horizons et base de comparaison.
- [ ] Évaluer les prévisions uniquement après leur échéance et conserver les versions initiales.

**Sortie :** un historique auditable de prévisions et de leurs résolutions, sans objectif artificiel de volume.

## M9 — Consolidation transversale des connaissances et synthèses

- [x] Réaliser un premier audit comparatif des dossiers, synthèses, registres, graphe et feuille de route.
- [x] Identifier les priorités de consolidation propres aux sujets TIG, SMIC, cordon sanitaire, réponses aux idées antidémocratiques et Parcoursup.
- [ ] Mettre à jour le tableau de suivi après chaque révision scientifique substantielle.
- [ ] Harmoniser les synthèses principales à partir du modèle commun, sans supprimer les informations déjà documentées.
- [ ] Vérifier les affirmations importantes à partir des textes intégraux, tableaux et données lorsque disponibles.
- [ ] Renforcer les relations du graphe entre études, affirmations, mécanismes, contradictions et conclusions.
- [ ] Produire des bilans par sujet qui distinguent explicitement établi, probable, débattu et inconnu.
- [ ] Publier des pages pédagogiques reliant chaque synthèse aux dossiers, études et sources.

**Document de suivi :** [audit transversal de l'état des connaissances](audit-transversal-etat-des-connaissances.md).

**Sortie :** des synthèses autonomes, traçables, comparables et révisables, dont le degré de maturité est explicite.

## Definition of Done

Un contenu est prêt lorsque son objectif est clair, ses sources sont identifiables, ses références vérifiables, ses limites explicites, ses relations cohérentes et les contrôles applicables passent. La création d'un fichier ou la génération d'un texte par IA ne suffit pas.
