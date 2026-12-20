/* Spot Nutrition Hussigny — serveur de réservation (Node.js, sans dépendance)
   Lancer :  ADMIN_PASSWORD=monmotdepasse node server.js   puis ouvrir http://localhost:3000 */
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const core = require('./public/core.js');
const mailer = require('./mailer.js');
const gcal = require('./gcal.js');

const PORT = Number(process.env.PORT) || 3000;
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'SpotHussigny2026';
const DATA_DIR = process.env.DATA_DIR || path.join(__dirname, 'data');
const DB_FILE = path.join(DATA_DIR, 'db.json');
const PUBLIC = path.join(__dirname, 'public');
const PHOTOS = path.join(DATA_DIR, 'photos');

fs.mkdirSync(PHOTOS, { recursive: true });
let db = { config: core.DEFAULT_CONFIG, rdvs: [], photos: [] };
try { db = Object.assign(db, JSON.parse(fs.readFileSync(DB_FILE, 'utf8'))); } catch (_) {}
const save = () => {
  const tmp = DB_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(db, null, 2));
  fs.renameSync(tmp, DB_FILE);
};
db.config = core.normaliser(db.config);
if (!Array.isArray(db.photos)) db.photos = [];
if (!db.agendaToken) { db.agendaToken = crypto.randomBytes(20).toString('hex'); save(); }
if (!process.env.ADMIN_PASSWORD) console.warn('⚠ Mot de passe gérant par défaut (SpotHussigny2026) : définissez ADMIN_PASSWORD.');

const tokens = new Map(); // token -> expiration
const isAdmin = req => {
  const t = (req.headers.authorization || '').replace('Bearer ', '');
  const exp = tokens.get(t);
  return exp && exp > Date.now();
};

