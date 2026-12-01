# B2B sales force tracker : pilotage et préparation client

Dossier de travail du porteur de projet

Version 1.0 • 11 novembre 2026 • Préparation documentaire, avant développement

## 1 Point de départ et résultat à obtenir

Le besoin est décrit dans la spécification v0.2 : 13 épiques, 42 stories et 18 scénarios. Cette base permet de discuter concrètement avec le client ; elle ne vaut ni accord sur le périmètre, ni validation de ses processus, ni estimation de réalisation. Aucun entretien client, développement produit, prototype, déploiement ou envoi n’est présenté comme réalisé.

Le résultat attendu du cadrage est un périmètre MVP accepté, des règles compréhensibles, des exemples testables, des sources de données identifiées et un backlog prêt. Il faut présenter ce cadrage au client avant de construire tout le MVP. Une présentation de cadrage explique le parcours et les choix à confirmer ; une démonstration opérationnelle ultérieure montre une tranche réellement développée et testée.

### 1 1 Les fichiers à utiliser

- [Spécification fonctionnelle v0.2](Specifications_force_de_vente_B2B_Telco.md) : référence des comportements et de la recette ; PDF du même nom pour lecture.
- [Backlog de travail](Backlog.md) : actions de préparation et tranches de réalisation, identifiants persistants, dépendances, responsabilités proposées et preuves de sortie.
- [Registres](Registres.md) : décisions D01 à D20, hypothèses, risques/dépendances et retours client. Aucun retour client n’y est inventé.
- [Index](README.md) : navigation, versions et statut des livrables.

Les sources Markdown sont modifiables. Les PDF sont des instantanés de lecture à régénérer après modification. Les registres et le backlog constituent la source vivante de pilotage ; ils ne sont pas dupliqués en détail dans ce guide.

### 1 2 État réel au démarrage

La préparation documentaire PM01 et PM02 est terminée pour revue. Les décisions D01 à D20 restent ouvertes. Les autres actions de cadrage sont à faire ou à clarifier ; toutes les stories produit restent à clarifier. Le catalogue, les prix, les parties prenantes, les systèmes sources et les critères chiffrés du pilote n’ont pas été confirmés par le client. Aucun budget, date de livraison ou effectif n’est engagé.

## 2 Méthode de gestion concrète

### 2 1 Rôles à désigner

| Rôle proposé | Responsabilité | Validation attendue |
| --- | --- | --- |
| Porteur de projet / produit | Tenir besoin, priorités, backlog et arbitrages | Préparer les décisions et recueillir l’accord du sponsor |
| Sponsor ou décideur client | Arbitrer valeur, moyens et périmètre | Approuver le cadrage, le lancement et le bilan pilote |
| Référents commerciaux PME / grands comptes | Valider visites, CUG, vente additionnelle et contrat | Confirmer cas réels, charge de saisie et parcours |
| Administration des ventes / catalogue | Vérifier prix, seuils, avenants et pièces | Valider les règles commerciales simples |
| Référent technique / exploitation | Valider faisabilité, équipement et confirmation | Confirmer la procédure opérateur et ses preuves |
| Référent BSS / revenu / données | Définir parc, facturation, sources et rapprochements | Confirmer autorité des champs et dates financières |
| Service client / qualité indépendante | Valider incidents, rétention et contre-vérification | Confirmer indépendance, canal et circuit de revue |
| Conception / réalisation / qualité | Maquetter, estimer, réaliser et vérifier après lancement | Apporter preuves de tests et limites d’exploitation |

Ces rôles ne sont attribués à aucune personne inventée. Le porteur renseigne les noms et disponibilités après identification des interlocuteurs. Un rôle peut être partagé ; le réviseur d’une contre-vérification demeure indépendant de la déclaration évaluée.

### 2 2 Statuts et règles du tableau de travail

À clarifier : une règle, donnée, priorité ou dépendance empêche de préparer correctement le travail. Prêt : résultat, critères, données, rôle responsable proposé, dépendances et périmètre sont compris. À faire : travail prêt et retenu pour la prochaine séquence. En cours : quelqu’un réalise effectivement le travail. En revue : résultat disponible, preuve jointe, vérification attendue. Terminé : critères satisfaits et vérification enregistrée ; une story produit exige une acceptation métier, pas seulement un écran disponible.

