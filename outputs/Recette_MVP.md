# Recette technique du MVP et couverture

Version 1.0 • 12 novembre 2026 • Démonstrateur local, à soumettre à revue métier

## Résultat vérifié

43 tests automatisés passent sur une vraie base PostgreSQL 16.1 / PostGIS 3.4.1 temporaire. Django ne signale aucune anomalie de configuration de base et les migrations sont cohérentes. Le résultat détaillé est conservé dans work/final-tests.log. Il ne constitue ni une acceptation client ni un pilote sur des données opérateur réelles.

Le central Django et le terrain Flask ont été ouverts dans le navigateur. Connexion, chargement de quatre visites et formulaire terrain fonctionnent. Largeurs de 320, 390 et 768 px contrôlées sans débordement horizontal ; capture smartphone 390 × 844 px. La carte affiche cinq sites et un rayon de 1 000 m ne conserve que le site attendu. Le sixième site, sans coordonnées, reste dans le référentiel.

Essai de reprise réel : arrêt du backend Django uniquement, saisie d’un compte rendu via Flask, rechargement du terrain et conservation de la file locale, redémarrage puis synchronisation. La file passe de 1 à 0, la visite à « Réalisée » et une seule SyncOperation existe. Aucune erreur JavaScript n’a été relevée dans le contrôle terrain. Les coupures radio, révocations déconnectées, saturation du stockage et restauration sur appareils réels restent à tester lors de la préparation du pilote.

## Parcours prioritaires

| Référence | Résultat testé | État technique |
| --- | --- | --- |
| SC13 / AC01, AC02 | Nouveau CUG, deux catégories ; 10 confirmations sur 12 ; deux échecs puis reprise à 12 sans doublon | Vérifié par test automatisé |
| SC14 / AC01, AC08 | Ajout de trois lignes au même compte, contrat et CUG ; total et variation distincts | Vérifié par test et jeu démonstrateur partiel |
| SC15 / AC07 | Connexion avec routeur ; blocage tant que les travaux requis ne sont pas terminés ; équipement et preuve conservés | Vérifié par test et démonstrateur |
| SC16 / AC03, AC04 | 20 actifs / 100 demandés ; échec conserve 20 ; confirmation applique 100 ; conflit de version refusé ; mode distant possible | Vérifié par test ; demande encore en attente dans le démonstrateur |
| SC17 / AC06 | Option B2B sur quatre lignes Encadrement, huit autres inchangées ; catalogue figé | Vérifié par test automatisé |
| SC18 / AC05 | Sous-seuil actif lors d’un partiel : exception ; base de comptage non qualifiée : validation refusée | Vérifié ; pas de moteur complet de réduction/résiliation |

## Contrôles transverses

- Deux confirmations concurrentes donnent un seul service et une seule preuve ; les références contradictoires sont refusées.
- Signature/contrat, demande, confirmation technique et date financière sont distincts ; une date financière exige sa source.
- Commercial hors portefeuille : consultation directe et données cartographiques refusées ; rôles sensibles contrôlés côté serveur ; compte désactivé ne synchronise plus.
- Une requête terrain sans jeton CSRF est refusée ; le proxy Flask n’accepte que ses actions/méthodes autorisées et marque les réponses API non cachables.
- Compte rendu répété avec le même UUID : une seule opération ; contenu différent ou version obsolète : conflit sans écrasement.
- Prospect synchronisé deux fois : une seule entreprise ; rapprochement de doublon nécessaire si entreprise déjà connue.
- Revenu : lot répété sans doublon, erreur numérique refusant tout le lot, mois non consécutifs sans fausse alerte ; revenu et usage traités séparément.
- Import entreprises répété : comptes identiques ignorés ; PDF privé téléchargeable uniquement dans le portefeuille et par les rôles autorisés.
- Le commercial ne peut pas modifier le retour indépendant ; clôture d’intervention sans tests/prérequis refusée ; chevauchement de rendez-vous détecté.
- Les principales pages centrales et formulaires sont rendus par les tests. Les données financières ne sont pas exposées par les écrans techniques.