const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.webmanifest': 'application/manifest+json' };
const send = (res, code, obj) => { res.writeHead(code, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(JSON.stringify(obj)); };
const body = req => new Promise((ok, ko) => {
  let s = ''; req.on('data', c => { s += c; if (s.length > 1e5) req.destroy(); });
  req.on('end', () => { try { ok(s ? JSON.parse(s) : {}); } catch (e) { ko(e); } });
});
// Photos du diaporama (image brute envoyée par l'espace gérant, déjà réduite dans le navigateur)
const IMG = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' };
const brut = (req, max) => new Promise((ok, ko) => {
  const parts = []; let n = 0;
  req.on('data', c => { n += c.length; if (n > max) { ko(new Error('trop gros')); req.destroy(); } else parts.push(c); });
  req.on('end', () => ok(Buffer.concat(parts))); req.on('error', ko);
});
const publicConfig = () => Object.assign({}, db.config, { photos: db.photos.map(f => 'photos/' + f) });
const today = () => core.localISO(new Date());
const liensAgenda = req => {
  const base = baseUrl(req) + '/agenda/' + db.agendaToken;
  return { flux: base + '.ics', fluxCoachs: (db.config.coachs || []).map(c => ({ nom: c.nom, url: base + '/' + c.id + '.ics' })) };
};
const publicRdv = r => ({ ref: r.ref, prestation: r.prestationNom, coach: r.coachNom || '', date: r.date, heure: r.heure, duree: r.duree, statut: r.statut, prenom: r.prenom, email: r.email || '' });
// Envoi en arrière-plan : la réservation ne dépend jamais de l'e-mail ; le résultat est noté sur le rendez-vous
const noterMail = (r, champ, envoi) => envoi.then(st => { const x = db.rdvs.find(y => y.id === r.id); if (x) { x[champ] = st; save(); } }).catch(() => {});
// Google Agenda : même principe, en arrière-plan
const versAgenda = r => noterMail(r, 'gcal', gcal.ajouter(r));
const horsAgenda = r => { const p = gcal.retirer(r); if (db.rdvs.some(x => x.id === r.id)) noterMail(r, 'gcal', p.then(st => st === 'ok' ? 'retire' : st)); };
const baseUrl = req => (req.headers['x-forwarded-proto'] || 'http').split(',')[0] + '://' + req.headers.host;

function creerRdv(input, parAdmin) {
  const out = core.preparer(db.config, db.rdvs, input, parAdmin);
  if (!out.rdv) return out;
  const r = Object.assign({ id: crypto.randomUUID(), ref: core.nouvelleRef() }, out.rdv);
  db.rdvs.push(r); save();
  return { code: 201, rdv: r };
}


async function api(req, res, url) {
  const m = req.method, p = url.pathname;
  if (m === 'GET' && p === '/api/config') return send(res, 200, publicConfig());
  if (m === 'GET' && p === '/api/creneaux') {
    const date = url.searchParams.get('date') || '';
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || date < today()) return send(res, 200, []);
    return send(res, 200, core.creneauxDetail(db.config, db.rdvs, date, url.searchParams.get('prestation'), url.searchParams.get('coach')));
  }
  if (m === 'POST' && p === '/api/rdv') {
    const out = creerRdv(await body(req), false);
    if (!out.rdv) return send(res, out.code, { errors: out.err });
    noterMail(out.rdv, 'mailConfirmation', mailer.confirmation(out.rdv, db.config.centre));
    mailer.alerteClub(out.rdv, db.config.centre).catch(() => {});
    versAgenda(out.rdv);
    return send(res, 201, publicRdv(out.rdv));
  }
  if (m === 'POST' && p === '/api/admin/login') {
    const b = await body(req);
    const a = Buffer.from(String(b.password || '')), e = Buffer.from(ADMIN_PASSWORD);
    if (a.length !== e.length || !crypto.timingSafeEqual(a, e)) { await new Promise(r => setTimeout(r, 600)); return send(res, 401, { error: 'Mot de passe incorrect.' }); }
    const t = crypto.randomBytes(24).toString('hex'); tokens.set(t, Date.now() + 12 * 3600e3);
    return send(res, 200, { token: t });
  }
  if (p.startsWith('/api/admin/')) {
    if (!isAdmin(req)) return send(res, 401, { error: 'Session expirée, reconnectez-vous.' });
    if (m === 'GET' && p === '/api/admin/rdv') return send(res, 200, db.rdvs);
    if (m === 'POST' && p === '/api/admin/rdv') {
      const out = creerRdv(await body(req), true);
      if (out.rdv && out.rdv.email) noterMail(out.rdv, 'mailConfirmation', mailer.confirmation(out.rdv, db.config.centre));
      if (out.rdv) versAgenda(out.rdv);
      return out.rdv ? send(res, 201, out.rdv) : send(res, out.code, { errors: out.err });
    }
    const mc = p.match(/^\/api\/admin\/rdv\/([\w-]+)\/(annuler|retablir|supprimer)$/);
    if (m === 'POST' && mc) {
      const r = db.rdvs.find(x => x.id === mc[1]);
      if (!r) return send(res, 404, { error: 'Rendez-vous introuvable.' });
      if (mc[2] === 'annuler' && r.statut !== 'annule') {
        r.statut = 'annule'; r.annulePar = 'gerant'; r.annuleLe = new Date().toISOString();
        if (r.email && r.date >= today()) noterMail(r, 'mailAnnulation', mailer.annulation(r, db.config.centre));
        horsAgenda(r);
      }
      if (mc[2] === 'retablir') {
        if (!core.retablissable(db.config, db.rdvs, r)) return send(res, 409, { error: 'Le créneau a été repris entre-temps.' });
        r.statut = 'confirme'; delete r.annulePar; delete r.annuleLe;
        versAgenda(r);
      }
      if (mc[2] === 'supprimer') { db.rdvs = db.rdvs.filter(x => x.id !== r.id); if (r.statut !== 'annule') horsAgenda(r); }
      save(); return send(res, 200, { ok: true });
    }
    if (m === 'GET' && p === '/api/admin/mail') return send(res, 200, mailer.etat());
    if (m === 'POST' && p === '/api/admin/mail/test') { const b = await body(req); return send(res, 200, await mailer.test(String(b.to || '').trim(), db.config.centre)); }
    if (m === 'GET' && p === '/api/admin/agenda') return send(res, 200, Object.assign(gcal.etat(), liensAgenda(req)));
    if (m === 'POST' && p === '/api/admin/agenda/sync') { const out = await gcal.toutSynchroniser(db.rdvs, today()); save(); return send(res, 200, out); }
    if (m === 'POST' && p === '/api/admin/agenda/nouveau-lien') { db.agendaToken = crypto.randomBytes(20).toString('hex'); save(); return send(res, 200, liensAgenda(req)); }
    if (m === 'POST' && p === '/api/admin/photos') {
      const ext = IMG[(req.headers['content-type'] || '').split(';')[0]];
      if (!ext) return send(res, 400, { error: 'Format non accepté : choisissez une photo JPG, PNG ou WebP.' });
      if (db.photos.length >= 12) return send(res, 400, { error: 'Maximum 12 photos : supprimez-en une avant d’en ajouter.' });
      let buf; try { buf = await brut(req, 6e6); } catch (_) { return send(res, 413, { error: 'Photo trop lourde (6 Mo maximum).' }); }
      const f = crypto.randomBytes(10).toString('hex') + '.' + ext;
      fs.writeFileSync(path.join(PHOTOS, f), buf); db.photos.push(f); save();
      return send(res, 201, publicConfig().photos);
    }
    const mp = p.match(/^\/api\/admin\/photos\/([0-9a-f]{20}\.(?:jpg|png|webp))(?:\/(monter|descendre))?$/);
    if (mp && (m === 'DELETE' || m === 'POST')) {
      const i = db.photos.indexOf(mp[1]); if (i < 0) return send(res, 404, { error: 'Photo introuvable.' });
      if (m === 'DELETE') { db.photos.splice(i, 1); try { fs.unlinkSync(path.join(PHOTOS, mp[1])); } catch (_) {} }
      else { const j = mp[2] === 'monter' ? i - 1 : i + 1; if (j >= 0 && j < db.photos.length) [db.photos[i], db.photos[j]] = [db.photos[j], db.photos[i]]; }
      save(); return send(res, 200, publicConfig().photos);
    }
    if (m === 'PUT' && p === '/api/admin/config') {
      const b = await body(req);
      if (!Array.isArray(b.prestations) || !b.prestations.length || !b.horaires || !b.centre) return send(res, 400, { error: 'Réglages incomplets.' });
      delete b.photos;
      db.config = core.normaliser(Object.assign({}, db.config, b)); save();
      return send(res, 200, publicConfig());
    }
  }
  send(res, 404, { error: 'Introuvable' });
}

