# Thème OSSAM B2B

Le central Django et le terrain Flask partagent le vocabulaire visuel du projet OSSAM Event : bleu nuit `#10121e`, panneaux `#1a1d2c`, or `#e8bb79`, monogramme O dans un cadre asymétrique. Référence : [styles OSSAM Event](https://github.com/yobbster/ossam-event-demo/blob/main/static/styles.css). Il s’agit d’une adaptation de cette référence existante, sans charte graphique officielle supplémentaire.

Les titres d’accueil utilisent Georgia ; les données, tableaux et formulaires utilisent Segoe UI ou la police système. Aucune police, bibliothèque ou image distante n’est nécessaire au thème. Les icônes sont des SVG locaux. Les états restent identifiés par leur libellé et leur couleur : vert pour une confirmation, ambre pour une attente, rose pour un échec.

Le central dispose d’une navigation latérale repliée sur smartphone et de tableaux défilants. Le terrain conserve un format de présentation de 540 px maximum sur ordinateur, avec une navigation inférieure et des champs de 16 px sur mobile.

Les identifiants des formulaires et la base IndexedDB historique sont conservés. La version du cache public du service worker est renouvelée ; seuls les anciens caches publics de cette application sont supprimés. Les API, identifiants et dossiers privés ne sont pas mis en cache par le service worker. Les brouillons existants restent dans IndexedDB.
