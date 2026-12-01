# Plateforme de pilotage de la force de vente B2B pour un opérateur télécom

Spécifications fonctionnelles et préparation du MVP

Version 0.2 • 11 novembre 2026 • Proposition amendée, à revoir avec le client avant développement

## 1 Objet du document

Ce document propose le fonctionnement d’une plateforme destinée à un opérateur télécom qui vend aux PME et aux grandes entreprises. Elle doit permettre de choisir les comptes à rencontrer, préparer les visites, suivre les opportunités jusqu’au contrat, coordonner la réalisation technique, accompagner les clients et comprendre les évolutions de revenu.

La proposition relie les besoins métier aux personas, scénarios, épiques, user stories, critères d’acceptation et tâches de développement. Elle sert de base à une revue du périmètre et à la préparation d’un MVP. Les règles proposées, les priorités et les choix techniques restent amendables. Aucun entretien avec les équipes du futur client ni audit de ses systèmes n’est présenté comme réalisé.

Le terme Salesforce Tracking désigne ici le suivi de la force de vente. Il n’impose pas l’utilisation de l’éditeur Salesforce. Le nom commercial de la solution reste à décider. Le précédent cas OSSAM de distribution d’airtime aux points de vente constitue un contexte distinct ; ses mécanismes de portefeuille et de crédit ne sont pas transposés dans ce périmètre B2B.

### 1 1 Résultat attendu

Le responsable commercial doit pouvoir répondre à six questions : quels comptes cibler, qui les prend en charge, quelle action est prévue, où le dossier est bloqué, quel service fonctionne réellement et quel revenu est conservé ou perdu. Chaque alerte doit conduire à une action attribuée, une échéance et un résultat vérifiable.

### 1 2 Statut des informations

- Besoin exprimé : demande formulée dans la conversation, encore à confirmer avec le client final.
- Proposition : fonctionnement recommandé pour rendre ce besoin exploitable.
- Hypothèse : choix provisoire nécessaire au cadrage, à valider avant réalisation.
- Dépendance : donnée, accès ou décision externe nécessaire à une capacité réelle.

### 1 3 Traçabilité de la version 0.2

La v0.1 est conservée intégralement dans archives. La v0.2 maintient les 12 personas, E01 à E12, US01 à US33, SC01 à SC12, L0 à L5 et D01 à D14. Elle comporte désormais 13 épiques, 42 stories et 18 scénarios. Les nouveaux identifiants complètent les anciens ; leur ordre dans les épiques ne constitue pas une renumérotation.

| Amendement | Demande prise en compte | Références ajoutées ou renforcées |
| --- | --- | --- |
| A01 | Nouvelle PME, lignes employés et CUG par catégorie | E06, E07, E13 ; US34, US36 à US38 ; SC13 |
| A02 | Ajout de lignes au groupe ou contrat existant | US16 à US18, US36 à US38 ; SC14 |
| A03 | Vente d’une connexion avec étude et équipements | E08, US37, US38 ; SC15 |
| A04 | Passage d’une connexion de 20 à 100 Mbit/s | US39, US42 ; SC16 |
| A05 | Forfaits et options B2B par ligne ou catégorie | US34, US40 ; SC17 |
| A06 | Offre conditionnée à un nombre de lignes et baisse du nombre | US35, US41 ; SC18 |

La section 11 fixe la proposition de périmètre MVP de cette version. Les priorités sont des propositions : elles ne valent pas accord client. Le dossier de pilotage, le backlog et les registres accompagnent la spécification ; aucun développement n’a commencé dans ce travail documentaire.

## 2 Besoins exprimés et périmètre

Les besoins exprimés couvrent la planification quotidienne, les visites terrain, la capture de prospects, le suivi de la vente, l’activation rapide lorsque possible, les visites conjointes avec un technicien, le reporting des interventions, le service après-vente, la veille concurrentielle et la cartographie du marché B2B.

Deux besoins différencient particulièrement la plateforme : détecter un désengagement même lorsqu’une ligne reste active et contre-vérifier les explications remontées par les commerciaux. La baisse d’usage et la baisse de revenu doivent rester deux signaux distincts.

### 2 1 Vision fonctionnelle

La plateforme comprend un espace web pour les responsables, les équipes centrales et les administrateurs, ainsi qu’une interface mobile pour les commerciaux et techniciens. Une PWA est une option de MVP, sous réserve de validation du fonctionnement hors connexion sur les appareils retenus.

Le référentiel métier suit la chaîne suivante : entreprise et sites > contacts > opportunités > offres > contrats > commandes > interventions > services activés > facturation et revenu > suivi et renouvellement. Une visite, un document ou une alerte se rattache à ces objets ; elle ne crée pas un dossier parallèle sans lien.

### 2 2 Limites du premier périmètre

La plateforme ne remplace pas par défaut la facturation, la supervision réseau, la gestion complète des stocks ou les outils d’activation de l’opérateur. Elle consulte et coordonne ces systèmes lorsque des interfaces existent. Une activation immédiate ne peut être promise que pour un produit éligible, avec droits, contrôles et intégration opérationnelle.

La surveillance permanente des déplacements, la détermination automatique d’un concurrent à partir du seul trafic et la publication automatique de sanctions commerciales ne font pas partie de la proposition. Les observations de concurrence restent qualifiées par leur source et leur degré de confirmation.

## 3 Personas et responsabilités

| Persona | Responsabilité principale | Décisions et informations nécessaires |
| --- | --- | --- |
| Commercial terrain PME | Prospecter et développer un portefeuille | Journée, contacts, offres éligibles, prochaines actions |
| Responsable de grands comptes | Piloter les relations multisites et les contrats complexes | Décideurs, sites, parc installé, échéances et plan de compte |
| Responsable commercial | Répartir la charge et débloquer les ventes | Couverture, résultats, prévisions, retards et motifs |
| Avant vente et expert produit | Valider la solution et son chiffrage | Besoins, éligibilité, contraintes et architecture cible |
| Coordinateur technique | Organiser les interventions | Compétences, créneaux, accès au site et matériel |
| Technicien terrain | Réaliser repérage, installation et vérification | Ordre de travail, prérequis, tests et compte rendu |
| Administration des ventes | Contrôler commandes et contrats | Documents, conditions approuvées et pièces manquantes |
| Service client et fidélisation | Traiter les incidents et prévenir le départ | Historique, engagements, satisfaction et plan de rétention |
| Analyste revenu et marché | Expliquer les tendances et les pertes | Données comparables, sources et limites des estimations |
| Contrôle qualité | Vérifier un échantillon de déclarations | Retour client, traces techniques et écarts à instruire |
| Administrateur de la plateforme | Gérer accès, référentiels et paramétrage | Rôles, territoires, journal et état des intégrations |
| Contact client entreprise | Confirmer rendez-vous et réception du service | Offre, statut, interlocuteur et retour d’expérience |

### 3 1 Principes de droits

Le commercial accède à son portefeuille et aux éléments partagés de ses dossiers. Le responsable voit le périmètre des équipes qu’il supervise. Le technicien reçoit les informations utiles à son intervention sans accès automatique aux marges ou à tout le portefeuille. Les réponses de contrôle qualité sont gérées par une équipe indépendante ; le commercial ne peut pas les modifier.

Les exports, modifications de droits, changements de propriétaire et validations sensibles sont journalisés. Les délégations temporaires ont une date de fin. L’administration technique ne vaut pas autorisation métier d’approuver une remise ou un contrôle qualité. Une séparation logique des opérateurs est nécessaire si la solution devient un SaaS mutualisé.

## 4 Parcours métier et règles transverses

### 4 1 Parcours de prospection et vente

Un prospect est créé ou rapproché d’une entreprise existante. Le commercial identifie le site, le besoin, le contact et la prochaine action. Après qualification, une opportunité rassemble produits envisagés, valeur estimée, décideurs, concurrence déclarée et échéance. L’offre passe par les validations nécessaires puis par la signature du contrat.

Un contact rencontré n’est pas automatiquement un décideur. Un montant potentiel n’est pas un revenu réalisé. Une opportunité gagnée commercialement ne signifie pas que la prestation est livrée.

### 4 2 Parcours de réalisation

Le contrat accepté déclenche une commande. La réalisation peut être directe ou nécessiter éligibilité, repérage, devis technique et intervention. Le coordinateur attribue les tâches et vérifie les prérequis. Le technicien distingue travail effectué, travail incomplet et impossibilité d’intervention. La réception client et la confirmation du système technique complètent la preuve de mise en service.

Les étapes sont configurables par produit. Une visite de repérage peut être nécessaire avant l’offre et non après le contrat. La plateforme doit permettre ces dépendances sans imposer un seul parcours à tous les produits.

### 4 3 Parcours de suivi et renouvellement

Après activation, le commercial et le service client disposent d’un historique commun. Les engagements non tenus, incidents récurrents, baisses d’usage, baisses de revenu et échéances contractuelles alimentent des actions distinctes. Le renouvellement peut couvrir tout un compte ou seulement une partie des produits et sites.

### 4 4 Statuts de référence

