// BÓP POP — machine à pince, tape-taupes, peinture tourbillon, broderie diamant, maïs à égrener
// (images Blender : outils/blender/trouvailles.py). Aides communes : machines.js, ateliers.js, douceurs.js et fantaisies.js.
const proche = (L, x, y, max) => { let r = null, m = max; for (const p of L) { const q = Math.hypot(p.x - x, p.y - y); if (q < m) { m = q; r = p; } } return r; };
const briller = (c, X, Y, T, t, n, d = 1.5) => { if (t > 0 && t < d + n * .1) for (let k = 0; k < n; k++) { const u = (t - k * .1) / .8; if (u > 0 && u < 1) etincelle(c, X + (.14 + .72 * ((k * .618) % 1)) * T, Y + (.12 + .66 * ((k * .382 + .2) % 1)) * T, T * .045, Math.sin(u * Math.PI)); } };

// ---- Machine à pince : on glisse pour placer la pince, on lâche pour la faire descendre
const LOTS = { rose: ['chat', 'fraise', 'axolotl', 'nuage'], menthe: ['grenouille', 'canard', 'panda', 'avocat'], nuit: ['pieuvre', 'thanhlong', 'boba', 'toast'] };
const RPE = .066, SOL_P = .665, REPOS = [.19, .165], GAUCHE_P = .295, DROITE_P = .895, BUT_PINCE = 10;
class Pince {
  constructor(jeu, nom) { this.jeu = jeu; this.nom = nom; this.doigts = new Map(); this.x = .5; this.y = REPOS[1]; this.etat = 'libre'; this.t = 0; this.temps = 0; this.lots = []; charge(this, [`pince/${nom}-fond`, `pince/${nom}-avant`, 'pince/griffe-0', 'pince/griffe-1', ...LOTS[nom].map((n) => `squishies/${n}-calme`)], (im) => { [this.f, this.av, ...this.g] = im; this.im = im.slice(4); this.g.length = 2; this.remplir(); jeu.reste(BUT_PINCE); }); }
  remplir() { this.L = uns(BUT_PINCE, (k) => ({ x: .36 + .125 * (k % 5) + (k > 4 ? -.02 : .01), y: .05 - .16 * (k / 5 | 0) - alea(0, .05), vx: 0, vy: 0, a: alea(-.4, .4), k: k % 4 })); this.prise = null; this.etat = 'libre'; }
  peluche(c, p, x, y, s, a = 0) { const im = this.im[p.k], e = cadre(im, 1.04); c.save(); c.translate(x, y); c.rotate(a); c.drawImage(im, e.x * im.width, e.y * im.height, e.s * im.width, e.s * im.height, -s / 2, -s / 2, s, s); c.restore(); }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.jeu.vibrer(8); this.doigts.set(id, { x }); Sons.jouer('bouton', { v: .45, x }); }
  bouge(id, x) { const d = this.doigts.get(id); if (d) d.x = x; }
  haut(id) { const d = this.doigts.get(id); this.doigts.delete(id); if (d && this.etat === 'libre' && this.L.length) { this.but = borne(d.x, GAUCHE_P + .05, DROITE_P - .05); this.etat = 'aller'; Sons.jouer('bouton', { v: .6, ton: .8 }); } }
  physique(dt) {
    const n = 3, h = dt / n; for (let s = 0; s < n; s++) {
      for (const p of this.L) { p.vy += 2.4 * h; p.vx *= Math.exp(-h * 3); p.x += p.vx * h; p.y += p.vy * h; }
      for (let i = 0; i < this.L.length; i++) for (let j = i + 1; j < this.L.length; j++) { const a = this.L[i], b = this.L[j], dx = b.x - a.x, dy = b.y - a.y, q = Math.hypot(dx, dy) || 1e-4, r = RPE * 2 - q; if (r > 0) { const u = dx / q, v = dy / q, w = (b.vx - a.vx) * u + (b.vy - a.vy) * v; a.x -= u * r * .5; a.y -= v * r * .5; b.x += u * r * .5; b.y += v * r * .5; if (w < 0) { a.vx += w * .55 * u; a.vy += w * .55 * v; b.vx -= w * .55 * u; b.vy -= w * .55 * v; } } }
      for (const p of this.L) { if (p.x < GAUCHE_P + RPE) { p.x = GAUCHE_P + RPE; p.vx = Math.abs(p.vx) * .2; } if (p.x > DROITE_P - RPE) { p.x = DROITE_P - RPE; p.vx = -Math.abs(p.vx) * .2; } if (p.y > SOL_P - RPE) { if (p.vy > .6) Sons.jouer('mou', { v: .18, ton: 1.3, x: p.x }); p.y = SOL_P - RPE; p.vy = 0; } p.a += (p.vx * 5 - p.a * .8) * h; }
    }
  }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; this.t += dt; this.physique(dt); const vers = (a, b, v) => a + borne(b - a, -v * dt, v * dt), d = [...this.doigts.values()][0]; let bruit = 0; const x0 = this.x;
    if (this.etat === 'libre') { if (d) this.x = vers(this.x, borne(d.x, GAUCHE_P + .05, DROITE_P - .05), 1.1); if (!this.L.length && !this.gagne && this.t > 2.6) { this.remplir(); this.jeu.reste(BUT_PINCE); } }
    else if (this.etat === 'aller') { this.x = vers(this.x, this.but, 1.1); if (Math.abs(this.x - this.but) < .004) this.etat = 'descend'; }
    else if (this.etat === 'descend') { const S = this.L.filter((p) => Math.abs(p.x - this.x) < .085).sort((a, b) => a.y - b.y)[0], fond = S ? S.y - .098 : SOL_P - .15; this.y = vers(this.y, fond, .5); bruit = 1; if (this.y >= fond - .003) { this.etat = 'ferme'; this.t = 0; this.vise = S; Sons.jouer('bouton', { v: .7, ton: .7, x: this.x }); if (S) this.jeu.son('mou', S.x, S.y - .05, { v: .6 }); this.jeu.vibrer(18); } }
    else if (this.etat === 'ferme') { if (this.vise) this.x = vers(this.x, this.vise.x, .3); if (this.t > .38) { this.etat = 'monte'; if (this.vise) { this.L = this.L.filter((p) => p !== this.vise); this.prise = this.vise; } this.vise = null; } }
    else if (this.etat === 'monte') { this.y = vers(this.y, REPOS[1], .42); bruit = 1; if (this.y <= REPOS[1] + .003) { this.etat = this.prise ? 'porte' : 'libre'; this.t = 0; } }
    else if (this.etat === 'porte') { this.x = vers(this.x, REPOS[0], .6); if (this.x <= REPOS[0] + .003) { this.etat = 'lache'; this.t = 0; } }
    else if (this.etat === 'lache' && this.t > .22) { this.chute = { ...this.prise, x: this.x, y: this.y + .125, vy: 0 }; this.prise = null; Sons.jouer('bouton', { v: .5, ton: 1.2, x: .2 }); this.etat = 'libre'; this.t = 0; }
    if (Math.abs(this.x - x0) > .0004) bruit = Math.max(bruit, .8); Sons.boucle('treuil', bruit * .26, bruit === 1 ? 1.25 : 1.6); const bal = doux ? 0 : (this.bal = (this.bal || 0) + ((x0 - this.x) / dt * .22 - (this.bal || 0)) * Math.min(1, dt * 5)) + .012 * Math.sin(this.temps * 2);
    if (this.chute) { this.chute.vy += 2.6 * dt; this.chute.y += this.chute.vy * dt; if (this.chute.y > .82) { this.gagne = { ...this.chute, t: 0 }; this.chute = null; this.jeu.son('sonnette', .3, .72, { v: .5 }); Sons.jouer('couine', { v: .5, i: 1 + (Math.random() * 2 | 0), delai: .25 }); this.jeu.vibrer([15, 30, 15]); const r = this.L.length; this.t = 0; if (r) this.jeu.reste(r); else this.jeu.fini('pince'); } }
    ombre(c, T, dpr, () => c.drawImage(this.f, X, Y, T, T)); const S = RPE * 2.3 * T; c.save(); c.shadowColor = 'rgba(40,10,60,.35)'; c.shadowBlur = T * .015 * dpr; c.shadowOffsetY = T * .008 * dpr;
    for (const p of [...this.L].sort((a, b) => a.y - b.y)) if (p.y > -.1) this.peluche(c, p, X + p.x * T, Y + p.y * T, S, p.a); if (this.chute) this.peluche(c, this.chute, X + this.chute.x * T, Y + this.chute.y * T, S);
    c.strokeStyle = '#e8ecf6'; c.lineWidth = T * .011; c.beginPath(); c.moveTo(X + this.x * T, Y + .085 * T); c.lineTo(X + this.x * T, Y + (this.y + .01) * T); c.stroke(); c.translate(X + this.x * T, Y + this.y * T); c.rotate(bal); const G = .25 * T, serre = this.etat === 'ferme' ? this.t > .12 : this.prise && this.etat !== 'lache'; if (this.prise) this.peluche(c, this.prise, 0, .112 * T, S); c.drawImage(this.g[serre ? 1 : 0], -G / 2, -.02 * T, G, G); c.restore();
    c.drawImage(this.av, X, Y, T, T);
    if (this.gagne) { const g = this.gagne; g.t += dt; const u = doux ? 1 : 1 + .35 * Math.sin(Math.min(1, g.t * 2.4) * Math.PI), e = lisse(0, .3, g.t) * (1 - lisse(1.7, 2.1, g.t)); ombre(c, T * .6, dpr, () => this.peluche(c, g, X + .235 * T, Y + (.8 - (doux ? 0 : .12 * lisse(0, .4, g.t))) * T, .25 * T * e * u, doux ? 0 : .14 * Math.sin(g.t * 9) * (1 - g.t / 2.1))); for (let k = 0; k < 6; k++) { const a = k * 1.047 + .3, q = g.t - .1 - k * .06; if (q > 0 && q < .6) etincelle(c, X + (.235 + .17 * Math.cos(a)) * T, Y + (.7 + .15 * Math.sin(a)) * T, T * .035, Math.sin(q / .6 * Math.PI)); } if (g.t > 2.1) this.gagne = null; }
  }
  geste() { if (this.etat !== 'libre' || !this.L.length || this.gagne || this.L.some((p) => Math.abs(p.vy) > .6)) return null; const p = this.L[Math.random() * this.L.length | 0]; return { pts: [[this.x, .4], [p.x, .42]], v: .45, tenir: .2, pause: 1 }; }
  neuf() { if (this.pret) { this.remplir(); this.chute = this.gagne = null; this.y = REPOS[1]; this.jeu.reste(BUT_PINCE); Sons.jouer('mou', { v: .7 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Tape-taupes : elles sortent de neuf trous, un petit coup de maillet et hop
const TROUS = uns(9, (k) => [.5 + (k % 3 - 1) * .291, .5 + ((k / 3 | 0) - 1) * .25]), RX_T = .119, RY_T = .08, IM_T = .43, BUT_TAUPE = 20;
class Taupes {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Set(); this.cases = TROUS; this.M = uns(9, () => ({ h: 0, e: 0, t: 0, d: 0 })); this.n = 0; this.temps = 0; this.suite = .6; this.fin = 0; this.coup = 9; this.lieu = [.5, .5]; charge(this, [`taupes/${nom}`, `taupes/${nom}-a`, `taupes/${nom}-b`, 'taupes/maillet'], (im) => { [this.p, this.a, this.b, this.m] = im; jeu.reste(BUT_TAUPE); }); }
  trouver(x, y) { return TROUS.findIndex(([u, v]) => Math.abs(u - x) < .135 && y < v + .1 && y > v - .15); }
  bas(id, x, y) {
    if (!this.pret) return; this.jeu.compter(); this.coup = 0; this.lieu = [x, y]; let i = -1; TROUS.forEach(([u, v], k) => { const m = this.M[k]; if (m.e === 1 && m.h > .3 && Math.abs(u - x) < .14 && y < v + .1 && y > v - .27) i = k; });
    if (i < 0) { Sons.jouer('domino', { v: .3, ton: .55, x }); this.jeu.vibrer(8); return; } const m = this.M[i]; m.e = 2; m.t = 0; mot(this.jeu, 'coup', x, TROUS[i][1] - .2); Sons.jouer('mou', { v: .8, ton: 1.1, x }); Sons.jouer('couine', { v: .4, ton: alea(1.1, 1.5), i: 5 + (Math.random() * 6 | 0), delai: .04, x }); this.jeu.vibrer(24); if (this.fin) return; this.n++; if (this.n < BUT_TAUPE) this.jeu.reste(BUT_TAUPE - this.n); else { this.fin = 1e-4; this.jeu.fini('taupes'); uns(5, (k) => Sons.jouer('note', { v: .4, i: [0, 2, 4, 7, 4][k], delai: .2 + k * .11, juste: true })); }
  }
  bouge() {} haut() {}
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; this.coup += dt; const dehors = this.M.filter((m) => m.e === 1).length;
    if (this.fin) { this.fin += dt; if (this.fin < 2.6) this.M.forEach((m, k) => { if (!m.e && this.fin > .7 + k * .06) { m.e = 1; m.t = 0; m.d = 9; } }); else if (this.fin > 4.2) { this.fin = 0; this.n = 0; this.jeu.reste(BUT_TAUPE); this.M.forEach((m) => { if (m.e === 1) m.e = 3; }); } }
    else if ((this.suite -= dt) <= 0 && dehors < (doux ? 2 : 3)) { this.suite = alea(.45, 1); const L = this.M.filter((m) => !m.e && m.h < .02), m = L[Math.random() * L.length | 0]; if (m) { m.e = 1; m.t = 0; m.d = doux ? 99 : alea(2.2, 3.4); Sons.jouer('popit', { v: .22, ton: alea(1, 1.4), x: TROUS[this.M.indexOf(m)][0] }); } }
    for (const m of this.M) { m.t += dt; if (m.e === 1 && m.t > m.d && !this.fin) m.e = 3; if (m.e === 2 && m.t > .42) m.e = 3; m.h += ((m.e === 1 || m.e === 2 ? 1 : 0) - m.h) * Math.min(1, dt * (m.e === 1 ? 13 : 9)); if (m.e === 3 && m.h < .03) { m.e = 0; m.h = 0; } }
    ombre(c, T, dpr, () => c.drawImage(this.p, X, Y, T, T)); const S = IM_T * T;
    TROUS.forEach(([u, v], k) => { const m = this.M[k]; if (m.h < .02) return; const x = X + u * T, y = Y + v * T; c.save(); c.beginPath(); c.ellipse(x, y, RX_T * T, RY_T * T, 0, 0, Math.PI); c.lineTo(x - RX_T * T, y - .02 * T); c.lineTo(x - .2 * T, y - .06 * T); c.lineTo(x - .2 * T, y - .5 * T); c.lineTo(x + .2 * T, y - .5 * T); c.lineTo(x + .2 * T, y - .06 * T); c.lineTo(x + RX_T * T, y - .02 * T); c.closePath(); c.clip(); const tape = m.e === 2 ? Math.sin(Math.min(1, m.t / .3) * Math.PI) * (doux ? .08 : .26) : 0, danse = this.fin && m.e === 1 && !doux ? .02 * Math.sin(this.fin * 11 + k) : 0, bouge = !doux && m.e === 1 ? .03 * Math.sin(m.t * 5) : 0; c.translate(x, y + (.1 + (1 - m.h) * .36 + danse) * T); c.rotate(bouge); c.scale(1 + tape * .6, 1 - tape); c.drawImage(m.e === 2 || (m.e === 3 && m.touche) ? this.b : this.a, -S / 2, -.2 * T - S / 2, S, S); c.restore(); m.touche = m.e === 2 || (m.e === 3 && m.touche); if (m.e === 2) for (let q = 0; q < 4; q++) { const a = this.temps * (doux ? 0 : 5) + q * 1.57; etincelle(c, x + .11 * T * Math.cos(a), y - (.26 - .03 * Math.sin(a)) * T, T * .022, 1 - m.t / .5); } });
    briller(c, X, Y, T, this.fin - .4, 9);
    if (this.coup < .4) { const t = this.coup, R = .5 * T, g = this.lieu[0] < .34 ? -1 : 1, r = doux ? 0 : (1 - lisse(0, .07, t)) * .9 - lisse(.12, .4, t) * .3; c.save(); c.globalAlpha = 1 - lisse(.22, .4, t); c.translate(X + this.lieu[0] * T, Y + (this.lieu[1] - .04) * T); c.scale(g, 1); c.translate(.62 * R, .62 * R); c.rotate(r); c.translate(-.62 * R, -.62 * R); ombre(c, T * .5, dpr, () => c.drawImage(this.m, -.27 * R, -.27 * R, R, R)); c.restore(); }
  }
  geste() { const L = this.M.map((m, k) => (m.e === 1 && m.h > .9 && m.t > .5 ? k : -1)).filter((k) => k >= 0); if (!L.length) return null; const [u, v] = TROUS[L[Math.random() * L.length | 0]]; return { pts: [[u, v - .12]], v: 1, tenir: .1, pause: alea(.3, .7) }; }
  neuf() { this.n = 0; this.fin = 0; this.suite = .4; for (const m of this.M) if (m.e) m.e = 3; this.jeu.reste(BUT_TAUPE); }
  detruire() { this.mort = true; }
}

// ---- Peinture tourbillon : le plateau tourne et la peinture file vers le bord
const ENCRES = ['#ff3f6d', '#ff8a1f', '#ffd21f', '#3fc95a', '#18c5c9', '#2f86ff', '#7a4dff', '#ff7fc4', '#ffffff', '#2a1f5c'], POTS = { arc: [0, 2, 3, 5, 6], ocean: [5, 4, 8, 9, 3], bonbon: [7, 8, 0, 4, 2], galaxie: [9, 6, 7, 5, 8] }, CDP = [.5, .43], RDP = .335, YPOT = .908, XPOT = (k) => .18 + .16 * k, GP = 26;
class Peinture {
  constructor(jeu, nom) { this.jeu = jeu; this.pots = POTS[nom]; this.doigts = new Map(); this.s = toile(900); this.G = []; this.ang = 0; this.w = 1; this.c = 0; this.auto = true; this.temps = 0; this.vide(); charge(this, [`peinture/${nom}`, ...this.pots.map((k) => `peinture/flacon-${k}`)], (im) => { this.p = im.shift(); this.fl = im; jeu.reste('100 %'); }); }
  vide() { this.s.getContext('2d').clearRect(0, 0, 900, 900); this.g = uns(GP * GP, (k) => (Math.hypot(k % GP - (GP - 1) / 2, (k / GP | 0) - (GP - 1) / 2) > GP / 2 - .3 ? 1 : 0)); this.libres = this.g.filter((v) => !v).length; this.dit = 10; this.fait = 0; this.G = []; }
  bas(id, x, y) {
    if (!this.pret) return; this.jeu.compter(); this.jeu.vibrer(10); if (y > .83) { const k = borne(Math.round((x - .18) / .16), 0, 4); this.c = k; this.auto = false; this.saut = { k, t: 0 }; this.jeu.son('popit', XPOT(k), YPOT - .04, { v: .7 }); return; }
    const dans = Math.hypot(x - CDP[0], y - CDP[1]) < RDP; if (this.auto && dans && this.servi) this.c = (this.c + 1) % 5; this.servi = this.servi || dans; this.doigts.set(id, { x, y, c: this.c, d: 0, s: 1 }); this.jeu.son('slime', x, y, { v: .45 });
  }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.x = x; d.y = y; } }
  haut(id) { this.doigts.delete(id); }
  goutte(d) { const dx = d.x - CDP[0], dy = d.y - CDP[1]; if (Math.hypot(dx, dy) > RDP || this.G.length > 260) return; const a = -this.ang, u = dx * Math.cos(a) - dy * Math.sin(a), v = dx * Math.sin(a) + dy * Math.cos(a), k = 450 / RDP; for (let q = 0; q < 2; q++) this.G.push({ x: u * k + alea(-9, 9), y: v * k + alea(-9, 9), v: alea(10, 60), w: alea(7, 25), q: 1, c: d.c, f: alea(.5, 1.3), l: Math.random() < .3 ? (Math.random() < .6 ? 'rgba(255,255,255,.34)' : 'rgba(40,0,60,.12)') : null }); }
  couler(dt) {
    const c = this.s.getContext('2d'); c.lineCap = 'round'; const w = Math.abs(this.w); this.G = this.G.filter((g) => {
      const r = Math.hypot(g.x, g.y) || 1, u = g.x / r, v = g.y / r; g.v += (r * .02 + 6) * w * w * .32 * dt * g.f; g.v *= Math.exp(-dt * 1.1); const l = g.v * dt, t = l * .42 * g.f, nx = g.x + u * l + v * t, ny = g.y + v * l - u * t; g.q -= dt * .42 + l / 900; const e = Math.max(1.5, g.w * Math.sqrt(Math.max(0, g.q)));
      c.strokeStyle = ENCRES[this.pots[g.c]]; c.lineWidth = e * 2; c.beginPath(); c.moveTo(450 + g.x, 450 + g.y); c.lineTo(450 + nx + .01, 450 + ny); c.stroke(); if (g.l) { c.strokeStyle = g.l; c.lineWidth = e * .7; c.stroke(); } g.x = nx; g.y = ny; const i = ((nx + 450) / 900 * GP) | 0, j = ((ny + 450) / 900 * GP) | 0, m = e > 17 ? 1 : 0; if (e > 4.5) for (let a = -m; a <= m; a++) for (let b = -m; b <= m; b++) { const p = j + b, o = i + a; if (p >= 0 && p < GP && o >= 0 && o < GP) this.g[p * GP + o] = 1; } return g.q > .02 && r < 465; });
    const r = Math.ceil(10 * (1 - this.g.reduce((s, v) => s + v, 0) / (GP * GP)) * (GP * GP) / this.libres - (this.jeu.doux ? 2 : .25)); if (r < this.dit && !this.fait) { this.dit = r; if (r > 0) this.jeu.reste(`${r * 10} %`); else { this.fait = 1e-4; this.jeu.fini('peinture'); [0, 2, 4, 7].forEach((i, k) => Sons.jouer('note', { v: .4, i, delai: .15 + k * .14, juste: true })); } }
  }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; if (this.fait) this.fait += dt; const D = [...this.doigts.values()], sur = D.some((d) => Math.hypot(d.x - CDP[0], d.y - CDP[1]) < RDP); this.w += ((sur ? (doux ? 7.5 : 9) : this.G.length ? 6 : doux ? .25 : .9) - this.w) * Math.min(1, dt * (sur ? 2.6 : 1)); this.ang += this.w * dt * (doux ? .28 : 1); Sons.boucle('roue', Math.min(.34, .02 + this.w * .036), .7 + this.w * .06);
    for (const d of D) { d.d += dt; while (d.d > .012) { d.d -= .012; this.goutte(d); } if ((d.s += dt) > .5) { d.s = alea(0, .2); Sons.jouer('slime', { v: .2, ton: alea(.9, 1.3), x: d.x }); if (this.G.length) mot(this.jeu, 'slime', d.x, d.y - .1); } } this.couler(dt);
    ombre(c, T, dpr, () => c.drawImage(this.p, X, Y, T, T)); const x = X + CDP[0] * T, y = Y + CDP[1] * T, R = RDP * T; c.save(); c.beginPath(); c.arc(x, y, R, 0, 6.3); c.clip(); c.save(); c.translate(x, y); c.rotate(this.ang); c.drawImage(this.s, -R, -R, 2 * R, 2 * R); c.restore(); let g = c.createLinearGradient(x - R, y - R, x + R, y + R); g.addColorStop(.05, 'rgba(255,255,255,.34)'); g.addColorStop(.42, 'rgba(255,255,255,0)'); g.addColorStop(.62, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(60,10,80,.16)'); c.fillStyle = g; c.fillRect(x - R, y - R, 2 * R, 2 * R); c.restore();
    if (this.saut && (this.saut.t += dt) > .4) this.saut = null; const k = this.c, px = X + XPOT(k) * T, py = Y + YPOT * T, e = this.saut ? 1 + .15 * Math.sin(this.saut.t / .4 * Math.PI) : 1; c.strokeStyle = '#fff'; c.lineWidth = T * .012; c.beginPath(); c.arc(px, py, .066 * T * e, 0, 6.3); c.stroke(); c.strokeStyle = '#3a1240'; c.lineWidth = T * .005; c.beginPath(); c.arc(px, py, .074 * T * e, 0, 6.3); c.stroke();
    for (const d of D) { const S = .42 * T, j = doux ? 0 : alea(-1, 1) * T * .001; ombre(c, T * .5, dpr, () => c.drawImage(this.fl[d.c], X + d.x * T - .13 * S + j, Y + d.y * T - .87 * S, S, S)); } briller(c, X, Y, T, this.fait, 9);
  }
  geste() { if (this.fait > 5) { this.neuf(); return null; } if (this.fait || this.G.length > 60) return null; const a = alea(0, 6.3), q = alea(0, .1), x = CDP[0] + q * Math.cos(a), y = CDP[1] + q * Math.sin(a), b = a + alea(-.8, .8), r = alea(.05, .2); return { pts: [[x, y], [CDP[0] + r * Math.cos(b), CDP[1] + r * Math.sin(b)]], v: .12, tenir: .5, pause: .9 }; }
  neuf() { if (this.pret) { this.vide(); this.servi = false; this.auto = true; this.jeu.reste('100 %'); Sons.jouer('papier', { v: .6 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Broderie diamant : on glisse pour poser les petites gemmes à leur place (motifs lus aussi par trouvailles.py)
const MOTIFS = {
  coeur: 'cccccccccccccc cccrrrccrrrccc ccrpprrrrrrrcc crpwprrrrrrrrc crpprrrrrrrrrc crrrrrrrrrrrrc crrrrrrrrrrrrc ccrrrrrrrrrrcc cccrrrrrrrrccc ccccrrrrrrcccc cccccrrrrccccc ccccccrrcccccc cccccccccccccc cccccccccccccc',
  chat: 'mmmmmmmmmmmmmm mmommmmmmmmomm mmoommmmmmoomm mmopommmmopomm mmoooooooooomm moooooooooooom moooooooooooom moonnoooonnoom moonwoooonwoom mpooowppwooopm mpoowwnnwwoopm mmooowwwwooomm mmmoooooooommm mmmmmmmmmmmmmm',
  fraise: 'jjjjjjjjjjjjjj jjjjjjvvjjjjjj jjjvvjvvjvvjjj jjjjvvvvvvjjjj jjrrrvvvvrrrjj jrrrrrvvrrrrrj jrrwrrrrrrwrrj jrrrrwrrrwrrrj jjrrrrrrrrrrjj jjrrwrrrrwrrjj jjjrrrwrrrrjjj jjjjrrrrrrjjjj jjjjjrrrrjjjjj jjjjjjrrjjjjjj',
  arc: 'bbbbbbbbbbbbbb bbbbbrrrrbbbbb bbbrroooorrbbb bbroojjjjoorbb bbrojjvvjjorbb brojjvccvjjorb brojvciicvjorb brojvciicvjorb brojvciicvjorb bwwwvciicvwwwb wwwwwciicwwwww wwwwwwbbwwwwww bwwwwbbbbwwwwb bbbbbbbbbbbbbb',
};
const ND = 14, B_D = .11, C_D = (1 - 2 * B_D) / ND, posD = (k) => [B_D + C_D * (k % ND + .5), B_D + C_D * ((k / ND | 0) + .5)];
class Diamants {
  constructor(jeu, nom) { this.jeu = jeu; this.m = MOTIFS[nom].replace(/ /g, ''); this.lettres = [...new Set(this.m)]; this.doigts = new Map(); this.s = toile(1100); this.temps = 0; this.tc = 0; charge(this, [`diamants/${nom}`, ...this.lettres.map((l) => `diamants/gemme-${l}`), 'diamants/stylo'], (im) => { this.p = im.shift(); this.st = im.pop(); this.i = Object.fromEntries(this.lettres.map((l, k) => [l, im[k]])); this.preparer(); }); }
  preparer() { this.s.getContext('2d').clearRect(0, 0, 1100, 1100); this.o = uns(ND * ND, () => 0); this.V = []; this.R = {}; for (const l of this.m) this.R[l] = (this.R[l] || 0) + 1; this.n = ND * ND; this.fin = 0; this.eclat = []; this.gamme = 0; this.jeu.reste(this.n); }
  poserGemme(k, x) { const l = this.m[k]; this.o[k] = 1; this.n--; this.V.push({ k, t: 0 }); if (this.temps - this.tc > .045) { this.tc = this.temps; const [u, v] = posD(k); this.jeu.son('billes', u, v, { v: .32, ton: 1.35 + .5 * (1 - this.n / 196) }); Sons.jouer('bouton', { v: .16, ton: 1.8, x }); this.jeu.vibrer(5); } if (--this.R[l] === 0 && this.n) { this.eclat.push({ l, t: 0 }); Sons.jouer('note', { v: .45, i: Math.min(7, this.gamme++), juste: true }); } if (this.n) this.jeu.reste(this.n); else { this.fin = 1e-4; this.jeu.fini('diamants'); uns(8, (i) => Sons.jouer('note', { v: .4, i, delai: .2 + i * .1, juste: true })); } }
  poserIci(x, y) { if (this.fin) return; for (let k = 0; k < ND * ND; k++) { if (this.o[k]) continue; const [u, v] = posD(k); if (Math.hypot(u - x, v - y) < .042) this.poserGemme(k, x); } }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.doigts.set(id, { x, y }); this.poserIci(x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; const n = Math.min(24, Math.ceil(Math.hypot(x - d.x, y - d.y) / .025)); for (let k = 1; k <= n; k++) this.poserIci(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n); d.x = x; d.y = y; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; const s = this.s.getContext('2d'), G = C_D * 1.06;
    ombre(c, T, dpr, () => c.drawImage(this.p, X, Y, T, T)); c.drawImage(this.s, X, Y, T, T);
    this.V = this.V.filter((v) => { v.t += dt; const [x, y] = posD(v.k), im = this.i[this.m[v.k]]; if (v.t > .22) { poser(s, im, x * 1100, y * 1100, G * 1100); return false; } const u = v.t / .22, e = doux ? 1 : 1 + .7 * (1 - u) * (1 - u); poser(c, im, X + x * T, Y + (y - (doux ? 0 : .012 * (1 - u))) * T, G * T * e); return true; });
    this.eclat = this.eclat.filter((e) => { e.t += dt; for (let k = 0; k < ND * ND; k++) if (this.m[k] === e.l) { const u = (e.t - (k % 14 + k / 14) * .012) / .45; if (u > 0 && u < 1 && (k * 7) % 3 === 0) { const [x, y] = posD(k); etincelle(c, X + x * T, Y + y * T, T * .02, Math.sin(u * Math.PI)); } } return e.t < 1; });
    if (this.fin) { this.fin += dt; for (let k = 0; k < ND * ND; k++) { const i = k % ND, j = k / ND | 0, u = (this.fin % 2.4 - .3 - (i + j) * .045) / .4; if (u > 0 && u < 1 && (i * 3 + j * 5) % 4 === 0) { const [x, y] = posD(k); etincelle(c, X + x * T, Y + y * T, T * .03, Math.sin(u * Math.PI) * (doux ? .6 : 1)); } } }
    for (const d of this.doigts.values()) { const S = .44 * T; ombre(c, T * .5, dpr, () => c.drawImage(this.st, X + d.x * T - .1 * S, Y + d.y * T - .9 * S, S, S)); }
  }
  geste() {
    if (this.fin) { if (this.fin > 6) this.neuf(); return null; } let L = this.o.map((v, k) => (v ? -1 : k)).filter((k) => k >= 0); if (!L.length) return null; let k = L[Math.random() * L.length | 0]; const l = this.m[k], M = L.filter((q) => this.m[q] === l), P = [posD(k)]; let R = M.filter((q) => q !== k);
    for (let i = 0; i < 16 && R.length; i++) { const [a, b] = P.at(-1); let m = 9, z = R[0]; for (const q of R) { const [u, v] = posD(q), d = Math.hypot(u - a, v - b); if (d < m) { m = d; z = q; } } if (m > .13) break; P.push(posD(z)); R = R.filter((q) => q !== z); } return { pts: P, v: .34, tenir: .08, pause: .25 };
  }
  neuf() { if (this.pret) { this.preparer(); Sons.jouer('papier', { v: .5 }); } }
  detruire() { this.mort = true; }
}

// ---- Maïs à égrener : chaque grain saute, et l'épi sourit quand il est tout nu
const RANGS_M = 14, COLS_M = 7, HAUT_M = .125, PAS_M = .0455, PAS_A = .42, rayonMais = (y) => { const t = borne((y - .085) / .68, .02, 1); return .186 * Math.min(1, Math.sqrt(t / .3)) * (1 - .14 * lisse(.65, 1, t)); };
class Mais {
  constructor(jeu, nom) { this.jeu = jeu; this.nom = nom; this.doigts = new Map(); this.B = []; this.sol = uns(24, () => 0); this.temps = 0; this.pousser(); charge(this, [`mais/${nom}`, 'mais/feuilles', ...uns(6, (k) => `mais/${nom}-g${k}`)], (im) => { [this.e, this.fe] = im; this.g = im.slice(2); jeu.reste(this.L.length); }); }
  pousser() { this.L = []; for (let j = 0; j < RANGS_M; j++) for (let i = 0; i < COLS_M; i++) { const a = (i - (COLS_M - 1) / 2) * PAS_A, y = HAUT_M + j * PAS_M + .006 * Math.cos(a), r = rayonMais(y); this.L.push({ x: .5 + r * Math.sin(a), y, w: Math.max(.3, Math.cos(a)) * r / .186, k: this.nom === 'arc' ? j * 6 / RANGS_M | 0 : (i * 5 + j * 3 + (Math.random() * 2 | 0)) % 6, d: j * .045 + Math.abs(a) * .1, z: Math.abs(a), a: alea(-.06, .06) }); } this.L.sort((p, q) => q.z - p.z || p.y - q.y); this.t0 = 0; this.fin = 0; this.saut = 9; }
  egrener(x, y) { if (this.fin || this.t0 < .9) return; let n = 0; this.L = this.L.filter((p) => { if (Math.hypot((p.x - x) * .9, p.y - y) > .043) return true; if (n++ < 4) Sons.jouer('popit', { v: .34, ton: alea(1.25, 1.9), x: p.x, delai: n * .018 }); this.B.push({ x: p.x, y: p.y, k: p.k, vx: (p.x - .5) * 2.4 + alea(-.22, .22), vy: -alea(.25, .75), a: 0, va: alea(-9, 9), b: 0 }); return false; }); if (!n) return; mot(this.jeu, 'popcorn', x, y); this.jeu.vibrer(9); if (this.L.length) this.jeu.reste(this.L.length); else { this.fin = 1e-4; this.saut = 0; this.jeu.fini('mais'); Sons.jouer('couine', { v: .45, i: 2, delai: .15 }); } }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.doigts.set(id, { x, y }); this.egrener(x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; const n = Math.min(24, Math.ceil(Math.hypot(x - d.x, y - d.y) / .025)); for (let k = 1; k <= n; k++) this.egrener(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n); d.x = x; d.y = y; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; this.t0 += dt; this.saut += dt; if (this.fin && (this.fin += dt) > 3.4) { this.pousser(); this.part = 1; this.jeu.reste(this.L.length); Sons.jouer('mou', { v: .5 }); }
    if (this.part && (this.part -= dt * 2.5) <= 0) { this.part = 0; this.B = this.B.filter((b) => !b.pose); this.sol.fill(0); }
    const b = !doux && this.saut < 1.6 ? Math.abs(Math.sin(this.saut * 7.8)) * .05 * (1 - this.saut / 1.6) : 0, pen = doux ? 0 : .012 * Math.sin(this.temps * 1.6); c.save(); c.translate(X + .5 * T, Y + (.9 - b) * T); c.rotate(pen); c.translate(-.5 * T, -.9 * T); ombre(c, T, dpr, () => c.drawImage(this.e, 0, 0, T, T)); c.save(); c.shadowColor = 'rgba(90,40,10,.4)'; c.shadowBlur = T * .008 * dpr; c.shadowOffsetY = T * .004 * dpr;
    for (const p of this.L) { const e = doux ? 1 : lisse(p.d, p.d + .25, this.t0); if (e > .02) poser(c, this.g[p.k], p.x * T, p.y * T, .098 * T * p.w * e, .068 * T * e, p.a); } c.restore(); c.drawImage(this.fe, 0, 0, T, T); c.restore();
    c.save(); c.shadowColor = 'rgba(50,10,50,.3)'; c.shadowBlur = T * .008 * dpr; c.shadowOffsetY = T * .005 * dpr;
    for (const g of this.B) { if (!g.pose) { g.vy += 2.3 * dt; g.x += g.vx * dt; g.y += g.vy * dt; g.a += g.va * dt * (doux ? .3 : 1); if (g.x < .04 || g.x > .96) { g.x = borne(g.x, .04, .96); g.vx *= -.5; } const i = borne(g.x * 24 | 0, 0, 23), sol = .965 - this.sol[i]; if (g.y > sol && g.vy > 0) { g.y = sol; if (g.b++ < 2 && g.vy > .3) { g.vy *= -.36; g.vx *= .65; if (Math.random() < .4) Sons.jouer('billes', { v: .1, ton: alea(1.6, 2.2), x: g.x }); } else { g.pose = true; for (let k = -2; k <= 2; k++) if (this.sol[i + k] !== undefined) this.sol[i + k] = Math.min(.1, this.sol[i + k] + [.0055, .004, .0025][Math.abs(k)]); } } } c.globalAlpha = g.pose && this.part ? this.part : 1; poser(c, this.g[g.k], X + g.x * T, Y + g.y * T, .078 * T, .058 * T, g.a); } c.restore(); briller(c, X, Y, T, this.fin - .1, 7);
  }
  geste() { if (this.fin || this.t0 < 1.3 || !this.L.length) return null; const p = this.L[Math.random() * this.L.length | 0], P = [[p.x, p.y]], h = Math.random() < .6; let R = this.L.filter((q) => (h ? Math.abs(q.x - p.x) < .05 : Math.abs(q.y - p.y) < .02)).sort((a, b) => (h ? a.y - b.y : a.x - b.x)); if (R.length > 1) return { pts: R.map((q) => [q.x, q.y]), v: .3, tenir: .08, pause: .45 }; return { pts: P, v: .3, tenir: .08, pause: .35 }; }
  neuf() { if (this.pret) { this.pousser(); this.B = []; this.sol.fill(0); this.part = 0; this.jeu.reste(this.L.length); Sons.jouer('mou', { v: .7 }); } }
  detruire() { this.mort = true; }
}
