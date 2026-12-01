# Architecture du MVP B2B sales force tracker

Django central, terrain web Flask, PostgreSQL et PostGIS

Version 1.0 • 12 novembre 2026 • Architecture implémentée, démonstration locale

## 1 Décision et périmètre

Deux services Python séparent les usages. Django porte le backend métier et les pages des équipes centrales. Flask sert l’interface web responsive des commerciaux et relaie une liste fermée d’appels API vers Django. Seul Django accède à PostgreSQL/PostGIS. Le navigateur terrain utilise HTML, CSS et JavaScript pour l’interaction et les brouillons locaux. Aucune application native Android ou iOS n’est nécessaire au MVP.

La demande explicite du porteur autorise la construction locale et précise Python, PostgreSQL, PostGIS et un serveur terrain distinct. Elle ne remplace pas les validations client et opérateur D01 à D20. Les prix, seuils, coordonnées et preuves du jeu de démonstration restent fictifs ; « fieldwise » est un nom d’interface provisoire.

Les services tournent dans deux processus sur ce poste. Un hébergement sur des machines distinctes est prévu par configuration (BACKEND_URL, FIELD_APP_URL, hôtes autorisés et origines CSRF). Il n’a pas été déployé. Le projet conserve un seul moteur métier et une seule base de référence.

## 2 Choix de simplicité

| Choix | Réalisation | Conséquence |
| --- | --- | --- |
| Python majoritaire | Django pour métier/central ; Flask pour terrain | Authentification, ORM et formulaires intégrés ; pas de duplication métier |
| Pages web serveur | Templates Django/Jinja, CSS, JavaScript natif | Pas de chaîne React ou Node nécessaire à l’exécution |
| PostgreSQL avec PostGIS | Données relationnelles et géographiques dans la même base | Transactions cohérentes entre compte, site, commande et parc |
| Monolithe métier modulaire | Modèles, services, formulaires et vues séparés | Pas de broker, Redis ou microservices métier dans le MVP |
| API terrain restreinte | Six routes et méthodes autorisées | Interface réutilisable par de futurs clients mobiles, à stabiliser avant extension |
| Exécution opérateur manuelle | Source, référence, preuve et personne habilitée | Aucune activation ni date financière inventée |

Flask est pertinent pour un serveur terrain sans ORM ni comptes propres. Il sert une coque web et un relais HTTP fermé. Un deuxième projet Django aurait ajouté de la configuration à cette responsabilité limitée. JavaScript reste nécessaire pour IndexedDB, le service worker et Leaflet ; les validations et l’application au parc restent en Python.

## 3 Schéma et responsabilités

```mermaid
flowchart TB
    C[Équipes centrales : navigateur] --> D[Django : central et API métier]
    M[Terrain : navigateur smartphone] --> F[Flask : interface web terrain]
    F -->|HTTP local ou HTTPS serveur| D
    D --> P[PostgreSQL avec PostGIS]
    D --> S[Justificatifs PDF privés]
```

Le navigateur terrain appelle sa propre origine Flask. Le relais transmet uniquement les méthodes, corps, cookies, jetons CSRF, origine et référent utiles aux routes permises. Les cookies émis par Django sont retransmis au navigateur sans être lus par JavaScript. Flask ne possède ni accès DB, ni secret de compte privilégié, ni règles tarifaires. La session et les droits restent ceux de l’utilisateur Django.

Le navigateur central utilise les formulaires Django protégés contre les requêtes intersites. Les modifications passent par les services transactionnels ; lectures, exports et téléchargements sont aussi filtrés par rôle et portefeuille. Les justificatifs PDF sont stockés hors fichiers statiques et téléchargés par une vue authentifiée, avec nom aléatoire, empreinte et auteur. Le dépôt seul ne vérifie pas une signature.

## 4 Technologies et organisation exécutées

| Élément | Version observée | Emplacement / rôle |
| --- | --- | --- |
| Python | 3.13.1 | .venv ; exécution des deux services |
| Django | 5.2.19 | config/ et tracker/ ; central, API, sessions, ORM |
| Flask | 3.1.3 | field_app/ ; serveur terrain sans base propre |
| Psycopg | 3.3.8 | Adaptateur PostgreSQL binaire |
| Waitress | 3.0.2 | Serveur WSGI Python du terrain, compatible Windows |
| PostgreSQL | 16.1 | Instance isolée du projet |
| PostGIS | 3.4.1 | Géographie, GeoJSON, recherche par rayon |
| Leaflet | 1.9.4 | Fichiers et licence locaux ; carte interactive |

requirements.lock fige les paquets réellement exécutés. Ces versions constatées ne dispensent pas de maintenir leurs correctifs de sécurité dans un environnement exploité. Aucun serveur Node, Redis ou Celery n’est nécessaire.

Les ports locaux sont 8000 (Django), 8001 (Flask) et 55432 (PostgreSQL), sur 127.0.0.1. work/local/pgdata est propre au projet. Les autres instances PostgreSQL du poste ne sont pas consultées ou modifiées. tracker/services.py porte les opérations critiques ; tracker/models.py et migrations/ portent données et contraintes ; les deux interfaces disposent de leurs propres templates et fichiers statiques.

