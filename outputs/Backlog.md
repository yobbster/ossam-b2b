# Backlog du projet B2B sales force tracker

Version initiale • 11 novembre 2026 • Source de suivi modifiable

## 1 Règles et état réel

Les identifiants PMxx désignent les actions de pilotage ; DEV-USxx désigne le paquet de réalisation lié à une story stable. Mise à jour du 11 novembre 2026 : le porteur a demandé explicitement la construction du MVP Python/PostgreSQL/PostGIS et la séparation du terrain web. Le code local est réalisé sur les parcours prioritaires ; la revue client n’est pas présentée comme effectuée. Les statuts produit ci-dessous distinguent réalisation technique et acceptation métier. PM01/PM02 désignent le travail documentaire initial. Tous les responsables sont des rôles proposés, à attribuer ; aucune personne ni disponibilité n’est inventée. Les échéances restent à convenir.

Statuts : À clarifier, Prêt, À faire, En cours, En revue, Terminé. Un élément est Prêt quand objectif, règles, données, droits, dépendances et critères sont compris ; Terminé exige une preuve et une revue adaptée. Voir [le guide](Pilotage_et_preparation_client.md) pour les jalons et [les registres](Registres.md) pour Dxx/Hxx/Rxx/Fxxx.

Les dépendances Dxx sont des décisions ouvertes ; une référence US ne vaut pas preuve de disponibilité. La demande directe du porteur autorise le développement local. PM14 reste à documenter pour les conditions d’un pilote et ne vaut pas accord du client sur les règles ouvertes. Les dépendances sont des conditions de préparation/réalisation, pas l’obligation d’achever tout un module avant le premier parcours. Les tâches pourront être décomposées en DEV-USxx-T01, T02, etc., sans changer l’identifiant parent.

## 2 Actions de cadrage et pilotage

### PM01 Amender et archiver la spécification

Statut : Terminé. Phase : Documentaire. Responsable proposé : Porteur / analyse.

Dépendances : Aucune. Sortie : v0.1 archivée, v0.2 MD/PDF générée et contrôlée ; revue métier encore attendue.

### PM02 Installer le pilotage local

Statut : Terminé. Phase : Documentaire. Responsable proposé : Porteur.

Dépendances : PM01. Sortie : Index, guide client, backlog et registres créés ; liens et PDF vérifiés.

### PM03 Relire les règles et le MVP

Statut : À faire. Phase : Cadrage. Responsable proposé : Porteur / analyse.

Dépendances : PM01, PM02. Sortie : Incohérences internes corrigées et questions client consignées ; J1.

### PM04 Proposer 2 à 3 produits et quatre cas

Statut : À faire. Phase : Cadrage. Responsable proposé : Porteur / catalogue.

Dépendances : PM03. Sortie : Catalogue test, variantes et SC13 à SC16 préparés ; seuil explicitement hypothétique ; J2.

### PM05 Identifier les parties prenantes

Statut : À faire. Phase : Cadrage. Responsable proposé : Porteur.

Dépendances : PM03. Sortie : Rôles, décideur, utilisateurs, référents technique/données/qualité et contacts renseignés.

### PM06 Préparer la première présentation

Statut : À faire. Phase : Cadrage. Responsable proposé : Porteur / analyse.

Dépendances : PM04, PM05. Sortie : Agenda adapté, questions ciblées et demande d’exemples préparés ; aucun envoi automatique.

### PM07 Présenter le cadrage et conduire la découverte

Statut : À faire. Phase : Cadrage client. Responsable proposé : Porteur / sponsor client.

Dépendances : PM06. Sortie : Besoin reformulé, cas réels et retours Fxxx relus ; décisions et actions consignées ; J3.

### PM08 Collecter les exemples et identifiants

Statut : À faire. Phase : Données. Responsable proposé : Référent données / ADV.

Dépendances : PM07. Sortie : Échantillons anonymisés ou fictifs approuvés : parc, offre/avenant, partiel, activation, débit, revenu ; dictionnaire initial.

### PM09 Qualifier interfaces et procédure manuelle

Statut : À clarifier. Phase : Faisabilité. Responsable proposé : Référent technique / BSS.

