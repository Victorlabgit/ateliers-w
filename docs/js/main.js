// Ateliers W — menu, curseur avant/après, pellicule, filtres, formulaire de devis (Formspree), suivi Umami
const suivre = (nom, donnees) => { if (window.umami) umami.track(nom, donnees); };

// En-tête et menu mobile
(function () {
  const entete = document.querySelector('.entete'), btn = document.querySelector('.menu-btn'), menu = document.querySelector('.menu-mobile');
  const barre = document.querySelector('.barre-mobile'), appel = document.querySelectorAll('.appel, .simu__resultat');
  const seuil = barre && 'toujours' in barre.dataset ? -1 : 500, visibles = new Set();
  const defile = () => {
    if (entete) entete.classList.toggle('est-descendu', scrollY > 8);
    if (barre) barre.classList.toggle('est-cachee', scrollY < seuil || visibles.size > 0);
  };
  if (barre && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => { es.forEach((e) => (e.isIntersecting ? visibles.add(e.target) : visibles.delete(e.target))); defile(); });
    appel.forEach((a) => io.observe(a));
  }
  addEventListener('scroll', defile, { passive: true }); defile();
  if (!btn || !menu) return;
  const ouvrir = (oui) => {
    btn.setAttribute('aria-expanded', oui); btn.querySelector('span').textContent = oui ? 'Fermer' : 'Menu';
    menu.classList.toggle('est-ouvert', oui); document.documentElement.style.overflow = oui ? 'hidden' : '';
  };
  btn.addEventListener('click', () => ouvrir(btn.getAttribute('aria-expanded') !== 'true'));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) ouvrir(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') { ouvrir(false); btn.focus(); } });
  matchMedia('(min-width:66.01rem)').addEventListener('change', () => ouvrir(false));
})();

// Curseur avant / après
document.querySelectorAll('.compare').forEach((c) => {
  const cadre = c.querySelector('.compare__cadre'), range = c.querySelector('input'), g = c.querySelector('.compare__nom--g'), d = c.querySelector('.compare__nom--d');
  let anim = 0, touche = false;
  const poser = (v) => {
    v = Math.max(0, Math.min(100, v)); c.style.setProperty('--pos', v + '%'); range.value = Math.round(v);
    g.style.opacity = v < 14 ? 0 : 1; d.style.opacity = v > 86 ? 0 : 1;
  };
  const debut = () => { cancelAnimationFrame(anim); if (!touche) { touche = true; suivre('avant-apres', { projet: c.dataset.projet || '' }); } };
  const suivi = (e) => { const r = cadre.getBoundingClientRect(); poser((e.clientX - r.left) / r.width * 100); };
  cadre.addEventListener('pointerdown', (e) => { if (e.button) return; debut(); cadre.setPointerCapture(e.pointerId); suivi(e); });
  cadre.addEventListener('pointermove', (e) => { if (cadre.hasPointerCapture(e.pointerId)) suivi(e); });
  range.addEventListener('input', () => { debut(); poser(+range.value); });
  // À l'ouverture de l'accueil : le plan s'efface et découvre la pose, une seule fois.
  if (c.hasAttribute('data-ouverture') && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    poser(100);
    Promise.all([...c.querySelectorAll('img')].map((i) => i.decode().catch(() => {}))).then(() => {
      if (touche) return;
      const t0 = performance.now() + 500, T = 1500;
      const pas = (t) => { const x = Math.max(0, Math.min(1, (t - t0) / T)); poser(100 - 54 * (x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2)); if (x < 1) anim = requestAnimationFrame(pas); };
      anim = requestAnimationFrame(pas);
    });
  }
});

// Envies de l'accueil : l'image suit la ligne survolée
(function () {
  const lignes = [...document.querySelectorAll('.envie')], imgs = [...document.querySelectorAll('.envies__images img')];
  const activer = (i) => { lignes.forEach((l, k) => l.classList.toggle('est-actif', k === i)); imgs.forEach((m, k) => m.classList.toggle('est-actif', k === i)); };
  lignes.forEach((l, i) => { l.addEventListener('mouseenter', () => activer(i)); l.addEventListener('focus', () => activer(i)); });
})();