Le déplacement vers Prêt exige les conditions de la section 12.4 de la spécification. Ne pas passer une story en cours pour indiquer qu’elle figure dans le MVP. Garder une seule priorité métier par élément et une trace des changements. Une question bloquante ouvre une décision ou une dépendance et renvoie l’élément à clarifier. Une story retirée reste conservée avec son motif et sa version de sortie.

### 2 3 Rythme recommandé

Pendant le cadrage, faire une revue courte à chaque livrable : nouvelles informations, décisions ouvertes, risques et prochaine action. Consigner les échanges le jour où ils ont lieu. Après lancement, organiser une revue régulière du backlog, un point court sur les blocages, puis démonstration et recette à la fin de chaque parcours vertical. La fréquence est à convenir avec les participants ; aucune disponibilité n’est présumée.

Limiter le travail en cours à un parcours principal et aux investigations nécessaires. Chaque réunion se clôture par des décisions, des actions proposées, un responsable à confirmer et une échéance à convenir. Aucun délai n’est inventé pour remplir un tableau.

## 3 Parcours pas à pas et jalons

### Étape 1 Revue interne de la v0.2

Lire d’abord sections 1, 4.6, 6, 11 et 16. Vérifier A01 à A06, puis relire US15 à US18 et US34 à US42. Confronter les parcours CUG et parc aux besoins exprimés. Vérifier que l’on parle de cartographie des entreprises, sites, potentiel et couverture technique, sans transposer la distribution d’airtime OSSAM. Relever les contradictions, imprécisions et exclusions dans les registres. Travail : PM03.

J1 - Passage autorisé lorsque les incohérences internes bloquantes sont corrigées et que les questions restantes sont formulées pour le client. Le dossier existe ; la revue humaine n’est pas encore réalisée.

### Étape 2 Choisir le catalogue test et les quatre cas

Proposer deux familles : mobile B2B avec deux variantes de forfait par catégorie, puis connexion entreprise avec capacités 20 et 100 Mbit/s. Une option B2B simple peut constituer un troisième produit si utile. Le client doit dire ce qu’il considère comme produit, variante ou option. Ne pas engager trois catalogues complets. Choisir une seule règle simple de seuil, les états comptés et la conduite à tenir sous ce seuil. Préparer SC13 à SC16 comme parcours prioritaires ; SC17 et SC18 testent les règles complémentaires. Travail : PM04.

J2 - Catalogue test proposé et fiches des quatre parcours prêtes pour discussion. Les prix et règles fictifs de la section 5 ne constituent pas un accord commercial.

### Étape 3 Identifier les parties prenantes et préparer l’atelier

Le porteur complète la liste des rôles de la section 2.1, identifie décideur et utilisateurs terrain, puis prépare l’agenda, les questions et les exemples à demander. Une revue interne ne remplace pas la présence d’un référent opérateur capable de confirmer parc et dates d’effet. Prévoir un contact client autorisé pour les validations futures ; ne pas le contacter automatiquement. Travaux : PM05 et PM06.

### Étape 4 Présenter le cadrage et découvrir les pratiques réelles

Utiliser la trame de la section 4. Présenter l’intention, raconter quatre parcours, montrer les séparations critique entre vente, activation et revenu, puis demander les corrections. Faire raconter au client un dossier réel récent et une exception, sans exiger une démonstration du futur logiciel. Recueillir les règles, variantes et désaccords avec leur source. La réunion est à organiser par le porteur ; elle n’a pas eu lieu dans ce travail. Travail : PM07.

J3 - Le besoin reformulé, les cas prioritaires et les questions non résolues sont consignés. Les retours sont relus avec les interlocuteurs concernés et les décisions urgentes identifiées ; aucun accord n’est déduit du silence.

### Étape 5 Collecter exemples et vérifier données/interfaces