Dépendances : PM05, PM07. Sortie : Autorité de chaque champ, accès, fréquence, reprise et preuve définis ; faisabilité distante ou intervention connue ; J4.

### PM10 Préparer les maquettes des parcours

Statut : À faire. Phase : Conception future. Responsable proposé : Conception / analyse.

Dépendances : PM07, PM08, PM09. Sortie : Écrans légers compte/parc, offre CUG, partiel, débit, terrain et contrôle ; aucune réalisation dans le setup actuel.

### PM11 Tester les maquettes avec les utilisateurs

Statut : À faire. Phase : Validation future. Responsable proposé : Conception / utilisateurs.

Dépendances : PM10. Sortie : Quatre cas parcourus, hésitations et corrections reliées à Fxxx ; J5.

### PM12 Arbitrer les retours et le périmètre

Statut : À faire. Phase : Arbitrage. Responsable proposé : Porteur / sponsor client.

Dépendances : PM08, PM09, PM11. Sortie : Inclus/exclus, règles, sources et critères de pilote acceptés explicitement ; Dxx actualisées ; J6.

### PM13 Décomposer et estimer le backlog retenu

Statut : À faire. Phase : Préparation réalisation. Responsable proposé : Analyse / réalisation / qualité.

Dépendances : PM12. Sortie : Première tranche prête : données, droits, erreurs, dépendances, recette et estimation ; charge interfaces séparée.

### PM14 Tenir la décision de lancement

Statut : À faire. Phase : Décision. Responsable proposé : Sponsor client / porteur.

Dépendances : PM13. Sortie : Décision réelle, périmètre, moyens et responsabilités documentés ; accès ou alternative manuelle acceptés ; J7.

### PM15 Coordonner recette et démonstrations

Statut : À faire. Phase : Après développement. Responsable proposé : Qualité / référents métier.

Dépendances : PM14 et stories MVP réalisées. Sortie : V1 à V4, socle transverse et AC01 à AC08 acceptés, preuves et anomalies suivies ; J8.

### PM16 Préparer puis évaluer le pilote autorisé

Statut : À faire. Phase : Pilote ultérieur. Responsable proposé : Porteur / exploitation / sponsor.

Dépendances : PM15. Sortie : Équipe/zone/produits, support, baseline et cibles convenus ; bilan et décision ultérieure ; J9.

## 3 Stories et tâches de réalisation

Pour chaque paquet : confirmer les règles et données ; concevoir le parcours et ses erreurs ; réaliser après J7 ; vérifier les critères de la story dans la spécification ; joindre la preuve et recueillir la recette métier. Les tâches ci-dessous précisent le résultat concret propre à chaque story. Le noyau implémenté est soumis à revue ; voir Recette_MVP.md pour la couverture et les écarts. Aucun élément n’est marqué Terminé sans recette métier. Les demandes hors catalogue, automatisations complexes et connecteurs sont des sous-tâches distinctes à arbitrer, pas des engagements implicites du MVP.

### DEV-US01 Définir puis appliquer rôles, périmètres et désactivation

Référence : E01 / US01. Priorité : MVP. Statut : En revue. Responsable proposé : Administration.

Dépendances : PM14. Preuve de sortie : Vérifier consultation/export et accès direct interdits ; preuve US01, plus critères US01 de la spécification.

### DEV-US02 Réaffecter comptes et tâches avec aperçu des exceptions

Référence : E01 / US02. Priorité : MVP. Statut : En revue. Responsable proposé : Responsable commercial.

Dépendances : DEV-US01, DEV-US03. Preuve de sortie : Ancien/nouveau propriétaire tracés, engagements conservés ; SC12, plus critères US02 de la spécification.

### DEV-US03 Rechercher, importer et créer une entreprise avec dédoublonnage

Référence : E02 / US03. Priorité : MVP. Statut : En cours. Responsable proposé : Commercial / données.

Dépendances : DEV-US01. Preuve de sortie : Import répété et fusion contrôlés sans perte de références, plus critères US03 de la spécification.

### DEV-US04 Relier sites, siège et contacts décisionnels

Référence : E02 / US04. Priorité : MVP. Statut : En cours. Responsable proposé : Responsable de compte.

Dépendances : DEV-US03. Preuve de sortie : Visite et service liés au bon site ; position inconnue admise ; SC02, plus critères US04 de la spécification.

