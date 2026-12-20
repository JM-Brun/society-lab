# Grille de revue éditoriale des synthèses

- **Statut :** protocole de revue documentaire et éditoriale
- **Portée :** synthèses publiques et dossiers de référence destinés à être publiés
- **Principe :** cette grille vérifie la qualité du travail documenté ; elle ne certifie pas la vérité d'une conclusion.

Cette grille opérationnalise `CHARTER.md`, `METHODOLOGY.md`, `docs/editorial-charter.md` et `templates/subject-synthesis.md`. Elle ne les remplace pas.

## 1. Statuts de revue

Chaque critère reçoit l'un des statuts suivants :

- **Conforme** : les éléments attendus sont présents et suffisamment justifiés.
- **Partiel** : le traitement existe, mais une lacune importante demeure.
- **Non vérifié** : les éléments disponibles ne permettent pas de contrôler le critère.
- **Non applicable** : le critère ne concerne pas ce sujet ; la raison est indiquée.

Ne pas calculer de note globale ni additionner les statuts. Une lacune bloquante sur une affirmation centrale ne peut pas être compensée par de nombreux critères secondaires conformes.

Distinguer le statut éditorial de la maturité scientifique du sujet et du statut de publication.

## 2. Grille obligatoire

| Domaine | Questions de contrôle | Éléments attendus |
|---|---|---|
| Question et périmètre | La question est-elle précise ? | Définitions, population, territoire, période, indicateurs, exclusions |
| Recherche documentaire | Le corpus est-il adapté et suffisamment diversifié ? | Stratégie de recherche, types de sources, lacunes connues |
| Provenance | Les affirmations centrales remontent-elles aux sources pertinentes ? | Référence, version, URL/DOI, localisation précise |
| Vérification | Les passages et chiffres ont-ils été contrôlés dans les originaux ? | Statut de vérification, page/tableau/figure, unité, dénominateur, période |
| Qualité des preuves | La méthode permet-elle de soutenir l'affirmation ? | Données, biais, identification, robustesse, validité externe |
| Indépendance des preuves | Plusieurs sources représentent-elles réellement des éléments indépendants ? | Dépendances entre études, reprises d'une même source, conflits d'intérêts |
| Contradiction loyale | Les explications concurrentes sont-elles présentées dans leur meilleure version ? | Steelman, objections sérieuses, éléments défavorables, résultats nuls |
| Proportionnalité | Les conclusions dépassent-elles les preuves ? | Distinction descriptif/causal/interprétatif/normatif, qualification des conclusions |
| Incertitudes | Que ne sait-on pas et pourquoi ? | Incertitudes de mesure, sélection, causalité, modèle, transfert, source et mise en œuvre |
| Pensée systémique | Les principaux effets indirects sont-ils considérés ? | Acteurs, mécanismes, rétroactions, délais, effets distributifs, externalités |
| Comparabilité | Les comparaisons sont-elles valides ? | Définitions, institutions, populations, périodes, unités et périmètres harmonisés |
| Valeurs et arbitrages | Les choix normatifs sont-ils visibles ? | Critères, compromis, bénéficiaires, coûts et risques |
| Actualisation | Le contenu est-il encore pertinent ? | Date de revue, évolutions récentes, déclencheurs de révision |
| Lisibilité | Le lecteur peut-il comprendre le sujet sans lire le dossier entier ? | Résumé autonome, définitions, hiérarchie, langage accessible |
| Visualisation | Les visuels aident-ils réellement à raisonner ? | Unités, sources, échelles, légendes, incertitudes, absence d'effets trompeurs |
| Révisabilité | Les changements sont-ils traçables ? | Historique, motifs, conclusions antérieures et éléments déclencheurs |

## 3. Contrôles spécifiques selon le type de sujet

Activer uniquement les contrôles pertinents, en indiquant les non-applicabilités :