Obtenir des exemples anonymisés ou des structures fictives approuvées : fiche entreprise/site, parc CUG, offre et avenant, commande partielle, preuve d’activation, étude de connexion, changement de débit, facture et extraction de revenu/usage. Pour chaque source : responsable, identifiants, champs, fréquence, ancienneté, accès, exemple d’erreur et mécanisme de reprise. Confirmer quelle source fait autorité pour état du parc, tarif accepté, date technique et date de facturation. Travaux : PM08 et PM09.

Une interface non confirmée peut être remplacée dans le MVP par une procédure manuelle explicite : demande référencée, traitement opérateur, retour et justificatif, saisie autorisée, rapprochement, puis mise à jour des seuls éléments confirmés. Décrire qui fait chaque étape et qui traite un désaccord. Un connecteur, un accès opérateur ou une preuve réelle n’est pas disponible par simple décision documentaire.

J4 - Faisabilité du parcours documentée pour chaque produit, avec option connectée ou manuelle acceptée et blocages restants. Une donnée non accessible reste une dépendance ; sa valeur n’est pas inventée.

### Étape 6 Préparer puis tester les écrans au bon moment

Après découverte, préparer des maquettes légères : fiche compte et parc ; agenda/compte rendu mobile ; offre/CUG par catégorie ; commande par élément ; demande avant/après de débit ; intervention et réception ; vue d’alerte/contre-vérification. Les limiter aux questions de compréhension et de saisie. Aucune maquette ni aucun prototype produit n’est construit dans le présent setup. Travaux futurs : PM10 et PM11.

Faire parcourir les quatre cas aux futurs utilisateurs et noter où ils hésitent, quelles informations manquent et comment ils interprètent les statuts. Un prototype cliquable sert à vérifier la compréhension ; il ne prouve ni activation ni intégration. Joindre les retours à Fxxx, l’écran concerné et la règle impactée.

J5 - Parcours et vocabulaire testés, corrections identifiées, règle actuelle/demandée/appliquée comprise ; problèmes bloquants résolus ou arbitrés.

### Étape 7 Traiter les retours et adapter le périmètre

Classer chaque retour : correction, besoin indispensable, amélioration, question ou hors périmètre. Conserver la formulation originale, la reformulation et la raison métier séparément. Évaluer valeur, urgence, dépendances, coût/complexité à estimer et impact sur les quatre parcours. Proposer accepter, différer, refuser avec raison ou investiguer. Une demande client ne passe pas automatiquement au MVP. Travail : PM12.

En cas de contrainte de capacité, proposer d’abord moins de variantes ou d’automatisations. Toute suppression d’un parcours prioritaire, de la mobilité utile, de la carte B2B, des contrôles de revenu ou de l’indépendance de la vérification doit faire l’objet d’un arbitrage explicite avec son effet sur la valeur testée. Ne pas laisser le PDF promettre ce que le backlog exclut.

J6 - Sponsor et référents valident le périmètre retenu, les exclusions, les règles ouvertes acceptables et les critères du pilote. Inscrire la date réelle de décision et la preuve ; ne pas présumer cette validation aujourd’hui.

### Étape 8 Rendre le backlog prêt et décider du lancement

Décomposer les stories retenues en tâches de conception, données, réalisation, intégration/manuelle et recette. Lier chaque tâche à sa story, au scénario et aux critères. Renseigner droits, exemples, erreurs, dépendances, volume cible et responsabilité réelle. Estimer seulement après ces informations ; distinguer socle, interfaces, données et accompagnement. Travaux : PM13 et PM14.

J7 - Lancement du développement : périmètre et responsabilités approuvés, première tranche prête, dépendances critiques accessibles ou solution manuelle acceptée, estimation revue et conditions d’exploitation identifiées. La décision appartient au décideur et au porteur de projet. Le présent dossier n’autorise ni n’exécute le lancement produit.

### Étape 9 Réaliser par parcours vertical