### DEV-US05 Rassembler les dossiers et leurs sources sur la fiche compte

Référence : E02 / US05. Priorité : MVP. Statut : En revue. Responsable proposé : Responsable de compte.

Dépendances : DEV-US04. Preuve de sortie : Liens vers vente, parc et support testés ; fraîcheur visible, plus critères US05 de la spécification.

### DEV-US06 Planifier visites, objectifs, durée et interlocuteurs

Référence : E03 / US06. Priorité : MVP. Statut : En cours. Responsable proposé : Commercial.

Dépendances : DEV-US04. Preuve de sortie : Chevauchement signalé ; proposé/confirmé séparés, plus critères US06 de la spécification.

### DEV-US07 Afficher couverture et priorités simples

Référence : E03 / US07. Priorité : MVP. Statut : En cours. Responsable proposé : Responsable commercial.

Dépendances : DEV-US06. Preuve de sortie : Compte prioritaire sans action visible ; modification motivée, plus critères US07 de la spécification.

### DEV-US08 Réserver une visite conjointe et ses prérequis

Référence : E03 / US08. Priorité : MVP simple. Statut : En cours. Responsable proposé : Coordination technique.

Dépendances : DEV-US06. Preuve de sortie : Disponibilité, compétence, accès et report vérifiés ; SC03/SC04, plus critères US08 de la spécification.

### DEV-US09 Clôturer une visite avec résultat et prochaine action

Référence : E04 / US09. Priorité : MVP. Statut : En cours. Responsable proposé : Commercial.

Dépendances : DEV-US06. Preuve de sortie : Visite non réalisée distincte de résultat insuffisant ; correction versionnée, plus critères US09 de la spécification.

### DEV-US10 Préparer cache, file locale et résolution de conflit

Référence : E04 / US10. Priorité : MVP limité. Statut : En revue. Responsable proposé : Mobilité / qualité.

Dépendances : DEV-US01, DEV-US09, D10. Preuve de sortie : Coupure/reprise, doublons et révocation vérifiés sur appareil cible ; SC08, plus critères US10 de la spécification.

### DEV-US11 Saisir un prospect imprévu et rapprocher à la reconnexion

Référence : E04 / US11. Priorité : MVP. Statut : En revue. Responsable proposé : Commercial.

Dépendances : DEV-US03, DEV-US10. Preuve de sortie : Origine et action conservées ; doublon traité dès que possible, plus critères US11 de la spécification.

### DEV-US12 Qualifier opportunité par produit et site

Référence : E05 / US12. Priorité : MVP. Statut : En revue. Responsable proposé : Commercial.

Dépendances : DEV-US04. Preuve de sortie : Besoin, contact, période/devise, stade et action complets, plus critères US12 de la spécification.

### DEV-US13 Suivre stagnation, pertes et réouvertures

Référence : E05 / US13. Priorité : MVP. Statut : En cours. Responsable proposé : Responsable commercial.

Dépendances : DEV-US12. Preuve de sortie : Motif et historique conservés ; suspension distincte, plus critères US13 de la spécification.

### DEV-US14 Construire une prévision explicable

Référence : E05 / US14. Priorité : MVP simple. Statut : En cours. Responsable proposé : Responsable commercial.

Dépendances : DEV-US12. Preuve de sortie : Signé, réalisé, estimé et montants ponctuels/récurrents séparés, plus critères US14 de la spécification.

### DEV-US15 Versionner offre, lignes, remises et conditions

Référence : E06 / US15. Priorité : MVP simple. Statut : En cours. Responsable proposé : Commercial / catalogue.

Dépendances : DEV-US12, DEV-US34, DEV-US35. Preuve de sortie : Version envoyée figée ; seuil d’approbation vérifié ; SC13, plus critères US15 de la spécification.

### DEV-US16 Lier accord, pièces, contrat et avenants

Référence : E06 / US16. Priorité : MVP simple. Statut : En revue. Responsable proposé : ADV.

Dépendances : DEV-US15, D18. Preuve de sortie : Contrat parent et version modifiée conservés ; validation humaine identifiée, plus critères US16 de la spécification.

### DEV-US17 Créer la commande depuis éléments commerciaux validés