// Pellicule d'un chantier
document.querySelectorAll('.film').forEach((f) => {
  const [av, ap] = f.parentElement.querySelectorAll('.film-btn'); if (!av) return;
  const etat = () => { av.disabled = f.scrollLeft < 8; ap.disabled = f.scrollLeft > f.scrollWidth - f.clientWidth - 8; };
  const aller = (s) => f.scrollBy({ left: s * f.clientWidth * .6, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  av.addEventListener('click', () => aller(-1)); ap.addEventListener('click', () => aller(1));
  f.addEventListener('scroll', etat, { passive: true }); addEventListener('resize', etat); addEventListener('load', etat); etat();
});

// Filtres du Journal
document.querySelectorAll('.filtres').forEach((z) => {
  z.hidden = false;
  z.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    z.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', x === b));
    document.querySelectorAll('.index li').forEach((li) => { li.hidden = !!b.value && li.dataset.cat !== b.value; });
  });
});

// Formulaire de devis
document.querySelectorAll('form[action*="formspree"]').forEach((form) => {
  const retour = form.querySelector('.retour'), btn = form.querySelector('button[type=submit]'), p = new URLSearchParams(location.search);
  form.noValidate = true;
  ['service', 'objectif'].forEach((n) => { const v = p.get(n), r = v && [...form.querySelectorAll(`[name=${n}]`)].find((x) => x.value === v); if (r) r.checked = true; });
  const joint = form.querySelector('.estimation-jointe'), est = (p.get('estimation') || '').slice(0, 300);
  if (joint && est) {
    joint.hidden = false; joint.querySelector('span').textContent = est; form.estimation.value = est;
    joint.querySelector('button').addEventListener('click', () => { joint.hidden = true; form.estimation.value = ''; });
  }
  const messages = { message: 'Décrivez votre projet en une phrase ou deux.', nom: 'Indiquez votre nom.', email: 'Indiquez un e-mail valide, par exemple vous@exemple.fr.' };
  const verifier = (c) => {
    const ok = c.checkValidity(), zone = c.closest('.champ').querySelector('.erreur');
    c.setAttribute('aria-invalid', !ok); zone.textContent = ok ? '' : messages[c.name]; zone.hidden = ok; return ok;
  };
  const champs = Object.keys(messages).map((n) => form.elements[n]);
  champs.forEach((c) => c.addEventListener('input', () => { if (c.getAttribute('aria-invalid') === 'true') verifier(c); }));
  form.addEventListener('submit', async (e) => {
    e.preventDefault(); retour.textContent = '';
    const faux = champs.filter((c) => !verifier(c));
    if (faux.length) { faux[0].focus(); return; }
    const libelle = btn.textContent; btn.disabled = true; btn.textContent = 'Envoi en cours…';
    try {
      const r = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!r.ok) throw new Error();
      suivre('devis-submit', { service: (form.querySelector('[name=service]:checked') || {}).value || '' });
      const ok = document.querySelector('.envoye'); ok.querySelector('strong').textContent = form.email.value;
      form.hidden = true; ok.hidden = false; ok.focus(); ok.scrollIntoView({ block: 'center' });
    } catch {
      retour.textContent = "L'envoi n'a pas abouti. Réessayez, ou écrivez-nous à contact@ateliers-w.com : votre texte est toujours là.";
      btn.disabled = false; btn.textContent = libelle;
    }
  });
});

// Bannière de confirmation après inscription à la newsletter (?subscribed=1)
(function () {
  const p = new URLSearchParams(location.search);
  if (p.get('subscribed') === '1' || p.get('newsletter') === 'confirmee') {
    const b = document.querySelector('.bandeau-ok');
    if (b) { b.hidden = false; setTimeout(() => { b.hidden = true; }, 7000); }
    suivre('newsletter-confirmed');
  }
})();

// Inscription newsletter (Brevo) sans quitter la page
document.querySelectorAll('form.newsletter__form').forEach((form) => {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    let msg = form.querySelector('.newsletter__retour');
    if (!msg) { msg = document.createElement('p'); msg.className = 'newsletter__retour'; msg.setAttribute('role', 'status'); form.appendChild(msg); }
    const btn = form.querySelector('button[type=submit]');
    if (btn) btn.disabled = true;
    try {
      const r = await fetch(form.action, { method: 'POST', body: new FormData(form) });
      const d = await r.json();
      if (d.success) {
        form.reset();
        msg.textContent = d.message || 'Merci ! Confirmez votre inscription grâce au lien reçu par e-mail.';
      } else {
        msg.textContent = (d.errors && Object.values(d.errors)[0]) || "L'inscription n'a pas pu être enregistrée. Merci de réessayer.";
      }
    } catch {
      msg.textContent = "L'inscription n'a pas pu être enregistrée. Merci de réessayer.";
    }
    if (btn) btn.disabled = false;
  });
});
