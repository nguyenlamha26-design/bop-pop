// BÓP POP — accueil, réglages, langues, et tout ce qui est commun aux jouets.
const SQUISHIES = ['chat', 'pieuvre', 'panda', 'boba', 'grenouille', 'fraise', 'axolotl', 'nuage', 'canard', 'thanhlong', 'avocat', 'toast'];
const JOUETS = {                                                      // modèles, banques de sons et fabrique de chaque jouet
  squishy: { modeles: SQUISHIES, sons: ['mou', 'couine'], creer: (j, m) => new Pate(j, m, 'squishy'), couleur: '#ff5a4f', taille: .9 },
  slime: { modeles: ['galaxie', 'licorne', 'fraise', 'perles', 'miel', 'matcha'], sons: ['slime', 'mousse'], creer: (j, m) => new Pate(j, m, 'slime'), couleur: '#ff9fd0', taille: 1 },
  bulles: { modeles: ['rond', 'coeur', 'etoile', 'patte'], sons: ['bulle'], creer: (j, m) => new Planche(j, m, 'bulles'), couleur: '#1fb8f0', taille: 1 },
  popit: { modeles: ['arc', 'chat', 'coeur', 'fleur'], sons: ['popit'], creer: (j, m) => new Planche(j, m, 'popit'), couleur: '#7a4dff', taille: 1 },
  clavier: { modeles: ['fruits', 'mer', 'bonbon'], sons: ['clavier'], creer: (j, m) => new Planche(j, m, 'clavier'), couleur: '#17b897', taille: 1 },
  savon: { modeles: ['pasteque', 'ocean', 'glace'], sons: ['savon'], creer: (j, m) => new Savon(j, m), couleur: '#8ee35c', taille: 1 },
  billes: { modeles: ['tout', 'lagon', 'bonbons', 'soleil'], sons: ['billes'], creer: (j, m) => new Billes(j, m), couleur: '#ff6fae', taille: 1 },
  coquille: { modeles: ['ciel', 'choco', 'rose', 'or'], sons: ['coquille', 'savon', 'mou'], creer: (j, m) => new Coquille(j, m), couleur: '#ff8a1f', taille: .92 },
  sable: { modeles: ['lagon', 'bonbon', 'galaxie', 'soleil'], sons: ['sable'], creer: (j, m) => new Sable(j, m), couleur: '#2f86f5', taille: 1 },
  creme: { modeles: ['choco', 'fraise', 'matcha', 'licorne'], sons: ['mousse', 'popit', 'billes', 'mou'], creer: (j, m) => new Creme(j, m), couleur: '#ff6a86', taille: 1 },
  gelee: { modeles: ['pasteque', 'orange', 'kiwi', 'thanhlong'], sons: ['tranche', 'slime', 'mou'], creer: (j, m) => new Gelee(j, m), couleur: '#12a874', taille: .94 },
  dominos: { modeles: ['arc', 'chat', 'coeur'], sons: ['domino'], creer: (j, m) => new Dominos(j, m), couleur: '#8a4df5', taille: 1 },
  papier: { modeles: ['lettre', 'devoirs', 'facture', 'journal'], sons: ['papier', 'moteur'], creer: (j, m) => new Papier(j, m), couleur: '#ff8a3c', taille: .92 },
  jet: { modeles: ['cochon', 'voiture', 'tortue', 'carreaux'], sons: ['jet', 'billes', 'slime'], creer: (j, m) => new Jet(j, m), couleur: '#19b5e8', taille: .96 },
  film: { modeles: ['miroir', 'tablette', 'tele'], sons: ['adhesif', 'popit', 'billes'], creer: (j, m) => new Film(j, m), couleur: '#ff7ab8', taille: .96 },
  presse: { modeles: ['canette', 'burger', 'cadeau', 'gateau'], sons: ['ecrase', 'treuil', 'slime', 'coquille', 'mou'], creer: (j, m) => new Presse(j, m), couleur: '#2fc08a', taille: .96 },
  cire: { modeles: ['rouge', 'or', 'menthe', 'violet'], sons: ['slime', 'popit', 'mou', 'mousse', 'papier'], creer: (j, m) => new Cire(j, m), couleur: '#5a5cf0', taille: 1 },
  the: { modeles: ['brun', 'matcha', 'taro', 'fraise'], sons: ['paille', 'aspire', 'billes', 'slime'], creer: (j, m) => new The(j, m), couleur: '#ffb04f', taille: 1 },
  brulee: { modeles: ['vanille', 'choco', 'matcha', 'fraise'], sons: ['jet', 'coquille', 'savon', 'billes', 'sable'], creer: (j, m) => new Brulee(j, m), couleur: '#ff6b5a', taille: .98 },
  popcorn: { modeles: ['beurre', 'caramel', 'fraise', 'arc'], sons: ['popcorn', 'jet', 'mou', 'billes'], creer: (j, m) => new Popcorn(j, m), couleur: '#2fbfe0', taille: 1 },
  ballon: { modeles: ['fete', 'chat', 'coeur', 'etoile'], sons: ['souffle', 'eclate', 'couine'], creer: (j, m) => new Ballons(j, m), couleur: '#5fc8ff', taille: 1 },
  zip: { modeles: ['jean', 'bonbon', 'monstre', 'nuit'], sons: ['zip', 'couine', 'bouton'], creer: (j, m) => new Zip(j, m), couleur: '#ffc22e', taille: .92 },
  toupie: { modeles: ['arc', 'fleur', 'patte', 'galaxie'], sons: ['roue', 'bouton'], creer: (j, m) => new Toupie(j, m), couleur: '#18bfa0', taille: .98 },
  boutons: { modeles: ['fusee', 'bonbon', 'ferme'], sons: ['bouton', 'sonnette'], creer: (j, m) => new Boutons(j, m), couleur: '#ff8f2e', taille: .96 },
  poterie: { modeles: ['ocean', 'corail', 'jade', 'nuit'], sons: ['roue', 'mousse', 'slime'], creer: (j, m) => new Poterie(j, m), couleur: '#a6c94a', taille: 1 },
  carillon: { modeles: ['etoiles', 'chats', 'barres', 'cloches'], sons: ['note'], creer: (j, m) => new Carillon(j, m), couleur: '#38348c', taille: 1 },
  crayon: { modeles: ['soleil', 'rose', 'menthe', 'arc'], sons: ['taille', 'billes'], creer: (j, m) => new Crayon(j, m), couleur: '#ff86b0', taille: 1 },
  mouton: { modeles: ['creme', 'rose', 'arc', 'nuit'], sons: ['moteur', 'mou', 'couine', 'popit'], creer: (j, m) => new Mouton(j, m), couleur: '#7fd06a', taille: 1 },
  cascade: { modeles: ['bonbon', 'espace', 'foret'], sons: ['note', 'billes'], creer: (j, m) => new Cascade(j, m), couleur: '#4a6cf0', taille: .98 },
  newton: { modeles: ['chats', 'perles', 'planetes', 'fruits'], sons: ['domino', 'bouton'], creer: (j, m) => new Newton(j, m), couleur: '#ffb93a', taille: 1 },
  neige: { modeles: ['chat', 'sapin', 'maison', 'ocean'], sons: ['note', 'sable'], creer: (j, m) => new Neige(j, m), couleur: '#5f8df2', taille: 1 },
  zen: { modeles: ['blanc', 'sakura', 'lagon', 'nuit'], sons: ['sable', 'mousse', 'billes', 'mou', 'note'], creer: (j, m) => new Zen(j, m), couleur: '#e58f6a', taille: .98 },
  pinata: { modeles: ['lama', 'etoile', 'licorne', 'cactus'], sons: ['ecrase', 'eclate', 'coquille', 'billes', 'mou', 'papier', 'souffle'], creer: (j, m) => new Pinata(j, m), couleur: '#ff62a8', taille: 1 },
  pince: { modeles: ['rose', 'menthe', 'nuit'], sons: ['treuil', 'bouton', 'mou', 'sonnette', 'couine'], creer: (j, m) => new Pince(j, m), couleur: '#3fa9f5', taille: 1 },
  taupes: { modeles: ['taupe', 'lapin', 'chat', 'monstre'], sons: ['popit', 'mou', 'couine', 'domino', 'note'], creer: (j, m) => new Taupes(j, m), couleur: '#8fd05a', taille: 1 },
  peinture: { modeles: ['arc', 'ocean', 'bonbon', 'galaxie'], sons: ['roue', 'slime', 'popit', 'note', 'papier'], creer: (j, m) => new Peinture(j, m), couleur: '#ff8a5c', taille: 1 },
  diamants: { modeles: ['coeur', 'chat', 'fraise', 'arc'], sons: ['billes', 'bouton', 'note', 'papier'], creer: (j, m) => new Diamants(j, m), couleur: '#8a6bff', taille: .98 },
  mais: { modeles: ['jaune', 'arc', 'rose', 'nuit'], sons: ['popit', 'billes', 'mou', 'couine'], creer: (j, m) => new Mais(j, m), couleur: '#2fbfa0', taille: 1 },
  gratter: { modeles: ['coeur', 'ocean', 'espace', 'gourmand'], sons: ['sable', 'papier', 'mousse', 'note', 'couine'], creer: (j, m) => new Gratter(j, m), couleur: '#ff7a9e', taille: .98 },
  gazon: { modeles: ['prairie', 'fleurs', 'automne', 'lune'], sons: ['moteur', 'papier', 'note'], creer: (j, m) => new Gazon(j, m), couleur: '#3fae6a', taille: 1 },
  vis: { modeles: ['bois', 'robot', 'bonbon', 'nuit'], sons: ['moteur', 'bouton', 'domino', 'note', 'popit'], creer: (j, m) => new Visser(j, m), couleur: '#2fa8d8', taille: 1 },
  gigogne: { modeles: ['poupee', 'chat', 'ours', 'lapin'], sons: ['bouton', 'domino', 'popit', 'coquille', 'mou', 'note', 'couine'], creer: (j, m) => new Gigogne(j, m), couleur: '#f2b02e', taille: 1 },
  artifice: { modeles: ['ville', 'lac', 'neige', 'lanternes'], sons: ['souffle', 'zip', 'eclate', 'popcorn'], creer: (j, m) => new Artifice(j, m), couleur: '#4a3aa8', taille: 1 },
};
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const Memoire = { lire(k, d) { try { return JSON.parse(localStorage.getItem('bop.' + k)) ?? d; } catch { return d; } }, ecrire(k, v) { try { localStorage.setItem('bop.' + k, JSON.stringify(v)); } catch { /* stockage bloqué */ } } };
const doucement = matchMedia('(prefers-reduced-motion: reduce)').matches, contrasteSys = matchMedia('(prefers-contrast: more)').matches;
const R = { muet: false, volume: 85, volAmb: 50, amb: 'rien', auto: false, bruits: true, vibre: true, calme: doucement, contraste: contrasteSys, ...Memoire.lire('reglages', {}), auto: false };
let langue = [new URLSearchParams(location.search).get('lang'), Memoire.lire('langue'), ...(navigator.languages || []).map((l) => l.slice(0, 2)), 'fr'].find((l) => TEXTES[l]);
let T = TEXTES[langue];
const nomModele = (jouet, m) => T.noms[{ slime: m + '-s', popit: m + '-p', dominos: m + '-p', creme: m + '-s', cire: m + '-c', the: m + '-t', brulee: m + '-t', popcorn: m + '-t', ballon: m + '-b', zip: m + '-z', toupie: m + '-f', boutons: m + '-m', poterie: m + '-e', carillon: m + '-n', crayon: m + '-y', mouton: m + '-w', cascade: m + '-k', newton: m + '-o', neige: m + '-g', zen: m + '-j', pinata: m + '-h', pince: m + '-v', taupes: m + '-x', peinture: m + '-a', diamants: m + '-d', mais: m + '-q', gratter: m + '-i', gazon: m + '-r', vis: m + '-l', gigogne: m + '-u', artifice: m + '-1' }[jouet]] || T.noms[m];