| Objet | Statuts proposés | Contrôle essentiel |
| --- | --- | --- |
| Prospect | Nouveau, à qualifier, qualifié, non retenu | Motif de non qualification et dédoublonnage |
| Opportunité | Qualification, étude, offre, négociation, gagnée, perdue, suspendue | Historique des changements et raison de clôture |
| Visite | Proposée, confirmée, réalisée, reportée, annulée, absence client | Résultat et prochaine action pour une visite réalisée |
| Contrat | Brouillon, en validation, envoyé, signé, expiré, résilié | Version signée et parties autorisées |
| Commande | À contrôler, acceptée, en réalisation, bloquée, terminée, annulée | Motif du blocage et responsable de résolution |
| Intervention | À planifier, planifiée, en cours, partielle, terminée, impossible | Tests et éléments manquants selon le type de travail |
| Service | Activation demandée, en attente, actif, suspendu, résilié | Source et date de confirmation du statut |
| Contrôle qualité | À vérifier, corroboré, contredit, non concluant | Source indépendante et droit de réponse |

### 4 5 Règles communes

- Toute action importante possède un propriétaire, une échéance, une origine et un historique.
- Tout changement critique conserve l’ancienne valeur, la nouvelle, l’auteur et la date serveur.
- Les motifs de blocage distinguent client, commercial, technique, stock, contrat, paiement et système externe.
- Une correction ne supprime pas silencieusement le compte rendu ou la preuve d’origine.
- Le système distingue date de l’événement, date de saisie et date de synchronisation.
- Un montant indique devise, période, nature ponctuelle ou récurrente et source. Les montants de devis, factures et encaissements restent séparés.
- Une donnée indisponible s’affiche comme inconnue ou périmée, jamais comme un résultat nul.

### 4 6 Parc actif et demandes de changement

RG01 - Le parc d’un compte rassemble lignes mobiles, groupes CUG (Closed User Group), forfaits et options B2B, connexions et capacités, équipements, contrats, avenants et sites. Le CUG est un groupe commercial et technique identifié ; il n’est ni l’entreprise ni le contrat. Un compte peut porter plusieurs groupes. Le détail des avantages intra-groupe reste à confirmer avec l’opérateur.

RG02 - Chaque objet distingue état actuel confirmé, changement demandé et état effectivement appliqué. Une demande conserve une référence à la version du parc sur laquelle elle a été préparée, ses valeurs avant/après et sa portée. Une demande commerciale, une signature ou une date souhaitée ne modifient jamais seules le parc actif. Seuls les éléments confirmés sont appliqués, avec référence opérateur et preuve consultable.

RG03 - Une vente additionnelle retrouve le compte et le site existants ; elle peut réutiliser un contrat valide avec avenant si la politique opérateur le permet. Un nouveau contrat n’est créé que si nécessaire. Une commande peut créer un service ou cibler explicitement un service existant ; ses éléments distinguent création, ajout, modification et retrait.

RG04 - Le catalogue versionné identifie produits exclusivement B2B, forfaits, options compatibles, catégorie d’employés, unités, prix, devise, périodicité, frais et quantité éligible. Une catégorie est une affectation commerciale configurable, sans collecte RH superflue. L’offre fige les versions et les conditions acceptées ; une modification future du catalogue ne réécrit pas les offres ou services antérieurs.

RG05 - Une règle de quantité indique seuil, périmètre de comptage (contrat, CUG ou compte), lignes commandées, actives ou éligibles, états comptés, date de contrôle, date d’effet tarifaire et action attendue. Ces choix restent à confirmer par le client, sans présumer une règle opérateur. Proposition pour le jeu test seulement : lignes actives confirmées d’un CUG, minimum de 10 ; lors de la vente, la quantité projetée est affichée séparément de la quantité effective. Les identifiants actifs sont uniques. Si l’activation partielle laisse le groupe sous le seuil, une exception commerciale est ouverte ; le tarif provisoire exige une décision autorisée et n’est pas inventé.

RG06 - Une réduction sous le seuil, une suspension ou une résiliation déclenche une analyse d’impact et une validation. Aucune pénalité, rétroactivité, migration ou nouvelle facture n’est appliquée automatiquement. Le MVP gère une règle simple de seuil et une décision tracée ; paliers multiples, cumul de remises, prorata, fiscalité, facturation et provisioning automatisés restent hors socle.

RG07 - Dates souhaitée, approuvée, d’exécution technique confirmée et de prise d’effet de facturation sont séparées. Chacune indique source et niveau de confirmation. La date de facturation reste inconnue tant que le BSS ou un justificatif opérateur validé ne la confirme pas. Des retours contradictoires ouvrent un rapprochement au lieu d’écraser la donnée. Une confirmation technique peut précéder la confirmation financière.

RG08 - Un lot conserve le résultat de chaque ligne ou service : à contrôler, accepté, en réalisation, bloqué, confirmé, échoué ou annulé. L’agrégat peut être partiel ; il n’est terminé que lorsque tous les éléments ont une issue explicite et que les annulations ou échecs restants ont été acceptés. La reprise cible les éléments non confirmés avec la même clé d’opération. Un délai sans réponse exige un rapprochement avant une nouvelle soumission ; il ne justifie pas un doublon.

RG09 - Pour une augmentation de débit, la capacité actuelle reste affichée pendant l’étude et la réalisation. La faisabilité, le matériel à remplacer, le tarif et les dates sont approuvés avant exécution. Une deuxième demande sur le même service détecte le changement de version ou la demande concurrente ; la résolution est explicite. Après échec, l’état confirmé antérieur subsiste, sauf preuve d’une modification partielle à réconcilier.

RG10 - Les migrations de forfait ou d’option, réductions, suspensions, résiliations et renouvellements utilisent le même dossier avant/après, avec motif, accord et preuve d’exécution. Le MVP couvre la migration simple dans le catalogue retenu et la détection/qualification manuelle d’une réduction sous seuil. Le cycle complet de suspension, résiliation, réduction et migration de masse relève du pilote enrichi ; le renouvellement simple de US23 reste dans le socle.

RG11 - Le revenu total du compte, le récurrent commercial estimé avant/après et la variation attribuable au changement sont trois informations distinctes. Une variation contractuelle estimée n’est pas du revenu facturé. Le rapprochement réel utilise la source financière et sa période ; s’il manque, le résultat reste à confirmer. La variation ne s’ajoute pas une seconde fois au total du compte.

RG12 - Les préparations et notes terrain peuvent être hors connexion dans le périmètre US10. Approbation commerciale, contrôle du seuil, soumission à l’opérateur et application d’une confirmation nécessitent une validation en ligne avec contrôle de version. Les droits séparent demandeur, approbateur et saisie de preuve selon la politique à valider ; tout passage sensible est journalisé.

## 5 Planification et exécution du terrain

### 5 1 Plan de couverture

Le responsable définit des portefeuilles, territoires, objectifs et fréquences de contact. Ces fréquences dépendent du segment, du potentiel, des contrats, du risque et du stade commercial. Le plan couvre les visites physiques, appels et rendez-vous à distance ; une entreprise ne doit pas être survisitée pour remplir un quota.

Les grands comptes sont gérés à deux niveaux : relation avec le siège et interventions dans les sites. Le système indique si une décision locale nécessite une autorisation centrale. Une affectation géographique ne remplace pas automatiquement le responsable national du compte.

### 5 2 Construction de la journée

Le système propose les rendez-vous à partir des engagements existants et des actions échues. Il signale les renouvellements proches, les prospects qualifiés sans suivi, les revenus en baisse et les promesses client non tenues. La raison de la priorité est visible. Le responsable peut ajuster la proposition en conservant la raison du changement.

Le planning tient compte des créneaux clients, du trajet estimé, de la durée de visite, des horaires de travail et d’une marge pour les imprévus. Les règles initiales de priorité sont explicites et paramétrables ; une optimisation avancée ne fait pas partie du socle MVP.

### 5 3 Préparation et ressources

La fiche de visite précise le besoin, l’objectif, les interlocuteurs attendus, les documents, les derniers échanges et les points à résoudre. Les visites conjointes vérifient les disponibilités et compétences du technicien, les accès au site et le matériel nécessaire. Un créneau commercial ne réserve pas implicitement une ressource technique.

### 5 4 Réalisation et adaptation

Le mobile présente l’agenda et les données nécessaires hors connexion dans les limites du périmètre téléchargé. Le commercial peut saisir une visite imprévue, un nouveau prospect ou un report. Une annulation suggère une nouvelle action sans confirmer automatiquement un autre rendez-vous auprès du client.

La clôture renseigne résultat, objections, besoin, engagement pris et prochaine action. Un écart entre prévu et réalisé conserve son motif. Un pointage ponctuel peut corroborer une présence si cette fonction est retenue ; il ne démontre pas à lui seul la qualité de la visite.

## 6 Scénarios métier de référence

### SC01 Prospect PME et activation rapide

Un commercial crée un prospect après une visite imprévue, vérifie un doublon et qualifie un besoin standard. Il prépare une offre éligible et recueille les validations requises. Si l’interface opérateur le permet, il soumet une activation avec une référence unique. Le service reste en attente tant qu’une confirmation technique n’est pas reçue. En cas de délai ou d’échec, une tâche de suivi est créée ; une nouvelle tentative ne doit pas créer deux services.

### SC02 Entreprise multisite

Le responsable de compte crée une opportunité pour un siège et plusieurs agences. Chaque site possède ses coordonnées, contacts, produits, éligibilité et jalons. Les décisions contractuelles centrales sont séparées des visites locales. Une installation peut avancer sur un site tandis qu’un autre reste bloqué ; l’affichage agrégé conserve ce détail et évite de compter plusieurs fois le contrat.

### SC03 Repérage puis installation