V1 : SC13 nouvelle PME/CUG, du compte à la confirmation partielle puis complète. V2 : SC14 ajout au parc, contrat réutilisé et delta distinct. V3 : SC15 étude, équipement, installation et réception de connexion. V4 : SC16 évolution de débit sans écrasement prématuré. Chaque tranche comprend accès, données, erreurs, historique, mobilité pertinente et preuve de recette. Les domaines L1 à L4 organisent les compétences ; ils n’imposent pas de livrer tous les écrans d’un domaine avant un premier parcours complet.

À chaque fin de tranche : démonstration opérationnelle sur données fictives explicites, vérification des critères, anomalies et retours reliés au backlog. Relier ensuite tickets, renouvellement, revenu, contre-vérification et carte aux mêmes comptes. Aucune donnée simulée ne doit apparaître comme un résultat réel de l’opérateur.

J8 - Quatre parcours et socle transverse acceptés en recette, AC01 à AC08 vérifiés, droits et reprise hors connexion testés sur appareils ciblés, anomalies bloquantes résolues. Travaux de suivi : PM15.

### Étape 10 Piloter, mesurer et adapter

Avant un pilote réel, désigner l’équipe, la zone, les produits, le support, le traitement des erreurs et les responsables des sources. Mesurer une situation de référence et choisir quelques critères : dossier complet, prochaine action, délai de réalisation, rapprochement parc et charge de saisie. Les valeurs cibles sont à convenir, pas calculables depuis la seule spécification. Le pilote et toute mise en production exigent une décision ultérieure ; ils ne sont pas exécutés ici. Travaux : PM16.

J9 - Bilan documenté avec résultats, limites, retours et décision explicite : poursuivre, corriger, réduire ou étendre. Réévaluer les priorités et la version documentaire après ce bilan.

## 4 Kit de première présentation de cadrage

### 4 1 Intention et messages clés

L’objectif proposé est de relier la prospection B2B au parc effectivement livré, au suivi du client et à une lecture fiable du revenu. Le projet suit les entreprises et leurs sites, leurs décideurs, leur potentiel et les conditions techniques de desserte. Le suivi de force de vente n’impose pas l’éditeur Salesforce.

Trois messages à faire passer : une vente gagnée n’est pas une activation ; une demande d’évolution n’est pas le parc actif ; une variation de prix ou de parc n’est pas automatiquement le revenu réellement facturé. La plateforme doit permettre de retrouver le dossier, la prochaine action et la source d’une confirmation.

Quatre parcours structurent la première discussion. Le catalogue reste petit ; les règles simples et la confirmation manuelle prouvée permettent de vérifier la valeur sans transformer le MVP en moteur de facturation/provisioning complet. La contre-vérification indépendante protège la qualité des explications et conserve les versions contradictoires.

### 4 2 Agenda proposé : 75 minutes à ajuster

| Séquence | Durée proposée | Résultat attendu |
| --- | --- | --- |
| Objectif, participants et problème | 10 min | Confirmer pourquoi et pour qui le projet existe |
| Parcours actuels et difficultés | 15 min | Identifier les ruptures de suivi et exemples réels |
| Quatre récits de parcours MVP | 20 min | Confirmer CUG, ajout, connexion et débit |
| Parc, seuils, données et interfaces | 15 min | Identifier sources, exceptions et responsables |
| Retours, périmètre et prochaines décisions | 15 min | Reformuler accords, désaccords et actions |

Cette durée est une proposition d’agenda, sans invitation créée ni disponibilité présumée. Si nécessaire, prévoir un atelier technique distinct plutôt que trancher une interface sans son propriétaire.

### 4 3 Trame à présenter

1. Le problème : informations terrain, engagement commercial et réalisation technique sont difficiles à rapprocher ; demander au client de confirmer ou corriger cette hypothèse.
2. La cible : PME et entreprises multisites ; montrer la chaîne entreprise/site, contacts, opportunité, offre, contrat, commande, parc, revenu et fidélisation.
3. Le terrain : préparation des visites, visites conjointes et compte rendu avec prochaine action, y compris connexion intermittente.
4. Le premier cas : création d’un CUG avec variantes par catégorie et résultat partiel d’un lot de lignes.
5. Le développement du compte : ajouter des lignes, puis une connexion et un équipement au même compte.
6. Le changement : passer de 20 à 100 Mbit/s en montrant actuel, demandé et confirmé séparément.
7. La qualité de suivi : incident, renouvellement, baisse de revenu/usage, contre-vérification et carte B2B avec sources.
8. Les limites et choix : petit catalogue, preuve manuelle possible, règles avancées différées, priorités encore à arbitrer.
9. Les décisions attendues : cas retenus, règles critiques, sources, référents et prochaine revue. Ne pas demander une validation globale abstraite de 42 stories.

