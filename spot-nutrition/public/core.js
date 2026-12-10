/* Logique partagée serveur + navigateur : créneaux, validation, données par défaut */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.SpotCore = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  const JOURS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'];

  const DEFAULT_CONFIG = {
    centre: {
      nom: 'Spot Nutrition Hussigny',
      adresse: '68 rue du Maréchal Foch',
      ville: '54590 Hussigny-Godbrange',
      telephone: '06 75 57 17 50',
      email: '',
      instagram: 'https://www.instagram.com/spotnutritionhussigny/',
      facebook: '',
      intro: "Un espace convivial au cœur d'Hussigny pour reprendre en main votre alimentation, votre énergie et votre forme, avec un accompagnement humain et un suivi régulier."
    },
    coachs: [
      { id: 'tony', nom: 'Tony' },
      { id: 'catarina', nom: 'Catarina' }
    ],
    pasMinutes: 30,
    delaiMinHeures: 2,
    joursMax: 60,
    // Horaires par jour (0 = dimanche). Plusieurs plages possibles : "08:30-12:00,14:00-18:00"
    horaires: {
      '0': '',
      '1': '08:30-18:00',
      '2': '08:30-18:00',
      '3': '08:30-18:00',
      '4': '08:30-18:00',
      '5': '08:30-18:00',
      '6': '09:00-12:00'
    },
    fermetures: [], // dates "AAAA-MM-JJ" où le centre est fermé
    prestations: [
      { id: 'bilan', nom: 'Bilan bien-être', duree: 45, prix: '',
        desc: "On fait le point ensemble : habitudes alimentaires, hydratation, sommeil, activité et objectifs. Vous repartez avec des conseils concrets et un plan d'action clair." },
      { id: 'perte-poids', nom: 'Programme perte de poids', duree: 30, prix: '',
        desc: "Un accompagnement progressif pour perdre du poids sans frustration : rééquilibrage, repas simples, astuces du quotidien et pesée de suivi." },
      { id: 'sport', nom: 'Nutrition sportive & prise de masse', duree: 30, prix: '',
        desc: "Pour les sportifs et ceux qui veulent se muscler : apports en protéines, timing des repas, récupération et énergie à l'entraînement." },
      { id: 'suivi', nom: 'Rendez-vous de suivi', duree: 30, prix: '',
        desc: "Votre point régulier : mesures, ajustements du programme, motivation et réponses à vos questions pour garder le cap." },
      { id: 'decouverte', nom: 'Petit-déjeuner découverte', duree: 30, prix: '',
        desc: "Venez découvrir le Spot autour d'un petit-déjeuner équilibré et repartez avec des idées faciles à refaire chez vous." }
    ]
  };

  const pad = n => String(n).padStart(2, '0');
  const toMin = hhmm => { const [h, m] = hhmm.split(':').map(Number); return h * 60 + m; };
  const toHHMM = min => pad(Math.floor(min / 60)) + ':' + pad(min % 60);
  const localISO = d => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  const parseDate = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };

  function plages(config, dateStr) {
    if ((config.fermetures || []).includes(dateStr)) return [];
    const txt = (config.horaires || {})[String(parseDate(dateStr).getDay())] || '';
    return txt.split(',').map(s => s.trim()).filter(Boolean).map(p => {
      const [a, b] = p.split('-').map(s => s.trim());
      return [toMin(a), toMin(b)];
    }).filter(([a, b]) => b > a);
  }

  // Complète une config ancienne avec les nouveautés (coachs, Instagram…)
  function normaliser(cfg) {
    const c = Object.assign({}, DEFAULT_CONFIG, cfg || {});
    c.centre = Object.assign({}, DEFAULT_CONFIG.centre, c.centre || {});
    delete c.centre.relais;
    if (!c.centre.instagram) c.centre.instagram = DEFAULT_CONFIG.centre.instagram;
    if (!Array.isArray(c.coachs) || !c.coachs.length) c.coachs = DEFAULT_CONFIG.coachs.map(x => Object.assign({}, x));
    return c;
  }

  const actifs = (rdvs, dateStr) => rdvs.filter(r => r.date === dateStr && r.statut !== 'annule');

  // Un rendez-vous ne bloque que l'agenda de son coach (un ancien RDV sans coach bloque tout le monde)
  function chevauche(rdvs, dateStr, debut, duree, ignoreId, coach) {
    return actifs(rdvs, dateStr).some(r => r.id !== ignoreId && (!coach || !r.coach || r.coach === coach) &&
      debut < toMin(r.heure) + r.duree && toMin(r.heure) < debut + duree);
  }

  function creneaux(config, rdvs, dateStr, prestationId, coach, now) {
    const p = config.prestations.find(x => x.id === prestationId);
    if (!p || !(config.coachs || []).some(c => c.id === coach)) return [];
    now = now || new Date();
    const limite = now.getTime() + (config.delaiMinHeures || 0) * 3600e3;
    const jour = parseDate(dateStr);
    const out = [];
    for (const [a, b] of plages(config, dateStr)) {
      for (let t = a; t + p.duree <= b; t += config.pasMinutes || 30) {
        const d = new Date(jour); d.setHours(0, t, 0, 0);
        if (d.getTime() < limite) continue;
        if (!chevauche(rdvs, dateStr, t, p.duree, null, coach)) out.push(toHHMM(t));
      }
    }
    return out;
  }

  const clean = (v, max) => String(v == null ? '' : v).trim().slice(0, max || 200);

  function validerClient(input) {
    const e = {};
    const f = {
      civilite: clean(input.civilite, 10),
      nom: clean(input.nom, 80),
      prenom: clean(input.prenom, 80),
      telephone: clean(input.telephone, 30),
      email: clean(input.email, 120).toLowerCase(),
      message: clean(input.message, 1000)
    };
    if (!['Femme', 'Homme'].includes(f.civilite)) e.civilite = 'Indiquez si vous êtes une femme ou un homme.';
    if (!f.nom) e.nom = 'Le nom est obligatoire.';
    if (!f.prenom) e.prenom = 'Le prénom est obligatoire.';
    if (f.telephone.replace(/[^\d]/g, '').length < 9) e.telephone = 'Numéro de téléphone invalide.';
    if (f.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) e.email = 'Adresse e-mail invalide.';
    return { fields: f, errors: e };
  }

  function nouvelleRef() {
    const c = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    let s = 'SN-';
    for (let i = 0; i < 6; i++) s += c[Math.floor(Math.random() * c.length)];
    return s;
  }

  return { JOURS, DEFAULT_CONFIG, normaliser, toMin, toHHMM, localISO, parseDate, plages, creneaux, chevauche, validerClient, nouvelleRef, clean };
});