Un besoin de connexion nécessite une étude sur site. Le coordinateur réserve un technicien et confirme l’accès client. Le repérage identifie du matériel ou des travaux manquants, avec responsable et échéance. L’offre est révisée si nécessaire. L’installation n’est planifiée qu’après validation des prérequis. Une intervention partielle ne clôture ni le reste à faire ni la commande complète.

### SC04 Client absent ou accès refusé

Le rendez-vous était confirmé, mais le contact est absent ou l’accès au bâtiment est refusé. L’équipe renseigne le motif, la tentative de contact et la suite proposée. La visite n’est pas comptée comme un objectif commercial atteint. Le déplacement et sa cause restent visibles pour améliorer la planification et traiter une répétition éventuelle.

### SC05 Service déclaré terminé mais contesté

Le technicien déclare son intervention terminée. Le client signale que le service ne fonctionne pas. Le dossier passe en écart à instruire, conserve les deux déclarations et consulte les tests ou le statut d’activation. Le service client ouvre une action de résolution. Le simple désaccord n’est pas présenté comme une fraude et la commande n’est pas automatiquement considérée livrée.

### SC06 Ligne active et désengagement progressif

Les données disponibles montrent une baisse d’usage ou de revenu par rapport à une base comparable. La plateforme ouvre une alerte et affiche les produits concernés. L’équipe vérifie incidents, facture, saisonnalité, changement de prix et évolution du besoin. Un entretien indépendant peut confirmer le recours à un concurrent. Tant que la cause n’est pas établie, l’alerte reste une hypothèse à investiguer.

### SC07 Motif déclaré incomplet

Le commercial attribue une perte au prix. Le contrôle qualité contacte un interlocuteur client connu et recueille séparément son retour. Si celui-ci évoque des relances sans réponse, le dossier présente les deux sources et leurs dates. Un responsable indépendant qualifie l’écart, permet une réponse du commercial et décide d’une action. Le système n’écrase pas le motif initial.

### SC08 Journée sans connexion

Le commercial prépare son portefeuille avant le départ. Il saisit visites, notes et prospects sans réseau ; l’application indique les éléments en attente. À la reconnexion, les opérations sont transmises sans doublon. Un conflit sur un propriétaire ou un statut est signalé pour résolution. Les actions sensibles, comme approbation de remise ou activation, restent soumises à une validation en ligne.

### SC09 Renouvellement partiel et rétention

Un contrat multiservice arrive à échéance. La plateforme crée une action selon les préavis configurés, par exemple à 90, 60 et 30 jours si le client valide cette règle. Le client conserve certains services et retire les autres. Le dossier distingue revenu reconduit, revenu perdu et revenu additionnel, puis suit les mesures de rétention et leur résultat. Dans le MVP, ce scénario couvre le suivi simple du renouvellement et la qualification des retraits ; l’exécution complète des réductions/suspensions/résiliations relève de US41 ultérieure. Les actions de rétention simples restent possibles, le plan enrichi US24 est différé.

### SC10 Opportunité perdue face à un concurrent

Le commercial clôture une opportunité avec motif, concurrent déclaré, offre connue et source. Une information non documentée reste déclarative. Le responsable décide si une vérification est nécessaire. La veille agrège les observations comparables par produit, segment et période ; plusieurs notes sur le même dossier ne deviennent pas plusieurs affaires perdues.

### SC11 Priorisation d’une zone de prospection

Le responsable consulte une zone où plusieurs entreprises correspondent à la cible. Il superpose potentiel estimé, présence commerciale, couverture réseau connue et comptes déjà équipés. Il crée une campagne de visites pour les prospects éligibles. La couverture commerciale de la base connue est distinguée d’une part de marché globale, qui nécessiterait une base externe suffisamment complète.

### SC12 Rupture d’intégration et réaffectation

La dernière synchronisation de facturation échoue et un commercial quitte son portefeuille. Les indicateurs affichent leur date de fraîcheur et les dossiers sont réaffectés par une personne autorisée. Les tâches restent ouvertes avec leur historique. Le rétablissement de l’intégration reprend les données sans les compter deux fois ni effacer les corrections validées.

### SC13 Nouvelle PME et CUG employés - parcours MVP prioritaire 1

Cas fictif : PME Atlas, un site, 12 lignes (8 Employés et 4 Encadrement) dans un CUG, deux variantes d’un produit mobile B2B. Le commercial crée ou rapproche le compte, qualifie l’opportunité, prépare une offre par catégorie et contrôle le minimum de 10 lignes projetées. Contrat validé et commande identifient les 12 éléments. Dix sont confirmés, deux échouent : le parc contient dix lignes actives, deux éléments restent à traiter et la commande est partielle. La reprise des deux éléments sans doublon termine le lot à 12. Une variante où neuf lignes seulement sont confirmées ouvre une exception de seuil sans inventer le tarif.

### SC14 Ajout de lignes à un CUG existant - parcours MVP prioritaire 2

Cas fictif : PME Atlas possède déjà son CUG, son contrat et ses 12 lignes. Trois lignes sont ajoutées avec référence du contrat et de l’avenant si requis. Aucun second compte ou CUG n’est créé pour cette vente. Deux lignes sont confirmées et une reste bloquée : le parc passe à 14, puis à 15 après confirmation du dernier élément. Une réponse opérateur répétée et une reprise réseau ne créent pas de seizième ligne. Le revenu total estimé et le supplément correspondant aux trois ajouts sont distincts.

### SC15 Connexion supplémentaire avec équipement - parcours MVP prioritaire 3

Cas fictif : le même compte demande une connexion de 20 Mbit/s au site Agence Sud. La visite conjointe, l’étude de couverture et d’accès, le routeur nécessaire et les prérequis précèdent l’engagement définitif. Le contrat existant est étendu ou un contrat produit est relié au compte selon la décision validée. Un matériel absent bloque l’installation. Après tests, preuve opérateur et réception client, le service apparaît actif ; les réserves client restent visibles. Le parc mobile existant est conservé.

### SC16 Évolution de 20 à 100 Mbit/s - parcours MVP prioritaire 4

Cas fictif : la connexion de 20 Mbit/s de SC15 existe et son identifiant est connu. L’étude détermine si le changement est réalisable à distance, sans déplacement, ou si équipement et/ou intervention sont nécessaires. Aucun déplacement n’est imposé lorsque la technique confirme une modification distante. L’offre d’évolution mentionne capacité, prix et dates souhaitées. Pendant le traitement, le parc indique 20 confirmé et 100 demandé. Une réalisation échouée laisse 20 confirmé. Un retour autorisé de réussite applique 100 avec date technique et preuve ; la facturation reste à confirmer séparément. Une demande concurrente fondée sur l’ancienne version est mise en conflit, sans écrasement.

### SC17 Forfait ou option réservés B2B

Cas fictif : une option B2B doit être appliquée à quatre lignes Encadrement, sans affecter huit autres lignes Employés. Compatibilité, version, consentement commercial et prix sont contrôlés ; une option grand public ne remplace pas silencieusement la variante B2B. Le parcours simple MVP applique seulement les éléments confirmés ; les migrations complexes et massives relèvent de l’ultérieur. L’historique permet de retrouver le forfait antérieur, le nouveau et leurs dates.

### SC18 Réduction sous un seuil et cycle de vie

Cas fictif distinct : un CUG de 12 lignes avec minimum de 10 fait l’objet d’une demande de retrait de trois lignes. Le système affiche 12 actives, 9 projetées et l’offre affectée. Dans le MVP il prépare une exception et une décision humaine, sans résilier ni recalculer automatiquement les factures. Le cycle enrichi, après arbitrage, traite retrait, suspension/résiliation et avenant : seules les confirmations réduisent le parc. La règle de comptage des lignes suspendues est explicite. Un renouvellement partiel renvoie à SC09 ; les pénalités et le prorata ne sont pas simulés comme des montants réels.

## 7 Backlog fonctionnel et tâches de réalisation

La hiérarchie retenue est objectif > épique > user story > critères d’acceptation > tâches. Une épique regroupe un ensemble cohérent de capacités. Une user story décrit le résultat attendu par un persona. Les tâches décrivent le travail à réaliser, sans constituer à elles seules une preuve que le besoin est satisfait.

Priorités proposées : P0 pour le socle du MVP, P1 pour le pilote enrichi, P2 pour les évolutions. Certains sous-ensembles d’une même épique ont des priorités différentes. Ces priorités constituent une recommandation à amender, pas une décision déjà approuvée.

### E01 Identités organisation et droits

Objectif : protéger et attribuer les dossiers. Priorité P0. Responsable métier proposé : administration de la plateforme. Dépendance : organisation et périmètres de visibilité validés.

US01 - En tant qu’administrateur, je crée un utilisateur et lui attribue un rôle et un périmètre. Acceptation : un utilisateur hors périmètre ne peut ni consulter ni exporter un dossier, y compris par accès direct ; une désactivation bloque les nouveaux accès et le traitement des sessions existantes suit la politique validée.

US02 - En tant que responsable, je réaffecte un portefeuille sans perdre les engagements. Acceptation : dossiers, actions et échéances restent reliés ; ancienne et nouvelle affectations, auteur et date sont conservés ; les exceptions sont signalées avant confirmation.

Tâches : modéliser utilisateurs, équipes et territoires ; mettre en place l’authentification et les autorisations côté serveur ; créer les écrans de gestion ; journaliser les actions sensibles ; tester l’isolation entre rôles et, si retenu, entre opérateurs.

