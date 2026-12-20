/* Spot Nutrition — synchronisation avec Google Agenda (sans dépendance)
   1) Synchro instantanée (recommandée) : un « compte de service » Google écrit directement dans l'agenda du gérant.
      Variables Render : GOOGLE_SERVICE_ACCOUNT (contenu du fichier JSON de la clé) et GOOGLE_CALENDAR_ID (adresse Gmail de l'agenda).
   2) Abonnement (.ics) : lien secret à ajouter dans Google Agenda (« À partir de l'URL ») ; Google le relit toutes les quelques heures. */
const crypto = require('crypto');

let SA = null, erreurConfig = '';
try {
  const brut = String(process.env.GOOGLE_SERVICE_ACCOUNT || '').trim();
  if (brut) {
    SA = JSON.parse(brut.startsWith('{') ? brut : Buffer.from(brut, 'base64').toString('utf8'));
    SA.private_key = String(SA.private_key || '').replace(/\\n/g, '\n');
    if (!SA.client_email || !SA.private_key.includes('PRIVATE KEY')) { erreurConfig = 'GOOGLE_SERVICE_ACCOUNT ne contient pas de clé valide (client_email / private_key manquants). Collez tout le contenu du fichier JSON téléchargé.'; SA = null; }
  }
} catch (_) { erreurConfig = 'GOOGLE_SERVICE_ACCOUNT n’est pas un JSON valide : collez tout le contenu du fichier .json, de la première { à la dernière }.'; SA = null; }
const CAL = String(process.env.GOOGLE_CALENDAR_ID || '').trim();
const API = process.env.GOOGLE_API_URL || 'https://www.googleapis.com';
const TOKEN_URL = process.env.GOOGLE_TOKEN_URL || 'https://oauth2.googleapis.com/token';
const actif = () => !!(SA && CAL);
let derniereErreur = '';

// ——— Horaires ———
const pad = n => String(n).padStart(2, '0');
function fin(r) {
  const [h, m] = r.heure.split(':').map(Number); const t = Math.min(h * 60 + m + Number(r.duree || 0), 23 * 60 + 59);
  return pad(Math.floor(t / 60)) + ':' + pad(t % 60);
}
const titre = r => `${r.prestationNom} – ${r.prenom} ${r.nom}`.trim() + (r.coachNom ? ` (${r.coachNom})` : '');
const details = r => [
  r.coachNom ? 'Coach : ' + r.coachNom : '',
  [r.civilite, r.prenom, r.nom].filter(Boolean).join(' '),
  r.telephone ? 'Tél. : ' + r.telephone : '', r.email ? 'E-mail : ' + r.email : '',
  r.message ? 'Message : « ' + r.message + ' »' : '',
  'Réservation ' + r.ref + (r.source === 'gerant' ? ' (ajoutée par le gérant)' : ' (réservée sur le site)')
].filter(Boolean).join('\n');

