/* Spot Nutrition Hussigny — serveur de réservation (Node.js, sans dépendance)
   Lancer :  ADMIN_PASSWORD=monmotdepasse node server.js   puis ouvrir http://localhost:3000 */
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const core = require('./public/core.js');

const PORT = Number(process.env.PORT) || 3000;
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'SpotHussigny2026';
const DATA_DIR = process.env.DATA_DIR || path.join(__dirname, 'data');
const DB_FILE = path.join(DATA_DIR, 'db.json');
const PUBLIC = path.join(__dirname, 'public');

fs.mkdirSync(DATA_DIR, { recursive: true });
let db = { config: core.DEFAULT_CONFIG, rdvs: [] };
try { db = Object.assign(db, JSON.parse(fs.readFileSync(DB_FILE, 'utf8'))); } catch (_) {}
const save = () => {
  const tmp = DB_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(db, null, 2));
  fs.renameSync(tmp, DB_FILE);
};
db.config = core.normaliser(db.config);
if (!process.env.ADMIN_PASSWORD) console.warn('⚠ Mot de passe gérant par défaut (SpotHussigny2026) : définissez ADMIN_PASSWORD.');

const tokens = new Map(); // token -> expiration
const isAdmin = req => {
  const t = (req.headers.authorization || '').replace('Bearer ', '');
  const exp = tokens.get(t);
  return exp && exp > Date.now();
};

const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon' };
const send = (res, code, obj) => { res.writeHead(code, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(JSON.stringify(obj)); };
const body = req => new Promise((ok, ko) => {
  let s = ''; req.on('data', c => { s += c; if (s.length > 1e5) req.destroy(); });
  req.on('end', () => { try { ok(s ? JSON.parse(s) : {}); } catch (e) { ko(e); } });
});
const today = () => core.localISO(new Date());
const publicRdv = r => ({ ref: r.ref, prestation: r.prestationNom, coach: r.coachNom || '', date: r.date, heure: r.heure, duree: r.duree, statut: r.statut, prenom: r.prenom });

function creerRdv(input, parAdmin) {
  const cfg = db.config;
  const p = cfg.prestations.find(x => x.id === input.prestationId);
  if (!p) return { code: 400, err: { prestationId: 'Choisissez une prestation.' } };
  const coach = (cfg.coachs || []).find(c => c.id === input.coach);
  if (!coach) return { code: 400, err: { coach: 'Choisissez avec qui vous souhaitez prendre rendez-vous.' } };
  const date = String(input.date || ''), heure = String(input.heure || '');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !/^\d{2}:\d{2}$/.test(heure)) return { code: 400, err: { heure: 'Choisissez une date et un horaire.' } };
  const v = core.validerClient(input);
  if (parAdmin) { delete v.errors.email; delete v.errors.civilite; delete v.errors.telephone; }
  if (Object.keys(v.errors).length) return { code: 400, err: v.errors };
  const duree = parAdmin && Number(input.duree) > 0 ? Number(input.duree) : p.duree;
  if (parAdmin) {
    if (!input.forcer && core.chevauche(db.rdvs, date, core.toMin(heure), duree, null, coach.id)) return { code: 409, err: { heure: 'Ce créneau chevauche un autre rendez-vous.' } };
  } else if (!core.creneaux(cfg, db.rdvs, date, p.id, coach.id).includes(heure)) {
    return { code: 409, err: { heure: "Ce créneau vient d'être pris ou n'est plus disponible. Choisissez-en un autre." } };
  }
  const r = Object.assign({
    id: crypto.randomUUID(), ref: core.nouvelleRef(), prestationId: p.id, prestationNom: p.nom, coach: coach.id, coachNom: coach.nom,
    date, heure, duree, statut: 'confirme', source: parAdmin ? 'gerant' : 'en ligne', creeLe: new Date().toISOString()
  }, v.fields);
  db.rdvs.push(r); save();
  return { code: 201, rdv: r };
}

const chiffres = v => String(v || '').replace(/\D/g, '').slice(-9);
const trouver = (ref, tel) => chiffres(tel).length === 9 && db.rdvs.find(r => r.ref === String(ref || '').trim().toUpperCase() && chiffres(r.telephone) === chiffres(tel));

async function api(req, res, url) {
  const m = req.method, p = url.pathname;
  if (m === 'GET' && p === '/api/config') return send(res, 200, db.config);
  if (m === 'GET' && p === '/api/creneaux') {
    const date = url.searchParams.get('date') || '';
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || date < today()) return send(res, 200, []);
    return send(res, 200, core.creneaux(db.config, db.rdvs, date, url.searchParams.get('prestation'), url.searchParams.get('coach')));
  }
  if (m === 'POST' && p === '/api/rdv') {
    const out = creerRdv(await body(req), false);
    return out.rdv ? send(res, 201, publicRdv(out.rdv)) : send(res, out.code, { errors: out.err });
  }
  if (m === 'POST' && p === '/api/rdv/chercher') {
    const b = await body(req); const r = trouver(b.ref, b.telephone);
    return r ? send(res, 200, publicRdv(r)) : send(res, 404, { error: 'Aucun rendez-vous ne correspond à ce numéro de réservation et ce téléphone.' });
  }
  if (m === 'POST' && p === '/api/rdv/annuler') {
    const b = await body(req); const r = trouver(b.ref, b.telephone);
    if (!r) return send(res, 404, { error: 'Aucun rendez-vous ne correspond à ce numéro de réservation et ce téléphone.' });
    if (r.statut !== 'annule') { r.statut = 'annule'; r.annulePar = 'client'; r.annuleLe = new Date().toISOString(); save(); }
    return send(res, 200, publicRdv(r));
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
      return out.rdv ? send(res, 201, out.rdv) : send(res, out.code, { errors: out.err });
    }
    const mc = p.match(/^\/api\/admin\/rdv\/([\w-]+)\/(annuler|retablir|supprimer)$/);
    if (m === 'POST' && mc) {
      const r = db.rdvs.find(x => x.id === mc[1]);
      if (!r) return send(res, 404, { error: 'Rendez-vous introuvable.' });
      if (mc[2] === 'annuler') { r.statut = 'annule'; r.annulePar = 'gerant'; r.annuleLe = new Date().toISOString(); }
      if (mc[2] === 'retablir') {
        if (core.chevauche(db.rdvs, r.date, core.toMin(r.heure), r.duree, r.id, r.coach)) return send(res, 409, { error: 'Le créneau a été repris entre-temps.' });
        r.statut = 'confirme'; delete r.annulePar; delete r.annuleLe;
      }
      if (mc[2] === 'supprimer') db.rdvs = db.rdvs.filter(x => x.id !== r.id);
      save(); return send(res, 200, { ok: true });
    }
    if (m === 'PUT' && p === '/api/admin/config') {
      const b = await body(req);
      if (!Array.isArray(b.prestations) || !b.prestations.length || !b.horaires || !b.centre) return send(res, 400, { error: 'Réglages incomplets.' });
      db.config = core.normaliser(Object.assign({}, db.config, b)); save();
      return send(res, 200, db.config);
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
    let f = url.pathname === '/' ? '/index.html' : url.pathname === '/gerant' ? '/admin.html' : url.pathname;
    f = path.normalize(path.join(PUBLIC, decodeURIComponent(f)));
    if (!f.startsWith(PUBLIC) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('Page introuvable'); }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  } catch (e) { send(res, 400, { error: 'Requête invalide' }); }
}).listen(PORT, () => console.log(`Spot Nutrition : http://localhost:${PORT}  (espace gérant : /gerant)`));