### E02 Référentiel des entreprises et des sites

Objectif : construire une vue B2B partagée. Priorité P0. Dépendance : règles d’identification des entreprises.

US03 - En tant que commercial, je retrouve une entreprise et ses contacts avant de la créer. Acceptation : une recherche propose les correspondances par nom, téléphone et identifiant disponible ; un doublon potentiel est signalé ; une fusion autorisée conserve les références et l’historique.

US04 - En tant que responsable de compte, je relie siège, filiales, sites et interlocuteurs. Acceptation : le site d’une visite est identifiable ; rôle du contact, pouvoir de décision et périmètre sont distincts ; un compte peut être connu sans coordonnées géographiques fiables.

US05 - En tant que commercial, je consulte l’historique du compte. Acceptation : visites, opportunités, contrats, commandes, services et tickets accessibles sont reliés ; source et fraîcheur des données externes sont visibles.

Tâches : créer modèles et formulaires ; recherche et dédoublonnage ; import CSV contrôlé avec rapport d’erreurs ; fiche compte et site ; contacts et rôles ; historique partagé ; règles de rapprochement des identifiants externes.

### E03 Planification du terrain

Objectif : attribuer le bon objectif au bon rendez-vous. Socle P0 ; suggestion avancée de tournée P2. Dépendances : E01 et E02.

US06 - En tant que commercial, je construis ma journée. Acceptation : chaque visite possède compte, site éventuel, interlocuteur, objectif, créneau et durée ; les chevauchements sont signalés ; les visites proposées et confirmées sont distinguées.

US07 - En tant que responsable, je contrôle la couverture et la charge. Acceptation : les comptes prioritaires sans action apparaissent ; un ajustement conserve son motif ; une visite à distance peut satisfaire une règle de couverture si le paramétrage le permet.

US08 - En tant que coordinateur, je réserve une visite conjointe. Acceptation : une ressource indisponible ou sans compétence requise est signalée ; l’accès et le matériel sont vérifiés ; la confirmation client est traçable ; un report conserve la réservation précédente dans l’historique.

Tâches : agenda et vues équipe ; disponibilité et conflits ; objectifs et fiches de préparation ; réservation technique ; modèles de confirmation ; règles simples de priorité ; replanification ; carte des visites ; indicateurs de couverture.

### E04 Application mobile et compte rendu

Objectif : saisir une information exploitable sur le terrain. Fonctions de base et saisie hors connexion P0 ; dictée assistée P2. Dépendances : E02 et E03.

US09 - En tant que commercial, je clôture une visite avec une suite claire. Acceptation : résultat, besoin ou objection et prochaine action sont renseignés ; un objectif non atteint est distingué d’une visite non réalisée ; une correction est versionnée.

US10 - En tant qu’utilisateur mobile, je travaille avec une connexion intermittente. Acceptation : les opérations en attente sont visibles ; une reprise ne duplique pas une visite ; un conflit sensible est soumis à résolution ; l’utilisateur sait quand sa donnée a été synchronisée.

US11 - En tant que commercial, je crée un prospect rencontré sans rendez-vous. Acceptation : le formulaire minimal est rapide ; la recherche de doublon est effectuée dès que possible ; l’origine et la prochaine action sont conservées.

Tâches : interface mobile adaptée ; cache limité au périmètre utile ; file locale et synchronisation ; identifiants uniques d’opération ; pièces jointes avec reprise ; gestion des erreurs ; formulaires courts ; protection et purge des données locales ; essai sur appareils réels.

### E05 Prospects opportunités et prévisions

Objectif : suivre une vente par produit, compte et site. Priorité P0. Dépendance : E02.

US12 - En tant que commercial, je qualifie une opportunité. Acceptation : besoin, produits, contact, responsable, échéance et prochaine action sont disponibles ; le montant indique devise et périodicité ; les champs obligatoires dépendent du stade.

US13 - En tant que responsable, je vois les opportunités qui stagnent. Acceptation : durée au stade et dernière action sont calculées ; toute clôture perdue possède un motif ; une réouverture est tracée ; les opportunités suspendues ne sont pas confondues avec les pertes.

US14 - En tant que responsable, je consulte une prévision explicable. Acceptation : réalisé, signé et estimé sont séparés ; les probabilités et dates restent visibles ; le total n’additionne pas sans conversion les montants ponctuels et récurrents.

Tâches : pipeline et fiche opportunité ; transitions et règles de qualification ; rappels ; motifs de perte ; historique ; vues par équipe et produit ; calcul de prévision simple ; règles d’agrégation multisite.

### E06 Offres contrats et validations

Objectif : formaliser un engagement commercial cohérent. Offre simple et dépôt du contrat signé P0 ; tarification complexe et signature intégrée P1 ou P2.

US15 - En tant que commercial, je prépare une offre versionnée. Acceptation : produits, sites, prix, frais initiaux, récurrence, durée et validité sont visibles ; une remise au-delà du seuil configuré exige l’approbateur prévu ; une version envoyée reste consultable après révision.

US16 - En tant qu’administration des ventes, je contrôle le contrat. Acceptation : le contrat est lié à la bonne version d’offre ; signataires et pièces requises sont renseignés ; le dépôt d’un fichier ne constitue pas à lui seul une vérification automatique de la signature ; la validation humaine est identifiée ; un avenant conserve le contrat parent, la version, le périmètre modifié, les dates et la preuve d’accord ; un ajout ne crée pas systématiquement un contrat entier.

Tâches : catalogue restreint ; lignes d’offre ; versionnement ; circuit de validation ; pièces jointes ; modèles de documents ; suivi des statuts ; liaison offre et contrat ; interfaces de signature uniquement si retenues.

US34 - En tant qu’avant vente, je configure un petit catalogue B2B avec forfaits et options par catégorie. Acceptation : produits B2B et grand public sont distingués ; compatibilités, version, devise et périodicité sont visibles ; deux catégories d’employés peuvent recevoir deux variantes ; une version d’offre acceptée reste stable après modification du catalogue. Socle P0, composition avancée P2.

US35 - En tant qu’administration des ventes, je contrôle les conditions de quantité. Acceptation : seuil, périmètre, états comptés et date de contrôle sont explicites ; quantité active et quantité projetée sont séparées ; activation partielle ou retrait sous seuil ouvre une exception assignée ; aucune révision tarifaire automatique n’est appliquée sans règle et accord confirmés. Contrôle simple et décision manuelle P0 ; tarification multi-paliers P2.

Tâches complémentaires E06 : versionner les variantes B2B ; affecter catégories et options ; définir une règle simple de seuil ; créer l’analyse d’impact et son circuit d’approbation ; relier avenant, contrat et offre ; vérifier figement et compatibilités.

### E07 Commandes et activation

Objectif : relier la vente à un service effectivement fourni. Suivi manuel documenté P0 ; activation connectée P1 selon faisabilité.

US17 - En tant qu’administration des ventes, je transforme un contrat en commande sans ressaisie inutile. Acceptation : seuls les éléments validés sont repris ; le périmètre produits et sites est conservé ; les tâches techniques ou administratives nécessaires sont créées ; un blocage possède propriétaire et échéance.

US18 - En tant que commercial, je consulte l’état réel d’activation. Acceptation : demande, accusé de réception et confirmation sont distincts ; le statut affiche sa source ; une réponse répétée ne crée pas deux activations ; un délai dépassé produit une exception à traiter.

Tâches : modèle de commande ; jalons et dépendances ; tableau des blocages ; statuts externes ; référence unique de soumission ; traitement des retours ; reprise et rapprochement ; simulateur explicitement identifié pour la démonstration.

US36 - En tant qu’administration des ventes, je suis chaque élément d’une commande de création ou de modification. Acceptation : chaque ligne/service a une opération, une cible éventuelle et un résultat ; 10 confirmations sur 12 ne confirment que 10 éléments du parc ; une reprise ou réponse dupliquée ne crée aucun service supplémentaire ; un élément échoué conserve motif, prochaine action et référence de rapprochement ; l’agrégat indique le reste à traiter. P0.

Tâches complémentaires E07 : introduire les éléments et leur clé d’opération ; gérer le partiel et les erreurs ; vérifier autorisation avant application au parc ; intégrer un formulaire de confirmation manuelle avec référence externe et pièce/preuve ; rapprocher les retours répétés ou contradictoires.

### E08 Coordination et réalisation technique

Objectif : gérer repérage, installation et interventions partielles. Priorité P0 pour le circuit simple, P1 pour les ressources avancées.

US19 - En tant que coordinateur, j’attribue un ordre de travail préparé. Acceptation : type, site, prérequis, contact, compétence et créneau sont visibles ; les prérequis manquants sont signalés ; l’autorité pour passer outre est paramétrée et journalisée.

US20 - En tant que technicien, je rends compte du travail. Acceptation : repérage, installation et dépannage utilisent des listes de contrôle adaptées ; tests, matériel utilisé ou manquant et reste à faire sont renseignés ; une réalisation partielle crée une suite sans clôturer tout le dossier.

US21 - En tant que responsable, je consulte la réception du service. Acceptation : confirmation client, résultats des tests et statut technique sont séparés ; une contestation rouvre une action ; l’absence de retour client est visible et ne devient pas une satisfaction présumée.

Tâches : ordres de travail ; réservation des ressources ; listes de contrôle ; saisie de tests et pièces jointes ; suivi du matériel nécessaire ; réception et réserves ; réintervention ; liaison au service activé.