Référence : E07 / US17. Priorité : MVP manuel. Statut : En revue. Responsable proposé : ADV.

Dépendances : DEV-US16, DEV-US36. Preuve de sortie : Portée site/produit conservée ; blocage avec responsable et suite, plus critères US17 de la spécification.

### DEV-US18 Enregistrer demande, accusé et confirmation avec preuve

Référence : E07 / US18. Priorité : MVP manuel. Statut : En revue. Responsable proposé : Exploitation / ADV.

Dépendances : DEV-US17, D05, D17. Preuve de sortie : Retours répétitifs sans doublon ; exceptions et source affichées, plus critères US18 de la spécification.

### DEV-US19 Préparer étude/installation, ressources et prérequis

Référence : E08 / US19. Priorité : MVP simple. Statut : En revue. Responsable proposé : Coordination technique.

Dépendances : DEV-US08, DEV-US04. Preuve de sortie : Ordre de travail exploitable ; dérogation autorisée et tracée, plus critères US19 de la spécification.

### DEV-US20 Saisir tests, matériel et reste à faire

Référence : E08 / US20. Priorité : MVP simple. Statut : En revue. Responsable proposé : Technicien.

Dépendances : DEV-US19. Preuve de sortie : Installation partielle ne clôture pas la commande ; SC03/SC15, plus critères US20 de la spécification.

### DEV-US21 Rapprocher réception, tests et statut technique

Référence : E08 / US21. Priorité : MVP. Statut : En revue. Responsable proposé : Service client / technique.

Dépendances : DEV-US20, DEV-US18. Preuve de sortie : Contestation ouvre une action ; absence de réponse visible ; SC05, plus critères US21 de la spécification.

### DEV-US22 Créer ou relier un ticket au service confirmé

Référence : E09 / US22. Priorité : MVP simple. Statut : En revue. Responsable proposé : Service client.

Dépendances : DEV-US37. Preuve de sortie : Priorité, responsable, délai et réouverture traçables, plus critères US22 de la spécification.

### DEV-US23 Préparer renouvellement et rappel simple

Référence : E09 / US23. Priorité : MVP simple. Statut : En cours. Responsable proposé : Responsable de compte.

Dépendances : DEV-US16, DEV-US37. Preuve de sortie : Conservé/retiré/ajouté séparés ; exécution des retraits via US41 ultérieur ; SC09, plus critères US23 de la spécification.

### DEV-US24 Formaliser un plan de rétention et son suivi

Référence : E09 / US24. Priorité : Pilote enrichi. Statut : À faire. Responsable proposé : Fidélisation.

Dépendances : DEV-US22, DEV-US26. Preuve de sortie : Coût/remise approuvés ; revenu conservé rapproché sur période définie, plus critères US24 de la spécification.

### DEV-US25 Importer revenu/usage avec contrôles puis détecter une baisse

Référence : E10 / US25. Priorité : MVP import simple. Statut : En revue. Responsable proposé : Analyste revenu.

Dépendances : DEV-US03, D06. Preuve de sortie : Périodes comparables et donnée absente séparées ; import sans double comptage ; SC06, plus critères US25 de la spécification.

### DEV-US26 Instruire causes et ouvrir action sur alerte

Référence : E10 / US26. Priorité : MVP manuel. Statut : En revue. Responsable proposé : Responsable de compte.

Dépendances : DEV-US25, DEV-US42. Preuve de sortie : Prix, incident, usage et concurrence distingués ; inconnu/probable/confirmé, plus critères US26 de la spécification.

### DEV-US27 Consigner une observation concurrentielle sourcée

Référence : E10 / US27. Priorité : MVP saisie simple. Statut : En revue. Responsable proposé : Analyste marché.

Dépendances : DEV-US12. Preuve de sortie : Déclaratif et confirmé séparés ; date/validité visibles ; SC10, plus critères US27 de la spécification.

### DEV-US28 Sélectionner dossiers et interlocuteurs à vérifier

Référence : E11 / US28. Priorité : MVP manuel. Statut : En cours. Responsable proposé : Qualité indépendante.

Dépendances : DEV-US09, D07, D08. Preuve de sortie : Échantillon et contacts indépendants du commercial ; tentatives conservées, plus critères US28 de la spécification.

