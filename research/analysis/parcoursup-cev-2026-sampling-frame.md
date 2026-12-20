# Parcoursup 2026 — cadre d'échantillonnage des rapports CEV

**Version :** 1.0 — 20 décembre 2026  
**Statut :** plan de constitution du cadre ; extraction complète et tirage non réalisés.  
**Objet :** préparer un échantillon descriptif reproductible de rapports publics d'analyse des candidatures de la session 2026.

## 1. Décision méthodologique

Le pilote raisonné de 13 rapports a montré que les rapports peuvent être comparés sur plusieurs dimensions, mais qu'il ne permet aucune estimation nationale. L'étape suivante n'est pas d'ajouter des rapports trouvés au fil des recherches : il faut d'abord construire un cadre de sondage explicite à partir de la liste des formations de la session 2026, puis documenter la disponibilité du rapport CEV correspondant.

Le jeu de données public **Cartographie des formations Parcoursup** du ministère constitue le meilleur point de départ identifié pour le cadre des formations. Il ne constitue pas un registre des rapports CEV : le lien vers chaque fiche de formation doit être utilisé pour vérifier l'existence et l'accessibilité du rapport.

## 2. Source du cadre

- [Cartographie des formations Parcoursup — jeu de données ministériel](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-cartographie_formations_parcoursup/information/).
- Identifiant technique : `fr-esr-cartographie_formations_parcoursup`.
- Licence : Licence Ouverte / Etalab 2.0.
- Producteur : Service à compétence nationale Parcoursup / ministère chargé de l'enseignement supérieur.
- Le jeu couvre plusieurs sessions (2020 à 2027 dans la version consultée le 19 décembre 2026) et est annoncé comme mis à jour quotidiennement.
- Le portail affichait 157 497 enregistrements pour l'ensemble du jeu, toutes sessions confondues. **Ce volume n'est ni le nombre de formations 2026, ni le nombre de rapports CEV.**
- La session doit être isolée par le champ `annee` ; le code interne Parcoursup `gta`, le code portail `gti`, le code UAI et le lien `fiche` permettent de contrôler l'identité et les doublons.
- Champs utiles documentés : `annee`, `etab_uai`, `etab_nom`, `tc` (secteur), `tf` (type de formation), `nm` et `fl` (intitulés), `region`, `departement`, `commune`, `fiche`, `gta`, `gti`. La version de décembre 2026 signale l'ajout de codes géographiques et de `date_extraction`, ainsi que le retrait de `rnd`.
- Le portail mentionne une évolution de schéma en décembre 2026 : il faut conserver le fichier brut et son schéma avec la date d'extraction, et ne pas supposer que les exports plus anciens ont les mêmes champs.

La documentation consultée indique que la carte comprend les formations des différentes sessions ; elle ne garantit pas que toutes les lignes 2026 disposent encore d'une fiche active ni d'un rapport public exploitable. Les annonces institutionnelles de 19 000 rapports d'analyse 2026 et 10 000 rapports publics pour la session 2026 ont des périmètres non réconciliés ; elles ne servent pas de dénominateur.

## 3. Unité statistique et dédoublonnage

**Unité cible :** une formation/procédure d'admission pour la session 2026, associée à son rapport public CEV.

Règles :
1. Filtrer `annee = 2026` avant tout décompte.
2. Préserver les lignes brutes ; ne pas supprimer les doublons avant de comprendre leur structure.
3. Utiliser d'abord `gta` comme identifiant de formation, en conservant `gti`, `etab_uai`, `fiche` et les intitulés comme clés de contrôle.
4. Si plusieurs lignes partagent le même `gta`, vérifier si elles représentent des sites, options, portails ou répétitions d'extraction. Ne pas les fusionner automatiquement.
5. Si un même rapport couvre plusieurs sites ou parcours, enregistrer le périmètre exact et appliquer une règle cohérente : une unité si la procédure et le rapport sont communs ; plusieurs unités uniquement si les rapports et décisions sont distincts.
6. Conserver un identifiant interne stable et non ambigu dans le fichier de travail, distinct du nom de la formation.

Les nombres de lignes, de `gta` distincts, de `gti` distincts, de fiches distinctes et de rapports distincts devront être calculés séparément.

## 4. Inventaire de l'accessibilité des rapports

