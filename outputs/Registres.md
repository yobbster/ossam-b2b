# Registres de pilotage B2B sales force tracker

Version initiale • 11 novembre 2026 • À tenir après chaque revue

## 1 Utilisation et source des informations

Ce fichier conserve décisions, hypothèses, risques/dépendances et retours. Il complète [la spécification](Specifications_force_de_vente_B2B_Telco.md), [le backlog](Backlog.md) et [le guide de pilotage](Pilotage_et_preparation_client.md). Aucune réunion client ou validation n’est présentée comme accomplie. Les rôles sont proposés, sans attribution nominative. Les échéances et dates de décision sont à convenir ou à renseigner lorsqu’elles existent réellement.

Une décision est Ouverte, À instruire, Décidée ou Remplacée. Une hypothèse est À valider, Confirmée ou Invalidée. Un risque est Ouvert, En traitement ou Clos ; une dépendance est À obtenir, Disponible ou Indisponible. Un retour est Reçu, À instruire, Arbitré, Intégré ou Vérifié. Ne pas marquer Terminé pour masquer une décision non prise. Conserver décision remplacée, référence de remplacement et raison.

## 2 Décisions ouvertes D01 à D20

Toutes les décisions ci-dessous sont Ouvertes. Le contenu « proposition » vient du cadrage documentaire ; il doit être confirmé par le décideur ou référent réellement compétent. Pour chaque décision, ajouter date réelle, décision exacte, motif, approbateur réel, preuve, impacts E/US/SC/AC et éventuelles conditions. Une validation de réunion n’est pas supposée acquise.

| ID / question | Proposition provisoire | Rôle à consulter et preuve attendue |
| --- | --- | --- |
| D01 Pays, opérateur et organisation ? | Un opérateur, une première équipe | Sponsor : périmètre organisationnel et interlocuteurs confirmés ; PM05/PM07 |
| D02 Quels produits au départ ? | Deux familles mobile B2B et connexion ; option simple éventuelle | Catalogue/ADV : liste versionnée, prix et variantes validés ; PM04/PM12 |
| D03 Quel segment prioritaire ? | PME et un cas multisite | Direction commerciale : cas et utilisateurs retenus ; SC02/SC13 |
| D04 Quel CRM ou référentiel existant ? | Application connectable, éditeur libre | SI/données : architecture existante, identifiants et responsabilités ; PM09 |
| D05 Activation réelle dès le MVP ? | Procédure manuelle prouvée si interface non validée | Exploitation : procédure, droits, preuve et traitement d’erreurs ; US18 |
| D06 Quelles sources revenu/usage ? | Import périodique contrôlé avant connecteur | BSS/revenu : extrait, granularité, périodes, devise, autorité ; US25 |
| D07 Qui réalise le contrôle indépendant ? | Rôle distinct de la personne évaluée | Qualité/sponsor : circuit, séparation et droit de réponse ; US28 à US30 |
| D08 Quel canal de confirmation client ? | Coordonnées et contact validés | Service client/qualité : procédure et interlocuteurs autorisés ; US21/US28 |
| D09 Quelle géolocalisation ? | Carte des sites ; pointage ponctuel séparé | Commercial/SI : besoin, précision et usages retenus ; US31 |
| D10 Quels appareils et hors connexion ? | Cache limité et actions sensibles en ligne | Terrain/SI : appareils et essais de coupure/reprise/révocation ; US10 |
| D11 Quel hébergement et modèle SaaS ? | À décider avant architecture détaillée | SI/exploitation/sponsor : contraintes et option choisie ; PM13 |
| D12 Quels moyens et priorités ? | Socle proposé, à estimer après découverte | Sponsor/porteur : inclus/exclus, capacité réelle, estimation ; J6/J7 |
| D13 Quels délais et engagements ? | Paramètres par segment, produit, contrat | ADV/technique/support : SLA réels distincts des objectifs internes |
| D14 Quels succès du pilote ? | Baseline et quelques seuils à convenir | Sponsor/utilisateurs : population, mesures, cibles et méthode ; PM16 |
| D15 CUG, catégories et rattachements ? | Plusieurs groupes par compte ; une appartenance courante par ligne dans le MVP | Catalogue/technique : définition, catégories, multisites et historique ; US34/US37 |
| D16 Comment compter et traiter les seuils ? | Une règle simple ; aucun mode de comptage validé | Catalogue/ADV/BSS : lignes commandées, actives ou éligibles ? Quel périmètre et quels états ? Contrôle à quelle date ? Quelle date d’effet tarifaire ? Partiel, baisse et suspension ? SC18/AC05 |
| D17 Quelle source du parc et quelle confirmation ? | Rapprochement opérateur et preuve manuelle autorisée si nécessaire | Exploitation/données : autorité par champ, identifiants, preuve, habilitation et fréquence ; US36/US37 |
| D18 Contrat, avenant et dates d’effet ? | Réutiliser si autorisé ; séparer technique et facturation | ADV/BSS/technique : cas d’avenant, dates et sources ; débit à distance si faisable ou équipement/intervention sinon ; US16/US39/US42 |
| D19 Quelle profondeur du cycle de vie ? | Quatre parcours MVP, migration simple et contrôle manuel de seuil ; exécution retrait/suspension/résiliation ultérieure | Sponsor/ADV/support : limites et exceptions acceptées ; US40/US41 |
| D20 Quand présenter et lancer ? | Cadrage client avant développement ; décision J7 | Sponsor/porteur : revue, arbitrage et accord explicite de lancement ; aucun lancement réalisé |