### DEV-US29 Conserver et rapprocher déclarations, client et traces

Référence : E11 / US29. Priorité : MVP manuel. Statut : En revue. Responsable proposé : Qualité indépendante.

Dépendances : DEV-US28, DEV-US21. Preuve de sortie : Trois issues corroboré/contredit/non concluant ; versions non écrasées ; SC07, plus critères US29 de la spécification.

### DEV-US30 Traiter l’écart et le droit de réponse

Référence : E11 / US30. Priorité : MVP manuel. Statut : En revue. Responsable proposé : Réviseur indépendant.

Dépendances : DEV-US29. Preuve de sortie : Commercial ne modifie pas le retour ; décision et action tracées, plus critères US30 de la spécification.

### DEV-US31 Afficher entreprises et sites sur carte/liste

Référence : E12 / US31. Priorité : MVP carte simple. Statut : En revue. Responsable proposé : Responsable commercial.

Dépendances : DEV-US04, D09. Preuve de sortie : Droits respectés ; coordonnées incertaines et manquantes signalées, plus critères US31 de la spécification.

### DEV-US32 Superposer potentiel, parc, concurrence et couverture disponibles

Référence : E12 / US32. Priorité : Ultérieur : couches avancées. Statut : À faire. Responsable proposé : Analyste marché.

Dépendances : DEV-US31, sources externes à confirmer. Preuve de sortie : Source/date et incertitude visibles ; aucun dénominateur de marché inventé ; SC11, plus critères US32 de la spécification.

### DEV-US33 Relier tableaux aux dossiers et exporter selon droits

Référence : E12 / US33. Priorité : MVP indicateurs essentiels. Statut : En cours. Responsable proposé : Direction / analyste.

Dépendances : DEV-US14, DEV-US25, DEV-US29, DEV-US42. Preuve de sortie : Signé/activé/facturé/encaissé séparés ; chaque total rapprochable, plus critères US33 de la spécification.

### DEV-US34 Définir variantes B2B, catégories, options et compatibilités

Référence : E06 / US34. Priorité : MVP petit catalogue. Statut : En revue. Responsable proposé : Catalogue / avant vente.

Dépendances : PM14, D02, D15. Preuve de sortie : Deux catégories et versions figées vérifiées ; SC13/SC17 ; règles complexes ultérieures, plus critères US34 de la spécification.

### DEV-US35 Compter effectif/projeté et traiter une exception sous seuil

Référence : E06 / US35. Priorité : MVP seuil simple. Statut : En revue. Responsable proposé : ADV / catalogue.

Dépendances : DEV-US34, D16. Preuve de sortie : Périmètre/états/date explicites ; pas de facture recalculée ; SC18/AC05, plus critères US35 de la spécification.

### DEV-US36 Suivre éléments de commande et appliquer confirmations idempotentes

Référence : E07 / US36. Priorité : MVP. Statut : En revue. Responsable proposé : ADV / exploitation.

Dépendances : DEV-US34, D17. Preuve de sortie : 10/12 puis reprise à 12 sans doublon ; partiel et suite visibles ; AC02/AC07, plus critères US36 de la spécification.

### DEV-US37 Rapprocher un parc initial puis afficher CUG/lignes/connexions

Référence : E13 / US37. Priorité : MVP. Statut : En revue. Responsable proposé : Responsable de compte / données.

Dépendances : DEV-US04, DEV-US34, D17. Preuve de sortie : État confirmé, contrat/site et source/fraîcheur visibles ; demandes séparées, plus critères US37 de la spécification.

### DEV-US38 Préparer création CUG, ajout lignes et ajout service

Référence : E13 / US38. Priorité : MVP. Statut : En revue. Responsable proposé : Commercial / ADV.

Dépendances : DEV-US37, DEV-US35, DEV-US16, DEV-US36. Preuve de sortie : Avant/après conservé ; aucun compte recréé ; SC13 à SC15/AC01, plus critères US38 de la spécification.

### DEV-US39 Préparer puis confirmer l’évolution de débit

Référence : E13 / US39. Priorité : MVP. Statut : En revue. Responsable proposé : Avant vente / exploitation.