### E09 Service après vente et fidélisation

Objectif : assurer la continuité après la vente. Tickets et échéances P0 ; plans de rétention enrichis P1.

US22 - En tant que service client, je traite un incident lié au bon service. Acceptation : priorité, engagements de traitement, responsable et échéance sont visibles ; escalade et réouverture sont tracées ; les engagements contractuels sont distingués des objectifs internes.

US23 - En tant que responsable de compte, je prépare un renouvellement. Acceptation : produits, sites, dates et préavis sont identifiés ; les alertes sont paramétrables ; un renouvellement partiel distingue conservé, retiré et ajouté.

US24 - En tant qu’équipe de fidélisation, je suis une action de rétention. Acceptation : cause présumée, action, coût ou remise, approbation et résultat sont conservés ; le revenu effectivement conservé est vérifié sur une période définie.

Tâches : tickets ou lien avec l’outil existant ; délais et escalades ; calendrier contractuel ; rappels ; plan de rétention ; suivi des promesses ; retour client après résolution.

### E10 Revenus désengagement et veille concurrentielle

Objectif : comprendre une perte progressive sans conclure trop tôt. Import contrôlé et règles simples P0 ; connecteurs et analyses avancées P1 ou P2.

US25 - En tant qu’analyste, je détecte une baisse sur une base comparable. Acceptation : compte, site, produit, période, devise et source sont définis ; absence de données et baisse réelle sont distinguées ; règle et référence de comparaison sont visibles ; les alertes répétées sont regroupées.

US26 - En tant que responsable de compte, j’instruis la cause. Acceptation : incidents, prix, facture, usage et déclarations sont consultables selon disponibilité ; plusieurs causes sont possibles ; statut inconnu, probable et confirmé est explicite ; chaque alerte possède une action et une échéance.

US27 - En tant qu’analyste marché, je structure la concurrence observée. Acceptation : concurrent, produit, prix connu, service, date, source et validité sont séparés ; une information client non corroborée reste déclarative ; une observation périmée ne devient pas une vérité actuelle.

Tâches : import et rapprochement des revenus et usages ; règles de baisse ; seuils configurables ; dossier d’investigation ; veille structurée ; dictionnaire des motifs ; tendance par segment ; contrôles de fraîcheur et qualité.

### E11 Contrôle qualité et contre vérification

Objectif : qualifier les déclarations par des sources indépendantes. Priorité P0 pour le circuit manuel ; automatisation ciblée P1.

US28 - En tant que contrôle qualité, je sélectionne les dossiers à vérifier. Acceptation : échantillon aléatoire et sélection par risque sont identifiables ; le commercial ne choisit pas seul les dossiers ni les répondants ; les contacts proviennent du référentiel validé ; les tentatives de contact sont conservées.

US29 - En tant que contrôleur, je rapproche les versions. Acceptation : déclaration commerciale, retour client et trace technique restent séparés ; l’issue peut être corroborée, contredite ou non concluante ; l’absence de preuve ne constitue pas une faute démontrée ; un désaccord possède un circuit de revue.

US30 - En tant que responsable, je traite un écart équitablement. Acceptation : le commercial peut apporter une explication sans modifier le retour indépendant ; le réviseur est identifié ; décision et action corrective sont tracées ; aucun indicateur automatique ne déclenche une sanction sans examen.

Tâches : formulaires de contrôle ; règles d’échantillonnage ; permissions distinctes ; journal des contacts ; rapprochement des preuves ; revue des divergences ; droit de réponse ; tableaux de suivi des actions correctives.

### E12 Cartographie B2B et pilotage

Objectif : orienter les efforts vers les comptes et zones pertinents. Carte simple et tableaux essentiels P0 ; estimation avancée du marché P2.

US31 - En tant que responsable, je visualise entreprises et sites. Acceptation : siège et sites sont distingués ; les coordonnées incertaines sont signalées ; une donnée sans position reste accessible dans une liste ; la carte respecte les droits du portefeuille.

US32 - En tant qu’analyste, je superpose les dimensions du marché. Acceptation : secteur, taille, potentiel, parc installé, concurrence déclarée, couverture réseau et actions commerciales sont filtrables selon les données disponibles ; source et date sont visibles ; aucune part de marché n’est calculée sans dénominateur défendable.

US33 - En tant que direction, je consulte un tableau de bord actionnable. Acceptation : chaque total peut être rapproché de ses dossiers sources ; filtres et périodes sont explicites ; signé, activé, facturé et encaissé restent séparés ; l’export conserve le périmètre de droits.

Tâches : géocodage et corrections ; carte et filtres ; agrégations compte et site ; indicateurs et vues équipe ; export contrôlé ; dictionnaire des calculs ; lien d’un indicateur aux dossiers concernés.

### E13 Gestion du parc et évolution des abonnements

Objectif : vendre et faire évoluer les services d’un client existant en conservant un parc fiable. Dépendances : E02, E06, E07 et E08 pour les connexions. Socle P0 ; cycle de vie étendu P1 ; automatisations complexes P2. Responsables métier proposés : administration des ventes et exploitation opérateur, à désigner.

US37 - En tant que responsable de compte, je consulte le parc client. Acceptation : lignes, CUG, forfaits/options, connexions/capacités, équipements, contrats et sites sont reliés ; seuls les états confirmés composent le parc actif ; source, date et éléments à rapprocher sont visibles ; l’accès respecte le portefeuille. P0.

US38 - En tant que commercial, je crée un CUG ou demande un ajout de lignes ou de service au compte existant. Acceptation : compte, site, contrat/groupe cible et catégories sont sélectionnés ; l’ajout réutilise les références existantes lorsque valides ; versions avant/après et quantités sont conservées ; une demande non confirmée ne change pas le parc actif ; chaque élément rejoint US36. P0.

US39 - En tant que responsable de compte, je demande une évolution de connexion. Acceptation : la capacité de 20 Mbit/s reste active durant la demande de 100 ; faisabilité, matériel éventuel, tarif et date souhaitée sont renseignés ; le traitement peut être distant si la technique le confirme, sinon une intervention est liée ; la confirmation technique seule permet l’application avec source ; un échec ou conflit conserve l’état confirmé et ouvre un traitement ; date de facturation reste indépendante. P0.

US40 - En tant que commercial, je demande une migration de forfait ou d’option pour certaines lignes ou catégories. Acceptation : compatibilité B2B, population cible et version tarifaire sont vérifiées ; les autres lignes sont inchangées ; ancien et nouveau forfait restent consultables ; le partiel est géré sans application globale anticipée. Migration simple dans le catalogue P0 ; migrations de masse et règles complexes P1/P2.

US41 - En tant que service client, je prépare une réduction, suspension ou résiliation. Acceptation : services ciblés, motif, accord, préavis et impact de seuil sont visibles ; demande et exécution sont séparées ; le parc ne diminue qu’avec confirmation ; l’impact financier reste estimé ou confirmé selon sa source ; le retrait partiel ne résilie pas tout le compte. P1 pour l’exécution complète ; le contrôle manuel de seuil US35 est P0.

US42 - En tant qu’analyste, je retrace l’effet commercial d’un changement. Acceptation : avant/après, dates souhaitée/technique/facturation, auteur, accord et source sont conservés ; total du compte et variation imputable sont séparés ; un prix estimé n’est pas un revenu réel ; un rapprochement répété ne double pas la variation ; renouvellement et avenant restent reliés à US23. P0 pour historique et variation simple.

Tâches : définir les identifiants et relations du parc ; charger un état initial rapproché ; produire fiche parc et vues avant/après ; lier dossier de changement aux éléments de commande ; contrôler versions et demandes concurrentes ; appliquer seulement les confirmations autorisées ; conserver l’historique et calculer la variation commerciale simple ; vérifier les parcours SC13 à SC18 dans leur périmètre MVP ou enrichi.

## 8 Données et intégrations

### 8 1 Modèle métier minimal

| Entité | Données essentielles | Relations et contrôles |
| --- | --- | --- |
| Entreprise | Identifiant, nom, segment, secteur, responsable | Groupe et filiales facultatifs ; doublons contrôlés |
| Site | Entreprise, adresse, position, fiabilité de position | Plusieurs sites par entreprise ; historique d’adresse |
| Contact | Identité utile, fonction, coordonnées, rôle décisionnel | Entreprise et sites ; règles de contact et accès |
| Opportunité | Besoin, stade, valeur, devise, échéance, responsable | Plusieurs produits et sites ; prochaine action |
| Visite et action | Objectif, créneau, participants, statut, résultat | Compte, site et dossier source ; dates séparées |
| Offre et contrat | Versions, lignes, durée, conditions, validations | Signature et contrôle distincts ; fichiers versionnés |
| Commande et intervention | Jalons, prérequis, ressources, blocages, tests | Une commande peut produire plusieurs interventions |
| Service installé | Produit, site, identifiant technique, état, dates | Lien vers contrat, commande et système opérateur |
| Ticket et renouvellement | Cause, priorité, délais, responsable, issue | Service concerné ; historique et engagements |
| Revenu et usage | Période, produit, valeur, unité, devise, source | Identifiant externe ; règles de rapprochement |
| Observation concurrentielle | Concurrent, offre, motif, source, confiance | Compte ou zone ; date de validité |
| Vérification et preuve | Déclaration, source indépendante, issue, réviseur | Versions originales préservées ; accès limité |

### 8 1 bis Compléments de modèle v0.2