## 3 Hypothèses de travail

Toutes les hypothèses sont À valider ; elles servent à préparer les échanges et ne décrivent pas les systèmes réels du client. Les invalider doit déclencher l’analyse d’impact et l’actualisation des documents.

| ID / hypothèse | Références et impact si fausse | Vérification proposée |
| --- | --- | --- |
| H01 Petit catalogue suffisant pour apprendre | D02/D19 ; variantes et estimation à revoir | Choisir produits/cas réels avec ADV et utilisateurs ; PM04/PM07 |
| H02 Confirmation manuelle opérateur praticable | D05/D17 ; pilote bloqué si aucune preuve ni procédure | Faire décrire un traitement réel et son justificatif ; PM09 |
| H03 Parc initial rapprochable par identifiants stables | US37 ; ventes additionnelles non fiables sinon | Échantillon parc/compte/contrat et contrôle des correspondances ; PM08 |
| H04 Une règle de seuil simple suffit au test | D16 ; tarification plus complexe ou périmètre à réduire | Recueillir partiel, baisse, éligibilité et dates ; PM07/PM12 |
| H05 PWA ou interface mobile adaptée possible | D10 ; choix technique et charge peuvent changer | Tester appareils, coupures, stockage et révocation après lancement autorisé |
| H06 Revenus/usages assez fins pour une alerte utile | D06 ; alerte impossible ou à limiter | Examiner périodes, qualité, fraîcheur et rapprochement ; PM08/PM09 |
| H07 Contrôle qualité indépendant organisable | D07/D08 ; valeur de contre-vérification limitée | Définir rôle, source contact et circuit contradictoire ; PM07 |
| H08 Évolution de débit parfois possible à distance | D18/US39 ; intervention et matériel à ajouter si nécessaire | Faire confirmer par technique selon produit et site ; ne pas imposer un déplacement |
| H09 Jeu fictif en unités de test utile au cadrage | Guide section 5 ; ne préjuge pas du vrai catalogue | Faire confirmer la structure et remplacer par prix approuvés avant usage opérationnel |

## 4 Risques et dépendances

Échelle proposée : Haut = menace la fiabilité d’un parcours ou le lancement ; Moyen = impose une adaptation locale. Ce sont des appréciations documentaires à réévaluer avec l’équipe. Tous les risques sont Ouverts. Les rôles de suivi sont à attribuer. Une dépendance externe non disponible ne peut pas être déclarée résolue par une simulation.

| ID / risque, niveau | Signal et conséquence | Traitement, rôle proposé et condition de sortie |
| --- | --- | --- |
| R01 Périmètre trop large - Haut | Tous produits/automatismes demandés ; pas de parcours complet | Porteur : limiter variantes et automatisations ; arbitrage J6 explicite |
| R02 Revenu incomplet - Haut | Périodes manquantes, montants non rapprochés ; fausse alerte | Revenu : qualité/fraîcheur et rapprochement ; D06 validée sur exemple |
| R03 Intégration indisponible - Haut | Aucun accès ni propriétaire ; confirmation impossible | SI/exploitation : interface ou procédure manuelle prouvée acceptée ; D05/D17 |
| R04 Saisie trop lourde - Moyen | Champs incompris ou répétitifs en atelier | Conception/commercial : formulaires courts testés ; J5 |
| R05 Reporting biaisé - Haut | Commercial seul auteur et seul répondant | Qualité : contact validé, preuve indépendante et droit de réponse ; D07/D08 |
| R06 GPS traité comme preuve absolue - Moyen | Présence assimilée à qualité | Porteur/qualité : usages séparés et limites écrites ; D09 |
| R07 Carte incomplète - Moyen | Coordonnées/potentiel inconnus interprétés comme zéro | Données : liste accessible et incertitude affichée ; US31/US32 |
| R08 Conflits hors connexion - Haut | Doublons, perte ou écrasement après reprise | Réalisation/qualité : idempotence, versions, conflit visible ; SC08 et D10 |
| R09 Trop de statuts - Moyen | Même état signifie vendu et livré | Analyse : dictionnaire testé et états par élément ; US36/J5 |
| R10 Accès trop larges - Haut | Dossier visible hors portefeuille ou contrôle modifiable | SI/qualité : vérification serveur et séparation de rôles ; US01/US29 |
| R11 Parc local divergent - Haut | Import ancien ou identifiants ambigus | Données/exploitation : rapprochement initial et révisions sourcées ; US37/AC07 |
| R12 Seuil ambigu - Haut | Actives/commandées/éligibles confondues ou partiel sous minimum | ADV/catalogue : D16 décidée ; exception manuelle ; aucune pénalité inventée |
| R13 Changements concurrents - Haut | Deux demandes modifient le même service depuis la même version | Réalisation : contrôle de version et résolution explicite ; US39/AC03 |
| R14 Date financière inconnue - Haut | Signature ou date technique utilisée comme date facturée | BSS/ADV : source et preuve ; inconnue sinon ; D18/AC04 |
| R15 Double revenu additionnel - Haut | Total du compte + variation additionnés deux fois | Revenu/qualité : estimé/réel et total/delta séparés ; US42/AC08 |

