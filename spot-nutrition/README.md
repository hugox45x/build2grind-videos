# Spot Nutrition Hussigny — site + prise de rendez-vous

Deux interfaces :

| Pour qui | Adresse | Ce qu'on y fait |
|---|---|---|
| Les clients | `/` | Découvrir le centre et les prestations, réserver un créneau (civilité femme/homme, prénom, nom, téléphone, e-mail, objectif), retrouver ou annuler son rendez-vous avec son numéro `SN-XXXXXX` + e-mail |
| Le gérant | `/gerant` | Agenda (à venir, aujourd'hui, annulés, passés), recherche, ajout de rendez-vous, annulation / rétablissement / suppression, export CSV, réglages (coordonnées, horaires, jours de fermeture, prestations, tarifs) |

Les créneaux se calculent selon les horaires et la durée de chaque prestation : deux rendez-vous ne peuvent pas se chevaucher (le gérant peut forcer).

## Lancer

Node.js 18 ou plus, aucune dépendance à installer.

```bash
cd spot-nutrition
ADMIN_PASSWORD="choisissez-un-mot-de-passe" node server.js
# site : http://localhost:3000   gérant : http://localhost:3000/gerant
```

Variables : `PORT` (3000 par défaut), `ADMIN_PASSWORD` (**à définir**, sinon `spot2026`), `DATA_DIR` (dossier où est enregistré `db.json`).

## Mettre en ligne

N'importe quel hébergeur Node.js avec un disque persistant convient (Render, Railway, Fly.io, un VPS…) :
1. Commande de démarrage : `node server.js` (dossier `spot-nutrition`).
2. Définir `ADMIN_PASSWORD`, et `DATA_DIR` vers le disque persistant.
3. Sauvegarder régulièrement `db.json` (il contient les données clients).

Sans serveur (fichiers ouverts tels quels), les pages passent en **mode démonstration** : tout reste dans le navigateur, mot de passe gérant `demo`.

## À vérifier avant ouverture

- Horaires : seuls mercredi et jeudi 8h30–18h00 apparaissent dans les annuaires publics ; les autres jours sont des valeurs par défaut à corriger dans *Réglages*.
- Prestations, descriptions et tarifs : proposés comme point de départ, à ajuster dans *Réglages*.
- Pas d'envoi automatique d'e-mail/SMS de confirmation pour l'instant.
- Ajouter une page mentions légales / RGPD (données clients collectées).