// ---- le jeu en cours, partagé avec les jouets
const Jeu = {
  toile: $('#toile'), toileGL: $('#toile-gl'), ctx: $('#toile').getContext('2d'), L: 0, H: 0, cote: 0, ox: 0, oy: 0, dpr: 1, trouves: new Set(Memoire.lire('trouves', [])), id: null, jouet: null, curseur: { x: .5, y: .5, bas: false },
  get doux() { return R.calme; },
  pret() { $('#scene').removeAttribute('aria-busy'); },
  son(b, x, y, o = {}) { Sons.jouer(b, { x, ...o }); if (R.bruits) this.ecrire(b, x, y); },
  ecrire(b, x, y) {
    const t = performance.now(); if (t - (this.tb || 0) < 95) return; this.tb = t; const L = T.bruit[b], n = document.createElement('b'); n.textContent = L[Math.random() * L.length | 0];
    n.style.left = Math.max(50, Math.min(this.L - 50, this.ox + x * this.cote + alea(-24, 24))) + 'px'; n.style.top = this.oy + y * this.cote - 58 + 'px'; n.style.setProperty('--r', alea(-12, 12) + 'deg'); const z = $('#bruits'); z.append(n); if (z.children.length > 9) z.firstChild.remove(); setTimeout(() => n.remove(), 820);
  },
  vibrer(ms) { if (R.vibre && navigator.vibrate && navigator.userActivation?.hasBeenActive !== false) navigator.vibrate(ms); },
  compter() { this.total = (this.total || 0) + 1; },
  dire(t) { if (!(performance.now() < this.annonce)) $('#message').textContent = t; },
  reste(n) { clearTimeout(this.tr); if (this.annonce && performance.now() < this.annonce) return; this.tr = setTimeout(() => { if (this.id && !(performance.now() < this.annonce)) $('#message').textContent = T.reste(n); }, 160); },
  fini(quoi, qui) {
    let t = T.fini[quoi]; if (quoi === 'coquille') { this.trouves.add(qui); Memoire.ecrire('trouves', [...this.trouves]); t = `${t(T.noms[qui])} ${T.trouves(this.trouves.size, SQUISHIES.length)}`; } else if (typeof t === 'function') t = t(qui);
    this.annonce = performance.now() + (quoi === 'coquille' ? 0 : 2200); clearTimeout(this.tr); $('#message').textContent = t; this.vibrer([20, 40, 20]);
  },
  mesurer() {
    const s = $('#scene'), L = s.clientWidth, H = s.clientHeight; if (!L || !this.id) return; const haut = $('.barre').getBoundingClientRect().bottom + 8, bas = $('.bas').getBoundingClientRect().top - 6, dispo = bas - haut;
    this.dpr = Math.min(2, devicePixelRatio || 1); this.L = L; this.H = H; this.cote = Math.min(L * .97, dispo) * JOUETS[this.id].taille; this.ox = (L - this.cote) / 2; this.oy = haut + (dispo - this.cote) / 2;
    for (const c of [this.toile, this.toileGL]) { c.width = L * this.dpr; c.height = H * this.dpr; } this.ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
  },
  versJouet(e) { return [(e.clientX - this.ox) / this.cote, (e.clientY - this.oy) / this.cote]; },
};
function ouvrirJouet(id, modele) {
  const d = JOUETS[id]; Jeu.jouet?.detruire(); const change = Jeu.id !== id; Jeu.id = id; Jeu.modele = modele && d.modeles.includes(modele) ? modele : d.modeles[0]; Jeu.annonce = 0; clearTimeout(Jeu.tr);
  $('#accueil').hidden = true; $('#jeu').hidden = false; $('#jeu').style.setProperty('--fond-jeu', R.contraste ? '' : d.couleur); if (change) $('#fond').src = `rendus/fonds/${id}.webp`; $('#message').textContent = ''; $('#bruits').textContent = '';
  if (id === 'coquille' && Jeu.trouves.size) $('#message').textContent = T.trouves(Jeu.trouves.size, SQUISHIES.length);
  ecrireJeu(); Jeu.mesurer(); Jeu.ctx.clearRect(0, 0, Jeu.L, Jeu.H); $('#scene').setAttribute('aria-busy', 'true'); Jeu.doigts?.clear(); Jeu.curseur = { x: .5, y: .5, bas: false }; $('#curseur').hidden = true;
  Jeu.jouet = d.creer(Jeu, Jeu.modele); d.sons.forEach((b) => Sons.charger(b)); if (change) $('#nom-jouet').focus({ preventScroll: true }); demarrer();
}
function ecrireJeu() {
  const id = Jeu.id; if (!id) return; const [n, a] = T.jouets[id]; $('#nom-jouet').textContent = n; $('#aide').textContent = a; $('#scene').setAttribute('aria-label', `${n}, ${nomModele(id, Jeu.modele)}. ${T.clavierAide}`); document.title = `${n} — BÓP POP`;
  $('#modeles').setAttribute('aria-label', T.modeles);
  $('#modeles').replaceChildren(...JOUETS[id].modeles.map((m) => { const b = document.createElement('button'), i = new Image(); b.type = 'button'; b.setAttribute('aria-pressed', m === Jeu.modele); b.setAttribute('aria-label', nomModele(id, m)); b.title = nomModele(id, m); i.src = `rendus/vignettes/${id}-${m}.webp`; i.alt = ''; b.append(i); b.onclick = () => { ouvrirJouet(id, m); $('#modeles [aria-pressed=true]')?.focus(); }; return b; }));
  $('#modeles [aria-pressed=true]')?.scrollIntoView({ inline: 'center', block: 'nearest' });
}
function fermerJouet() { const id = Jeu.id; Jeu.jouet?.detruire(); Jeu.jouet = null; Jeu.id = null; $('#jeu').hidden = true; $('#accueil').hidden = false; document.title = T.titre; if (id) $(`[data-jouet=${id}]`)?.focus(); }
function router() { const id = location.hash.slice(1); if (JOUETS[id]) { if (Jeu.id !== id) ouvrirJouet(id); } else if (Jeu.id) fermerJouet(); }

