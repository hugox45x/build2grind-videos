# Spot Nutrition Hussigny — site + prise de rendez-vous

Deux interfaces :

| Pour qui | Adresse | Ce qu'on y fait |
|---|---|---|
| Les clients | `/` | Découvrir le centre et les prestations, choisir son coach (Tony ou Catarina), réserver un créneau (femme/homme, prénom, nom, téléphone, e-mail facultatif, objectif), retrouver ou annuler son rendez-vous avec son numéro `SN-XXXXXX` + son téléphone. Liens Instagram et Facebook du club |
| Le gérant | `/gerant` (ou `/#gerant`) | Agenda en liste (à venir, aujourd'hui, annulés, passés, par coach), agenda de la semaine en couleurs (une couleur par prestation, clic pour voir/annuler, clic sur un espace libre pour ajouter), recherche, ajout de rendez-vous, annulation / rétablissement / suppression, export CSV, réglages (coordonnées, Instagram, noms des coachs, horaires, jours de fermeture, prestations, tarifs) |

Horaires des rendez-vous : 7h00-17h00 (mardi 18h00, samedi 15h00, vendredi sans rendez-vous de 9h à 12h), pas de rendez-vous le dimanche. Tony suit ces horaires ; Catarina a les siens : lundi 7h-12h, mardi 7h-19h, mercredi 15h-17h, jeudi 7h-17h, vendredi 7h-9h et 12h-17h, samedi 7h-15h (modifiable dans Réglages › Horaires de chaque coach). Le club est ouvert sans rendez-vous de 6h à 11h du lundi au vendredi et de 8h à 12h le samedi : ces horaires sont affichés mais ne limitent pas les rendez-vous. Les rendez-vous durent 45 min. Le petit-déjeuner découverte (avec premier bilan bien-être) se réserve avec un coach, de 7h00 à 11h00 (7h00, 7h45, 8h30, 9h15, 10h00), « Tarif sur place ». Pressothérapie : 45 min, 45 €, une seule machine : une seule personne à la fois, tous coachs confondus. Séances de sport découverte à heure fixe (lundi 18h Step, 19h30 Cardio + renforcement ; mercredi 18h Musculation, 19h30 Cardio HIIT ; jeudi 19h30 Step ; vendredi 10h Renforcement musculaire, 19h30 Cardio) : 1 heure, séance collective normale avec au maximum 2 personnes en découverte par séance, 7,50 €, shaker offert en fin de séance, sans choix du coach. Chaque coach a son propre agenda : Tony et Catarina peuvent avoir un rendez-vous à la même heure, mais un même coach ne peut jamais avoir deux rendez-vous qui se chevauchent, y compris quand le gérant ajoute un rendez-vous. Les prestations sans tarif affichent « Offert ».

## Lancer

Node.js 18 ou plus, aucune dépendance à installer.

```bash
cd spot-nutrition
ADMIN_PASSWORD="choisissez-un-mot-de-passe" node server.js
# site : http://localhost:3000   gérant : http://localhost:3000/gerant
```

Variables : `PORT` (3000 par défaut), `ADMIN_PASSWORD` (**à définir**, sinon `SpotHussigny2026`), `DATA_DIR` (dossier où est enregistré `db.json`).

## Mettre en ligne

N'importe quel hébergeur Node.js avec un disque persistant convient (Render, Railway, Fly.io, un VPS…) :
1. Commande de démarrage : `node server.js` (dossier `spot-nutrition`).
2. Définir `ADMIN_PASSWORD`, et `DATA_DIR` vers le disque persistant.
3. Sauvegarder régulièrement `db.json` (il contient les données clients).

Sans serveur (fichiers ouverts tels quels), les pages passent en **mode démonstration** : tout reste dans le navigateur, mot de passe gérant `SpotHussigny2026`.

## À vérifier avant ouverture

- Horaires : seuls mercredi et jeudi 8h30–18h00 apparaissent dans les annuaires publics ; les autres jours sont des valeurs par défaut à corriger dans *Réglages*.
- Prestations, descriptions et tarifs : proposés comme point de départ, à ajuster dans *Réglages*.
- Logo : remplacer le logo dessiné par la photo de profil Instagram (à fournir).
- Pas d'envoi automatique d'e-mail/SMS de confirmation pour l'instant.
- Ajouter une page mentions légales / RGPD (données clients collectées).
