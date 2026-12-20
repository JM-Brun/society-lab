# IA conversationnelles et intermédiation politique à l'approche de la présidentielle de 2027

> **Statut :** recherche documentaire en cours — cadrage et premières études comparatives, 20 décembre 2026.

## Question centrale

Dans quelles conditions les assistants conversationnels deviennent-ils des intermédiaires de l'information politique et du jugement électoral, et quels mécanismes permettent de préserver le pluralisme, la traçabilité et l'autonomie de décision ?

L'objet n'est pas de déterminer si une IA est « neutre » en général, ni de mesurer par anticipation son effet sur le résultat de la présidentielle française. Il s'agit d'examiner les mécanismes par lesquels un système conversationnel sélectionne, ordonne, résume et personnalise l'information politique.

## Périmètre

- **Géographie :** France en priorité ; études néerlandaise et américaine utilisées comme contrepoints empiriques, sans extrapolation directe.
- **Période :** travaux disponibles au 20 décembre 2026 ; contexte de la présidentielle française de 2027.
- **Unité d'analyse :** systèmes conversationnels, réponses, protocoles d'audit et intentions déclarées d'utilisation.
- **Hors périmètre :** recommandation de vote, prédiction du résultat électoral, mesure propre de persuasion ou expérimentation menée par Society Lab.

## Corpus initial et statut des preuves

