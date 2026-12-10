/* Envoi des e-mails (confirmation, annulation, alerte au club) via l'API de Brevo (brevo.com).
   À régler sur l'hébergeur :
     BREVO_API_KEY  : clé API Brevo (Paramètres > SMTP & API > Clés API)
     MAIL_FROM      : adresse d'expédition validée dans Brevo (ex. contact@spotnutrition.fr)
     MAIL_CLUB      : (facultatif) adresse qui reçoit une alerte à chaque réservation en ligne ;
                      à défaut, l'e-mail du centre indiqué dans Réglages
   Sans BREVO_API_KEY, aucun e-mail n'est envoyé (le site fonctionne normalement). */
const core = require('./public/core.js');

const KEY = process.env.BREVO_API_KEY || '';
const FROM = process.env.MAIL_FROM || '';
const actif = () => !!(KEY && FROM);

const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const dateLongue = d => core.parseDate(d).toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
const heureFr = h => h.replace(':', 'h');
const telLien = t => 'tel:+33' + String(t).replace(/\D/g, '').replace(/^0/, '');

// Fichier agenda (.ics) joint à la confirmation
function ics(r, c) {
  const pad = n => String(n).padStart(2, '0');
  const debut = core.parseDate(r.date); const [h, m] = r.heure.split(':').map(Number);
  debut.setHours(h, m, 0, 0); const fin = new Date(debut.getTime() + r.duree * 60e3);
  const f = d => `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}T${pad(d.getHours())}${pad(d.getMinutes())}00`;
  const txt = s => String(s).replace(/[\\;,]/g, x => '\\' + x).replace(/\n/g, '\\n');
  return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Spot Nutrition//RDV//FR', 'METHOD:PUBLISH', 'BEGIN:VEVENT',
    `UID:${r.ref}@spot-nutrition`, `DTSTAMP:${new Date().toISOString().replace(/[-:]/g, '').slice(0, 15)}Z`,
    `DTSTART;TZID=Europe/Paris:${f(debut)}`, `DTEND;TZID=Europe/Paris:${f(fin)}`,
    `SUMMARY:${txt(r.prestationNom + ' – ' + c.nom)}`, `LOCATION:${txt(c.adresse + ', ' + c.ville)}`,
    `DESCRIPTION:${txt((r.coachNom ? 'Avec ' + r.coachNom + '. ' : '') + 'Réservation ' + r.ref + '. Un empêchement ? Appelez le ' + c.telephone + '.')}`,
    'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
}

function gabarit(c, titre, corps) {
  const tels = [c.telephone, c.telephone2].filter(Boolean).map(t => `<a href="${telLien(t)}" style="color:#23804f;font-weight:700;text-decoration:none;white-space:nowrap">${esc(t)}</a>`).join(' · ');
  return `<!doctype html><html lang="fr"><body style="margin:0;background:#f4faf5;font-family:Arial,Helvetica,sans-serif;color:#173325">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f4faf5;padding:24px 12px"><tr><td align="center">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#ffffff;border-radius:18px;overflow:hidden;border:1px solid #d6eadb">
<tr><td style="background:#2e9a62;padding:22px 26px;color:#ffffff"><div style="font-size:20px;font-weight:800">${esc(c.nom)}</div><div style="font-size:14px;opacity:.9">${esc(c.adresse)}, ${esc(c.ville)}</div></td></tr>
<tr><td style="padding:26px"><h1 style="margin:0 0 14px;font-size:22px">${titre}</h1>${corps}
<p style="margin:22px 0 0;font-size:14px;color:#4b6656">Un empêchement ou une question ? Appelez-nous : ${tels}</p></td></tr>
<tr><td style="background:#eaf7ee;padding:14px 26px;font-size:12px;color:#4b6656">Vous recevez cet e-mail suite à votre prise de rendez-vous chez ${esc(c.nom)}.</td></tr>
</table></td></tr></table></body></html>`;
}