## 5 Données et architecture géographique

Account relie Site et Contact. Opportunity, Offer et OfferLine décrivent besoin et versions commerciales. Contract peut référencer un contrat parent pour un avenant. CUG se rattache au compte et au contrat. Service représente uniquement une ligne ou connexion confirmée : forfait/options, catégorie, capacité, équipement, récurrent théorique, dates et source.

ChangeRequest conserve besoin, contrat, site, faisabilité, date souhaitée et totaux de départ. OrderItem conserve clé unique, cible éventuelle, version attendue et proposition figée. Confirmation est unique par élément et ServiceRevision préserve avant/après. Visit, WorkOrder, Ticket, Revenue, Alert, QualityCheck et Competition couvrent le suivi. Audit journalise les actions critiques ; SyncOperation et ImportBatch empêchent les doubles traitements.

La migration 0002 crée PostGIS si nécessaire et une colonne location de type geography(Point,4326), générée par PostgreSQL depuis les coordonnées du site. Une position absente reste NULL. Un index GiST couvre location ; des contraintes contrôlent plages et paire de coordonnées. Les formulaires Django ordinaires saisissent latitude/longitude, sans imposer GDAL/GEOS au serveur Python pour cette version.

L’API géographique applique le périmètre utilisateur, la couverture et, si demandé, ST_DWithin avec rayon en mètres. ST_AsGeoJSON fournit les points à Leaflet. Les paramètres sont liés en SQL, pas interpolés. Rayon maximal : 200 km ; réponse limitée à 5 000 sites. Des volumes supérieurs demanderont pagination et regroupement spatial.

Le quadrillage géographique local fonctionne sans fournisseur de tuiles. Le premier fond OpenStreetMap a été refusé dans l’environnement de vérification ; aucun contournement n’est intégré. MAP_TILE_URL et MAP_ATTRIBUTION permettent un fournisseur autorisé, facultatif et désactivé par défaut. Les fonds en ligne ne sont pas téléchargés pour usage hors connexion.

## 6 Cohérence et transactions du parc

Une demande crée des éléments en attente et ne modifie aucun service actif. L’ADV ou le responsable habilité valide commercialement ; l’ADV ou le technicien affecté enregistre ensuite la preuve. Le commercial ne peut pas appliquer seul une activation.

La confirmation verrouille dans cet ordre : compte, demande, élément, puis service cible. Une transaction applique le changement, crée confirmation et révision, puis met à jour élément et agrégat. Une répétition identique retourne le service existant ; une preuve différente est refusée pour rapprochement. Le test à deux confirmations simultanées vérifie un seul service et une seule preuve.

La modification compare version actuelle et version attendue ; une autre demande ouverte sur la cible est signalée dès la création. Une capacité demandée de 100 Mbit/s laisse 20 actifs tant que l’exécution n’est pas confirmée. Un échec conserve 20. L’étude peut autoriser une évolution distante ; si une intervention est requise, ses travaux et tests doivent être terminés avant confirmation.

Le partiel n’applique que les éléments confirmés. L’échec conserve motif et suite ; la reprise réutilise la même clé. Actif et projeté du CUG sont séparés. Le moteur de test calcule un seuil sur lignes actives ; les bases commandées ou éligibles peuvent être documentées mais bloquent la validation tant que leur règle n’a pas été qualifiée. Une exception ouvre une alerte sans recalculer la facture.

Date souhaitée, date technique et date financière sont distinctes. La date financière peut rester vide ; si renseignée, sa propre source est requise. Total du parc, variation du changement et revenu des relevés restent séparés. Le catalogue et les offres sont versionnés par création de nouvelles versions ; les snapshots antérieurs ne sont pas réécrits.

## 7 Terrain web et connexion intermittente

L’interface vise 320 px et plus ; elle a été contrôlée à 320, 390 et 768 px, avec une présentation smartphone de 390 × 844 px. Les applications natives éventuelles seront des clients futurs, pas une dépendance du MVP.

La connexion initiale et le chargement des visites nécessitent le réseau. IndexedDB conserve identité locale, visites téléchargées, brouillons et opérations, séparés par utilisateur. Aucun mot de passe n’y est stocké. Le service worker conserve seulement la coque publique, CSS et JavaScript ; aucune réponse API ni page privée n’est placée dans son cache.

Les comptes rendus et prospects peuvent être saisis avant transmission. Chaque opération reçoit un UUID. À la reprise, le client vérifie que la session appartient au même utilisateur, puis le backend recontrôle droits, compte, version et empreinte du contenu. Une répétition renvoie le résultat antérieur. Un conflit conserve le brouillon et permet de relire la version serveur avant correction. Les validations de prix et activations sensibles restent en ligne.