// ---- boucle d'animation
let tourne = false, avant = 0;
function demarrer() { if (!tourne) { tourne = true; avant = performance.now(); requestAnimationFrame(tour); } }
function tour(t) {
  if (!Jeu.jouet) { tourne = false; return; } const dt = Math.min(.034, Math.max(.001, (t - avant) / 1000)); avant = t;
  if (R.auto && !Jeu.doigts.size && !$('#reglages').open) robot(dt); else if (Jeu.robot) { Jeu.jouet.haut('robot'); Jeu.robot = null; }
  Jeu.jouet.image(dt); requestAnimationFrame(tour);
}
// Mains libres : un doigt tranquille qui sait jouer avec chaque jouet.
function robot(dt) {
  const j = Jeu.jouet, r = Jeu.robot ||= { t: .5, x: .5, y: .5, bas: false }; r.t -= dt;
  if (j.geste) {                                                      // le jouet propose lui-même son prochain geste
    if (!r.g) { if (r.t > 0) return; r.g = j.geste(); if (!r.g) { r.t = .4; return; } r.i = 0; r.t = r.g.tenir || 0; [r.x, r.y] = r.g.pts[0]; j.bas('robot', r.x, r.y); return; }
    if (r.t > 0) return; let k = r.g.v * dt; const P = r.g.pts; while (k > 0 && r.i < P.length - 1) { const [x, y] = P[r.i + 1], l = Math.hypot(x - r.x, y - r.y); if (l <= k) { r.x = x; r.y = y; r.i++; } else { r.x += (x - r.x) * k / l; r.y += (y - r.y) * k / l; } k -= l; }
    if (P.length > 1) j.bouge('robot', r.x, r.y); if (r.i >= P.length - 1) { j.haut('robot'); r.t = r.g.pause; r.g = null; } return;
  }
  if (r.bas) { const k = Math.min(1, dt * (Jeu.id === 'slime' || Jeu.id === 'billes' ? 1.6 : 4)); r.x += (r.cx - r.x) * k; r.y += (r.cy - r.y) * k; j.bouge('robot', r.x, r.y); }
  if (r.t > 0) return;
  if (r.bas && (!['slime', 'billes', 'savon'].includes(Jeu.id) || --r.n <= 0)) { j.haut('robot'); r.bas = false; r.t = { squishy: 1.5, clavier: .09, bulles: .42, popit: .5, coquille: .65 }[Jeu.id] || .5; if (Jeu.id === 'coquille' && j.ouvert > 3.5) j.neuf(); return; }
  if (!r.bas) {
    let c = null; if (j.cases) { const L = j.cases.filter((_, i) => (j.prof ? j.prof[i] < 3 : !j.etat[i])); c = L[Math.random() * L.length | 0]; } else if (j.pieces) { const L = j.pieces.filter((p) => p.e < 2 && Math.hypot(p.c[0] - .5, p.c[1] - .5) < .36), F = L.filter((p) => p.e === 1); c = (F[0] || L[Math.random() * L.length | 0])?.c; }
    const a = alea(0, 6.283), q = alea(0, .24); [r.x, r.y] = c || [.5 + q * Math.cos(a), .52 + q * Math.sin(a)]; r.cx = r.x; r.cy = r.y; if (!c) { r.cx += alea(-.14, .14); r.cy += alea(-.14, .14); } j.bas('robot', r.x, r.y); r.bas = true; r.n = 5;
  } else { const a = alea(0, 6.283), q = alea(.08, .3); r.cx = .5 + q * Math.cos(a); r.cy = .5 + q * Math.sin(a); }
  r.t = { squishy: 1.7, slime: .9, billes: .7, savon: .55, clavier: .07, coquille: .1 }[Jeu.id] || .12;
}