Support recommandé aujourd’hui : ce dossier, la spécification et les fiches de cas de la section 5. Après découverte, remplacer les descriptions d’écran par les maquettes testées. Une démonstration réelle sera préparée seulement après développement autorisé et recette d’une tranche.

## 5 Cas illustratifs : données entièrement fictives

### 5 1 Jeu de données cohérent

Entreprise fictive : PME Atlas. Sites fictifs : Siège et Agence Sud, sans coordonnées géographiques réelles. Groupe : CUG-ATLAS-01. Contrat : CT-ATLAS-01. Les références L001 à L015 sont internes au jeu de test ; elles ne sont ni numéros de téléphone ni abonnements réels. Aucun nom de personne, identifiant opérateur réel, adresse client ou tarif réel n’est utilisé.

Catalogue de discussion uniquement : famille Mobile B2B avec forfait Employés à 10 unités monétaires de test par ligne/mois et Encadrement à 20 ; famille Connexion entreprise à 100 unités/mois pour 20 Mbit/s et 250 pour 100 Mbit/s ; option B2B de test à 2 par ligne/mois, si retenue. Ces valeurs n’indiquent aucune devise, taxe, frais réels ou condition opérateur. Prix, taxes et devise du vrai catalogue restent à confirmer. Minimum fictif : 10 lignes actives confirmées dans un CUG, sans automatisation de pénalité.

### 5 2 Fiche cas 1 : nouveau CUG (SC13)

Entrée : 8 lignes Employés et 4 Encadrement, soit 12 demandées. Récurrent commercial fictif projeté : 8 × 10 + 4 × 20 = 160 unités/mois. Étapes à raconter : rapprochement du compte, catégories, offre, contrat, commande, 10 confirmations puis reprise des 2 échecs. Si L001 à L008 et L009 à L010 sont confirmées en premier, le parc contient 10 lignes ; le récurrent théorique de ces éléments est 120, tandis que 160 reste le montant projeté de l’offre. Aucune facture n’est inférée.

Résultat observable : 10 actives et 2 échouées, commande partielle ; puis 12 actives après preuve. Test complémentaire : neuf confirmations seulement ouvrent l’exception de seuil. Question : qui décide du traitement commercial si le groupe reste sous le minimum ?

### 5 3 Fiche cas 2 : ajout de trois lignes (SC14)

Entrée : CUG de 12 lignes, même compte et contrat ; 3 nouvelles lignes Employés. Avenant à confirmer selon politique opérateur. Récurrent total projeté après ajout : 190 ; delta estimé : +30. Deux confirmations portent le parc à 14, la dernière à 15. Rejouer un retour ne crée pas une ligne supplémentaire.

Résultat observable : historique des ajouts et mêmes références de compte/CUG. Question : l’ajout exige-t-il un avenant signé ou une autorisation différente ?

### 5 4 Fiche cas 3 : ajout d’une connexion (SC15)

Entrée : compte de 15 lignes, besoin de connexion 20 Mbit/s à Agence Sud. Étude et routeur fictif RTR-01 ; frais d’installation non définis. Un manque de matériel bloque la réalisation. Après disponibilité et validation des tests, une preuve opérateur confirme la connexion ; la réception client demeure une information séparée.

Résultat observable : 15 lignes mobiles conservées, une connexion active ; récurrent commercial total théorique 290, delta connexion +100. La date de facturation est à confirmer ; aucun revenu réel n’est affiché à partir de ce calcul. Question : quel justificatif matérialise la mise en service et qui le valide ?