Pour chaque formation du cadre, consulter la fiche `fiche` et enregistrer :

| Champ | Valeurs / règle |
|---|---|
| `frame_session` | 2026 uniquement |
| `formation_code_gta` | Code interne Parcoursup ; conserver comme texte |
| `portal_code_gti` | Code portail ; conserver comme texte |
| `uai` | UAI de l'établissement de rattachement |
| `institution` | Nom tel que publié |
| `family_raw` | Type de formation brut `tf` |
| `family_harmonized` | Famille harmonisée selon le codebook |
| `sector_raw` | Secteur brut `tc` |
| `selectivity` | Sélectif / non sélectif / indéterminé, à vérifier sur la fiche officielle |
| `region`, `department`, `commune` | Localisation du site de formation |
| `fiche_url` | URL exacte de la fiche |
| `report_url` | URL directe du rapport CEV, si accessible |
| `report_status` | accessible / absent après vérification / lien brisé / accès restreint / document incomplet / à vérifier |
| `report_session` | Session inscrite dans le rapport ; doit être 2026 pour inclusion |
| `report_date` | Date ou version du rapport si publiée |
| `checked_at` | Date de consultation |
| `notes` | Doublon, multi-site, incohérence ou difficulté d'identification |

**Important :** « absent après vérification » signifie que le rapport n'a pas été trouvé sur la fiche à la date indiquée ; cela ne prouve pas qu'aucun rapport n'existe ailleurs. Une recherche infructueuse ne doit pas être codée comme absence certaine.

## 5. Règles d'inclusion et d'exclusion

Inclure :
- les formations présentes dans le cadre officiel de la session 2026 ;
- les procédures pour lesquelles un rapport public de la session 2026 est accessible et rattachable sans ambiguïté à la formation ;
- les formations sélectives et non sélectives, y compris les licences en tension lorsqu'elles sont soumises à un classement.

Exclure de l'analyse principale :
- les lignes d'autres sessions ;
- les formations hors Parcoursup ;
- les fiches sans rapport public accessible après vérification documentée ;
- les rapports dont la session ou le rattachement ne peut être établi ;
- les doublons de même procédure et même rapport.

Les exclusions restent dans le cadre d'échantillonnage avec leur motif. Elles ne sont pas supprimées du journal : le taux d'accessibilité et les biais de disponibilité doivent pouvoir être décrits.

## 6. Plan d'échantillonnage proposé

**Cible indicative : 120 rapports accessibles**, sous réserve du volume réellement inventorié et des ressources de codage. Ce nombre est un objectif opérationnel exploratoire, pas un calcul de puissance statistique ni une garantie de précision nationale.

Stratification principale par famille harmonisée :
1. licences et formations universitaires non sélectives ;
2. BTS/BTSA ;
3. BUT ;
4. CPGE ;
5. écoles (commerce, ingénieurs, spécialisées) ;
6. DEUST et diplômes universitaires ;
7. formations sanitaires et sociales ;
8. autres formations.

Allocation :
- viser au moins 8 rapports par famille lorsque le nombre de rapports accessibles le permet ;
- répartir le solde proportionnellement au nombre de rapports accessibles dans chaque famille ;
- plafonner une famille si son effectif disponible est inférieur à l'allocation ;
- redistribuer les places non attribuées selon une règle proportionnelle documentée ;
- si le total accessible est inférieur à 120, réduire la cible et publier la couverture réelle.

Variables d'équilibrage secondaires, à contrôler sans créer des cellules croisées trop petites :
- secteur public / privé sous contrat / privé hors contrat ;
- sélectivité / non-sélectivité ;
- région ou grande zone géographique ;
- apprentissage / voie scolaire ;
- taille/capacité de la formation, si une variable fiable est disponible.

Pour limiter la concentration de l'échantillon dans quelques établissements sans introduire de plafond qui modifierait les probabilités d'inclusion, utiliser l'UAI comme variable d'équilibrage : dans chaque strate, trier les unités par UAI puis par identifiant de formation, appliquer une permutation aléatoire reproductible de l'ordre des UAI et des unités au sein de chaque UAI, puis effectuer le tirage probabiliste prévu. Cette procédure d'ordre aléatoire ne garantit pas une limite stricte par UAI ; elle permet de contrôler la dispersion sans exclure arbitrairement des unités. Publier le nombre et la part des rapports retenus par UAI et effectuer une analyse de sensibilité descriptive sur la concentration institutionnelle.