Dépendances : DEV-US38, DEV-US19, DEV-US20, D18. Preuve de sortie : 20 reste actif avant confirmation 100 ; distant si faisable, intervention sinon ; échec/conflit testés ; AC03/AC04, plus critères US39 de la spécification.

### DEV-US40 Changer forfait/option sur un sous-ensemble de lignes

Référence : E13 / US40. Priorité : MVP migration simple. Statut : En revue. Responsable proposé : Commercial / catalogue.

Dépendances : DEV-US38, DEV-US34. Preuve de sortie : Compatibilité/catégorie contrôlées ; autres lignes conservées ; partiel et historique ; SC17/AC06, plus critères US40 de la spécification.

### DEV-US41 Traiter exécution de réduction, suspension et résiliation

Référence : E13 / US41. Priorité : Pilote enrichi. Statut : À faire. Responsable proposé : Service client / ADV.

Dépendances : DEV-US35, DEV-US37, DEV-US36, D18. Preuve de sortie : Accord/préavis et confirmation par service ; seuil évalué ; compte entier non résilié ; SC18, plus critères US41 de la spécification.

### DEV-US42 Conserver révisions et rapprocher impacts estimés/réels

Référence : E13 / US42. Priorité : MVP historique/delta simple. Statut : En revue. Responsable proposé : Analyste / ADV.

Dépendances : DEV-US36, DEV-US37, D18. Preuve de sortie : Dates séparées, total compte/delta/revenu réel distincts ; absence de source affichée ; AC08, plus critères US42 de la spécification.

## 4 Séquence de réalisation après J7

V1 nouvelle PME/CUG : socle minimal DEV-US01/03/04/12/34/35/15/16/36/17/18/37/38 et AC01/AC02/AC05/AC07. Concevoir les interfaces entre ces paquets ensemble ; aucun ordre ne crée un cycle de livraison imposé.

V2 ajout de lignes : réutiliser V1, vérifier SC14, contrat existant, reprise et DEV-US42. V3 connexion : ajouter DEV-US08/19/20/21 et SC15. V4 débit : DEV-US39 et SC16, distant ou avec intervention selon faisabilité. DEV-US40 vérifie la migration simple ; SC18 reste limité au contrôle/qualification MVP, l’exécution DEV-US41 est ultérieure.

En parallèle de ces parcours, relier terrain/mobile (US02, US05 à US11), pipeline/prévision (US13/US14), ticket/renouvellement (US22/US23), alerte/revenu/concurrence (US25 à US27), contre-vérification (US28 à US30), carte/indicateurs essentiels (US31/US33). US24 et les couches avancées US32 sont ultérieures. SC11 peut être démontré dans le socle sur carte et liste filtrée avec potentiel/couverture indiqués comme données disponibles ou inconnues ; l’ensemble des superpositions avancées n’est pas promis au MVP.

Les critères transverses AC01 à AC08, droits, fraîcheur des données, absence de double comptage et SC08/SC12 accompagnent la recette ; ils ne sont pas reportés à une phase finale sans vérification intermédiaire.

## 5 Fiche de suivi à compléter lors d’un démarrage réel

Pour chaque ID : statut, responsable réel, date de début réelle, échéance convenue, blocage lié Rxx/Dxx, lien livrable/preuve, date et rôle du réviseur, résultat de recette, retour Fxxx éventuel, décision de clôture. Laisser vide ou « à convenir » ce qui est inconnu. Ne pas déduire la fin d’une story de la seule présence d’un document.

Historique initial : 11 novembre 2026, création documentaire ; PM01 et PM02 livrés et vérifiés ; Les actions de découverte et décisions client restent ouvertes. État de réalisation actualisé ci-dessus ; les 42 stories ne sont pas toutes intégralement livrées. Voir Recette_MVP.md pour la tranche exacte et les suites. Les nouvelles demandes créent des IDs supplémentaires ; les anciens restent réservés.

## 6 Mise à jour de réalisation

Le MVP local et son architecture sont livrés pour revue. Validation technique : 43 tests PostgreSQL/PostGIS, rendu navigateur central/terrain, largeur smartphone, rayon PostGIS et interruption/reprise backend. Les états En cours désignent les écarts explicites du rapport de recette ; En revue ne vaut pas acceptation client. Prochaine action : revue métier du démonstrateur et arbitrage des écarts avant pilote.