| Entité | Données essentielles | Relations et contrôles |
| --- | --- | --- |
| Produit et version de catalogue | Type B2B, unité, compatibilités, validité | Référence figée dans l’offre ; famille mobile ou connexion |
| Forfait, option et catégorie | Code opérateur, version, prix, période, devise | Une catégorie peut désigner plusieurs lignes ; affectations datées |
| Groupe CUG | Identifiant interne/externe, compte, nom, état | Un compte a 0 à n CUG ; une ligne a 0 ou 1 CUG courant dans le MVP, historique conservé ; multisites possibles selon règle validée |
| Ligne mobile | Identifiant stable interne, référence opérateur si connue, numéro si confirmé, état | Un compte, site facultatif explicite, contrat et affectations ; un numéro provisoire n’est pas une nouvelle identité métier |
| Connexion | Identifiant stable, site, capacité confirmée et unité | Un compte, un site ; contrat et service installé ; capacité demandée dans le dossier de changement |
| Équipement affecté | Type, référence, identifiant si disponible, état et dates | Affectation datée à connexion/site ; remplacement conserve l’ancien ; pas de stock complet |
| Avenant et ligne de contrat | Version, portée, accord, dates | Un contrat a 0 à n avenants ; lignes et connexions pointent les conditions applicables |
| Dossier de changement | Type, motif, demandeur, valeurs avant/après, version cible, dates | Un compte, 1 à n éléments ; références parc et contrat ; contrôles de concurrence |
| Élément de commande | Clé d’opération, création/modification/retrait, cible, résultat | Une commande a 1 à n éléments ; chaque résultat peut appliquer une révision du parc |
| Confirmation et révision du parc | Source, référence externe, preuve, auteur, date technique | Liées à l’élément et au service ; unicité et audit ; corrections rapprochées |
| Règle de quantité et exception | Seuil, population, états comptés, version, décision | Liée aux conditions d’offre/contrat ; résultat projeté et réel séparés |
| Impact commercial | Montants avant/après, delta, devise, période, source | Lié au changement ; estimation commerciale séparée des données de revenu |

Le parc est une vue des services et affectations confirmés, pas une copie divergente. Les identifiants internes et externes ont une table de correspondance avec système source ; une ligne d’import en erreur ne crée pas automatiquement une nouvelle entreprise. Le modèle logique sera détaillé après validation métier.

### 8 2 Interfaces à étudier

Le CRM existant peut fournir comptes, contacts et contrats. Le système commercial et de facturation peut fournir catalogue, commandes, factures et revenu. Les systèmes techniques peuvent fournir éligibilité, activation et parc installé. Le support fournit incidents et engagements de service. Une solution de calendrier, de cartographie ou de messagerie peut compléter le parcours.

Chaque interface exige un propriétaire, un contrat de données, une méthode d’authentification, une fréquence, des règles de reprise et un suivi d’erreur. La source de référence de chaque champ doit être décidée. Une modification locale ne doit pas être écrasée par un import sans règle explicite.

Le MVP peut démarrer avec un import CSV contrôlé. Le fichier doit préciser période, identifiants, devise et unités. L’import fournit un aperçu, un bilan des lignes rejetées et un identifiant de lot. Réimporter le même lot ne double pas les chiffres. Les données de démonstration sont séparées des données réelles et portent une mention visible.

Complément v0.2 : investiguer explicitement catalogue B2B/CUG, référentiel du parc, gestion des avenants, commandes par élément et confirmations de modification. Pour chaque champ critique, préciser la source faisant autorité (capacité technique, prix contractuel, date d’effet de facturation). Sans connecteur, une personne autorisée saisit une preuve provenant de l’opérateur, sa référence et sa date ; une simple case cochée par le commercial ne suffit pas. Un import ancien ne remplace pas une révision confirmée plus récente sans rapprochement.

### 8 3 Conditions de l’activation le jour même

L’offre doit être éligible au site, le client correctement identifié selon le processus de l’opérateur, les conditions contractuelles remplies, les droits présents et l’interface disponible. La plateforme affiche une demande en attente tant que l’opérateur n’a pas confirmé l’exécution. En l’absence d’interface, elle suit une demande traitée par l’équipe centrale ; elle ne simule pas une activation réelle.

## 9 Indicateurs et règles de calcul

| Indicateur | Définition proposée | Précaution de lecture |
| --- | --- | --- |
| Couverture du portefeuille | Comptes éligibles contactés selon la règle sur comptes attendus sur la période | Publier population, fréquence et types de contact admis |
| Rendez vous réalisés | Réalisés sur rendez vous confirmés de la période | Séparer report, absence, annulation et objectif atteint |
| Conversion | Opportunités gagnées sur opportunités clôturées de la cohorte définie | Ne pas mélanger flux d’entrée et de sortie |
| Délai de vente | Durée de qualification à signature, avec médiane et distribution | Segmenter produit et type de client |
| Délai d’activation | Durée d’acceptation de commande à activation confirmée | Les commandes non terminées restent visibles |
| Réalisation au premier passage | Interventions finalisées sans retour selon fenêtre convenue | Exclure ou distinguer les repérages planifiés |
| Revenu récurrent | Revenu récurrent selon source et période comptable définies | Séparer ponctuel, facture, revenu reconnu et encaissement |
| Baisse de revenu ou usage | Écart à une référence comparable et seuil configuré | Afficher saisonnalité, prix, données manquantes et unité |
| Renouvellement | Contrats ou revenu reconduits sur population arrivée à échéance | Distinguer renouvellement partiel et ajout de produits |
| Qualité des déclarations | Issues corroborées, contredites et non concluantes de l’échantillon | Ne pas extrapoler un échantillon ciblé à tout le personnel |
| Position concurrentielle | Gains et pertes documentés sur dossiers connus | Ce n’est pas une mesure exhaustive de part de marché |

Les comparaisons entre commerciaux doivent tenir compte du segment, de la maturité du portefeuille, du potentiel de territoire et des blocages externes. La vitesse de saisie et le volume brut de visites ne sont pas des mesures suffisantes de performance.

### 9 1 Indicateurs de parc et de changement

- Parc confirmé : nombre de lignes actives et capacités de connexion par compte/site, à une date donnée ; demandes en attente exclues et affichées séparément.
- Complétude du lot : nombre d’éléments confirmés, échoués, bloqués et restants ; aucun pourcentage global ne masque le détail.
- Éligibilité quantité : nombre effectif et projeté, seuil et version de règle ; exception encore ouverte visible.
- Variation commerciale : récurrent estimé après moins avant sur même périmètre, devise et période. Le revenu réel du compte provient de la source financière ; son évolution peut avoir d’autres causes que le changement.
- Délai de modification : demande validée à confirmation technique ; date d’effet financière traitée séparément.

## 10 Exigences non fonctionnelles

### 10 1 Sécurité et confidentialité

Les contrôles d’accès sont appliqués côté serveur. Les échanges et le stockage utilisent les protections retenues avec l’opérateur. Les secrets d’intégration ne sont pas embarqués dans le mobile. Les pièces jointes font l’objet de contrôles de type, taille et accès. Les comptes privilégiés utilisent une authentification renforcée selon les capacités retenues.

Les données de contacts professionnels et de localisation sont limitées au besoin métier. Les durées de conservation, règles d’information des utilisateurs et clients, et modalités d’accès ou d’effacement doivent être validées pour le pays et le contexte du déploiement. Ces dispositions sont des points de conception à confirmer, pas une certification de conformité juridique.

### 10 2 Fiabilité et traçabilité

Les actions critiques sont idempotentes : répéter la même opération ne répète pas son effet. La synchronisation et les imports possèdent des journaux, mécanismes de reprise et rapprochements. Les sauvegardes sont accompagnées d’un exercice de restauration. Les objectifs de reprise et de perte maximale de données restent à fixer avec le client.

### 10 3 Mobilité et ergonomie

Les parcours terrain privilégient peu de champs obligatoires, une saisie progressive et des états explicites. La première version vise le français ; autres langues à confirmer. Les composants restent utilisables avec clavier, contraste suffisant et libellés accessibles. Les appareils, navigateurs et limites de stockage hors connexion sont testés avant le pilote.

### 10 4 Performance et exploitation

Les volumes d’utilisateurs, comptes, sites, fichiers et données d’usage doivent être recueillis avant engagement de performance. Cible provisoire à discuter : affichage des écrans courants en moins de trois secondes dans les conditions de réseau et de charge convenues. La mesure, les jeux de données et les exceptions doivent être documentés avant recette.

L’exploitation prévoit supervision, erreurs de synchronisation, fraîcheur des sources, saturation de stockage et échecs de notification. Un environnement de démonstration, un environnement de recette et un environnement de production sont séparés. Les données de test n’exposent pas les dossiers réels sans autorisation.

## 11 Périmètre recommandé du MVP

### 11 1 Socle démontrable

Le premier MVP relie un nombre limité de produits et de rôles au parcours complet. Il comprend comptes et sites, contacts, agenda, visites, opportunités, offre simple, contrat joint, commande, intervention simple, suivi après vente, renouvellement, carte de base, contrôle qualité manuel et import de données de revenu pour une alerte explicable.

Cette largeur vise à démontrer la continuité du parcours. Chaque brique reste volontairement simple : pas de tarification exhaustive, de planification algorithmique complexe, de gestion intégrale du stock ou de prédiction automatique du churn. Le socle doit être réduit après revue si la capacité de réalisation ne permet pas de le livrer correctement.