// ---- doigts, souris, clavier
Jeu.doigts = new Set(); const scene = $('#scene');
scene.addEventListener('pointerdown', (e) => { if (e.button > 0 || !Jeu.jouet) return; Sons.reveiller(); lancerAmbiance(); try { scene.setPointerCapture(e.pointerId); } catch { /* pointeur déjà levé */ } if (Jeu.robot) { Jeu.jouet.haut('robot'); Jeu.robot = null; } Jeu.doigts.add(e.pointerId); $('#curseur').hidden = true; Jeu.jouet.bas(e.pointerId, ...Jeu.versJouet(e)); });
scene.addEventListener('pointermove', (e) => { if (!Jeu.doigts.has(e.pointerId)) return; for (const c of e.getCoalescedEvents?.() || []) Jeu.jouet?.bouge(e.pointerId, ...Jeu.versJouet(c)); Jeu.jouet?.bouge(e.pointerId, ...Jeu.versJouet(e)); });
for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) scene.addEventListener(n, (e) => { if (Jeu.doigts.delete(e.pointerId)) Jeu.jouet?.haut(e.pointerId); });
scene.addEventListener('contextmenu', (e) => e.preventDefault());
const FLECHES = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }, touches = new Map();
function montrerCurseur() { const c = Jeu.curseur, n = $('#curseur'); n.hidden = false; n.style.left = Jeu.ox + c.x * Jeu.cote + 'px'; n.style.top = Jeu.oy + c.y * Jeu.cote + 'px'; n.classList.toggle('appuie', c.bas); }
addEventListener('keydown', (e) => {
  if (!Jeu.jouet || $('#reglages').open || e.ctrlKey || e.metaKey || e.altKey) return; const c = Jeu.curseur, j = Jeu.jouet;
  if (e.key === 'Escape') { location.hash = ''; return; }
  const surScene = document.activeElement === scene || document.activeElement === document.body || document.activeElement === $('#nom-jouet'); if (!surScene) return;
  if (FLECHES[e.key]) {
    e.preventDefault(); if (document.activeElement !== scene) scene.focus(); const [dx, dy] = FLECHES[e.key];
    if (j.cases) { let m = null, md = 9; for (const [x, y] of j.cases) { const a = (x - c.x) * dx + (y - c.y) * dy, b = Math.abs((x - c.x) * dy) + Math.abs((y - c.y) * dx); if (a > .012 && a + b * 2.2 < md) { md = a + b * 2.2; m = [x, y]; } } if (m) [c.x, c.y] = m; } else { c.x = Math.max(.08, Math.min(.92, c.x + dx * .055)); c.y = Math.max(.08, Math.min(.92, c.y + dy * .055)); }
    if (c.bas) j.bouge('clavier', c.x, c.y); montrerCurseur();
  } else if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); if (e.repeat) return; if (document.activeElement !== scene) scene.focus(); Sons.reveiller(); lancerAmbiance(); if (j.cases && j.trouver(c.x, c.y) < 0) [c.x, c.y] = j.cases[0]; c.bas = true; j.bas('clavier', c.x, c.y); montrerCurseur(); }
  else if (Jeu.id === 'clavier' && /^[\p{L}\p{N}]$/u.test(e.key)) { if (e.repeat || touches.has(e.code)) return; Sons.reveiller(); const i = e.key.toLowerCase().codePointAt(0) * 7 % j.cases.length; touches.set(e.code, i); j.appuyer(i); }
  else if (e.key.toLowerCase() === 'n') j.neuf();
});
function leverClavier(e) { const c = Jeu.curseur; if ((!e || e.key === ' ' || e.key === 'Enter') && c.bas) { c.bas = false; Jeu.jouet?.haut('clavier'); if (Jeu.id) montrerCurseur(); } if (e && touches.has(e.code)) { Jeu.jouet?.relacher?.(touches.get(e.code)); touches.delete(e.code); } }
addEventListener('keyup', leverClavier); addEventListener('blur', () => { leverClavier(); for (const i of touches.values()) Jeu.jouet?.relacher?.(i); touches.clear(); });
scene.addEventListener('focus', () => { if (scene.matches(':focus-visible')) montrerCurseur(); }); scene.addEventListener('blur', () => { $('#curseur').hidden = true; });

