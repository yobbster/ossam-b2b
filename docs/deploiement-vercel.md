# Déploiement Vercel du prototype

Déploiement vérifié le 15 décembre 2026. Les deux interfaces restent des applications Python distinctes.

## Projets

- `ossam-b2b` : racine du dépôt, Django, entrée `config.wsgi:application`.
- `ossam-b2b-terrain` : dossier `field_app`, Flask, entrée `app:app`.
- Les deux projets sont reliés à `yobbster/ossam-b2b`, branche de production `main`.

Les fichiers pyproject.toml et vercel.json déclarent les frameworks et les entrées. Vercel collecte les fichiers statiques Django ; le build terrain copie sa coque publique et ses statiques dans public/. Les données privées, dossiers de travail, base locale, secrets et documents de cadrage ne sont pas inclus dans les fichiers déployés.

## Base dédiée et documents

La ressource Neon `ossam-b2b-db`, sur l’offre gratuite, est dédiée à ce prototype. PostGIS est activé par la migration. DATABASE_URL fournit une connexion TLS ; les curseurs serveur sont désactivés pour le pool et les connexions ne sont pas conservées entre invocations. Le build utilise la connexion non mutualisée pour les migrations et un verrou de schéma afin de sérialiser les builds.

Les PDF privés du MVP sont stockés dans PostgreSQL avec une limite de 3 Mo sur Vercel. Ils restent servis uniquement par les téléchargements Django authentifiés. Le système ne dépend pas du disque temporaire d’une fonction. Le stockage local de 10 Mo reste disponible pour l’exécution sur poste ; les fichiers locaux existants ne sont pas migrés automatiquement vers le cloud.

## Configuration

Central : DATABASE_URL, SECRET_KEY générée, DEBUG=0, DEMO_MODE=1 pour ce démonstrateur fictif, ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS, CENTRAL_APP_URL, FIELD_APP_URL, TRUST_PROXY=1.

Terrain : BACKEND_URL doit pointer vers le domaine HTTPS du central. La session reste gérée dans Django ; les cookies et jetons CSRF sont relayés par Flask. Le stockage hors connexion reste séparé par utilisateur et exige une première connexion en ligne.

Les variables et accès ne doivent jamais être inscrits dans Git. Les fichiers de configuration du poste, métadonnées Vercel et accès générés sont ignorés. Une prévisualisation doit disposer de sa propre base et de ses secrets ; les variables de la base de démonstration ne sont reliées qu’à la production de ces projets, sans accès automatique par les prévisualisations.

## Initialisation et mises à jour

Le build applique les migrations mais ne crée aucun utilisateur et ne recharge jamais les données de démonstration. L’initialisation fictive est une commande séparée, exécutée une seule fois sur une base vide, avec un fichier de sortie privé distinct pour ses mots de passe aléatoires. Elle refuse d’écraser une base contenant déjà des utilisateurs ou comptes.

Une mise à jour de main déclenche les builds des deux projets. La préparation de schéma est additive dans cette version (table des justificatifs privés). Pour une future migration incompatible, prévoir une évolution du schéma compatible avec la version encore en ligne et une validation avant bascule.

Vérifier après chaque mise à jour : santé du central `/health/ready/`, connexion, accès au portefeuille, carte PostGIS, session terrain, synchronisation, puis dépôt et téléchargement d’un PDF privé. Sauvegarder la base hébergée avec PostGIS et les justificatifs avant toute opération risquée.

## Vérifications de cette préparation

49 tests locaux passent sur PostgreSQL/PostGIS : parcours CUG, ajouts et débit, idempotence et confirmations concurrentes, droits, imports, synchronisation, URL PostgreSQL/TLS, persistance des PDF et limite de taille.

Les deux déploiements de production ont atteint READY. Les contrôles HTTPS ont vérifié : santé du central, fichiers statiques et service worker, connexion authentifiée au tableau de bord, recherche géographique à 1 000 m, dépôt/téléchargement d’un PDF privé, refus de ce PDF à un visiteur anonyme, connexion Flask/Django avec CSRF, chargement de quatre visites et répétition du même compte rendu sans doublon. Les URL stables sont indiquées dans le README. Les règles et données opérateur réelles restent à valider ; aucune activation réelle n’est effectuée.

Références : [Django sur Vercel](https://vercel.com/docs/frameworks/full-stack/django), [Flask sur Vercel](https://vercel.com/docs/frameworks/backend/flask), [PostGIS sur Neon](https://neon.com/docs/extensions/postgis).
