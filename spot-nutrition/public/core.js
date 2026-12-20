/* Logique partagée serveur + navigateur : créneaux, validation, données par défaut */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.SpotCore = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  const JOURS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'];

  // Horaires propres à Catarina (0 = dimanche)
  const CATARINA = { '0': '', '1': '07:00-12:00', '2': '07:00-19:00', '3': '15:00-17:00', '4': '07:00-17:00', '5': '07:00-09:00,12:00-17:00', '6': '07:00-15:00' };
  const TONY = { '0': '', '1': '07:00-17:00', '2': '07:00-18:15', '3': '07:00-17:00', '4': '07:00-18:15', '5': '07:00-09:00,12:00-17:00', '6': '07:00-15:00' };

  const SPORT_DESC = "Rejoignez une vraie séance collective d'une heure, encadrée par nos coachs : step, cardio, musculation ou renforcement, quel que soit votre niveau. Pour bien accueillir chaque nouveau, nous prenons au maximum 2 personnes en découverte par séance. Un shaker vous est offert à la fin de la séance.";

  const DEFAULT_CONFIG = {
    centre: {
      nom: 'Spot Nutrition Hussigny',
      adresse: '68 rue du Maréchal Foch',
      ville: '54590 Hussigny-Godbrange',
      telephone: '06 75 57 17 50',
      telephone2: '06 42 72 83 41',
      whatsapp: '06 75 57 17 50',
      email: '',
      instagram: 'https://www.instagram.com/spotnutritionhussigny/',
      facebook: 'https://www.facebook.com/luxfitcouple',
      avisGoogle: 'https://g.page/r/CfUmvGj2tmCLEAE/review',
      intro: "Un espace convivial au cœur d'Hussigny pour reprendre en main votre alimentation, votre énergie et votre forme, avec un accompagnement humain et un suivi régulier."
    },
    coachs: [
      { id: 'tony', nom: 'Tony', horaires: TONY }, // mardi et jeudi : dernier rendez-vous à 17h30
      { id: 'catarina', nom: 'Catarina', horaires: CATARINA }
    ],
    pasMinutes: 45,
    debutCoachs: '', // facultatif : heure avant laquelle aucun rendez-vous avec un coach n'est proposé
    delaiMinHeures: 2,
    joursMax: 60,
    // Horaires des RENDEZ-VOUS par jour (0 = dimanche). Plusieurs plages possibles : "07:00-12:00,14:00-17:00"
    horaires: {
      '0': '',
      '1': '07:00-17:00',
      '2': '07:00-18:00',
      '3': '07:00-17:00',
      '4': '07:00-17:00',
      '5': '07:00-09:00,12:00-17:00', // pas de rendez-vous le vendredi de 9h à 12h
      '6': '07:00-15:00'
    },
    // Horaires d'OUVERTURE du club (passage sans rendez-vous), affichés seulement — n'influencent pas les rendez-vous
    ouverture: {
      '0': '',
      '1': '06:00-11:00',
      '2': '06:00-11:00',
      '3': '06:00-11:00',
      '4': '06:00-11:00',
      '5': '06:00-11:00',
      '6': '08:00-12:00'
    },
    fermetures: [], // dates "AAAA-MM-JJ" où le centre est fermé
    prestations: [
      // prix vide = « Offert » ; prixAvant = ancien prix affiché barré (promotion)
      { id: 'bilan', nom: 'Bilan bien-être', duree: 45, prix: '', prixAvant: '50 €',
        desc: "On fait le point ensemble : habitudes alimentaires, hydratation, sommeil, activité et objectifs. Vous repartez avec des conseils concrets et un plan d'action clair." },
      { id: 'suivi', nom: 'Rendez-vous de suivi', duree: 45, prix: '', prixAvant: '50 €',
        desc: "Votre point régulier : mesures, ajustements du programme, motivation et réponses à vos questions pour garder le cap." },
      { id: 'pressotherapie', nom: 'Pressothérapie', duree: 45, prix: '45 €', prixAvant: '60 €', machine: true, // une seule machine : une personne à la fois
        desc: "Installez-vous confortablement : des bottes se gonflent et se dégonflent en douceur le long des jambes. Un moment de détente pour retrouver une sensation de jambes légères." },
      { id: 'sport-decouverte', nom: 'Séance de sport découverte', duree: 60, prix: '7,50 €', prixAvant: '15 €', groupe: true, capacite: 2,
        desc: SPORT_DESC,
        // Séances à heure fixe chaque semaine (jour : 1 = lundi … 0 = dimanche)
        seances: [
          { jour: '1', heure: '18:00', nom: 'Step' },
          { jour: '1', heure: '19:30', nom: 'Cardio + renforcement' },
          { jour: '3', heure: '18:00', nom: 'Musculation' },
          { jour: '3', heure: '19:30', nom: 'Cardio HIIT' },
          { jour: '4', heure: '19:30', nom: 'Step' },
          { jour: '5', heure: '10:00', nom: 'Renforcement musculaire' },
          { jour: '5', heure: '19:30', nom: 'Cardio' }
        ] },
      { id: 'decouverte', nom: 'Petit-déjeuner découverte', duree: 45, prix: '7,50 €', prixAvant: '15 €', masquerDuree: true, groupe: false, plage: '07:00-11:00', // avec un coach, de 7h à 11h
        desc: "Venez découvrir le Spot autour d'un petit-déjeuner équilibré, avec un premier bilan bien-être offert, et repartez avec des idées faciles à refaire chez vous." }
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

  const lirePlages = txt => String(txt || '').split(',').map(s => s.trim()).filter(Boolean).map(p => {
    const [a, b] = p.split('-').map(s => s.trim());
    return /^\d{1,2}:\d{2}$/.test(a || '') && /^\d{1,2}:\d{2}$/.test(b || '') ? [toMin(a), toMin(b)] : [0, 0];
  }).filter(([a, b]) => b > a);

  // Horaires d'un coach ce jour-là : ses horaires propres s'il en a, sinon ceux des rendez-vous
  function plagesCoach(config, coachId, dateStr) {
    if ((config.fermetures || []).includes(dateStr)) return [];
    const co = (config.coachs || []).find(c => c.id === coachId);
    if (!co) return [];
    if (!co.horaires || typeof co.horaires !== 'object') return plages(config, dateStr);
    return lirePlages(co.horaires[String(parseDate(dateStr).getDay())]);
  }

  // Intersection de deux listes de plages [[début, fin]]
  const croiser = (A, B) => A.flatMap(([a, b]) => B.map(([c, d]) => [Math.max(a, c), Math.min(b, d)])).filter(([a, b]) => b > a);

  // Plages où une prestation avec coach est possible
  function plagesPresta(config, p, coachId, dateStr) {
    let pl = plagesCoach(config, coachId, dateStr);
    if (p.plage) pl = croiser(pl, lirePlages(p.plage));
    else if (/^\d{2}:\d{2}$/.test(config.debutCoachs || '')) pl = croiser(pl, [[toMin(config.debutCoachs), 24 * 60]]);
    return pl;
  }

  // Couleur de chaque prestation dans l'agenda de la semaine
  const COULEURS = { 'bilan': '#3a86ff', 'perte-poids': '#e4572e', 'sport': '#8338ec', 'suivi': '#2a9d8f', 'decouverte': '#ffb43c', 'pressotherapie': '#ff5d8f', 'sport-decouverte': '#00a6c8' };
  const PALETTE = ['#3a86ff', '#e4572e', '#8338ec', '#2a9d8f', '#ffb43c', '#ff5d8f', '#00a6c8', '#8d6e63'];

  // Complète une config ancienne avec les nouveautés (coachs, Instagram…)
  function normaliser(cfg) {
    const c = Object.assign({}, DEFAULT_CONFIG, cfg || {});
    c.centre = Object.assign({}, DEFAULT_CONFIG.centre, c.centre || {});
    delete c.centre.relais;
    if (!c.centre.instagram) c.centre.instagram = DEFAULT_CONFIG.centre.instagram;
    if (!(c.maj || []).includes('whatsapp')) { if (c.centre.whatsapp == null) c.centre.whatsapp = c.centre.telephone || ''; c.maj = (c.maj || []).concat('whatsapp'); }
    if (!(c.maj || []).includes('telephone2')) { if (!c.centre.telephone2) c.centre.telephone2 = DEFAULT_CONFIG.centre.telephone2; c.maj = (c.maj || []).concat('telephone2'); }
    if (!(c.maj || []).includes('avis-google')) { if (!c.centre.avisGoogle) c.centre.avisGoogle = DEFAULT_CONFIG.centre.avisGoogle; c.maj = (c.maj || []).concat('avis-google'); }
    if (!(c.maj || []).includes('facebook')) { if (!c.centre.facebook) c.centre.facebook = DEFAULT_CONFIG.centre.facebook; c.maj = (c.maj || []).concat('facebook'); }
    if (!Array.isArray(c.coachs) || !c.coachs.length) c.coachs = DEFAULT_CONFIG.coachs.map(x => Object.assign({}, x));
    // Petit-déjeuner découverte : créneaux de groupe 6h30-11h, 5 places, sans coach (une seule fois, réglable ensuite)
    c.prestations = (c.prestations || []).map(p => p.id === 'decouverte' && p.groupe === undefined
      ? Object.assign({}, p, { groupe: true, capacite: 5, plage: '06:30-11:00' }) : p);
    if (c.debutCoachs === undefined) c.debutCoachs = DEFAULT_CONFIG.debutCoachs;
    // Le petit-déjeuner est payant : « Tarif sur place » (appliqué une seule fois, modifiable ensuite dans Réglages)
    c.maj = Array.isArray(c.maj) ? c.maj.slice() : [];
    if (!c.maj.includes('prix-petit-dej')) {
      c.prestations = c.prestations.map(p => p.id === 'decouverte' && !p.prix ? Object.assign({}, p, { prix: 'Tarif sur place' }) : p);
      c.maj.push('prix-petit-dej');
    }
    // Nouvelle organisation (appliquée une seule fois, tout reste modifiable dans Réglages) :
    // RDV 7h-17h (mardi 18h, samedi 15h), club ouvert 8h30-16h30, tout en 45 min, petit-déj 7h-11h pour 1 personne, pressothérapie 45 €
    if (!c.maj.includes('organisation-2026-12-10')) {
      c.horaires = Object.assign({}, DEFAULT_CONFIG.horaires);
      c.ouverture = Object.assign({}, DEFAULT_CONFIG.ouverture);
      c.pasMinutes = 45;
      c.prestations = c.prestations.map(p => Object.assign({}, p, { duree: 45 },
        p.id === 'decouverte' ? { capacite: 1, plage: '07:00-11:00', desc: DEFAULT_CONFIG.prestations.find(x => x.id === 'decouverte').desc } : {}));
      if (!c.prestations.some(p => p.id === 'pressotherapie')) {
        const pr = Object.assign({}, DEFAULT_CONFIG.prestations.find(x => x.id === 'pressotherapie'), { couleur: COULEURS.pressotherapie });
        const i = c.prestations.findIndex(p => p.id === 'decouverte');
        c.prestations.splice(i < 0 ? c.prestations.length : i, 0, pr);
      }
      c.maj.push('organisation-2026-12-10', 'petit-dej-45');
    }
    // Séances de sport découverte (planning du club), ajoutées une seule fois
    if (!c.maj.includes('seances-sport')) {
      if (!c.prestations.some(p => p.id === 'sport-decouverte')) {
        const sp = JSON.parse(JSON.stringify(DEFAULT_CONFIG.prestations.find(x => x.id === 'sport-decouverte')));
        sp.couleur = COULEURS['sport-decouverte'];
        const i = c.prestations.findIndex(p => p.id === 'decouverte');
        c.prestations.splice(i < 0 ? c.prestations.length : i, 0, sp);
      }
      c.maj.push('seances-sport');
    }
    // Horaires de Catarina, rendez-vous dès 7h, petit-déj avec coach, pressothérapie une à la fois,
    // séances de sport d'1h pour 2 personnes à 7,50 € (appliqué une seule fois, modifiable dans Réglages)
    if (!c.maj.includes('coachs-horaires')) {
      c.coachs = c.coachs.map(x => x.id === 'catarina' ? Object.assign({}, x, { horaires: Object.assign({}, CATARINA) }) : x);
      c.debutCoachs = '';
      c.prestations = c.prestations.map(p => {
        if (p.id === 'decouverte') { const q = Object.assign({}, p, { groupe: false, plage: p.plage || '07:00-11:00' }); delete q.capacite; return q; }
        if (p.id === 'pressotherapie') return Object.assign({}, p, { machine: true });
        if (p.id === 'sport-decouverte') return Object.assign({}, p, { duree: 60, capacite: 2, prix: '7,50 €', desc: SPORT_DESC });
        return p;
      });
      c.maj.push('coachs-horaires');
    }
    // Club ouvert sans rendez-vous : 6h-11h du lundi au vendredi, 8h-12h le samedi (une seule fois, modifiable ensuite)
    if (!c.maj.includes('ouverture-6h-11h')) {
      c.ouverture = Object.assign({}, DEFAULT_CONFIG.ouverture);
      c.maj.push('ouverture-6h-11h');
    }
    // Vendredi : aucun rendez-vous avec un coach entre 9h et 12h (une seule fois, modifiable ensuite)
    if (!c.maj.includes('vendredi-9h-12h')) {
      c.horaires = Object.assign({}, c.horaires, { '5': '07:00-09:00,12:00-17:00' });
      c.coachs = c.coachs.map(x => x.horaires && typeof x.horaires === 'object' ? Object.assign({}, x, { horaires: Object.assign({}, x.horaires, { '5': '07:00-09:00,12:00-17:00' }) }) : x);
      c.maj.push('vendredi-9h-12h');
    }
    // Séances : ce ne sont pas des petits groupes, seulement 2 places découverte par séance (texte mis à jour une fois)
    if (!c.maj.includes('sport-desc-2')) {
      c.prestations = c.prestations.map(p => p.id === 'sport-decouverte' ? Object.assign({}, p, { desc: SPORT_DESC }) : p);
      c.maj.push('sport-desc-2');
    }
    if (!c.ouverture) c.ouverture = Object.assign({}, DEFAULT_CONFIG.ouverture);
    // Petit-déjeuner en créneaux de 45 min (appliqué une seule fois)
    // Tony : rendez-vous possibles jusqu'à 17h30 (dernier créneau) le mardi et le jeudi
    if (!c.maj.includes('tony-mardi-jeudi-1730')) {
      c.coachs = c.coachs.map(x => x.id !== 'tony' ? x : Object.assign({}, x, { horaires: Object.assign({}, x.horaires && typeof x.horaires === 'object' ? x.horaires : c.horaires, { '2': '07:00-18:15', '4': '07:00-18:15' }) }));
      c.maj.push('tony-mardi-jeudi-1730');
    }
    if (!c.maj.includes('petit-dej-45')) {
      c.prestations = c.prestations.map(p => p.id === 'decouverte' ? Object.assign({}, p, { duree: 45 }) : p);
      c.maj.push('petit-dej-45');
    }
    // Tarifs de décembre 2026 : prix barrés (promotions) et retrait de deux prestations (une seule fois, modifiable ensuite)
    if (!c.maj.includes('tarifs-2026-12-20')) {
      const T = { bilan: { prix: '', prixAvant: '50 €' }, suivi: { prix: '', prixAvant: '50 €' }, pressotherapie: { prix: '45 €', prixAvant: '60 €' },
        'sport-decouverte': { prix: '7,50 €', prixAvant: '15 €' }, decouverte: { prix: '7,50 €', prixAvant: '15 €', masquerDuree: true } };
      c.prestations = c.prestations.filter(p => p.id !== 'perte-poids' && p.id !== 'sport').map(p => T[p.id] ? Object.assign({}, p, T[p.id]) : p);
      c.maj.push('tarifs-2026-12-20');
    }
    c.prestations = c.prestations.map((p, i) => p.couleur ? p : Object.assign({}, p, { couleur: COULEURS[p.id] || PALETTE[i % PALETTE.length] }));
    return c;
  }

  const actifs = (rdvs, dateStr) => rdvs.filter(r => r.date === dateStr && r.statut !== 'annule');

  // Un rendez-vous ne bloque que l'agenda de son coach (un ancien RDV sans coach bloque tout le monde).
  // Les réservations de groupe (petit-déjeuner) ne bloquent aucun coach.
  function chevauche(rdvs, dateStr, debut, duree, ignoreId, coach) {
    return actifs(rdvs, dateStr).some(r => r.id !== ignoreId && !r.groupe && (!coach || !r.coach || r.coach === coach) &&
      debut < toMin(r.heure) + r.duree && toMin(r.heure) < debut + duree);
  }

  // Conflit pour une prestation : le coach est déjà pris, ou la machine (ex. pressothérapie) est déjà utilisée
  function conflit(rdvs, dateStr, debut, duree, ignoreId, coach, p) {
    if (chevauche(rdvs, dateStr, debut, duree, ignoreId, coach)) return true;
    return !!(p && p.machine) && actifs(rdvs, dateStr).some(r => r.id !== ignoreId && r.prestationId === p.id &&
      debut < toMin(r.heure) + r.duree && toMin(r.heure) < debut + duree);
  }

  const capacite = p => Math.max(1, Number(p.capacite) || 1);
  const inscrits = (rdvs, dateStr, p, heure, ignoreId) =>
    actifs(rdvs, dateStr).filter(r => r.id !== ignoreId && r.prestationId === p.id && r.heure === heure).length;

  // Séances à heure fixe prévues ce jour-là (ne dépendent pas des horaires de rendez-vous)
  function seancesDuJour(config, p, dateStr) {
    if (!Array.isArray(p.seances) || (config.fermetures || []).includes(dateStr)) return [];
    const j = String(parseDate(dateStr).getDay());
    return p.seances.filter(x => String(x.jour) === j && /^\d{2}:\d{2}$/.test(x.heure || '')).sort((x, y) => x.heure.localeCompare(y.heure));
  }

  // Plage propre à une prestation de groupe, seulement les jours où le centre est ouvert
  function plagesGroupe(config, p, dateStr) {
    if (!plages(config, dateStr).length) return [];
    return String(p.plage || '').split(',').map(x => x.trim()).filter(Boolean).map(x => x.split('-').map(y => toMin(y.trim()))).filter(([a, b]) => b > a);
  }

  // Créneaux libres avec, pour les groupes, le nombre de places restantes : [{ h, places }]
  function creneauxDetail(config, rdvs, dateStr, prestationId, coach, now) {
    const p = config.prestations.find(x => x.id === prestationId);
    if (!p) return [];
    now = now || new Date();
    const limite = now.getTime() + (config.delaiMinHeures || 0) * 3600e3;
    const jour = parseDate(dateStr);
    const out = [];
    if (Array.isArray(p.seances)) {
      for (const x of seancesDuJour(config, p, dateStr)) {
        const d = new Date(jour); d.setHours(0, toMin(x.heure), 0, 0);
        if (d.getTime() < limite) continue;
        const places = capacite(p) - inscrits(rdvs, dateStr, p, x.heure);
        if (places > 0) out.push({ h: x.heure, places, nom: x.nom || '' });
      }
      return out;
    }
    if (p.groupe) {
      for (const [a, b] of plagesGroupe(config, p, dateStr)) {
        for (let t = a; t + p.duree <= b; t += Math.max(5, Number(p.duree) || 30)) { // créneaux qui se suivent, de la durée de la prestation
          const d = new Date(jour); d.setHours(0, t, 0, 0);
          if (d.getTime() < limite) continue;
          const places = capacite(p) - inscrits(rdvs, dateStr, p, toHHMM(t));
          if (places > 0) out.push({ h: toHHMM(t), places });
        }
      }
      return out;
    }
    if (!(config.coachs || []).some(c => c.id === coach)) return [];
    for (const [a, b] of plagesPresta(config, p, coach, dateStr)) {
      for (let t = a; t + p.duree <= b; t += config.pasMinutes || 30) {
        const d = new Date(jour); d.setHours(0, t, 0, 0);
        if (d.getTime() < limite) continue;
        if (!conflit(rdvs, dateStr, t, p.duree, null, coach, p)) out.push({ h: toHHMM(t), places: null });
      }
    }
    return out;
  }

  // Jours où une prestation est proposée
  const jourOuvert = (config, p, dateStr, coach) => p && Array.isArray(p.seances) ? seancesDuJour(config, p, dateStr).length > 0
    : p && p.groupe ? plagesGroupe(config, p, dateStr).length > 0
    : p ? (coach ? [coach] : (config.coachs || []).map(c => c.id)).some(id => plagesPresta(config, p, id, dateStr).some(([a, b]) => b - a >= p.duree))
    : plages(config, dateStr).length > 0;

  // Vérifie et prépare un rendez-vous (sans id ni référence) — utilisé par le serveur et la démo
  function preparer(config, rdvs, input, parAdmin) {
    const p = config.prestations.find(x => x.id === input.prestationId);
    if (!p) return { code: 400, err: { prestationId: 'Choisissez une prestation.' } };
    const coach = p.groupe ? null : (config.coachs || []).find(c => c.id === input.coach);
    if (!p.groupe && !coach) return { code: 400, err: { coach: 'Choisissez avec qui vous souhaitez prendre rendez-vous.' } };
    const date = String(input.date || ''), heure = String(input.heure || '');
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !/^\d{2}:\d{2}$/.test(heure)) return { code: 400, err: { heure: 'Choisissez une date et un horaire.' } };
    const v = validerClient(input);
    if (parAdmin) { if (!v.fields.email) delete v.errors.email; delete v.errors.civilite; delete v.errors.telephone; }
    if (Object.keys(v.errors).length) return { code: 400, err: v.errors };
    const duree = parAdmin && Number(input.duree) > 0 ? Number(input.duree) : p.duree;
    if (parAdmin) {
      // Même pour le gérant : jamais deux prestations en même temps pour un coach, jamais plus de places que prévu
      if (p.groupe && inscrits(rdvs, date, p, heure) >= capacite(p)) return { code: 409, err: { heure: `Ce créneau est complet (${capacite(p)} personnes).` } };
      if (!p.groupe && chevauche(rdvs, date, toMin(heure), duree, null, coach.id)) return { code: 409, err: { heure: `${coach.nom} a déjà un rendez-vous sur ce créneau.` } };
      if (!p.groupe && conflit(rdvs, date, toMin(heure), duree, null, coach.id, p)) return { code: 409, err: { heure: `${p.nom} : déjà une personne sur ce créneau (une seule à la fois).` } };
    } else if (!creneauxDetail(config, rdvs, date, p.id, coach && coach.id).some(x => x.h === heure)) {
      return { code: 409, err: { heure: "Ce créneau vient d'être pris ou n'est plus disponible. Choisissez-en un autre." } };
    }
    const seance = Array.isArray(p.seances) ? (seancesDuJour(config, p, date).find(x => x.heure === heure) || {}).nom || '' : '';
    if (Array.isArray(p.seances) && !seance && !parAdmin) return { code: 409, err: { heure: "Il n'y a pas de séance à cet horaire." } };
    return { code: 201, rdv: Object.assign({
      prestationId: p.id, prestationNom: p.nom + (seance ? ' – ' + seance : ''), seance, coach: coach ? coach.id : '', coachNom: coach ? coach.nom : '', groupe: !!p.groupe,
      date, heure, duree, statut: 'confirme', source: parAdmin ? 'gerant' : 'en ligne', creeLe: new Date().toISOString()
    }, v.fields) };
  }

  // Un rendez-vous annulé peut-il être rétabli ?
  function retablissable(config, rdvs, r) {
    if (r.groupe) { const p = config.prestations.find(x => x.id === r.prestationId) || r; return inscrits(rdvs, r.date, { id: r.prestationId }, r.heure, r.id) < capacite(p); }
    return !conflit(rdvs, r.date, toMin(r.heure), r.duree, r.id, r.coach, config.prestations.find(x => x.id === r.prestationId));
  }

  function creneaux(config, rdvs, dateStr, prestationId, coach, now) {
    return creneauxDetail(config, rdvs, dateStr, prestationId, coach, now).map(x => x.h);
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
    if (!f.email) e.email = 'Indiquez votre e-mail pour recevoir la confirmation.';
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) e.email = 'Adresse e-mail invalide.';
    return { fields: f, errors: e };
  }

  function nouvelleRef() {
    const c = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    let s = 'SN-';
    for (let i = 0; i < 6; i++) s += c[Math.floor(Math.random() * c.length)];
    return s;
  }

  return { JOURS, DEFAULT_CONFIG, normaliser, plagesCoach, lirePlages, seancesDuJour, creneauxDetail, jourOuvert, preparer, retablissable, toMin, toHHMM, localISO, parseDate, plages, creneaux, chevauche, validerClient, nouvelleRef, clean };
});