// ---- réglages
function lancerAmbiance() { if (Jeu.ambLancee !== R.amb) { Jeu.ambLancee = R.amb; Sons.ambiance(R.amb); } }
function appliquer() { Sons.muet = R.muet; Sons.volume = R.volume / 100; Sons.volumeAmbiance = R.volAmb / 100; document.documentElement.classList.toggle('contraste', R.contraste); document.documentElement.classList.toggle('doux', R.calme); if (Jeu.id) $('#jeu').style.setProperty('--fond-jeu', R.contraste ? '' : JOUETS[Jeu.id].couleur); $$('[data-action=son]').forEach((b) => { b.firstElementChild.src = `rendus/icones/${R.muet ? 'muet' : 'son'}.webp`; b.setAttribute('aria-label', R.muet ? T.sonOff : T.son); b.title = R.muet ? T.sonOff : T.son; }); const { auto, ...garde } = R; Memoire.ecrire('reglages', garde); }
function ecrireReglages() {
  $('#ambiances').innerHTML = ['rien', 'pluie', 'mer', 'feu', 'chat', 'foret'].map((a) => `<label><input type="radio" name="amb" value="${a}" ${R.amb === a ? 'checked' : ''}><img src="rendus/icones/${a === 'rien' ? 'muet' : a}.webp" alt="" width="46" height="46">${T.amb[a]}</label>`).join('');
  $('#options').innerHTML = ['auto', 'bruits', 'vibre', 'calme', 'contraste'].filter((o) => o !== 'vibre' || navigator.vibrate).map((o) => `<label><img src="rendus/icones/${o}.webp" alt="" width="44" height="44"><span><strong>${T[o][0]}</strong><small id="aide-${o}">${T[o][1]}</small></span><input type="checkbox" role="switch" name="${o}" aria-label="${T[o][0]}" aria-describedby="aide-${o}" ${R[o] ? 'checked' : ''}></label>`).join('');
  $('#volume').value = R.volume; $('#volume-ambiance').value = R.volAmb;
}
$('#reglages').addEventListener('input', (e) => {
  const c = e.target; Sons.reveiller(); if (c.name === 'amb') { R.amb = c.value; if (R.amb !== 'rien' && R.muet) R.muet = false; } else if (c.type === 'checkbox') R[c.name] = c.checked; else if (c.id === 'volume') R.volume = +c.value; else if (c.id === 'volume-ambiance') R.volAmb = +c.value; appliquer(); lancerAmbiance();
});
$('#volume').addEventListener('change', () => Sons.charger('bulle').then(() => Sons.jouer('bulle')));
$('#reglages').addEventListener('click', (e) => { if (e.target === e.currentTarget) e.currentTarget.close(); });
document.addEventListener('click', (e) => {
  const a = e.target.closest('[data-action]')?.dataset.action; if (!a) return; Sons.reveiller(); lancerAmbiance();
  if (a === 'son') { R.muet = !R.muet; appliquer(); } if (a === 'reglages') { ecrireReglages(); $('#reglages').showModal(); } if (a === 'retour') location.hash = ''; if (a === 'neuf') Jeu.jouet?.neuf();
});