// ——— Google Calendar API ———
const b64u = b => Buffer.from(b).toString('base64').replace(/=+$/, '').replace(/\+/g, '-').replace(/\//g, '_');
let jeton = null;
async function token() {
  if (jeton && jeton.exp > Date.now() + 60e3) return jeton.v;
  const now = Math.floor(Date.now() / 1000);
  const entete = b64u(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const corps = b64u(JSON.stringify({ iss: SA.client_email, scope: 'https://www.googleapis.com/auth/calendar.events', aud: SA.token_uri || 'https://oauth2.googleapis.com/token', iat: now, exp: now + 3600 }));
  const sig = crypto.createSign('RSA-SHA256').update(entete + '.' + corps).sign(SA.private_key);
  const res = await fetch(TOKEN_URL, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: entete + '.' + corps + '.' + b64u(sig) }) });
  const j = await res.json().catch(() => ({}));
  if (!res.ok || !j.access_token) throw new Error('Connexion à Google refusée (' + res.status + ') : la clé du compte de service est peut-être supprimée ou incorrecte. ' + (j.error_description || j.error || ''));
  jeton = { v: j.access_token, exp: Date.now() + (j.expires_in || 3600) * 1000 };
  return jeton.v;
}
function expliquer(status, txt) {
  if (status === 404) return 'Agenda introuvable : vérifiez GOOGLE_CALENDAR_ID (votre adresse Gmail) et que l’agenda est bien partagé avec ' + (SA ? SA.client_email : 'le compte de service') + '.';
  if (status === 403) return /api has not been used|disabled/i.test(txt) ? 'L’API Google Calendar n’est pas activée dans votre projet Google Cloud : activez « Google Calendar API ».'
    : 'Accès refusé : partagez votre agenda avec ' + (SA ? SA.client_email : 'le compte de service') + ' avec le droit « Apporter des modifications aux événements ».';
  return 'Erreur Google (' + status + ').';
}
async function appel(methode, chemin, data) {
  const res = await fetch(API + '/calendar/v3/calendars/' + encodeURIComponent(CAL) + '/events' + chemin, {
    method: methode, headers: { Authorization: 'Bearer ' + await token(), 'Content-Type': 'application/json' }, body: data ? JSON.stringify(data) : undefined });
  if (res.ok || (methode === 'DELETE' && (res.status === 404 || res.status === 410))) return res.status === 204 || methode === 'DELETE' ? {} : res.json().catch(() => ({}));
  const txt = await res.text(); const e = new Error(expliquer(res.status, txt) + ' Réponse de Google : ' + txt.slice(0, 300)); e.status = res.status; throw e;
}
const idEvt = r => 'spot' + String(r.id).toLowerCase().replace(/[^0-9a-v]/g, '');
const evenement = r => ({
  id: idEvt(r), status: 'confirmed', summary: titre(r), description: details(r),
  start: { dateTime: `${r.date}T${r.heure}:00`, timeZone: 'Europe/Paris' },
  end: { dateTime: `${r.date}T${fin(r)}:00`, timeZone: 'Europe/Paris' },
  colorId: r.source === 'gerant' ? '5' : '10'
});
// Crée ou met à jour (un rendez-vous rétabli réutilise le même événement)
async function poser(r) {
  try { await appel('POST', '', evenement(r)); }
  catch (e) { if (e.status === 409) await appel('PUT', '/' + idEvt(r), evenement(r)); else throw e; }
}
// Renvoie 'ok' | 'erreur' | 'non-configure' — ne lève jamais d'exception
async function garde(fn) {
  if (!actif()) return 'non-configure';
  try { await fn(); derniereErreur = ''; return 'ok'; }
  catch (e) { derniereErreur = e.message; console.error('Google Agenda :', e.message); return 'erreur'; }
}
const ajouter = r => garde(() => poser(r));
const retirer = r => garde(() => appel('DELETE', '/' + idEvt(r)));
async function toutSynchroniser(rdvs, aujourdhui) {
  if (!actif()) return { ok: false, message: erreurConfig || 'Synchro non activée : ajoutez GOOGLE_SERVICE_ACCOUNT et GOOGLE_CALENDAR_ID sur Render.' };
  const aVenir = rdvs.filter(r => r.statut !== 'annule' && r.date >= aujourdhui);
  try { await appel('GET', '?maxResults=1'); for (const r of aVenir) { await poser(r); r.gcal = 'ok'; } derniereErreur = ''; }
  catch (e) { derniereErreur = e.message; return { ok: false, message: e.message }; }
  return { ok: true, message: aVenir.length ? `${aVenir.length} rendez-vous à venir envoyé${aVenir.length > 1 ? 's' : ''} dans Google Agenda (${CAL}).` : `Connexion à Google Agenda réussie (${CAL}). Aucun rendez-vous à venir pour l’instant : les prochains arriveront automatiquement.` };
}
function etat() { return { actif: actif(), compte: SA ? SA.client_email : '', agenda: CAL, cle: !!SA, erreurConfig, derniereErreur }; }

// ——— Flux d'abonnement .ics ———
function flux(rdvs, c, depuis, coach) {
  const txt = s => String(s).replace(/[\\;,]/g, x => '\\' + x).replace(/\r?\n/g, '\\n');
  const d = (date, h) => date.replace(/-/g, '') + 'T' + h.replace(':', '') + '00';
  const plier = l => { const out = []; let s = l; while (Buffer.byteLength(s) > 74) { let n = 74; while (Buffer.byteLength(s.slice(0, n)) > 74) n--; out.push(s.slice(0, n)); s = ' ' + s.slice(n); } out.push(s); return out.join('\r\n'); };
  const stamp = new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z';
  const lignes = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Spot Nutrition//Agenda gerant//FR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'X-WR-CALNAME:' + txt('RDV ' + c.nom + (coach ? ' – ' + coach.nom : '')), 'X-WR-TIMEZONE:Europe/Paris', 'REFRESH-INTERVAL;VALUE=DURATION:PT1H', 'X-PUBLISHED-TTL:PT1H'];
  for (const r of rdvs) {
    if (r.statut === 'annule' || r.date < depuis || (coach && r.coach !== coach.id)) continue;
    lignes.push('BEGIN:VEVENT', `UID:${r.id}@spot-nutrition`, 'DTSTAMP:' + stamp,
      `DTSTART;TZID=Europe/Paris:${d(r.date, r.heure)}`, `DTEND;TZID=Europe/Paris:${d(r.date, fin(r))}`,
      'SUMMARY:' + txt(titre(r)), 'DESCRIPTION:' + txt(details(r)), 'END:VEVENT');
  }
  lignes.push('END:VCALENDAR');
  return lignes.map(plier).join('\r\n') + '\r\n';
}

module.exports = { actif, etat, ajouter, retirer, toutSynchroniser, flux, idEvt };