http.createServer(async (req, res) => {
  let url;
  try { url = new URL('http://x' + (req.url.startsWith('/') ? req.url : '/' + req.url)); }
  catch (_) { res.writeHead(400); return res.end('Adresse invalide'); }
  try {
    if (url.pathname.startsWith('/api/')) return await api(req, res, url);
    const ph = url.pathname.match(/^\/photos\/([0-9a-f]{20}\.(jpg|png|webp))$/);
    if (ph) {
      const f = path.join(PHOTOS, ph[1]);
      if (!db.photos.includes(ph[1]) || !fs.existsSync(f)) { res.writeHead(404); return res.end('Introuvable'); }
      res.writeHead(200, { 'Content-Type': { jpg: 'image/jpeg', png: 'image/png', webp: 'image/webp' }[ph[2]], 'Cache-Control': 'public, max-age=31536000, immutable' });
      return fs.createReadStream(f).pipe(res);
    }
    // Abonnement Google Agenda : /agenda/<jeton>.ics (tout) ou /agenda/<jeton>/<coach>.ics (un seul coach)
    const fa = url.pathname.match(/^\/agenda\/([0-9a-f]{40})(?:\/([a-z0-9-]{1,40}))?\.ics$/);
    if (fa) {
      const a = Buffer.from(fa[1]), e = Buffer.from(db.agendaToken);
      if (a.length !== e.length || !crypto.timingSafeEqual(a, e)) { res.writeHead(404); return res.end('Introuvable'); }
      const depuis = core.localISO(new Date(Date.now() - 60 * 864e5));
      res.writeHead(200, { 'Content-Type': 'text/calendar; charset=utf-8', 'Cache-Control': 'no-store' });
      const coach = fa[2] ? (db.config.coachs || []).find(c => c.id === fa[2]) : null;
      if (fa[2] && !coach) { res.writeHead(404); return res.end('Introuvable'); }
      return res.end(gcal.flux(db.rdvs, db.config.centre, depuis, coach));
    }
    let f = url.pathname === '/' ? '/index.html' : url.pathname === '/gerant' ? '/admin.html' : url.pathname;
    f = path.normalize(path.join(PUBLIC, decodeURIComponent(f)));
    if (!f.startsWith(PUBLIC) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('Page introuvable'); }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  } catch (e) { send(res, 400, { error: 'Requête invalide' }); }
}).listen(PORT, () => console.log(`Spot Nutrition : http://localhost:${PORT}  (espace gérant : /gerant)` + (mailer.actif() ? '' : '\n⚠ E-mails désactivés : définissez BREVO_API_KEY et MAIL_FROM.') + (gcal.actif() ? '\n✓ Synchro Google Agenda active' : '')));