// ---- langues
function ecrireTout() {
  T = TEXTES[langue]; document.documentElement.lang = langue; document.title = T.titre; $$('[data-t]').forEach((n) => (n.textContent = T[n.dataset.t])); $('#passer').textContent = T.passer; $('#langues').setAttribute('aria-label', T.langue);
  $('#langues').replaceChildren(...[['fr', 'Français'], ['en', 'English'], ['vi', 'Tiếng Việt']].map(([l, n]) => { const b = document.createElement('button'); b.type = 'button'; b.lang = l; b.textContent = innerWidth < 480 ? l.toUpperCase() : n; b.setAttribute('aria-label', n); b.setAttribute('aria-pressed', l === langue); b.onclick = () => { langue = l; Memoire.ecrire('langue', l); ecrireTout(); $(`#langues [lang=${l}]`).focus(); }; return b; }));
  for (const a of ['retour', 'reglages', 'neuf']) $$(`[data-action=${a}]`).forEach((b) => { b.setAttribute('aria-label', T[a]); b.title = T[a]; });
  $('#etagere').replaceChildren(...Object.keys(JOUETS).map((id) => { const li = document.createElement('li'), b = document.createElement('button'); b.type = 'button'; b.dataset.jouet = id; b.innerHTML = `<img src="rendus/niches/${id}.webp" alt="" width="640" height="640"><span>${T.jouets[id][0]}</span>`; b.onclick = () => { Sons.reveiller(); lancerAmbiance(); location.hash = id; }; li.append(b); return li; }));
  ecrireReglages(); appliquer(); ecrireJeu();
}
Sons.surErreur(() => { if (Jeu.id) $('#message').textContent = T.sansSon; });
addEventListener('resize', () => Jeu.mesurer()); addEventListener('hashchange', router); document.fonts?.ready.then(() => Jeu.mesurer());
ecrireTout(); router();