### 5 5 Fiche cas 4 : évolution de débit (SC16)

Entrée : connexion 20 Mbit/s confirmée, cible 100. Faisabilité et remplacement éventuel de routeur à vérifier. Afficher 20 actuel / 100 demandé ; après échec, 20 subsiste. Après succès confirmé, 100 devient effectif avec sa source et sa date. Le total commercial théorique devient 440, delta de cette évolution +150 ; ne pas ajouter une deuxième connexion ni compter +250 comme supplément.

Résultat observable : même connexion, historique avant/après, dates souhaitée, technique et financière distinctes. Question : une augmentation peut-elle prendre effet techniquement avant son nouveau tarif ?

### 5 6 Deux exceptions à discuter

SC17 : choisir quatre lignes Encadrement pour une option B2B ; delta fictif +8 unités/mois, seulement après confirmation des quatre éléments pour l’état commercial appliqué. Les autres lignes restent inchangées. Cet exemple est une branche de test distincte des totaux précédents.

SC18 : repartir d’un CUG distinct de 12 lignes avec seuil de 10 et demander le retrait de trois. Montrer 12 effectives et 9 projetées ; ouvrir une décision sur le seuil. Aucun prix après retrait n’est calculé tant que la règle client n’est pas validée. Le cycle complet de retrait n’est pas promis dans le socle MVP.

## 6 Questions ciblées pour la découverte

| Sujet | Questions à poser | Références |
| --- | --- | --- |
| Priorité métier | Quelle rupture coûte le plus ? Quels quatre parcours tester en premier et auprès de quels utilisateurs ? | D01 à D03, D12, D19 |
| Catalogue/CUG | Comment définir produits B2B, catégories, groupes et options ? Une ligne peut-elle appartenir à plusieurs groupes simultanément ? | D02, D15 ; US34, US37 |
| Quantité | Que compte le seuil, à quel moment et dans quels états ? Que faire en activation partielle, suspension ou retrait ? | D16 ; US35 ; SC18 |
| Contrat | Dans quels cas réutiliser le contrat, signer un avenant ou en créer un autre ? Qui approuve remises et modifications ? | D18 ; US15, US16 |
| Parc et dates | Quelle source fait foi pour une ligne active, le débit, l’équipement, le prix et la date de facturation ? | D17, D18 ; US36 à US42 |
| Réalisation | Qui vérifie faisabilité, disponibilité matériel et réception ? Comment traiter un échec partiel ou une contestation ? | D05, D13 ; E08 |
| Terrain | Quels appareils et quelles actions réellement nécessaires hors connexion ? Quels contacts et accès site ? | D09, D10 ; E03, E04 |
| Revenu/qualité | Quel historique et quelle granularité de revenu/usage ? Qui vérifie indépendamment le compte rendu et contacte le client ? | D06 à D08 ; E10, E11 |
| Données/interfaces | Quels outils existent, quels identifiants sont stables, quels accès/exemples sont disponibles et qui les autorise ? | D04 à D06, D11, D17 |
| Pilote | Quelle équipe, zone, baseline et quels critères de succès ? Qui arbitre et qui valide la recette ? | D12, D14, D20 |

## 7 Collecte des retours et décisions attendues

### 7 1 Fiche de retour à copier dans les registres

Identifiant Fxxx, date réelle, réunion/source et rôle de l’auteur ; besoin ou verbatim original ; reformulation proposée ; exemple et résultat attendu ; références E/US/SC/RG/AC ; type (correction/ajout/suppression/question) ; importance selon le client ; impact sur périmètre, données, droits, interfaces, charge et recette ; recommandation ; décision liée Dxx ; décideur réel à renseigner ; état (reçu/à instruire/arbitré/intégré/vérifié) ; version et preuve de vérification ; prochaine action et échéance convenue.

Ne pas confondre retour et décision. Demander confirmation de la reformulation avant d’affirmer que le besoin est compris. Conserver des retours contradictoires séparés puis arbitrer, sans attribuer arbitrairement la préférence d’un interlocuteur à tout le client. Ne pas inscrire un retour fictif dans le registre réel.

