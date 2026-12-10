/* Onglet « Conseils » : articles classés par thème, liste filtrable + page article.
   Affiché dans index.html quand l'adresse se termine par #conseils ou #conseils/<article>. */
(function () {
  'use strict';

  const THEMES = {
    repas: { nom: 'Repas', fond: 'linear-gradient(135deg,#ffcf7a,#ffb43c)', ico: '<circle cx="24" cy="26" r="15" fill="#fff"/><circle cx="24" cy="26" r="10" fill="#e3f4e8"/><path d="M18 26c2-5 9-6 12-2-3 4-9 5-12 2Z" fill="#2f8a62"/><circle cx="27" cy="29" r="2.6" fill="#e8492b"/><path d="M6 12v28M4 12v7a2 2 0 0 0 4 0v-7M42 12c-3 2-3 9 0 11v17" stroke="#174d36" stroke-width="2" fill="none" stroke-linecap="round"/>' },
    equilibre: { nom: 'Équilibre', fond: 'linear-gradient(135deg,#bfe9cf,#7fd1a2)', ico: '<path d="M24 8v32M12 40h24" stroke="#174d36" stroke-width="2.4" stroke-linecap="round"/><path d="M8 16h32" stroke="#174d36" stroke-width="2.4" stroke-linecap="round"/><path d="M8 16 3 28h10Z M40 16l-5 12h10Z" fill="#fff" stroke="#174d36" stroke-width="2" stroke-linejoin="round"/><circle cx="24" cy="8" r="3" fill="#ffb43c"/>' },
    silhouette: { nom: 'Silhouette', fond: 'linear-gradient(135deg,#ffc9b8,#ff8f73)', ico: '<path d="M10 34c4-12 10-18 14-18s10 6 14 18" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M6 40h36" stroke="#174d36" stroke-width="2.4" stroke-linecap="round"/><path d="M24 10a6 6 0 1 0 0 .1" fill="#fff"/><path d="M14 22h20" stroke="#174d36" stroke-width="2" stroke-dasharray="2 3"/>' },
    sport: { nom: 'Sport', fond: 'linear-gradient(135deg,#b6ecf5,#5cc9df)', ico: '<rect x="4" y="18" width="6" height="12" rx="2" fill="#174d36"/><rect x="38" y="18" width="6" height="12" rx="2" fill="#174d36"/><rect x="10" y="14" width="5" height="20" rx="2" fill="#fff"/><rect x="33" y="14" width="5" height="20" rx="2" fill="#fff"/><rect x="15" y="22" width="18" height="4" fill="#ffb43c"/>' }
  };

  // Textes écrits pour Spot Nutrition Hussigny. Conseils généraux : ils ne remplacent pas un avis médical.
  const ARTICLES = [
    {
      id: 'petit-dejeuner-equilibre', theme: 'repas', min: 3, une: true,
      titre: 'Un petit-déjeuner qui tient jusqu’à midi',
      resume: 'Un café avalé debout ne suffit pas. Protéines, fibres et une boisson : la recette d’un matin qui coupe les fringales de 10 h.',
      essentiel: 'Un bon petit-déjeuner associe une source de protéines, un produit céréalier plutôt complet, un fruit et une boisson. Il évite le coup de barre de la matinée et rend le déjeuner plus facile à gérer.',
      sections: [
        { t: 'Pourquoi le matin compte', p: ['Après une nuit sans manger, le corps a besoin de carburant. Quand on saute ce repas, la faim revient brutalement en fin de matinée et pousse vers ce qui est rapide et sucré. Un repas complet le matin, c’est souvent moins de grignotage dans la journée.'] },
        { t: 'Les 4 éléments à réunir', l: ['Une protéine : yaourt nature, fromage blanc, œuf, ou un shake protéiné.', 'Un féculent complet : pain complet, flocons d’avoine, muesli sans sucre ajouté.', 'Un fruit entier, de préférence de saison.', 'Une boisson : eau, thé, café ou infusion, sans sucre ajouté.'] },
        { t: 'Quand on n’a pas le temps', p: ['Préparer la veille un bol de flocons d’avoine et de fromage blanc, ou passer prendre son petit-déjeuner au club avant le travail : le Spot est ouvert dès 6 h en semaine, justement pour ça.'] },
        { t: 'Les pièges classiques', l: ['Le jus de fruits « pour la vitamine » : il apporte surtout du sucre, le fruit entier rassasie mieux.', 'La viennoiserie quotidienne : à garder pour le week-end.', 'Les céréales très sucrées, même présentées comme « équilibrées ».'] }
      ]
    },
    {
      id: 'bien-s-hydrater', theme: 'repas', min: 2,
      titre: 'Bien s’hydrater, le réflexe le plus simple',
      resume: 'On confond souvent soif et faim. Combien boire, quoi boire, et comment y penser dans une journée chargée.',
      essentiel: 'Boire régulièrement de l’eau tout au long de la journée aide à garder de l’énergie et à mieux distinguer la vraie faim. Les boissons sucrées, même « light » ou aux fruits, ne remplacent pas l’eau.',
      sections: [
        { t: 'Combien boire ?', p: ['Les besoins varient selon la chaleur, l’activité et le gabarit. Un repère courant est d’environ 1,5 litre de boisson par jour pour un adulte, davantage quand on transpire. La couleur des urines, claire, est un bon indicateur.'] },
        { t: 'Des astuces pour y penser', l: ['Une bouteille ou une gourde toujours à portée de main.', 'Un grand verre d’eau au réveil et à chaque repas.', 'Une boisson chaude non sucrée (thé, infusion) l’après-midi.', 'Aromatiser l’eau avec du citron, de la menthe ou du concombre.'] },
        { t: 'Soif ou faim ?', p: ['Une envie de grignoter en milieu d’après-midi cache parfois une simple soif. Avant d’ouvrir le placard, buvez un verre d’eau et attendez quelques minutes.'] }
      ]
    },
    {
      id: 'proteines-au-quotidien', theme: 'repas', min: 3,
      titre: 'Les protéines au quotidien : où les trouver et comment les répartir',
      resume: 'Elles rassasient et protègent les muscles. Encore faut-il en avoir à chaque repas, et pas seulement le soir.',
      essentiel: 'Les protéines participent à l’entretien des muscles et aident à se sentir rassasié. Les répartir sur les 3 repas est plus efficace que de tout concentrer au dîner.',
      sections: [
        { t: 'À quoi elles servent', p: ['Les protéines entretiennent les muscles, la peau, les défenses de l’organisme. Pendant une perte de poids, en avoir assez aide à perdre du gras plutôt que du muscle.'] },
        { t: 'Où les trouver', l: ['Animales : œufs, poisson, volaille, viande, produits laitiers.', 'Végétales : lentilles, pois chiches, haricots, tofu, et en complément les céréales.', 'Pratique : un shake protéiné peut dépanner au petit-déjeuner ou en collation.'] },
        { t: 'Bien les répartir', p: ['Beaucoup de personnes mangent peu de protéines le matin et beaucoup le soir. L’idée est d’en prévoir une portion à chaque repas. Lors du bilan, votre coach vous aide à estimer vos besoins selon votre âge, votre activité et vos objectifs.'] }
      ]
    },
    {
      id: 'calmer-les-fringales', theme: 'equilibre', min: 2,
      titre: 'Calmer les fringales sans grignoter',
      resume: 'Faim réelle, fatigue, ennui ou stress ? Reconnaître ce qui se cache derrière l’envie de manger change tout.',
      essentiel: 'Une fringale vient souvent d’un repas trop léger, d’un manque de sommeil ou d’une émotion. Des repas complets à heures régulières et une collation prévue à l’avance limitent le grignotage.',
      sections: [
        { t: 'Faim ou envie ?', p: ['La vraie faim monte progressivement et n’importe quel aliment la calme. L’envie arrive d’un coup et vise un aliment précis, souvent sucré ou salé. Se poser la question quelques secondes aide à faire le tri.'] },
        { t: 'Prévoir plutôt que résister', l: ['Des repas avec une protéine et des légumes, qui tiennent au corps.', 'Une collation choisie : un fruit et une poignée d’amandes, un yaourt nature.', 'Ne pas laisser de biscuits en vue sur le plan de travail.'] },
        { t: 'Et les émotions ?', p: ['Stress, fatigue ou ennui poussent souvent vers la nourriture. Marcher dix minutes, appeler quelqu’un ou boire une boisson chaude sont des alternatives à tester. On en parle volontiers pendant le suivi au club.'] }
      ]
    },
    {
      id: 'sommeil-et-poids', theme: 'equilibre', min: 2,
      titre: 'Mieux dormir pour mieux manger',
      resume: 'Les nuits courtes ouvrent l’appétit. Quelques habitudes du soir qui aident aussi la balance.',
      essentiel: 'Un sommeil insuffisant augmente souvent l’envie d’aliments sucrés et gras le lendemain. Un dîner léger, des horaires réguliers et moins d’écrans le soir favorisent de meilleures nuits.',
      sections: [
        { t: 'Le lien entre sommeil et appétit', p: ['Après une mauvaise nuit, on cherche de l’énergie rapide : sucre, café, grignotage. Le sommeil fait donc partie de l’équilibre, au même titre que l’assiette.'] },
        { t: 'Les bonnes habitudes du soir', l: ['Dîner léger, environ 2 heures avant le coucher.', 'Limiter café et boissons énergisantes après 16 h.', 'Couper les écrans une demi-heure avant de dormir.', 'Se coucher et se lever à heures à peu près fixes, même le week-end.'] },
        { t: 'Bouger aide aussi', p: ['Une activité physique régulière, comme les séances du soir au club, aide beaucoup de personnes à mieux dormir. Évitez simplement l’effort très intense juste avant le coucher.'] }
      ]
    },
    {
      id: 'perdre-du-poids-a-son-rythme', theme: 'silhouette', min: 3,
      titre: 'Perdre du poids à son rythme, sans se priver',
      resume: 'Les régimes express font rarement de vieux os. Pourquoi viser une perte progressive et comment s’y prendre.',
      essentiel: 'Une perte de poids progressive, de l’ordre de 0,5 à 1 kg par semaine, est plus facile à tenir et à garder. Elle repose sur des repas réguliers et équilibrés, pas sur l’interdiction.',
      sections: [
        { t: 'Pourquoi aller doucement', p: ['Une restriction trop forte fatigue, fait perdre du muscle et finit souvent par un relâchement. Changer ses habitudes une par une est plus lent au départ, mais bien plus durable.'] },
        { t: 'Par où commencer', l: ['Remettre de la régularité : 3 repas à heures fixes, dont un vrai petit-déjeuner.', 'Mettre des légumes dans l’assiette du midi et du soir.', 'Remplacer les boissons sucrées par de l’eau.', 'Ajouter une nouvelle habitude toutes les deux semaines.'] },
        { t: 'Garder le plaisir', p: ['Rien n’est interdit. Le repas de famille, le gâteau d’anniversaire ou le restaurant entre amis gardent leur place : ils deviennent des moments choisis plutôt que quotidiens.'] },
        { t: 'Se faire accompagner', p: ['Un suivi régulier aide à tenir dans la durée : on mesure les progrès, on ajuste et on garde la motivation. C’est tout le principe du suivi avec Tony et Catarina au club.'] }
      ]
    },
    {
      id: 'garder-ses-resultats', theme: 'silhouette', min: 2,
      titre: 'Garder ses résultats après une perte de poids',
      resume: 'Atteindre son objectif, c’est la moitié du chemin. Les clés pour stabiliser et éviter l’effet yo-yo.',
      essentiel: 'La stabilisation demande autant d’attention que la perte. On réintroduit progressivement, on garde les habitudes qui ont fonctionné et on continue de se peser ou de se mesurer de temps en temps.',
      sections: [
        { t: 'Ne pas tout arrêter d’un coup', p: ['Revenir brutalement à ses anciennes habitudes est la première cause de reprise. Les portions et les plaisirs se réintroduisent petit à petit, en observant la balance.'] },
        { t: 'Les habitudes à garder', l: ['Le petit-déjeuner complet.', 'L’eau comme boisson principale.', 'Une activité physique régulière, même modérée.', 'Un point régulier avec son coach.'] },
        { t: 'Accepter les variations', p: ['Le poids varie naturellement d’un jour à l’autre. Ce qui compte, c’est la tendance sur plusieurs semaines. Un écart de 1 à 2 kg se rattrape facilement en reprenant le cadre habituel.'] }
      ]
    },
    {
      id: 'reprendre-le-sport', theme: 'sport', min: 3,
      titre: 'Reprendre le sport après une longue pause',
      resume: 'Step, cardio ou renforcement : comment redémarrer sans se blesser ni se décourager.',
      essentiel: 'Pour reprendre, mieux vaut des séances courtes et régulières que des efforts intenses et rares. Une séance encadrée aide à trouver le bon niveau. En cas de problème de santé, demandez d’abord l’avis de votre médecin.',
      sections: [
        { t: 'Commencer petit', p: ['Deux séances par semaine suffisent pour démarrer. L’essentiel est de tenir dans le temps : l’envie revient avec l’habitude, pas l’inverse.'] },
        { t: 'Choisir son activité', l: ['Step et cardio : pour le souffle et l’énergie.', 'Renforcement musculaire : pour la posture, le dos et la silhouette.', 'Musculation : pour gagner en force, à tout âge.', 'Au quotidien : marcher, prendre les escaliers, aller au travail à vélo.'] },
        { t: 'Bien s’alimenter autour de l’effort', p: ['Boire avant, pendant et après la séance. Après l’effort, une collation avec des protéines aide la récupération : c’est pour ça qu’un shaker est offert à la fin de la séance découverte au club.'] },
        { t: 'Essayer au club', p: ['Le Spot propose des séances collectives encadrées en semaine. La première se réserve en ligne : 1 h, 7,50 €, avec 2 places découverte par séance.'] }
      ]
    }
  ];

  const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const visuel = (a, cls) => `<div class="cv ${cls || ''}" style="background:${THEMES[a.theme].fond}" aria-hidden="true"><svg viewBox="0 0 48 48">${THEMES[a.theme].ico}</svg></div>`;
  const carte = a => `<a class="ccard" href="#conseils/${a.id}">${visuel(a)}<span class="ctag">${esc(THEMES[a.theme].nom)}</span><b>${esc(a.titre)}</b><span class="note">${a.min} min de lecture</span></a>`;
  const bilanBox = (titre, texte) => `<div class="cbil"><div><b>${titre}</b><p>${texte}</p></div><a class="btn main" href="#reserver" data-bilan>Réserver mon bilan offert</a></div>`;

  let filtre = 'tous';

  function liste() {
    const une = ARTICLES.find(a => a.une) || ARTICLES[0];
    const autres = ARTICLES.filter(a => a !== une && (filtre === 'tous' || a.theme === filtre));
    const montrerUne = filtre === 'tous' || une.theme === filtre;
    return `<div class="wrap">
      <h1 class="ch1">Nutrition, forme et bien-être : nos conseils</h1>
      <p class="lead">Les questions que nos membres nous posent le plus souvent au club, et nos réponses, classées par thème.</p>
      <div class="cfil" role="group" aria-label="Filtrer par thème">
        ${[['tous', 'Tous']].concat(Object.keys(THEMES).map(k => [k, THEMES[k].nom])).map(([k, n]) => `<button type="button" data-cfil="${k}" aria-pressed="${filtre === k}">${n}</button>`).join('')}
      </div>
      ${montrerUne ? `<a class="cune" href="#conseils/${une.id}">${visuel(une, 'big')}<div><span class="ctag">À la une · ${esc(THEMES[une.theme].nom)}</span><h2>${esc(une.titre)}</h2><p>${esc(une.resume)}</p><span class="note">${une.min} min de lecture</span></div></a>` : ''}
      <div class="cgrid">${autres.map(carte).join('')}</div>
      ${bilanBox('Une question sur votre situation ?', 'Pendant un bilan nutritionnel offert de 45 min, Tony ou Catarina fait le point avec vous et vous oriente.')}
    </div>`;
  }

  function article(a) {
    const th = THEMES[a.theme];
    const ancre = i => `cs-${a.id}-${i}`;
    const memes = ARTICLES.filter(x => x !== a && x.theme === a.theme);
    const suite = (memes.length ? memes : ARTICLES.filter(x => x !== a)).slice(0, 3);
    return `<div class="wrap cart">
      <nav class="cfil-ar note" aria-label="Fil d’Ariane"><a href="#accueil">Spot Nutrition</a> › <a href="#conseils">Conseils</a> › ${esc(th.nom)}</nav>
      <span class="ctag">${esc(th.nom)}</span>
      <h1 class="ch1">${esc(a.titre)}</h1>
      <p class="note">Spot Nutrition Hussigny · ${a.min} min de lecture</p>
      <div class="cess"><b>L’essentiel</b><p>${esc(a.essentiel)}</p></div>
      ${bilanBox('Échangeons-en pendant un bilan offert', 'Au club, un coach étudie votre situation et vous propose un accompagnement adapté, sans engagement.')}
      <div class="csom"><b>Dans cet article</b><ol>${a.sections.map((s, i) => `<li><a href="#${ancre(i)}" data-ancre>${esc(s.t)}</a></li>`).join('')}</ol></div>
      ${a.sections.map((s, i) => `<section class="csec"><h2 id="${ancre(i)}">${esc(s.t)}</h2>${(s.p || []).map(p => `<p>${esc(p)}</p>`).join('')}${s.l ? `<ul>${s.l.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}</section>`).join('')}
      <p class="note cmed">Ces conseils sont généraux et ne remplacent pas l’avis d’un médecin, à consulter avant de modifier votre alimentation ou votre activité si vous avez une maladie ou un traitement.</p>
      <h2 class="csuite">À lire aussi</h2>
      <div class="cgrid">${suite.map(carte).join('')}</div>
      ${bilanBox('Envie d’avancer avec un coach ?', 'Réservez votre bilan nutritionnel offert en ligne, ou passez au club : 68 rue du Maréchal Foch, Hussigny-Godbrange.')}
      <p style="margin-top:24px"><a class="btn ghost" href="#conseils">← Tous les conseils</a></p>
    </div>`;
  }

  function afficher(el, hash) {
    const id = hash.replace(/^#conseils\/?/, '');
    const a = ARTICLES.find(x => x.id === id);
    el.innerHTML = a ? article(a) : liste();
    document.title = (a ? a.titre + ' · ' : 'Conseils · ') + 'Spot Nutrition Hussigny';
  }

  function brancher(el) {
    el.addEventListener('click', e => {
      const f = e.target.closest('[data-cfil]');
      if (f) { filtre = f.dataset.cfil; afficher(el, '#conseils'); return; }
      const an = e.target.closest('[data-ancre]');
      if (an) { e.preventDefault(); const t = document.getElementById(an.getAttribute('href').slice(1)); if (t) t.scrollIntoView(); }
    });
  }

  window.SpotConseils = { ARTICLES, THEMES, afficher, brancher };
})();
