# Comparaison pilote — assertion n-aire et graphe binaire (TIG)

**Date :** 30 novembre 2026  
**Issue :** [#219](https://github.com/JM-Brun/society-lab/issues/219)  
**Décision du pilote :** ne pas ajouter d'objet Hyperedge/GraphAssertion distinct pour ce cas ; conserver le Claim canonique comme assertion structurée et le graphe existant comme projection relationnelle.

## 1. Cas canonique et périmètre

- Claim : `CLAIM-TIG-EXECUTION-DELAY-2025`
- Étude : `STUDY-COUR-DES-COMPTES-TIG-DDSE-2025`
- Source primaire : `SOURCE-COUR-DES-COMPTES-PEINES-ALTERNATIVES-2025`
- Localisateur : rapport de la Cour des comptes, p. 47 et annexe 5, p. 151.
- Résultat : moyenne de 16,7 mois entre condamnation et fin d'exécution.
- Population : TIG ou sursis-TIG prononcés en 2020 et exécutés dans les trois ans.
- Périmètre : France ; données administratives SSER/DACG.
- Dénominateur : cohorte conditionnelle aux mesures exécutées dans les 36 mois ; effectif exact non publié dans le tableau.
- Statut : `under_review` ; vérification de la source primaire enregistrée comme `source_checked`.

Le résultat est descriptif. Il ne représente pas le délai moyen de toutes les mesures prononcées en 2020 et ne doit pas être confondu avec les délais observés dans l'enquête de terrain menée dans neuf SPIP.

## 2. Représentation binaire actuelle

Le graphe contient notamment :

```yaml
- id: REL-EDGE-STUDY-TIG-SUPPORTS-DELAY
  type: REL-SUPPORTS
  from: STUDY-COUR-DES-COMPTES-TIG-DDSE-2025
  to: CLAIM-TIG-EXECUTION-DELAY-2025

- id: REL-EDGE-DOSSIER-TIG-INCLUDES-CLAIM-DELAY
  type: REL-INCLUDES
  from: DOSSIER-TIG-EFFECTIVENESS-AND-UNDERUSE
  to: CLAIM-TIG-EXECUTION-DELAY-2025
```

La première arête relie l'étude au claim ; la seconde classe le claim dans un dossier. Les identifiants de source, l'étude, la portée géographique/temporelle, la population, le localisateur et l'extraction détaillée sont déjà conservés dans la fiche Claim. Le lien étude-source est conservé dans les registres documentaires.

**Limite observée :** l'arête `REL-SUPPORTS` garde une justification ancienne et imprécise (« délai moyen supérieur à 16 mois », vérifications encore demandées), alors que la fiche Claim contient désormais le résultat exact et un localisateur vérifié. C'est un défaut de synchronisation éditoriale de la justification, pas une absence de structure n-aire.

## 3. Assertion n-aire candidate (modèle de comparaison seulement)

Une représentation autonome pourrait être écrite ainsi :

```yaml
id: ASSERTION-TIG-DELAY-2020-36M
type: empirical_observation
proposition:
  metric: mean_execution_delay
  value: 16.7
  unit: month
roles:
  - role: study
    ref: STUDY-COUR-DES-COMPTES-TIG-DDSE-2025
  - role: primary_source
    ref: SOURCE-COUR-DES-COMPTES-PEINES-ALTERNATIVES-2025
  - role: population
    value: TIG and sursis-TIG pronounced in 2020 and executed within 36 months
  - role: geography
    value: France
  - role: observation_period
    value: pronouncements in 2020; follow-up up to 36 months
  - role: method
    value: administrative SSER/DACG cohort data
  - role: measurement_start
    value: conviction date
  - role: measurement_end
    value: end of execution
  - role: source_locator
    value: annex 5, page 151
qualification:
  epistemic_status: under_review
  verification_status: source_checked
  denominator: executed measures within 36 months; exact count not published
  causal_interpretation: none
  limitations:
    - conditional cohort; not all measures pronounced in 2020
    - not interchangeable with the nine-SPIP field survey
provenance:
  claim_ref: CLAIM-TIG-EXECUTION-DELAY-2025
  extraction_method: manual
```

This candidate is deliberately not proposed as a new canonical object. It makes the participants and roles explicit, but repeats nearly all information already held by the Claim and its source verification.

## 4. Analytical query comparison

**Question:** « Quelle est la durée moyenne entre condamnation et fin d'exécution pour les TIG prononcés en 2020, et à quelle population ce résultat s'applique-t-il ? »

| Need | Current model | Separate n-ary object |
|---|---|---|
| Retrieve value and unit | Claim extraction: 16.7 months | Assertion proposition |
| Restrict to 2020 cohort and 36-month follow-up | Claim scope/extraction | Population and period roles |
| Identify exact population | Claim scope and extraction | Population role |
| Identify source and page | source_verifications locator | primary_source + source_locator |
| Distinguish national cohort from field survey | Claim limitations and evidence | qualification limitations |
| Preserve review state | Claim status + source verification status | assertion qualification |
| Join to study and dossier | Existing typed edges | Participants/roles, then projection needed |

For this single observation, the existing Claim record answers the query without traversing or interpreting a hyperedge. The n-ary form would become useful if one indivisible observation had several independently identified participants whose *joint configuration* was not representable in the existing Claim scope, evidence and provenance fields—for example, a comparison whose treatment/control groups, intervention, outcome, time window and adjustment method must remain bound together across multiple source records.

## 5. Gain, cost and risks

### Gain demonstrated

- The n-ary notation makes the semantic roles explicit in one place.
- It can make the joint participation of several entities easier to inspect when no existing record already binds them.

### Gain not demonstrated here

- No information is recovered that is absent from the Claim and source-verification records.
- No analytical query becomes more accurate or simpler for this particular claim.
- No current binary edge ambiguity requires an additional relation object.

### Costs and risks

- Duplicating population, period, method, source locator and status creates two mutable representations.
- A new assertion identifier and lifecycle would require identity, revision and validation rules.
- Projection to existing graph edges would add synchronization obligations.
- A hyperedge must not imply that every participant independently supports the proposition or that the observation is causal.

## 6. Decision

**Reject a separate hyperedge for this pilot case; retain the n-ary concept as a conditional modelling option, not a global convention.**

The canonical Claim is already a structured assertion with scope, typed references, evidence, limitations and source-level extraction. The graph is a useful binary projection for navigation and typed links. Adding a second assertion object would duplicate the authoritative record without a demonstrated query or validation benefit.

This is a bounded negative result, not a rejection of hyperedges in general. The LLM Lab Attention pilot should test a different case: a pedagogical holon whose components, roles, prerequisites and composition may not be represented by one existing Claim-like record.

## 7. Minimal follow-up in Society Lab

1. Align the stale `REL-SUPPORTS` justification with the already verified claim and precise scope; do not change the claim's `under_review` status.
2. Keep the existing Claim, source verification, study and graph registries as the only canonical records.
3. Do not add a schema, registry, database, workflow or CI action for this pilot.
4. Report this negative result to cross-domain issue #112 and the shared architecture note only when the two pilots have been compared.