## Couverture des stories et limites

Le backlog conserve les 42 stories cibles ; aucune n’est déclarée « Terminée » par une simple présence de code. Les états En revue signifient que le noyau indiqué est implémenté et testé, avec recette métier encore attendue. En cours signale une couverture partielle ou un raffinement nécessaire. Les fonctions ultérieures restent à faire.

| Stories | Couverture actuelle | Compléments encore ouverts |
| --- | --- | --- |
| US01, US02 | Rôles, portefeuilles, réaffectation, désactivation et journal | Organisation fine, délégations temporaires et politique d’identité réelle |
| US03 à US05 | Création/recherche/import sans doublon exact, comptes, sites, contacts et historique | Fusion complexe de dossiers, hiérarchie complète siège/filiales et dédoublonnage avancé |
| US06 à US11 | Création de visites, conflits, technicien conjoint, comptes rendus et prospects web, file locale/reprise | Replanification complète, règles de couverture paramétrables, compétences techniques détaillées et campagne appareils réels |
| US12 à US14 | Opportunités, stades, dates, estimation/probabilité et prochaine action | Historique précis des durées par stade et agrégations de prévision enrichies |
| US15, US16 | Deux catégories par offre, versions figées, acceptation ADV, contrats/avenants et PDF privés | Circuit paramétrable de remises, modèles contractuels du client et signature intégrée |
| US17 à US21 | Demandes/éléments, partiel, confirmation manuelle, faisabilité, travaux, tests, réception et ticket de contestation | Interface réelle opérateur et coordination de ressources avancée |
| US22, US23 | Ticket lié au service, suivi et échéances/préavis contractuels | Escalade automatisée et cycle complet de renouvellement partiel du parc |
| US24 | Plan de rétention enrichi | Ultérieur ; suivi simple des causes/actions déjà possible sur alertes |
| US25 à US27 | Imports mensuels, seuil de baisse simple, investigation, concurrence sourcée | Seuils métier configurables, sources réelles et traitement avancé des corrections/saisonnalités |
| US28 à US30 | Sélection manuelle documentée, contact validé, retour indépendant, trois issues et droit de réponse | Échantillonnage aléatoire automatisé et circuit de revue détaillé |
| US31 à US33 | Carte/liste par droits, couverture simple, rayon PostGIS et indicateurs essentiels | Couches avancées, géocodage, agrégations financières et définitions d’indicateurs validées |
| US34 à US40, US42 | Petit catalogue versionné, seuil simple, parc, créations/ajouts, débit, option/forfait et révisions | Règles réelles, remises avancées, transformations massives, suivi financier BSS |
| US41 | Réduction/suspension/résiliation complète | Ultérieur ; qualification du seuil déjà traitée par US35 |

## Revue client à préparer

Faire parcourir les quatre cas aux référents commerciaux/ADV/technique, confirmer les règles de CUG, les seuils commandés/actifs/éligibles, la preuve d’exécution et les dates d’effet. Renseigner prix, appareils, données et responsabilités réels. Enregistrer chaque retour dans Fxxx, arbitrer les écarts ci-dessus et actualiser les critères du pilote. Un démonstrateur fonctionnel ne vaut pas validation de toutes les 42 stories de la cible.

## Livrables associés

- [Architecture modifiable](Architecture_MVP.md) et [PDF](Architecture_MVP.pdf).
- [Aperçu central](MVP_espace_central.jpg), [terrain smartphone](MVP_terrain_smartphone.jpg), [carte PostGIS](MVP_cartographie.jpg).
- [Spécification cible](Specifications_force_de_vente_B2B_Telco.md), [backlog](Backlog.md), [registres](Registres.md), [index](README.md).