La déconnexion n’abandonne pas silencieusement une file non vide. Une commande distincte efface les données de l’appareil après confirmation locale. IndexedDB n’est pas un coffre chiffré ; appareils, conservation et traitement d’une perte restent à qualifier avant pilote. Une révocation bloque la requête suivante mais ne peut pas effacer à distance un appareil déconnecté.

Essai navigateur réalisé : arrêt de Django, compte rendu enregistré, rechargement de Flask avec copie locale, rétablissement puis synchronisation. La file revient à zéro ; une seule SyncOperation est présente. Cet essai d’indisponibilité backend ne remplace pas une campagne de coupure radio sur les appareils réels.

## 8 Sécurité et exploitation

Les rôles sont administration, responsable commercial, commercial, ADV, technique, qualité indépendante, analyse revenu et support. Le commercial est limité à son portefeuille. Le technicien voit les comptes liés à ses travaux/visites conjointes, sans écrans financiers ni PDF commerciaux. Les retours indépendants sont modifiables uniquement par le contrôle ; le droit de réponse commercial est séparé. Les accès désactivés ne peuvent plus synchroniser.

Sessions PostgreSQL, cookies HttpOnly/SameSite=Lax et protection CSRF sont utilisés. Hors DEBUG, les cookies Secure sont activés. Les origines terrain autorisées sont explicites ; Flask ne propose pas de proxy arbitraire et n’ajoute aucun accès privilégié. Ses corps sont limités à 64 Ko et les réponses API sont non cachables. Une indisponibilité produit une erreur explicite en conservant le brouillon.

Les PDF sont limités à 10 Mo, extension et en-tête PDF, puis téléchargés en pièce jointe. Ces contrôles ne remplacent pas un antivirus de production. Les exports neutralisent les cellules CSV pouvant être interprétées comme formules. Les imports atomiques contrôlent références, périodes, devise, source, unités et valeurs ; un fichier répété ne double pas les chiffres.

Le README décrit installation, migrations, démonstration et scripts. start-local.ps1 lance les deux processus ; stop-local.ps1 cible les seuls processus connus du projet. .env.local, media/ et work/local/ sont ignorés par Git. Les mots de passe fictifs sont générés aléatoirement et ne sont pas inclus dans ce PDF.

Pour un futur hébergement : services WSGI supervisés (Waitress possible pour Django et Flask), reverse proxy HTTPS, statiques collectés et documents privés. Remplacer le serveur de développement Django. Configurer domaines, origines CSRF, secrets, cookies et privilèges ; TRUST_PROXY n’est utilisable que derrière un proxy de confiance maîtrisant les en-têtes. Le rôle applicatif de production n’a besoin ni de privilèges superutilisateur ni de CREATEDB ; l’administrateur prépare PostGIS.

Sauvegarder PostgreSQL et les PDF ensemble, restaurer sur une instance avec PostGIS et vérifier empreintes/rattachements. Fréquence, objectifs de reprise, supervision, volumes et conservation restent à convenir. Aucun hébergement public ou déploiement opérateur n’est effectué.

## 9 Recette, couverture et limites

SC13 à SC16 sont implémentés : CUG/catégories, ajout de lignes, connexion équipée et évolution de débit distante ou avec intervention. SC17 couvre forfait/option simple sur les seules lignes sélectionnées. SC18 reste limité à qualification du seuil et exceptions ; retrait, suspension et résiliation complets sont ultérieurs.

Le socle comprend référentiel/imports, contacts, agenda conjoint, comptes rendus, opportunités, offres versionnées, contrats/avenants et PDF, interventions, contestation avec ticket, incidents, échéances contractuelles, revenus/usages, alertes, observations concurrentielles, contrôle indépendant et carte simple. Les échéances ne constituent pas un moteur complet de renouvellement du parc.

Le rapport Recette_MVP.md distingue preuves techniques et recette client. Les 43 tests utilisent PostgreSQL/PostGIS. Les règles réelles, intégrations opérateur, remises complexes, signature électronique, géocodage, couches avancées, notifications, charge et appareils pilotes demeurent à confirmer ou à enrichir. Aucun accord client n’est présumé.

## 10 Références et navigation

- [Transactions Django](https://docs.djangoproject.com/en/5.2/topics/db/transactions/) : transactions des services métier.
- [Colonnes générées PostgreSQL 16](https://www.postgresql.org/docs/16/ddl-generated-columns.html) : représentation géographique recalculée côté base.
- [PostGIS ST_DWithin](https://postgis.net/documentation/tips/st-dwithin/) : proximité et index spatial.
- [Flask et Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/) : serveur WSGI Python et Windows.
- [Déploiement Django](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) : passage de local à exploité.
- [Leaflet 1.9.4](https://leafletjs.com/reference-1.9.4.html) : carte et couche locale.
- [Recette](Recette_MVP.md), [spécification cible](Specifications_force_de_vente_B2B_Telco.md), [backlog](Backlog.md), [registres](Registres.md), [index](README.md).

Prochaine étape métier : revue du MVP avec utilisateurs et référents, arbitrage des écarts et des règles réelles, puis décision de pilote.