## 7. Tirage et traçabilité

Une fois le cadre et l'accessibilité vérifiés :
1. publier les effectifs par strate avant tirage ;
2. définir l'allocation finale et les règles de redistribution ;
3. tirer aléatoirement sans remise à l'intérieur des strates ;
4. conserver le générateur, la graine, la date et la version du cadre ;
5. enregistrer les probabilités d'inclusion : pour un tirage aléatoire simple sans remise dans chaque strate, `pi_i = n_h/N_h` pour chaque unité de la strate ; si une procédure de sélection ou de contrainte supplémentaire est introduite, recalculer les probabilités selon ce plan et ne pas réutiliser automatiquement `n_h/N_h` ;
6. constituer une liste de réserve ordonnée par strate ;
7. documenter chaque remplacement et sa raison (rapport inaccessible, session incorrecte, doublon confirmé) ;
8. ne jamais remplacer silencieusement une formation difficile d'accès par une formation plus commode.

Un tirage aléatoire sur la seule liste des rapports accessibles estime des caractéristiques de cette population accessible, pas nécessairement de l'ensemble des formations. Les formations sans rapport accessible restent indispensables pour décrire le biais de couverture.

Les pondérations de sondage ne sont envisageables que si le cadre est suffisamment complet, les probabilités d'inclusion connues et la non-réponse documentée. La formule `N_h/n_h` est l'inverse de la probabilité d'inclusion uniquement dans le cas du tirage aléatoire simple sans remise au sein de la strate. Elles ne corrigent pas automatiquement un biais de publication non aléatoire.

## 8. Fiabilité du codage

- Coder les 120 rapports avec le [manuel de codage CEV](parcoursup-cev-2026-codebook.md).
- Double-coder indépendamment au moins 24 rapports (20 %), répartis entre familles, secteurs et niveaux de sélectivité.
- Sélectionner le sous-échantillon de double codage avant lecture, sans choisir uniquement les rapports faciles.
- Mesurer l'accord brut par variable et, pour les variables nominales, un coefficient adapté (kappa de Cohen à deux codeurs, en explicitant les limites liées à la prévalence).
- Arbitrer après mesure de l'accord initial ; conserver les deux codages initiaux et le codage arbitré.
- Si un second codeur n'est pas disponible, réaliser un recodage différé à l'aveugle et le présenter comme stabilité intra-codeur, non comme accord inter-codeurs.

## 9. Biais et limites à mesurer

- **Couverture :** toutes les formations du jeu 2026 ne sont pas nécessairement associées à un rapport encore accessible.
- **Disponibilité :** la publication peut être corrélée aux caractéristiques des établissements ; les rapports accessibles ne sont donc pas nécessairement manquants au hasard.
- **Doublons :** portails, sites et composantes peuvent produire des lignes multiples.
- **Concentration institutionnelle :** plusieurs formations d'un même établissement peuvent partager une méthode ou un outil.
- **Classification :** les familles harmonisées et le caractère sélectif doivent être vérifiés ; les catégories administratives brutes ne suffisent pas toujours.
- **Temporalité :** le jeu cartographique évolue ; il faut archiver le fichier, le schéma et la date d'extraction.
- **Mesure :** les rapports sont des déclarations institutionnelles, pas une observation directe des pratiques.
- **Généralisation :** même probabiliste parmi les rapports accessibles, l'échantillon ne permet pas de généraliser aux formations sans rapport accessible.

## 10. Livrables avant le codage principal

Le tirage ne doit pas commencer avant la production de :
1. l'export brut de la cartographie filtré sur 2026 et sa date d'extraction ;
2. un inventaire dédoublonné avec règles de traitement documentées ;
3. un journal de disponibilité des rapports CEV ;
4. un tableau des effectifs et taux d'accessibilité par famille, secteur, sélectivité et région ;
5. un plan d'allocation, la graine et la liste du tirage et des réserves ;
6. un test de codage et de double codage du manuel.

**Décision à ce stade :** le jeu cartographique ministériel fournit un cadre potentiel de formations, mais aucun décompte fiable des formations 2026 ni taux de disponibilité des rapports CEV n'a encore été calculé. Le prochain travail doit produire ces mesures avant d'annoncer un échantillon national.
