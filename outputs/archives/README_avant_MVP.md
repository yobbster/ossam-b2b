# B2B sales force tracker - index de référence

État au 11 novembre 2026 : préparation documentaire terminée pour revue ; cadrage client et développement non commencés. Le besoin concerne la force de vente télécom B2B, les entreprises/sites, le parc CUG et connexions, la réalisation et le suivi du revenu. Aucun choix d’éditeur Salesforce n’est imposé et le cas OSSAM ne constitue pas ce périmètre.

## Ouvrir les documents principaux

1. [Spécification v0.2 - PDF](Specifications_force_de_vente_B2B_Telco.pdf) ou [source Markdown](Specifications_force_de_vente_B2B_Telco.md). 13 épiques, 42 stories, 18 scénarios ; les identifiants v0.1 sont conservés. Les nouvelles règles RG01 à RG12 et critères AC01 à AC08 encadrent CUG, parc et changements.
2. [Pilotage et préparation client - PDF](Pilotage_et_preparation_client.pdf) ou [source Markdown](Pilotage_et_preparation_client.md). Étapes, jalons J1 à J9, rôles, agenda, quatre cas fictifs, questions, fiche de retour et guide d’amendement.

## Tenir le suivi

- [Backlog](Backlog.md) : 16 actions PM01 à PM16 et 42 paquets DEV-US01 à DEV-US42. Seules PM01/PM02 sont terminées au titre du travail documentaire livré ; les stories produit sont toutes à clarifier. Priorités MVP proposées, non encore approuvées par le client.
- [Registres](Registres.md) : vingt décisions ouvertes D01 à D20, neuf hypothèses, quinze risques, sept dépendances et registre client vide (prochain F001).
- [Archive v0.1 Markdown](archives/Specifications_force_de_vente_B2B_Telco_v0.1.md) et [PDF](archives/Specifications_force_de_vente_B2B_Telco_v0.1.pdf) : copies intégrales de la version précédente, conservées avant remplacement du document courant.

## Première séquence

Relire la v0.2 (PM03), proposer le catalogue test (PM04), identifier les référents (PM05), adapter la préparation de réunion (PM06), puis présenter le cadrage et recueillir les retours (PM07). Préparer les maquettes après découverte, arbitrer et rendre le backlog prêt avant J7. Ne pas développer tout le MVP avant la première discussion client.

## Maintenir une seule référence de travail

Les sources de travail sont les Markdown de ce dossier dans le projet local. Les PDF sont des instantanés de lecture ; les copies dans le dossier de livraison du coordinateur doivent être actualisées après toute modification. Ne pas modifier séparément deux copies divergentes. Avant remplacement, archiver les documents courants avec un numéro explicite ; ne pas réutiliser les identifiants retirés.

Les contrôles automatiques, les scripts de génération et les aperçus visuels restent dans work/ au niveau du projet. Les livrables finaux seuls sont dans outputs/. Aucun code produit, commit, push, envoi client, déploiement ou publication n’a été réalisé.