### 11 1 bis Parcours obligatoires et limites v0.2

Le MVP doit démontrer de bout en bout SC13 (nouvelle PME/CUG et catégories), SC14 (ajout de lignes), SC15 (ajout de connexion avec équipement) et SC16 (augmentation de débit). Ils utilisent un petit catalogue de deux à trois produits/familles à choisir avec le client, des variantes B2B simples et une règle de seuil documentée. SC17 est couvert par une migration simple ; SC18 par l’analyse et la décision manuelle sur seuil, sans moteur complet de résiliation.

Inclus dans le socle : US34 à US40 dans leurs limites simples et US42 ; contrôle des quantités, versionnement/avenant, vue parc, éléments de commande, traitement partiel, confirmation manuelle prouvée, historique avant/après, dates séparées et variation estimée. L’import initial du parc doit être rapproché avant de traiter un client existant. US41 complet, tarification avancée, migrations massives, prorata, pénalités et orchestration/provisioning automatiques relèvent de l’ultérieur.

Les fonctions initiales E01 à E12 restent couvertes dans leurs versions simples : visite conjointe, hors connexion limité, ticket, renouvellement, alerte de revenu, contre-vérification et carte B2B. Le backlog précise chaque tranche ; toute réduction de ce socle doit être arbitrée, tracée et répercutée dans la recette, plutôt que présentée comme déjà approuvée.

### 11 2 Démonstration et pilote opérationnel

| Capacité | Démonstration | Condition pour un pilote réel |
| --- | --- | --- |
| Entreprises et visites | Jeu fictif cohérent | Référentiel et droits validés |
| Offre et contrat | Catalogue limité et document exemple | Prix, validations et documents approuvés |
| Intervention | Parcours simple avec tests saisis | Responsabilités et procédure terrain validées |
| Activation | Simulation identifiée ou suivi manuel | Connecteur réel ou procédure centrale contrôlée |
| Revenu et désengagement | Données fictives ou import d’exemple | Source réelle, rapprochement et périodes validées |
| Contre vérification | Réponse client fictive ou exercice de contrôle | Équipe indépendante et canal de contact autorisé |
| Carte | Entreprises et sites fictifs | Coordonnées fiables et droits d’usage des fonds de carte |
| Hors connexion | Scénario contrôlé sur appareils ciblés | Essais de coupure, reprise, conflit et révocation |

### 11 3 Critères de sortie du MVP

- Un utilisateur autorisé peut traiter les scénarios SC01 à SC09 sur le périmètre convenu, y compris leurs exceptions essentielles.
- Les scénarios de concurrence, cartographie et rupture d’intégration sont démontrés avec des sources et limites explicites. SC11 utilise la carte simple, la liste et les filtres disponibles ; les superpositions avancées de US32 restent ultérieures.
- Les statuts signé, activé et revenu sont séparés dans tous les écrans et calculs concernés.
- Un contrôle qualité peut contredire une déclaration sans que celle-ci soit effacée ou modifiable par le commercial.
- Les accès interdits, reprises de synchronisation, doublons et imports répétés ont été vérifiés.
- Aucune donnée simulée ni activation fictive n’est présentée comme réelle.
- Les anomalies bloquantes sont résolues ; les autres limites sont documentées et acceptées pour le pilote.

Critères de recette complémentaires v0.2 :

- AC01 : SC13 à SC16 passent sur un même compte fictif cohérent, sans recréation du compte lors des ventes additionnelles.
- AC02 : un lot de 12 lignes dont 10 confirmées affiche 10 actives et 2 non appliquées ; les échecs possèdent une suite et la reprise aboutit à 12 sans doublon.
- AC03 : une demande de 100 Mbit/s n’écrase pas 20 Mbit/s actif ; échec, confirmation et conflit de version donnent les résultats RG09.
- AC04 : date souhaitée, date technique et date de facturation ne sont pas confondues ; une date financière absente demeure inconnue.
- AC05 : une baisse projetée de 12 à 9 sous un seuil de 10 ouvre une exception ; aucun recalcul réel de facture n’est simulé.
- AC06 : les catégories, options ciblées et variantes B2B sont vérifiées sur SC17 ; une version de catalogue changée ne réécrit pas l’accord antérieur.
- AC07 : preuve manuelle, auteur autorisé et référence sont requis pour appliquer une confirmation ; retours répétés ou hors ordre sont rapprochés.
- AC08 : total du compte, supplément contractuel et revenu effectivement observé sont séparés, avec source, devise et période ; aucun double comptage.

## 12 Architecture indicative et organisation du développement

### 12 1 Composants proposés

Une architecture initiale peut réunir une application web, une interface mobile avec cache local, une API métier, une base relationnelle, un stockage documentaire et un traitement asynchrone pour imports, notifications et échanges externes. Un monolithe modulaire est une option raisonnable pour limiter la complexité initiale ; le choix final dépendra de l’environnement du client et des contraintes d’hébergement.

Les modules reprennent les domaines du backlog, avec des règles de statut centralisées. Les connecteurs sont isolés pour permettre de remplacer une simulation de démonstration par une interface réelle sans réécrire le parcours métier. Les indicateurs sont calculés depuis des données identifiables et rapprochables, avec leur date de fraîcheur.

### 12 2 Lots et dépendances

| Lot | Contenu | Dépendances et preuve attendue |
| --- | --- | --- |
| L0 Cadrage | Atelier métier, produits pilotes, droits, données et revue des spécifications | Périmètre validé et accès identifiés |
| L1 Fondations | E01 et E02, environnements, journal et import de base | Comptes et rôles utilisables sans fuite de données |
| L2 Terrain et vente | E03 à E06 dans leur périmètre simple | Visite liée à une opportunité et une offre versionnée |
| L3 Réalisation et suivi | E07 à E09 et E13, parc, changements, commandes, interventions, réception et tickets | Contrat suivi jusqu’au service confirmé et à la prochaine action |
| L4 Contrôle et pilotage | E10 à E12, import revenu, enquête, carte et indicateurs | Alerte instruite et divergence qualifiée avec sources |
| L5 Recette et pilote | Parcours complets, mobilité, sécurité, formation et support | Recette métier et bilan pilote documentés |

Les lots ne constituent pas un calendrier engagé. Certains travaux de données et de sécurité commencent dès L0 et accompagnent tous les lots. Les connecteurs externes font l’objet d’investigations précoces car ils peuvent conditionner le pilote.

Les lots L1 à L4 sont des domaines de travail, pas des silos à achever successivement. Après L0 et décision explicite de lancement, construire des parcours verticaux : V1 nouvelle PME/CUG ; V2 ajout de lignes ; V3 connexion et équipement ; V4 évolution de débit. Chaque tranche embarque ses droits, son terrain, sa vente, son parc, sa preuve et sa recette. Les alertes, tickets, renouvellements, carte et contrôle indépendant sont reliés progressivement à ces dossiers, puis vérifiés ensemble en L5.

Avant toute réalisation produit : revue interne v0.2, découverte client, examen d’exemples et interfaces, préparation puis validation de maquettes à l’étape de conception, retours structurés et arbitrage du périmètre. Une première présentation de cadrage précède le développement ; la démonstration opérationnelle vient après une tranche testée. Voir le dossier de pilotage pour les jalons et conditions de passage.

### 12 3 Équipe et estimation

Les responsabilités nécessaires sont produit et arbitrage métier, analyse fonctionnelle, conception d’interface, développement web et serveur, mobilité, intégration, qualité et exploitation. Une même personne peut couvrir plusieurs responsabilités selon ses compétences ; les validations métier demeurent attribuées au client.

Un chiffrage fiable exige le nombre de produits et de workflows, les volumes, les systèmes à connecter, les appareils, la politique d’hébergement et le niveau d’automatisation. L’estimation doit séparer socle fonctionnel, connecteurs, reprise de données, recette et accompagnement du pilote. Aucun budget ni délai ferme n’est déduit de la seule liste de fonctionnalités.

### 12 4 Définition de prêt et définition de terminé

Une story est prête lorsque persona, problème, données, règles, droits, dépendances et critères d’acceptation sont compris, avec les questions bloquantes résolues. Une story est terminée lorsque comportement et erreurs sont implémentés, droits et cas limites vérifiés, journalisation et exploitation prévues, documentation mise à jour et démonstration métier acceptée.

## 13 Stratégie de recette et de pilote

La recette reprend les critères de chaque story et les scénarios SC01 à SC18 et AC01 à AC08, dans les tranches définies en section 11. Elle utilise des données cohérentes : une PME à activation simple, une entreprise multisite, une commande bloquée, un client en désengagement, une perte concurrentielle, une contestation technique et un appareil déconnecté. Ces cas sont fictifs et identifiés comme tels dans la démonstration.

Les tests portent sur le parcours complet, les transitions interdites, les droits, la synchronisation, les imports répétés, le rapprochement financier et la fraîcheur des données. Le contrôle qualité teste les trois résultats possibles : corroboré, contredit et non concluant. Une baisse de revenu doit pouvoir être expliquée par une modification de prix sans être automatiquement attribuée à un concurrent.

Le pilote est limité à une équipe, une zone et des produits à convenir. Avant son lancement, les responsables de support, de correction des données et de traitement des alertes sont nommés. Le bilan compare les résultats à une situation de référence : couverture du portefeuille, qualité des suites de visite, délai de réalisation et charge de saisie. Le déploiement plus large dépend de ce bilan et de l’acceptation des utilisateurs.