const recap = r => `<table role="presentation" cellpadding="0" cellspacing="0" style="width:100%;background:#fff6e3;border:1px dashed #ffb43c;border-radius:12px"><tr><td style="padding:14px 16px;font-size:15px;line-height:1.6">
<b>${esc(r.prestationNom)}</b>${r.coachNom ? `<br>Avec ${esc(r.coachNom)}` : ''}<br>Le <b>${esc(dateLongue(r.date))} à ${esc(heureFr(r.heure))}</b> (${esc(r.duree)} min)<br><span style="color:#4b6656">Réservation ${esc(r.ref)}</span></td></tr></table>`;

async function envoyer(a, sujet, html, piece) {
  if (!actif()) { console.log(`[e-mail non envoyé : BREVO_API_KEY ou MAIL_FROM manquant] ${sujet}`); return 'non-configure'; }
  try {
    const res = await fetch(process.env.BREVO_API_URL || 'https://api.brevo.com/v3/smtp/email', {
      method: 'POST', headers: { 'api-key': KEY, 'Content-Type': 'application/json', accept: 'application/json' },
      body: JSON.stringify(Object.assign({ sender: { email: FROM, name: a.nomExp }, to: [{ email: a.email, name: a.nom || undefined }], subject: sujet, htmlContent: html },
        a.replyTo ? { replyTo: { email: a.replyTo } } : {}, piece ? { attachment: [piece] } : {}))
    });
    if (!res.ok) { console.error('Brevo', res.status, await res.text()); return 'erreur'; }
    return 'envoye';
  } catch (e) { console.error('Brevo', e.message); return 'erreur'; }
}

const exp = c => ({ nomExp: c.nom, replyTo: c.email || undefined });

function confirmation(r, c) {
  if (!r.email) return Promise.resolve('sans-email');
  const corps = `<p style="margin:0 0 16px;font-size:16px">Bonjour ${esc(r.prenom)},<br>votre rendez-vous est bien enregistré. Nous avons hâte de vous accueillir !</p>${recap(r)}
<p style="margin:16px 0 0;font-size:14px;color:#4b6656">Le fichier joint permet d'ajouter le rendez-vous à votre agenda.</p>`;
  return envoyer(Object.assign(exp(c), { email: r.email, nom: `${r.prenom} ${r.nom}` }), `Votre rendez-vous du ${dateLongue(r.date)} à ${heureFr(r.heure)} est confirmé`,
    gabarit(c, 'Votre rendez-vous est confirmé ✅', corps), { name: 'rendez-vous-spot-nutrition.ics', content: Buffer.from(ics(r, c)).toString('base64') });
}

function annulation(r, c) {
  if (!r.email) return Promise.resolve('sans-email');
  const corps = `<p style="margin:0 0 16px;font-size:16px">Bonjour ${esc(r.prenom)},<br>votre rendez-vous ci-dessous a été annulé.</p>${recap(r)}
<p style="margin:16px 0 0;font-size:15px">Pour en fixer un nouveau, réservez en ligne ou appelez-nous.</p>`;
  return envoyer(Object.assign(exp(c), { email: r.email, nom: `${r.prenom} ${r.nom}` }), `Votre rendez-vous du ${dateLongue(r.date)} est annulé`, gabarit(c, 'Rendez-vous annulé', corps));
}

function alerteClub(r, c) {
  const dest = process.env.MAIL_CLUB || c.email;
  if (!dest) return Promise.resolve('sans-email');
  const corps = `${recap(r)}<p style="margin:16px 0 0;font-size:15px;line-height:1.6">${esc(r.civilite)} <b>${esc(r.prenom)} ${esc(r.nom)}</b><br>${esc(r.telephone)}${r.email ? ' · ' + esc(r.email) : ''}${r.message ? `<br><i>« ${esc(r.message)} »</i>` : ''}</p>`;
  return envoyer({ nomExp: 'Site ' + c.nom, email: dest, replyTo: r.email || undefined }, `Nouveau RDV : ${r.prenom} ${r.nom} – ${dateLongue(r.date)} ${heureFr(r.heure)}`, gabarit(c, 'Nouvelle réservation en ligne', corps));
}

module.exports = { actif, confirmation, annulation, alerteClub, ics };