### 4 1 Dépendances externes à obtenir

| ID / dépendance | Statut initial | Fournisseur de l’information et impact |
| --- | --- | --- |
| DEP01 Référents et décideur client | À obtenir | Sponsor/porteur ; PM07 et arbitrages ne peuvent pas être validés sans eux |
| DEP02 Catalogue, CUG et règles commerciales | À obtenir | ADV/catalogue ; US15/US34/US35 attendent D02/D15/D16 |
| DEP03 Parc, contrats et identifiants opérateur | À obtenir | Données/exploitation ; US37/US38 nécessitent rapprochement |
| DEP04 Procédure/interface de confirmation et droits | À obtenir | Exploitation/SI ; activation et modification réelles impossibles sans preuve |
| DEP05 Sources financières et dates d’effet | À obtenir | BSS/revenu ; revenu réel et date financière restent inconnus sinon |
| DEP06 Contraintes réseau, équipement et appareils | À obtenir | Technique/terrain ; faisabilité, interventions et hors connexion à qualifier |
| DEP07 Conditions du pilote, support et baseline | À obtenir | Sponsor/exploitation/utilisateurs ; aucun pilote réel avant décision |

Pour chaque dépendance, compléter propriétaire réel, accès demandé, prochaine action, échéance convenue et preuve de disponibilité. L’absence d’échéance aujourd’hui n’est pas un retard mesuré.

## 5 Registre des retours client

Aucun retour client reçu dans le présent travail. Le tableau ci-dessous est volontairement vide. Les demandes du porteur déjà connues sont tracées A01 à A06 dans la spécification ; les précisions sur seuils et débit sont portées par D16/D18 et H08. Elles ne sont pas présentées comme résultats d’un atelier client.

| ID / date / source | Retour original et résultat attendu | Références et impact | État / décision / preuve |
| --- | --- | --- | --- |

Prochain identifiant disponible : F001. Créer une fiche par retour avec : auteur/rôle et date réels, contexte, texte d’origine, reformulation à confirmer, exemple, priorité demandée, impact périmètre/données/droits/interfaces/recette, recommandation, décideur réel, décision Dxx, version d’intégration, preuve de vérification et prochaine action. Ne pas remplir les champs inconnus avec des personnes, dates ou accords supposés.

## 6 Journal documentaire et engagements

11 novembre 2026 : v0.1 conservée en MD/PDF ; v0.2 et pilotage préparés pour revue. Nouveaux E13, US34 à US42, SC13 à SC18, RG01 à RG12 et AC01 à AC08. A01 à A06 relient les six précisions métier à leurs effets documentaires. Les documents sont livrés ; aucune décision client D01 à D20 n’est close.

À chaque revue, ajouter date réelle, références changées, motif, auteur réel, preuve de décision et version. Une décision de lancement produit, de pilote, de publication ou d’envoi client exige une instruction distincte ; aucune n’est exécutée dans ce setup.

## 7 Décisions de réalisation ajoutées après le cadrage initial

Ces décisions viennent des instructions directes du porteur et de la réalisation technique. Elles ne clôturent pas D01 à D20, qui concernent les règles et validations du futur client.

| ID | Décision et état | Source / effet |
| --- | --- | --- |
| D21 | Décidée : construire le MVP local en Python avec PostgreSQL/PostGIS | Instruction du porteur le 11 novembre 2026 ; autorisation de développement, pas de publication |
| D22 | Décidée : terrain web responsive, sans application native au MVP | Précision du porteur ; serveur Flask séparé, API et règles dans Django |
| D23 | Choix technique proposé, implémenté pour revue : Django central/API, Flask sans accès DB | Architecture_MVP.md ; deux processus locaux et configuration d’hébergement séparé |
| D24 | Choix technique proposé : quadrillage local, fournisseur de fond facultatif | Tuiles refusées dans l’environnement de contrôle ; pas de contournement ni de fournisseur imposé |

Réalisation vérifiée : 43 tests PostgreSQL/PostGIS, interfaces navigateur et reprise d’un compte rendu après indisponibilité backend. Les identités, règles et données démonstratrices sont fictives. La recette métier, les données réelles, les interfaces et le pilote restent ouverts. Le registre client demeure vide ; aucun retour de client n’est inventé.

12 novembre 2026 : finalisation de l’architecture et de la recette technique du démonstrateur ; aucune validation client ou publication ajoutée.