## 14 Risques et mesures de traitement

| Risque | Effet possible | Réponse proposée |
| --- | --- | --- |
| Périmètre trop large | MVP lent et superficiel | Limiter produits, rôles et automatisations ; garder un parcours complet |
| Données de revenu incomplètes | Alertes trompeuses | Contrôler fraîcheur, rapprochement, période et qualité avant calcul |
| Intégrations indisponibles | Activation réelle impossible | Prévoir suivi manuel explicite ; investiguer les interfaces tôt |
| Saisie trop lourde | Faible adoption terrain | Formulaires courts, réutilisation des données et essais utilisateurs |
| Reporting orienté | Causes de perte biaisées | Sources indépendantes, échantillonnage et revue contradictoire |
| GPS interprété comme preuve absolue | Évaluation injuste | Présence et qualité séparées ; contexte et autres sources conservés |
| Cartographie incomplète | Fausses parts de marché | Publier couverture de la base et incertitude des estimations |
| Conflits hors connexion | Données perdues ou dupliquées | File locale, idempotence, reprise et résolution des conflits |
| Multiplication des statuts | Parcours difficile à comprendre | États communs et variantes limitées par produit |
| Accès trop larges | Exposition des dossiers | Périmètres, contrôle serveur et tests d’accès direct |

Risques complémentaires v0.2 : écart entre parc local et opérateur (rapprocher avant/après et afficher la fraîcheur) ; seuil ambigu en cas de partiel (règle et exception humaine) ; changement concurrent (version et verrou métier) ; date financière inconnue (source BSS ou justificatif, jamais déduite) ; faux revenu additionnel (delta commercial séparé du revenu observé). Ils sont suivis avec responsables proposés et signaux dans le registre de pilotage.

## 15 Références du marché et choix proposés

Les sources ci-dessous sont reprises de la v0.1, qui indiquait une consultation le 11 novembre 2026. La v0.2 conserve ces références fonctionnelles ; elle ne constitue pas un nouvel audit des fournisseurs ou du client. Il s’agit d’une comparaison fonctionnelle ciblée, pas d’une évaluation de prix, de déploiement ou d’une recommandation d’achat. Les descriptions fournisseurs ne constituent pas une preuve de performance dans l’environnement du futur client.

### 15 1 Salesforce Communications Cloud

La documentation décrit catalogue produits, configuration et tarification des offres, devis et commandes multisites, orchestration des commandes et gestion des contrats. La proposition retient la continuité entre offre, commande et activation, ainsi que la granularité par site. Elle ne présuppose pas l’adoption de Salesforce.

Source : [Fonctions de Communications Cloud](https://help.salesforce.com/s/articleView?id=ind.comms_learn_about_communications_cloud.htm&language=en_US&type=5).

### 15 2 Salesforce Maps

La documentation présente la visualisation des dossiers sur une carte, la préparation d’itinéraires et la saisie d’activité terrain. La proposition retient la carte des comptes et les tournées, en ajoutant les contraintes B2B de décideur, de siège et de visite conjointe.

Source : [Présentation de Salesforce Maps](https://help.salesforce.com/s/articleView?id=sf.salesforce_maps_setup_maps.htm&language=en_US&type=5).

### 15 3 Microsoft Dynamics 365 Field Service

La documentation présente l’automatisation des interventions, la planification et les outils mobiles, ainsi que le suivi des équipements et problèmes clients. Ces capacités inspirent la coordination du commercial, du coordinateur et du technicien.

Source : [Présentation de Dynamics 365 Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview).

### 15 4 Microsoft Dynamics 365 Customer Voice

La documentation décrit des enquêtes automatiques après résolution de dossiers de service client et le rattachement des réponses au dossier. La proposition retient un retour client indépendant relié à l’événement concerné. Le circuit de contradiction et de revue décrit ici est une proposition métier spécifique.

Source : [Intégration de Customer Voice avec Customer Service](https://learn.microsoft.com/en-us/dynamics365/customer-voice/integrate-cv-cs).

### 15 5 Oracle Communications Digital Business Experience

La présentation relie vente, gestion des offres, réalisation des commandes, facturation et service client. Elle renforce l’intérêt de rapprocher la promesse commerciale de l’exécution et du revenu. La proposition conserve les outils opérateur existants comme sources lorsque cela est pertinent.

Source : [Oracle Communications Digital Business Experience](https://www.oracle.com/communications/digital-experience/).

### 15 6 Positionnement proposé

L’intérêt à défendre auprès du client est un pilotage terrain B2B qui relie action commerciale, réalisation technique, vérification indépendante et évolution du revenu. Ce positionnement reste à tester avec les futurs utilisateurs ; il n’est pas présenté comme une fonctionnalité exclusive ou absente de toutes les autres plateformes.

## 16 Décisions à prendre pendant la revue

Les questions suivantes servent à amender le document. Elles n’empêchent pas sa lecture et ne constituent pas une demande d’approbation immédiate.

| Référence | Décision | Hypothèse provisoire |
| --- | --- | --- |
| D01 | Pays, opérateur et organisation cible | Un premier opérateur et une équipe pilote |
| D02 | Produits de départ | Petit catalogue couvrant un cas simple et un cas avec intervention |
| D03 | Segment prioritaire | PME et un scénario grand compte multisite |
| D04 | CRM existant ou référentiel autonome | Application connectable, sans choix d’éditeur imposé |
| D05 | Activation réelle dès le MVP | Suivi manuel contrôlé tant que l’interface n’est pas validée |
| D06 | Sources de revenu et usage | Import périodique contrôlé avant connecteur automatique |
| D07 | Responsable du contre check | Équipe distincte de la personne évaluée |
| D08 | Confirmation client | Canal et coordonnées validés avec le client |
| D09 | Géolocalisation | Carte des sites ; pointage ponctuel à décider séparément |
| D10 | Appareils et hors connexion | Périmètre limité, testé sur les appareils pilotes |
| D11 | Hébergement et SaaS | Choix à valider avant architecture détaillée |
| D12 | Priorités et moyens | Backlog P0 à arbitrer selon capacité et valeur métier |
| D13 | Délais de visite et de traitement | Paramétrage par segment, produit et contrat |
| D14 | Critères de succès du pilote | Baseline et seuils à convenir avant lancement |

### 16 0 Décisions complémentaires v0.2

| Référence | Décision | Hypothèse provisoire |
| --- | --- | --- |
| D15 | CUG, catégories et rattachements | Plusieurs CUG par compte ; une appartenance courante par ligne dans le MVP, à valider |
| D16 | Quantités et seuils | Une règle simple ; lignes commandées/actives/éligibles, périmètre, états, contrôle, date d’effet tarifaire, partiel et réduction à confirmer |
| D17 | Source du parc et autorité de confirmation | Parc opérateur rapproché ; preuve manuelle autorisée si pas de connecteur |
| D18 | Contrat, avenant et dates d’effet | Réutilisation si permise ; dates technique et financière distinctes |
| D19 | Cycle de vie dans le MVP | Quatre parcours prioritaires ; migration simple ; retrait complet ultérieur |
| D20 | Première présentation et lancement | Cadrage client avant réalisation, décision de lancement après arbitrage |

Ces vingt décisions sont ouvertes dans Registres.md. Une hypothèse documentaire n’est pas une règle opérateur validée.

### 16 1 Méthode d’amendement

Pour chaque correction, citer la référence de l’épique, de la story, du scénario ou de la décision ; préciser le comportement attendu et sa raison. Classer la demande comme ajout, modification, suppression ou question. La version suivante mettra à jour le périmètre MVP, les critères de recette et les dépendances en conséquence.

Le guide d’amendement opérationnel figure dans [le dossier de pilotage](Pilotage_et_preparation_client.md), avec [backlog](Backlog.md) et [registres](Registres.md). Chaque retour conserve son texte d’origine et sa source ; un arbitrage doit relier décision, stories, scénarios, données, priorité et critères de recette. Un identifiant retiré reste réservé et n’est pas réutilisé.

## 17 Glossaire

- Épique : ensemble cohérent de capacités répondant à un objectif métier.
- User story : résultat attendu par un utilisateur dans une situation donnée.
- Critère d’acceptation : condition observable permettant de vérifier ce résultat.
- Tâche : travail de conception, développement, intégration ou validation nécessaire.
- MVP : première version suffisamment complète pour tester la valeur du parcours prioritaire.
- CUG : Closed User Group, groupe fermé de lignes selon les règles commerciales et techniques de l’opérateur.
- Parc : services et affectations effectivement confirmés d’un compte, avec historique et source.
- Avenant : modification liée à un contrat existant, avec portée, accord et version.
- BSS : systèmes de support commercial, notamment catalogue, commande et facturation.
- OSS : systèmes de support opérationnel, notamment activation et opérations techniques.
- SLA : engagement de niveau de service à distinguer d’un objectif interne.
- Churn : départ ou résiliation ; le désengagement peut précéder ce départ.
- Part de portefeuille client : estimation de la part des dépenses du client captée par l’opérateur ; elle nécessite des données sur la dépense totale et n’est pas déduite du seul revenu interne.

La prochaine étape est la revue interne de la v0.2, puis une présentation de cadrage et un atelier client. Les retours et arbitrages précèdent la décision de développement du MVP. Aucune prise de contact, publication ou mise en production n’est réalisée par ce dossier.
