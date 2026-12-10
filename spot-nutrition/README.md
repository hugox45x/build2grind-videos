# Spot Nutrition Hussigny — site + prise de rendez-vous

Deux interfaces :

| Pour qui | Adresse | Ce qu'on y fait |
|---|---|---|
| Les clients | `/` | Découvrir le centre et les prestations, choisir son coach (Tony ou Catarina), réserver un créneau (femme/homme, prénom, nom, téléphone, e-mail facultatif, objectif), retrouver ou annuler son rendez-vous avec son numéro `SN-XXXXXX` + son téléphone. Lien Instagram du club |
| Le gérant | `/gerant` (ou `/#gerant`) | Agenda en liste (à venir, aujourd'hui, annulés, passés, par coach), agenda de la semaine en couleurs (une couleur par prestation, clic pour voir/annuler, clic sur un espace libre pour ajouter), recherche, ajout de rendez-vous, annulation / rétablissement / suppression, export CSV, réglages (coordonnées, Instagram, noms des coachs, horaires, jours de fermeture, prestations, tarifs) |

Le petit-déjeuner découverte se réserve en groupe, sans coach : créneaux de 45 min de 6h30 à 11h (6h30, 7h15, 8h00, 8h45, 9h30, 10h15), 5 personnes maximum par créneau (réglable). Chaque coach a son propre agenda : Tony et Catarina peuvent avoir un rendez-vous à la même heure, mais un même coach ne peut jamais avoir deux rendez-vous qui se chevauchent, y compris quand le gérant ajoute un rendez-vous. Les rendez-vous avec un coach commencent à partir de 11h30 (réglable). Les prestations sans tarif affichent « Offert » ; le petit-déjeuner affiche « Tarif sur place ».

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