### 7 2 Décisions à obtenir à l’issue du cadrage

- Choisir segment, utilisateurs pilotes, deux à trois produits et quatre parcours prioritaires (D01 à D03, D19).
- Fixer catégories/CUG, seuil, traitement du partiel, contrat/avenant et dates d’effet (D15 à D18).
- Valider source du parc/revenu et option d’exécution manuelle ou connectée par produit (D04 à D06, D17).
- Désigner rôles responsables, indépendance du contrôle et conditions de mobilité (D07 à D10, D13).
- Arbitrer inclus/exclus, moyens à estimer, critères du pilote et condition de lancement (D11, D12, D14, D20).

Si une décision reste ouverte, lui associer un impact et une prochaine action. Elle n’est pas réputée validée parce que le document a été présenté. Un compte rendu confirme les décisions effectivement prises ; aucun message n’est envoyé par ce dossier.

## 8 Guide d’amendement et traçabilité

### 8 1 Procédure de modification

1. Ouvrir un retour Fxxx ou une question interne identifiée ; conserver origine, date, exemple et raison métier.
2. Citer la référence stable : A01 à A06 pour l’amendement, E01 à E13, US01 à US42, SC01 à SC18, RG01 à RG12, AC01 à AC08 ou D01 à D20. Pour une nouvelle référence, prendre le prochain numéro disponible ; ne jamais recycler un identifiant.
3. Décrire avant/après et examiner les effets sur parc actuel/demandé/appliqué, droits, contrat, seuil, dates, source financière, hors connexion et erreurs.
4. Proposer la priorité MVP/pilote enrichi/ultérieur et l’impact de dépendance/estimation. Obtenir l’arbitrage du rôle compétent avant de changer un engagement de périmètre.
5. Mettre à jour ensemble spécification, backlog, scénarios/critères et registres ; relier le retour à la décision et à la version livrée.
6. Archiver la version courante MD/PDF avant remplacement, régénérer le PDF, vérifier identifiants, sommaire, liens et rendu visuel. Enregistrer auteur réel, date et preuve de contrôle.
7. Passer le retour à intégré puis vérifié seulement après lecture de la modification et vérification du comportement documentaire ou produit correspondant.

### 8 2 Exemple interne d’amendement, distinct d’un retour client

A04 : passage de 20 à 100 Mbit/s. Références : E13, US39, SC16, RG07/RG09, AC03/AC04, D17/D18. La demande doit afficher 20 confirmé et 100 demandé ; elle n’applique 100 qu’après confirmation technique. Le tarif projeté est distingué du revenu réel et la date financière dépend d’une source opérateur. Backlog : DEV-US39 et DEV-US42. Cet exemple est la traçabilité de la demande déjà exprimée par le porteur, pas un résultat de réunion client.

### 8 3 Cohérence à maintenir

La priorité affichée dans le backlog doit correspondre à la section 11 de la spécification. Les exclusions gardent leur trace et leurs critères futurs. Les copies du dossier partagées pour lecture doivent annoncer leur version ; le porteur met à jour d’abord les sources du projet, puis régénère les instantanés et actualise les copies de livraison. Sans nouvelle décision, une hypothèse demeure une hypothèse.

## 9 Premières actions du porteur de projet

1. Ouvrir la v0.2 et relire A01 à A06, RG01 à RG12, SC13 à SC18 et le MVP ; consigner les corrections internes (PM03).
2. Choisir une proposition de catalogue test et confirmer les quatre récits prioritaires pour discussion (PM04).
3. Renseigner les interlocuteurs et rôles sans inventer leurs disponibilités (PM05).
4. Adapter l’agenda et préparer les exemples à demander avant d’organiser la réunion de cadrage (PM06).
5. Après la réunion, saisir les retours réels, faire confirmer les règles et sources, puis lancer la préparation des maquettes et l’arbitrage (PM07 à PM12).

La prochaine décision attendue est la validation du besoin et du périmètre avec le client. Le développement commencera seulement après J7 ; la démonstration opérationnelle et le pilote viennent ensuite.