Les références détaillées, la provenance et les résumés canoniques sont conservés dans [wiki-knowledge #910](https://github.com/JM-Brun/wiki-knowledge/issues/910). Ce dossier ne duplique pas leurs fiches.

1. **France — intentions d'usage.** L'enquête Toluna Harris Interactive pour Terra Nova (2–3 décembre 2026, 2 435 adultes) rapporte que 42 % envisagent de consulter l'IA pour les aider dans leur choix présidentiel. 25 % envisagent de l'utiliser pour départager des candidats ou identifier celui correspondant à leurs convictions ; ce total comprend 15 % pour départager et 10 % pour identifier le candidat correspondant le mieux à leurs convictions. Il s'agit d'intentions déclarées, pas d'usages observés ni d'un effet sur le vote. Source canonique wiki : `src-toluna-harris-interactive-terra-nova-ai-presidentielle-2026`.

2. **Pays-Bas — distribution des recommandations.** L'Autoriteit Persoonsgegevens a testé quatre chatbots sur 3 000 profils fictifs et 21 000 demandes. Les recommandations de première position se concentraient notamment sur PVV (30,5 %) et GroenLinks-PvdA (24,9 %). Les profils reposaient sur 30 affirmations et les partis étaient explicitement nommés dans les prompts. Ce protocole contrôlé révèle des asymétries de distribution et des omissions dans ses conditions de test ; il ne démontre ni une intention partisane des fournisseurs ni un effet sur les suffrages réels. Source canonique wiki : `src-autoriteit-persoonsgegevens-ai-chatbots-voting-aid-2025`.

3. **États-Unis — personnalisation.** L'audit de terrain Princeton/CITP (160 utilisateurs de ChatGPT dans cinq États, 31 octobre–3 novembre 2026) rapporte un déplacement moyen modeste de l'orientation des réponses lorsque mémoire/personnalisation est activée : 0,10 écart-type vers le parti de l'utilisateur, dans ce protocole. L'écart entre réponses personnalisées et non personnalisées dépassait de 0,12 écart-type la variabilité observée entre deux réponses dans une même condition. L'étude est préliminaire, limitée à ChatGPT et au contexte américain ; elle ne mesure ni persuasion, ni changement d'opinion, ni comportement électoral. Source canonique wiki : `src-princeton-citp-chatgpt-election-personalization-2026`.

Ces trois études portent sur des objets différents. Leurs pourcentages et tailles d'effet ne doivent pas être agrégés dans un score commun.

## Chaîne d'intermédiation à examiner

1. **Accès et exposition :** qui consulte les assistants, à quelle fréquence, pour quelles tâches et avec quel niveau de confiance ?
2. **Sélection :** quelles sources, formations politiques, propositions et controverses sont retenues ou omises ?
3. **Hiérarchisation :** dans quel ordre les options et arguments apparaissent-ils, et selon quels critères ?
4. **Cadrage :** les formulations, exemples, niveaux de détail et exigences de preuve sont-ils symétriques ?
5. **Personnalisation :** mémoire, préférences explicites, inférences et contexte de session modifient-ils les réponses ?
6. **Interaction :** les relances, corrections et demandes de justification améliorent-elles la qualité ou renforcent-elles un cadrage initial ?
7. **Réception :** l'utilisateur vérifie-t-il les sources, comprend-il les incertitudes et conserve-t-il la maîtrise des critères de jugement ?
8. **Effets éventuels :** exposition, confiance, persuasion, changement d'opinion et comportement électoral sont des variables distinctes à mesurer séparément.

Cette chaîne constitue un cadre d'analyse. Elle ne signifie pas que chaque étape produit nécessairement un effet, ni que les effets éventuels sont unidirectionnels.

## Hypothèses de travail — non établies

- Les omissions et la hiérarchisation pourraient exercer une influence moins visible que les recommandations explicites.
- Une personnalisation accrue pourrait améliorer la pertinence perçue tout en réduisant la diversité des arguments présentés.
- La possibilité de demander des sources ne garantit pas leur qualité, leur représentativité ni leur ouverture effective.
- Les différences de maîtrise numérique et de capacité à vérifier les réponses pourraient produire des expositions inégales.
- Plusieurs assistants ne constituent pas nécessairement des sources indépendantes s'ils partagent des corpus, des fournisseurs ou des conventions similaires.

Ces hypothèses appellent une revue de travaux existants ; elles ne sont pas des résultats de Society Lab.

## Contrepoints à instruire

- Les assistants peuvent réduire le coût d'accès à des programmes complexes, expliquer des notions et faciliter la comparaison.
- Une comparaison structurée peut être utile sans prétendre à une neutralité absolue, à condition de rendre visibles les critères, les sources et les omissions.
- Les biais observés peuvent dépendre conjointement du modèle, du prompt, des corpus de recherche, des garde-fous, de la version et du contexte utilisateur.
- Les outils humains et institutionnels d'information ont eux aussi des limites, des choix éditoriaux et des asymétries ; la comparaison doit porter sur des critères explicites, non sur une présomption de supériorité.
- Désactiver la mémoire ne supprime ni les biais du modèle ni ceux du prompt, du corpus ou de la session.

## Régulation et institutions

L'analyse réglementaire est documentée dans le commentaire de [Society Lab #266](https://github.com/JM-Brun/society-lab/issues/266). Elle doit conserver quatre distinctions : transparence des systèmes d'IA, gestion des risques systémiques des grandes plateformes, encadrement de la publicité politique et pluralisme audiovisuel. Ces régimes ne couvrent pas indistinctement chaque réponse conversationnelle. Les obligations de transparence ne garantissent pas la neutralité, l'exhaustivité ou l'exactitude des réponses.

## Questions à approfondir

1. Quelles études documentent les effets réels des assistants sur la connaissance politique, la confiance, les attitudes ou les comportements, au-delà des audits de sortie ?
2. Comment mesurer les omissions et la couverture pluraliste sans supposer que tous les partis ou arguments doivent recevoir un poids identique indépendamment de leur pertinence ?
3. Quelles garanties de traçabilité et de symétrie sont réellement vérifiables par un utilisateur ordinaire ?
4. Quels travaux évaluent les différences selon l'âge, le niveau d'éducation, la familiarité numérique et les ressources de vérification ?
5. Quels mécanismes réglementaires s'appliquent précisément aux usages électoraux, aux fournisseurs et aux plateformes de distribution ?

## Réutilisation inter-projets

- **Provenance et extraction :** [wiki-knowledge #910](https://github.com/JM-Brun/wiki-knowledge/issues/910), propriétaire des fiches et identifiants sources.
- **Synthèse sociétale :** [Society Lab #266](https://github.com/JM-Brun/society-lab/issues/266), présente.
- **Évaluation technique des LLM :** [LLM-lab #2434](https://github.com/JM-Brun/llm-lab/issues/2434), propriétaire des protocoles et métriques propres aux modèles.

Society Lab ne conduit aucune expérimentation et ne crée pas de benchmark. Toute évaluation technique ultérieure relève de LLM-lab et nécessite un protocole, des données et une autorisation distincts.

## Historique

- 2026-12-20 — Création du cadrage à partir de trois études documentées dans wiki-knowledge ; conclusions limitées à leurs variables et contextes.
