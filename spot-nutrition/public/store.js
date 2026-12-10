/* Accès aux données : serveur (/api) si disponible, sinon mode démonstration dans ce navigateur */
window.SpotStore = (function () {
  const C = window.SpotCore;
  let mode = null, token = null;
  try { token = sessionStorage.getItem('spot-token'); } catch (_) {}
  const KEY = 'spot-demo-v1';

  const demoLoad = () => { let d = null; try { d = JSON.parse(localStorage.getItem(KEY)); } catch (_) {} if (!d || !d.config) d = { config: JSON.parse(JSON.stringify(C.DEFAULT_CONFIG)), rdvs: [] }; d.config = C.normaliser(d.config); return d; };
  let demo = null;
  const demoSave = () => { try { localStorage.setItem(KEY, JSON.stringify(demo)); } catch (_) {} };
  const fail = (status, data) => { const e = new Error(data.error || 'Erreur'); e.status = status; e.data = data; throw e; };

  async function detect() {
    if (mode) return mode;
    try {
      const r = await fetch('api/config', { cache: 'no-store' });
      const ok = r.ok && (r.headers.get('content-type') || '').includes('json');
      mode = ok ? 'api' : 'demo';
    } catch (_) { mode = 'demo'; }
    if (mode === 'demo') demo = demoLoad();
    return mode;
  }

  async function call(method, url, data) {
    const h = { 'Content-Type': 'application/json' };
    if (token) h.Authorization = 'Bearer ' + token;
    const r = await fetch(url, { method, headers: h, body: data ? JSON.stringify(data) : undefined });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) fail(r.status, j);
    return j;
  }

  // ---- implémentation démo (même règles que le serveur) ----
  const pub = r => ({ ref: r.ref, prestation: r.prestationNom, coach: r.coachNom || '', date: r.date, heure: r.heure, duree: r.duree, statut: r.statut, prenom: r.prenom });
  function demoCreate(input, admin) {
    const p = demo.config.prestations.find(x => x.id === input.prestationId);
    if (!p) fail(400, { errors: { prestationId: 'Choisissez une prestation.' } });
    const coach = demo.config.coachs.find(c => c.id === input.coach);
    if (!coach) fail(400, { errors: { coach: 'Choisissez avec qui vous souhaitez prendre rendez-vous.' } });
    if (!input.date || !input.heure) fail(400, { errors: { heure: 'Choisissez une date et un horaire.' } });
    const v = C.validerClient(input);
    if (admin) { delete v.errors.email; delete v.errors.civilite; delete v.errors.telephone; }
    if (Object.keys(v.errors).length) fail(400, { errors: v.errors });
    const duree = admin && Number(input.duree) > 0 ? Number(input.duree) : p.duree;
    if (admin ? (!input.forcer && C.chevauche(demo.rdvs, input.date, C.toMin(input.heure), duree, null, coach.id)) : !C.creneaux(demo.config, demo.rdvs, input.date, p.id, coach.id).includes(input.heure))
      fail(409, { errors: { heure: admin ? 'Ce créneau chevauche un autre rendez-vous.' : "Ce créneau n'est plus disponible." } });
    const r = Object.assign({ id: 'd' + Date.now() + Math.random().toString(36).slice(2, 6), ref: C.nouvelleRef(), prestationId: p.id, prestationNom: p.nom, coach: coach.id, coachNom: coach.nom, date: input.date, heure: input.heure, duree, statut: 'confirme', source: admin ? 'gerant' : 'en ligne', creeLe: new Date().toISOString() }, v.fields);
    demo.rdvs.push(r); demoSave(); return r;
  }
  const dig = v => String(v || '').replace(/\D/g, '').slice(-9);
  const demoFind = (ref, tel) => { demo = demoLoad(); return dig(tel).length === 9 && demo.rdvs.find(r => r.ref === String(ref || '').trim().toUpperCase() && dig(r.telephone) === dig(tel)); };

  return {
    detect,
    get mode() { return mode; },
    get connecte() { return !!token; },
    async config() { if ((await detect()) === 'api') return C.normaliser(await call('GET', 'api/config')); demo = demoLoad(); return demo.config; },
    async creneaux(date, prestation, coach) {
      if ((await detect()) === 'api') return call('GET', 'api/creneaux?date=' + encodeURIComponent(date) + '&prestation=' + encodeURIComponent(prestation) + '&coach=' + encodeURIComponent(coach));
      demo = demoLoad();
      return date < C.localISO(new Date()) ? [] : C.creneaux(demo.config, demo.rdvs, date, prestation, coach);
    },
    async reserver(input) { if ((await detect()) === 'api') return call('POST', 'api/rdv', input); demo = demoLoad(); return pub(demoCreate(input, false)); },
    async chercher(ref, telephone) {
      if ((await detect()) === 'api') return call('POST', 'api/rdv/chercher', { ref, telephone });
      const r = demoFind(ref, telephone); if (!r) fail(404, { error: 'Aucun rendez-vous ne correspond à ce numéro de réservation et ce téléphone.' }); return pub(r);
    },
    async annulerClient(ref, telephone) {
      if ((await detect()) === 'api') return call('POST', 'api/rdv/annuler', { ref, telephone });
      const r = demoFind(ref, telephone); if (!r) fail(404, { error: 'Aucun rendez-vous ne correspond à ce numéro de réservation et ce téléphone.' });
      r.statut = 'annule'; r.annulePar = 'client'; demoSave(); return pub(r);
    },
    async login(password) {
      if ((await detect()) === 'api') token = (await call('POST', 'api/admin/login', { password })).token;
      else if (password === 'SpotHussigny2026') token = 'demo'; else fail(401, { error: 'Mot de passe incorrect.' });
      try { sessionStorage.setItem('spot-token', token); } catch (_) {}
    },
    logout() { token = null; try { sessionStorage.removeItem('spot-token'); } catch (_) {} },
    async liste() {
      if ((await detect()) === 'api') return call('GET', 'api/admin/rdv');
      if (!token) fail(401, {}); demo = demoLoad(); return demo.rdvs;
    },
    async ajouter(input) { if ((await detect()) === 'api') return call('POST', 'api/admin/rdv', input); demo = demoLoad(); return demoCreate(input, true); },
    async action(id, act) {
      if ((await detect()) === 'api') return call('POST', 'api/admin/rdv/' + id + '/' + act);
      demo = demoLoad(); const r = demo.rdvs.find(x => x.id === id); if (!r) return;
      if (act === 'annuler') { r.statut = 'annule'; r.annulePar = 'gerant'; }
      if (act === 'retablir') { if (C.chevauche(demo.rdvs, r.date, C.toMin(r.heure), r.duree, r.id, r.coach)) fail(409, { error: 'Le créneau a été repris entre-temps.' }); r.statut = 'confirme'; }
      if (act === 'supprimer') demo.rdvs = demo.rdvs.filter(x => x.id !== id);
      demoSave();
    },
    async enregistrerConfig(cfg) {
      if ((await detect()) === 'api') return call('PUT', 'api/admin/config', cfg);
      demo = demoLoad(); demo.config = C.normaliser(cfg); demoSave(); return demo.config;
    }
  };
})();