- **Politique publique :** théorie du changement, population cible, mise en œuvre réelle, coûts complets, effets distributifs, contrefactuel et effets non intentionnels.
- **Économie :** incidence, horizons temporels, élasticités, effets d'équilibre, hétérogénéité, transferts entre agents et finances publiques.
- **Justice et sécurité :** définition des résultats, récidive/réitération, sélection des publics, exposition réelle au dispositif, suivi et comparateur pertinent.
- **Éducation :** sélection, composition des populations, trajectoires, effets de contexte et inégalités d'accès.
- **Environnement et énergie :** frontières du système, unités physiques, temporalité, scénarios, contraintes matérielles et transferts d'impacts.
- **Politique et démocratie :** distinction entre déclarations et actes, règles institutionnelles, pluralité des sources, chronologie et symétrie des critères d'évaluation.

## 4. Fiche de revue à remplir pour chaque synthèse

```yaml
synthesis_id: "SYNTHESIS-..."
review_date: "YYYY-MM-DD"
reviewer_role: "editorial-review"
review_scope: "documentary-and-editorial"
editorial_status: "partial" # conforming | partial | not_reviewed
scientific_maturity: "provisional" # exploratory | provisional | consolidated
publication_status: "published" # draft | published | archived
criteria:
  question_and_scope:
    status: "conforming"
    note: ""
  source_provenance:
    status: "not_reviewed"
    note: ""
  source_verification:
    status: "partial"
    note: ""
  evidence_quality:
    status: "partial"
    note: ""
  counterarguments:
    status: "not_reviewed"
    note: ""
  proportionality:
    status: "conforming"
    note: ""
  uncertainty:
    status: "partial"
    note: ""
  systemic_analysis:
    status: "partial"
    note: ""
  visual_readability:
    status: "conforming"
    note: ""
blocking_gaps: []
next_actions: []
review_limitations: []
```

Les valeurs ci-dessus sont un exemple de structure, pas une évaluation réelle d'une synthèse. Ne pas les copier comme résultat.

## 5. Règles de décision éditoriale

- Une affirmation centrale non vérifiée doit rester explicitement qualifiée ; elle ne devient pas établie par répétition.
- Une référence bibliographique présente n'est pas une preuve que son contenu a été consulté ou correctement interprété.
- Les chiffres centraux doivent être contrôlés sur leur source, leur champ, leur période, leur unité et leur dénominateur.
- Une estimation observationnelle ajustée ne devient pas automatiquement un effet causal.
- Une simulation doit exposer ses hypothèses et ne doit pas être présentée comme une observation.
- Les avis des parties prenantes documentent leurs positions ; ils ne démontrent pas à eux seuls les effets d'une politique.
- Une comparaison internationale exige de contrôler la comparabilité des institutions et des indicateurs.
- Une synthèse peut être publiée avec des inconnues, à condition de les rendre visibles et de ne pas sur-vendre ses conclusions.
- Les validateurs automatiques peuvent contrôler la présence et la cohérence des métadonnées ; ils ne peuvent pas certifier la qualité scientifique, la loyauté contradictoire ou l'objectivité.

## 6. Statuts à afficher au lecteur

Ne pas confondre trois dimensions indépendantes :

1. **Maturité des connaissances :** exploratoire, provisoire, consolidée.
2. **Publication :** brouillon, publiée, archivée.
3. **Revue éditoriale :** non revue, partielle, conforme au protocole.

Une synthèse publiée peut rester provisoire. Une synthèse consolidée peut nécessiter une actualisation. Une revue éditoriale conforme signifie que le protocole a été appliqué et documenté, pas que toutes les questions scientifiques sont résolues.

## 7. Périmètre du premier audit

Appliquer en priorité la grille aux synthèses publiées :

- Parcoursup et égalité des chances ;
- Augmenter le SMIC en France ;
- Travail d'intérêt général en France ;
- Comparaison des scénarios de transition énergétique ;
- Un commun accord et l'assemblée citoyenne.

Puis examiner les dossiers politiques et démocratiques qui ne disposent pas encore d'une page pédagogique publiée. Les qualifier comme contenus documentaires en cours, sans les présenter comme des synthèses publiques finalisées.

## 8. Articulation avec les autres documents

- `CHARTER.md` reste la référence pour la mission et les principes.
- `METHODOLOGY.md` reste la référence pour l'évaluation scientifique et les méthodes.
- `docs/editorial-charter.md` reste la référence pour la production éditoriale.
- `templates/subject-synthesis.md` reste le modèle de contenu.
- Cette grille sert à consigner la revue effective et ses limites.

Toute évolution de cette grille doit préserver cette séparation des responsabilités.
