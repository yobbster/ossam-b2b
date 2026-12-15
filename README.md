# OSSAM B2B — MVP Python

Django pour le backend et l’espace central, un serveur Flask séparé pour le terrain web, PostgreSQL et PostGIS. Interface française responsive ; aucune application native Android/iOS. Thème OSSAM bleu nuit et or, commun aux espaces central et terrain. Voir [les choix visuels](docs/theme-ossam.md).

## Démonstrateur en ligne

Déployé et vérifié le 15 décembre 2026 :

- [Espace central Django](https://ossam-b2b-eight.vercel.app/).
- [Terrain web responsive Flask](https://ossam-b2b-terrain.vercel.app/).
- PostgreSQL/PostGIS hébergé sur une base Neon dédiée ; les données restent fictives.
- Les accès de cette installation sont conservés uniquement sur le poste de préparation dans `work/deploy/ACCES_VERCEL.txt`, exclus du dépôt. Ils sont distincts des accès locaux et ne sont jamais publiés dans le README.

49 tests locaux passent et les contrôles HTTPS ont validé connexion, carte, PDF privé et synchronisation idempotente. Voir [la configuration Vercel](docs/deploiement-vercel.md). Les documents d’architecture de novembre décrivent le premier état local ; cette note précise l’adaptation hébergée, dont la conservation des petits PDF en PostgreSQL.

## Lancer sur ce poste

Sur le poste de préparation, les dépendances, la base isolée et le jeu fictif ont été installés localement. Après un clonage du dépôt, suivre d’abord la section « Installation reproductible » : ni les mots de passe, ni la base, ni l’environnement Python ne sont inclus dans Git. Depuis PowerShell :

```powershell
.\scripts\start-local.ps1
```

- Central : [http://127.0.0.1:8000/](http://127.0.0.1:8000/).
- Terrain : [http://127.0.0.1:8001/](http://127.0.0.1:8001/), à présenter en 390 × 844 px ; largeurs de 320, 390 et 768 px contrôlées.
- Accès locaux et mot de passe aléatoire : fichier `work/local/ACCES_DEMO.txt`, généré par `seed_demo` sur chaque installation. Comptes : admin, commercial, adv, tech, qualite, analyste, responsable, support. Ce fichier, les données et secrets sont exclus du dépôt.
- Arrêt : `.\scripts\stop-local.ps1` ; ajouter `-Database` pour arrêter aussi la seule instance PostgreSQL propre au projet.

Les services écoutent sur la boucle locale, sans publication. Le central utilise runserver pour la démonstration ; ce n’est pas un serveur de production. Le terrain utilise Waitress. Les autres bases du poste ne sont ni consultées ni modifiées.

## Montrer les quatre parcours

1. PME Atlas : 12 lignes initiales, deux catégories, un compte, un contrat et un CUG.
2. Ajout de trois lignes : deux confirmées, une échouée avec suite. Le parc contient 14 lignes mobiles.
3. Connexion Agence Sud : 20 Mbit/s confirmés, routeur et installation documentés, date financière inconnue.
4. Évolution : 100 Mbit/s demandés, 20 encore actifs, faisabilité distante dans le jeu fictif. Sous ADV, confirmer l’élément pour appliquer la modification et conserver l’historique.
5. Terrain sous « commercial » : agenda, compte rendu, prochaine action, prospect imprévu et synchronisation. La file locale survit à une indisponibilité du backend.

Le jeu contient cinq entreprises, six sites (un sans position), quinze services confirmés et quatre demandes. Prix en UT, emplacements et preuves sont fictifs. Les nombres évolueront avec l’usage de la démonstration. Aucune commande réelle n’est transmise à un opérateur.

## Installation reproductible

Prérequis : Python 3.13, PostgreSQL 16 et PostGIS 3.4. Installer les paquets :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
```

Pour une nouvelle instance isolée Windows, avec PostgreSQL installé dans C:/Program Files/PostgreSQL/16, exécuter uniquement sur un répertoire neuf :

```powershell
New-Item -ItemType Directory -Force work/local | Out-Null
& 'C:/Program Files/PostgreSQL/16/bin/initdb.exe' -D work/local/pgdata -U b2b_local --auth-local=trust --auth-host=trust --encoding=UTF8 --locale=C
& 'C:/Program Files/PostgreSQL/16/bin/pg_ctl.exe' -D work/local/pgdata -l work/local/postgres.log -o '-h 127.0.0.1 -p 55432' -w start
.\.venv\Scripts\python.exe scripts/bootstrap_local.py
& 'C:/Program Files/PostgreSQL/16/bin/pg_ctl.exe' -D work/local/pgdata reload
```

Le bootstrap génère des mots de passe et passe immédiatement cette instance locale à SCRAM. Il crée une base et un modèle PostGIS de test appartenant au rôle applicatif local. Ne pas rejouer initdb sur le poste déjà configuré. Le droit CREATEDB sert aux tests locaux ; il n’est pas nécessaire en production.

Avec une autre base destinée à ce projet, faire créer PostGIS par l’administrateur, accorder CREATE/USAGE sur le schéma au rôle applicatif, copier .env.example vers .env.local et renseigner la connexion. Pour les tests, un rôle avec CREATEDB et une base modèle contenant PostGIS sont nécessaires ; renseigner PGTEST_TEMPLATE. Ne pas reprendre les secrets locaux en production.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\scripts\start-local.ps1
```

seed_demo exige DEMO_MODE=1 et une base sans utilisateur ni compte. Il refuse tout écrasement. Pour un usage réel, ne pas charger ce jeu fictif.

## Vérification et organisation

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test tracker --noinput
```

Les tests utilisent PostgreSQL/PostGIS, pas SQLite. Code : config/ pour Django ; tracker/ pour données, services transactionnels, formulaires et API ; templates/ et static/ pour l’espace central ; field_app/ pour Flask, le terrain et IndexedDB ; scripts/ pour l’exploitation locale. requirements.lock contient les versions exécutées. media/ contient les PDF privés ; work/local/ les données locales ignorées.

Lire [l’architecture](outputs/Architecture_MVP.md), [la recette et les écarts](outputs/Recette_MVP.md) et [l’index documentaire](outputs/README.md). La spécification v0.2 reste la cible ; le backlog distingue réalisation et recette client. Restent ultérieurs les intégrations opérateur, facturation/provisioning complets, cycle complet de renouvellement/résiliation, remises complexes, migrations massives et couches cartographiques avancées. Le prototype est maintenant déployé sur Vercel pour démonstration ; aucune validation client ni mise en service chez un opérateur n’est présumée.
