// BÓP POP — déchiqueteuse, nettoyage au jet, film à peler, presse et sceaux de cire (images Blender : outils/blender/machines.py).
const ombre = (c, T, dpr, f) => { c.save(); c.shadowColor = 'rgba(50,10,50,.35)'; c.shadowBlur = T * .05; c.shadowOffsetY = T * .025 * dpr; f(); c.restore(); };
const charge = (jouet, L, suite) => Promise.all(L.map((f) => image(`rendus/${f}.webp`))).then((im) => { if (jouet.mort) return; suite(im); jouet.pret = true; jouet.jeu.pret(); });
class Eclats {                                                        // miettes, gouttes : petits points soumis à la gravité
  constructor(max = 140) { this.p = []; this.max = max; }
  jeter(x, y, n, cs, v = .5, haut = .3, r = .006) { for (let k = 0; k < n && this.p.length < this.max; k++) { const a = alea(0, 6.283); this.p.push({ x, y, vx: Math.cos(a) * v * alea(.3, 1), vy: Math.sin(a) * v * alea(.3, 1) - haut, r: r * alea(.5, 1.5), t: 0, c: cs[Math.random() * cs.length | 0] }); } }
  image(c, dt, X, Y, T) { this.p = this.p.filter((p) => (p.t += dt) < .8); for (const p of this.p) { p.vy += 2.4 * dt; p.x += p.vx * dt; p.y += p.vy * dt; c.globalAlpha = Math.min(1, (.8 - p.t) * 4); c.fillStyle = p.c; c.beginPath(); c.arc(X + p.x * T, Y + p.y * T, p.r * T, 0, 6.3); c.fill(); } c.globalAlpha = 1; }
}
function etincelle(c, x, y, r, a) { c.save(); c.translate(x, y); c.globalAlpha = Math.max(0, a); c.fillStyle = '#fff'; c.beginPath(); for (let k = 0; k < 8; k++) { const q = k % 2 ? r * .22 : r, b = k * Math.PI / 4; c.lineTo(q * Math.sin(b), -q * Math.cos(b)); } c.closePath(); c.fill(); c.restore(); }

// ---- Déchiqueteuse : la feuille descend dans la fente et ressort en rubans
const FENTE = .347, SORTIE = .5, FOND_BAC = .945, LF = .37, HF = LF * 1.36, RUBANS = 18, BUT_PAPIER = 6;
class Papier {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.miettes = new Eclats(); this.tas = toile(1000); this.n = 0; this.vide = 0; this.nouvelle(); charge(this, [`papier/${nom}`, `papier/${nom}-fond`, `papier/${nom}-devant`], ([f, b, d]) => { this.feuille = f; this.fond = b; this.devant = d; jeu.reste(BUT_PAPIER); }); }
  nouvelle() { this.p = .05; this.entree = 0; this.chute = 0; this.vit = 0; this.ph = Array.from({ length: RUBANS }, () => [alea(0, 6), alea(.6, 1.3), alea(-1, 1)]); }
  bas(id, x, y) { this.doigts.set(id, { y }); this.jeu.compter(); this.jeu.vibrer(12); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; if (y > d.y && this.entree >= 1 && this.p < HF) this.p = Math.min(HF, this.p + Math.min(.02, (y - d.y) * .5)); d.y = y; }
  haut(id) { this.doigts.delete(id); }
  ruban(c, k, X, Y, T, long, chute) {                                 // un ruban qui pend sous la machine, tracé par petits morceaux
    const F = this.feuille, w = LF / RUBANS, W = F.width / RUBANS, [a, b, g] = this.ph[k], s0 = Math.max(0, long - HF), e = .024, t = this.temps || 0;
    for (let s = s0; s < long; s += e) { const h = Math.min(e, long - s), r = (long - s) / HF, u = Math.min(1, (s + chute) / .16), x = .5 - LF / 2 + w * (k + .5) + (.5 - k / RUBANS) * -.10 * u + u * (.011 * b * Math.sin(a + s * 22 + t * 3) + g * .008); c.drawImage(F, W * k, Math.max(0, (1 - r) * F.height), W, Math.min(F.height, h / HF * F.height + 1), X + (x - w * .43) * T, Y + (SORTIE + s + chute) * T, w * .86 * T, h * T + 1); }
  }
  entasser(k) {                                                       // le ruban tombé s'enroule sur le tas
    const c = this.tas.getContext('2d'), F = this.feuille, W = F.width / RUBANS, S = 1000, w = LF / RUBANS * .86 * S, h = Math.min(.30, .04 + this.n * .045), sol = (FOND_BAC - .008) * S, e = 7; let a = alea(0, 6.283), q = alea(.02, .10) * (Math.random() < .5 ? -1 : 1), x = alea(.27, .73) * S, y = (FOND_BAC - .02 - Math.random() ** 1.3 * h) * S; const nuit = alea(0, .26) + (k % 3 === 0 ? .1 : 0);
    const P = []; for (let i = 0; i < 40; i++) { if (y > sol - 5) a += Math.sin(a) > 0 ? -(a % 6.283 > 1.57 ? -.35 : .35) : 0; a += q; if (i % 13 === 12) q = -q * alea(.6, 1.4); x = borne(x + Math.cos(a) * e, 236, 764); y = Math.min(sol, y + Math.sin(a) * e); P.push([x, y, a]); }
    c.save(); c.strokeStyle = 'rgba(40,10,60,.4)'; c.lineWidth = w + 3; c.lineJoin = 'round'; c.beginPath(); for (const p of P) c.lineTo(p[0] + 1, p[1] + 3); c.stroke(); c.restore();   // ombre sous le ruban
    P.forEach(([u, v, b], i) => { c.save(); c.translate(u, v); c.rotate(b - Math.PI / 2); c.drawImage(F, W * k, i / 40 * F.height, W, F.height / 40, -w / 2, -e * .7, w, e * 1.4); c.fillStyle = `rgba(50,15,80,${borne(nuit + .13 * Math.sin(b * 2), 0, .4)})`; c.fillRect(-w / 2, -e * .5, w, e); c.restore(); });
  }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux, dpr } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; const marche = (this.doigts.size > 0 || this.p >= HF) && !this.chute && this.entree >= 1 && !this.vide; this.temps = (this.temps || 0) + (doux ? 0 : dt);
    this.entree = Math.min(1, this.entree + dt * 2.4); this.vit += ((marche ? .2 : 0) - this.vit) * Math.min(1, dt * 9); const av = this.p; this.p += this.vit * dt; Sons.boucle('moteur', marche ? .5 : 0, .75 + this.vit * 1.6);
    if (marche && (av / .032 | 0) !== (this.p / .032 | 0) && this.p < HF + .03) { this.jeu.son('papier', .5, .42, { v: alea(.5, .8), ton: alea(1, 1.3) }); this.jeu.vibrer(8); if (!doux) this.miettes.jeter(alea(.36, .64), SORTIE + .07, 3, ['#fff', '#ffd9e6'], .12, 0, .004); }
    if (this.p >= HF + .06 && !this.chute) this.chute = 1e-4;
    if (this.chute) { this.chute += dt; if (this.chute > .42) { this.n++; for (let k = 0; k < RUBANS; k++) this.entasser(k); Sons.jouer('papier', { v: .5, ton: .8, i: 12 }); if (this.n >= BUT_PAPIER) { this.vide = 1e-4; this.jeu.fini('papier'); } else this.jeu.reste(BUT_PAPIER - this.n); this.nouvelle(); } }
    if (this.vide && (this.vide += dt) > 1.9) { this.tas.getContext('2d').clearRect(0, 0, 1000, 1000); this.vide = 0; this.n = 0; this.nouvelle(); }
    const j = marche && !doux ? T * .0022 : 0, X = ox + alea(-j, j), Y = oy + alea(-j, j); ombre(c, T, dpr, () => c.drawImage(this.fond, X, Y, T, T));
    c.save(); c.beginPath(); c.rect(X + .222 * T, Y + .45 * T, .556 * T, .505 * T); c.clip(); if (this.vide > 1.2) c.globalAlpha = Math.max(0, 1 - (this.vide - 1.2) * 2); c.drawImage(this.tas, X, Y + (this.vide > 1.2 && !doux ? (this.vide - 1.2) ** 2 * T : 0), T, T); c.globalAlpha = 1;
    const long = this.p; if (long > 0) for (let k = 0; k < RUBANS; k++) this.ruban(c, k, X, Y, T, long, this.chute * this.chute * 2.6); this.miettes.image(c, dt, X, Y, T); c.restore();
    ombre(c, T * .4, dpr, () => c.drawImage(this.devant, X, Y, T, T));
    const v = borne(1 - this.p / HF, 0, 1); if (v > 0 && !this.vide) { const F = this.feuille, d = doux ? 0 : (1 - lisse(0, 1, this.entree)) * .5; c.save(); c.globalAlpha = doux ? this.entree : 1; c.beginPath(); c.rect(0, 0, L, Y + FENTE * T); c.clip(); c.shadowColor = 'rgba(50,10,50,.3)'; c.shadowBlur = T * .03; c.drawImage(F, 0, 0, F.width, F.height * v, X + (.5 - LF / 2) * T, Y + (FENTE - HF * v - d) * T, LF * T, HF * v * T); c.restore(); }
  }
  geste() { return this.vide || this.entree < 1 || this.chute ? null : { pts: [[.5, .2]], v: 1, tenir: 3.6, pause: .9 }; }
  neuf() { if (!this.pret) return; this.tas.getContext('2d').clearRect(0, 0, 1000, 1000); this.n = 0; this.vide = 0; this.nouvelle(); this.jeu.reste(BUT_PAPIER); Sons.jouer('papier', { v: .6, i: 13 }); }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Nettoyage au jet : la couche sale s'efface sous l'eau
const BOUES = { cochon: ['#6b4426', '#8a5a34'], voiture: ['#7a5a38', '#5e4229'], tortue: ['#4f7a34', '#6f9a48'], carreaux: ['#5c4a3a', '#77614c'] }, GR = 48;
class Jet {
  constructor(jeu, nom) {
    this.jeu = jeu; this.doigts = new Map(); this.eau = new Eclats(190); this.boue = BOUES[nom]; this.sale = toile(800); this.voile = 0; this.fin = 0; this.a = 0; this.l = { x: .5, y: .5 };
    this.brosse = toile(160); const b = this.brosse.getContext('2d'); for (let k = 0; k < 46; k++) { const a = alea(0, 6.283), q = Math.sqrt(Math.random()) * 52, r = alea(14, 30), g = b.createRadialGradient(80 + q * Math.cos(a), 80 + q * Math.sin(a), 0, 80 + q * Math.cos(a), 80 + q * Math.sin(a), r); g.addColorStop(0, 'rgba(0,0,0,.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); b.fillStyle = g; b.fillRect(0, 0, 160, 160); }
    charge(this, [`jet/${nom}-a`, `jet/${nom}-b`, 'jet/lance'], ([a, b, l]) => { this.im = [a, b]; this.lance = l; const m = toile(GR), x = m.getContext('2d'); x.drawImage(a, 0, 0, GR, GR); const d = x.getImageData(0, 0, GR, GR).data; this.plein = Array.from({ length: GR * GR }, (_, k) => (d[k * 4 + 3] > 130 ? 1 : 0)); this.total = this.plein.reduce((s, v) => s + v, 0); this.salir(); });
  }
  salir() { const c = this.sale.getContext('2d'); c.globalCompositeOperation = 'copy'; c.drawImage(this.im[0], 0, 0, 800, 800); c.globalCompositeOperation = 'source-over'; this.g = [...this.plein]; this.fin = 0; this.voile = 0; this.dit = 10; }
  laver(x, y) {
    const c = this.sale.getContext('2d'), r = .088; c.save(); c.globalCompositeOperation = 'destination-out'; c.translate(x * 800, y * 800); c.rotate(alea(0, 6.283)); c.drawImage(this.brosse, -r * 800, -r * 800, r * 1600, r * 1600); c.restore(); let mouille = 0;
    const R = r * .8, i0 = Math.max(0, (x - R) * GR | 0), i1 = Math.min(GR - 1, (x + R) * GR | 0), j0 = Math.max(0, (y - R) * GR | 0), j1 = Math.min(GR - 1, (y + R) * GR | 0); for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) if (Math.hypot((i + .5) / GR - x, (j + .5) / GR - y) < R) { const k = j * GR + i; if (this.g[k] > 0) { this.g[k] = Math.max(0, this.g[k] - .4); mouille++; } }
    if (!this.jeu.doux) { this.eau.jeter(x, y, 3, ['#ffffff', '#c9f2ff', '#8fdcff'], .5, .12, .006); if (mouille > 6) this.eau.jeter(x, y, 2, this.boue, .42, .1, .008); }
  }
  bas(id, x, y) { if (!this.pret) return; this.doigts.set(id, { x, y, t: 0 }); this.jeu.compter(); this.jeu.vibrer(10); if (R.bruits) this.jeu.ecrire('jet', x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; const l = Math.hypot(x - d.x, y - d.y), n = Math.min(30, l / .028 | 0); for (let k = 1; k <= n; k++) this.laver(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n); if (n) { d.x = x; d.y = y; } }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux, dpr } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; const D = [...this.doigts.values()]; Sons.boucle('jet', D.length ? .75 : 0, 1.15);
    for (const d of D) { d.t -= dt; if (d.t <= 0) { d.t = .055; this.laver(d.x, d.y); this.tac = (this.tac || 0) + 1; if (this.tac % 5 === 0) this.jeu.vibrer(5); if (this.tac % 22 === 0 && R.bruits) this.jeu.ecrire('jet', d.x, d.y); } }
    const reste = this.g.reduce((s, v) => s + (v > .1 ? 1 : 0), 0) / this.total, p = Math.ceil(reste * 10); if (p < this.dit && !this.fin) { this.dit = p; this.jeu.reste(`${p * 10} %`); } if (reste < .05 && !this.fin) { this.fin = 1e-4; this.jeu.fini('jet'); Sons.jouer('billes', { v: .6, ton: 1.5 }); }
    this.voile = Math.min(1, this.voile + dt * 2.2); if (this.fin && (this.fin += dt) > 4 && !D.length) this.salir();
    ombre(c, T, dpr, () => c.drawImage(this.im[1], ox, oy, T, T)); c.globalAlpha = this.fin ? Math.max(0, 1 - this.fin * 3) : this.voile; c.drawImage(this.sale, ox, oy, T, T); c.globalAlpha = 1;
    if (this.fin) for (let k = 0; k < 6; k++) { const t = this.fin - k * .16; if (t > 0 && t < .9) etincelle(c, ox + (.24 + .53 * ((k * .618) % 1)) * T, oy + (.28 + .42 * ((k * .382 + .1) % 1)) * T, T * .055 * (doux ? 1 : Math.sin(t / .9 * Math.PI)), Math.sin(t / .9 * Math.PI)); }
    this.eau.image(c, dt, ox, oy, T); const d = D[0]; this.a += ((d ? 1 : 0) - this.a) * Math.min(1, dt * 12); if (d) { this.l.x = d.x; this.l.y = d.y; }
    if (this.a > .02) for (const q of D.length ? D : [this.l]) {
      const X = ox + q.x * T, Y = oy + q.y * T, bx = X + .15 * T, by = Y + .17 * T, S = .62 * T; c.globalAlpha = this.a;
      if (d) { const g = c.createLinearGradient(bx, by, X, Y); g.addColorStop(0, 'rgba(255,255,255,.95)'); g.addColorStop(1, 'rgba(205,242,255,.6)'); c.fillStyle = g; const w = .05 * T * (doux ? 1 : alea(.85, 1.15)); c.beginPath(); c.moveTo(bx - 3, by + 3); c.lineTo(X - w * .75, Y + w * .66); c.quadraticCurveTo(X - w * .9, Y - w * .9, X + w * .66, Y - w * .75); c.lineTo(bx + 3, by - 3); c.fill(); }
      c.drawImage(this.lance, bx - .233 * S, by - .183 * S, S, S); } c.globalAlpha = 1;
  }
  geste() {
    if (this.fin || this.voile < 1) return null; const L = []; this.g.forEach((v, k) => { if (v > .1) L.push(k); }); if (!L.length) return null; const k = L[0], y = ((k / GR | 0) + 2) / GR, X = L.filter((q) => Math.abs((q / GR | 0) / GR - y) < .06).map((q) => (q % GR) / GR), a = Math.min(...X), b = Math.max(...X), p = []; for (let i = 0; i <= 14; i++) p.push([a + (b - a + .02) * (i % 2 ? 1 : 0), y + i * .009]);
    return { pts: p, v: .75, pause: .5 };
  }
  neuf() { if (this.pret) { this.salir(); Sons.jouer('slime', { v: .8, ton: .7 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Film à peler : le film se replie autour d'une ligne à mi-chemin entre le coin et le doigt
const ECRANS = { miroir: [.736, .736], tablette: [.636, .845], tele: [.773, .555] }, COUCHES = 4;
const trancher = (P, mx, my, nx, ny) => { const R = [], f = (p) => (p[0] - mx) * nx + (p[1] - my) * ny; P.forEach((p, i) => { const q = P[(i + 1) % P.length], a = f(p), b = f(q); if (a >= 0) R.push(p); if (a * b < 0) { const t = a / (a - b); R.push([p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]); } }); return R; };
class Film {
  constructor(jeu, nom) {
    this.jeu = jeu; this.doigts = new Map(); [this.w, this.h] = ECRANS[nom]; const { w, h } = this, r = .035, P = []; for (const [x, y, a] of [[.5 + w / 2 - r, .5 - h / 2 + r, -90], [.5 + w / 2 - r, .5 + h / 2 - r, 0], [.5 - w / 2 + r, .5 + h / 2 - r, 90], [.5 - w / 2 + r, .5 - h / 2 + r, 180]]) for (let k = 0; k <= 6; k++) { const t = (a + k * 15) * Math.PI / 180; P.push([x + r * Math.cos(t), y + r * Math.sin(t)]); } this.forme = P;
    this.coins = [[.5 - w / 2, .5 - h / 2], [.5 + w / 2, .5 - h / 2], [.5 + w / 2, .5 + h / 2], [.5 - w / 2, .5 + h / 2]]; this.commencer(); charge(this, [`film/${nom}`, 'film/film0', 'film/film1', 'film/film2'], ([o, ...f]) => { this.objet = o; this.f = f; jeu.reste(COUCHES); });
  }
  commencer() { this.n = 0; this.fin = 0; this.pose = 0; this.k0 = Math.random() * 3 | 0; this.coin(2); }
  coin(i) { this.c = i; const [x, y] = this.coins[i]; this.p = [x + (x > .5 ? -.075 : .075), y + (y > .5 ? -.06 : .06)]; this.but = null; this.vol = 0; this.pris = false; this.vit = 0; }
  bas(id, x, y) { if (!this.pret || this.fin || this.vol) { this.doigts.set(id, {}); return; } if (!this.pris) { let m = 0; this.coins.forEach((q, i) => { if (Math.hypot(q[0] - x, q[1] - y) < Math.hypot(this.coins[m][0] - x, this.coins[m][1] - y)) m = i; }); this.coin(m); this.pris = true; } this.doigts.set(id, { x, y, px: this.p[0], py: this.p[1], n: this.n }); this.jeu.compter(); if (R.bruits) this.jeu.ecrire('adhesif', x, y); this.jeu.vibrer(8); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d || d.n !== this.n || this.vol) return; if (!d.m && Math.hypot(x - d.x, y - d.y) < .015) return; d.m = true; this.but = [d.px + (x - d.x) * 1.35, d.py + (y - d.y) * 1.35]; }
  haut(id) { this.doigts.delete(id); if (!this.doigts.size) this.but = this.p; }
  pli() { const [cx, cy] = this.coins[this.c], dx = this.p[0] - cx, dy = this.p[1] - cy, l = Math.hypot(dx, dy) || 1e-3; return { mx: cx + dx / 2, my: cy + dy / 2, nx: dx / l, ny: dy / l }; }
  film(c, i, X, Y, T) { const S = Math.max(this.w, this.h) * T; c.globalAlpha *= (this.k0 + i) % 3 ? .97 : .78; c.drawImage(this.f[(this.k0 + i) % 3], X + .5 * T - S / 2, Y + .5 * T - S / 2, S, S); }
  chemin(c, P, X, Y, T) { c.beginPath(); P.forEach((p, i) => (i ? c.lineTo(X + p[0] * T, Y + p[1] * T) : c.moveTo(X + p[0] * T, Y + p[1] * T))); c.closePath(); }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; this.pose = Math.min(1, this.pose + dt * 2.5); const [cx, cy] = this.coins[this.c], tenu = [...this.doigts.values()].find((d) => d.n === this.n && d.x !== undefined), av = [...this.p];
    if (tenu && !tenu.m && !this.vol) { const a = Math.atan2(.5 - cy, .5 - cx); this.p = [this.p[0] + Math.cos(a) * dt * .42, this.p[1] + Math.sin(a) * dt * .42]; tenu.px = this.p[0]; tenu.py = this.p[1]; }   // appui sans bouger : le film se décolle tout seul
    else if (this.but && !this.vol) { const k = Math.min(1, dt * 14); this.p = [this.p[0] + (this.but[0] - this.p[0]) * k, this.p[1] + (this.but[1] - this.p[1]) * k]; }
    if (this.vol) { this.vol += dt; this.p = [this.p[0] + this.dir[0] * dt * 2.6, this.p[1] + this.dir[1] * dt * 2.6]; }
    const v = Math.hypot(this.p[0] - av[0], this.p[1] - av[1]) / Math.max(dt, .001); this.vit += (Math.min(1.6, v) - this.vit) * Math.min(1, dt * 10); Sons.boucle('adhesif', this.vit > .02 && (tenu || this.vol) && this.vol < .4 ? Math.min(.8, .15 + this.vit * .7) : 0, .75 + this.vit * .45); this.trace = (this.trace || 0) + v * dt; if (this.trace > .16) { this.trace = 0; this.jeu.vibrer(6); if (R.bruits) this.jeu.ecrire('adhesif', borne(this.p[0], .1, .9), borne(this.p[1], .1, .9)); }
    const { mx, my, nx, ny } = this.pli(), reste = this.n < COUCHES ? trancher(this.forme, mx, my, nx, ny) : [], leve = this.n < COUCHES ? trancher(this.forme, mx, my, -nx, -ny) : [];
    if (!this.vol && this.n < COUCHES && (reste.length < 3 || aire(reste) < .42 * aire(this.forme))) { this.vol = 1e-4; this.dir = [nx, ny]; Sons.jouer('popit', { v: .7, ton: .8, delai: .16 }); this.jeu.vibrer(20); }
    if (this.vol > (doux ? .45 : .75)) { this.n++; if (this.n < COUCHES) { this.jeu.reste(COUCHES - this.n); this.coin(2); } else { this.vol = 0; this.fin = 1e-4; this.jeu.fini('film'); Sons.jouer('billes', { v: .5, ton: 1.6 }); } }
    if (this.fin && (this.fin += dt) > 3.6) { this.commencer(); this.jeu.reste(COUCHES); }
    ombre(c, T, dpr, () => c.drawImage(this.objet, X, Y, T, T)); c.save(); c.globalAlpha = this.pose;
    if (this.n + 1 < COUCHES) { c.save(); this.chemin(c, this.forme, X, Y, T); c.clip(); this.film(c, this.n + 1, X, Y, T); c.restore(); }
    if (this.n < COUCHES) {
      if (reste.length > 2) { c.save(); this.chemin(c, reste, X, Y, T); c.clip(); this.film(c, this.n, X, Y, T); c.restore(); c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = T * .003; this.chemin(c, reste, X, Y, T); c.stroke(); }
      if (leve.length > 2) {
        const M = mx * nx + my * ny, miroir = (p) => { const d = p[0] * nx + p[1] * ny - M; return [p[0] - 2 * d * nx, p[1] - 2 * d * ny]; }, A = leve.map(miroir), m = M * T + X * nx + Y * ny; c.globalAlpha = this.pose * (this.vol ? borne(1 - (this.vol - (doux ? .05 : .3)) * 2.8, 0, 1) : 1);
        c.save(); c.shadowColor = 'rgba(40,10,60,.5)'; c.shadowBlur = T * .05 * dpr; c.shadowOffsetX = T * .008 * dpr; c.shadowOffsetY = T * .014 * dpr; c.fillStyle = '#e9e4f5'; this.chemin(c, A, X, Y, T); c.fill(); c.restore();
        c.save(); this.chemin(c, A, X, Y, T); c.clip(); c.save(); c.transform(1 - 2 * nx * nx, -2 * nx * ny, -2 * nx * ny, 1 - 2 * ny * ny, 2 * m * nx, 2 * m * ny); this.film(c, this.n, X, Y, T); c.restore();
        const l = Math.max(.05, Math.hypot(this.p[0] - cx, this.p[1] - cy) / 2) * T, x0 = X + mx * T, y0 = Y + my * T, g = c.createLinearGradient(x0, y0, x0 + nx * l, y0 + ny * l); g.addColorStop(0, 'rgba(60,20,80,.38)'); g.addColorStop(.16, 'rgba(255,255,255,.85)'); g.addColorStop(.4, 'rgba(255,255,255,.4)'); g.addColorStop(1, 'rgba(255,255,255,.55)'); c.fillStyle = g; c.fillRect(X - T, Y - T, 3 * T, 3 * T); c.restore();
      }
    }
    c.restore(); if (this.fin) for (let k = 0; k < 6; k++) { const t = this.fin - k * .14; if (t > 0 && t < .9) etincelle(c, X + (.5 + this.w * (((k * .618) % 1) - .5) * .85) * T, Y + (.5 + this.h * (((k * .382 + .2) % 1) - .5) * .85) * T, T * .06 * (doux ? 1 : Math.sin(t / .9 * Math.PI)), Math.sin(t / .9 * Math.PI)); }
  }
  geste() { if (this.fin || this.vol || this.pose < 1) return null; const i = Math.random() * 4 | 0, [x, y] = this.coins[i], q = this.coins[(i + 2) % 4], u = alea(.8, 1); return { pts: [[x + (q[0] - x) * .06, y + (q[1] - y) * .06], [x + (q[0] - x) * .4, y + (q[1] - y) * .34 * u], [x + (q[0] - x) * 1.05, y + (q[1] - y) * u]], v: .42, pause: 1.1 }; }
  neuf() { if (this.pret) { this.commencer(); this.jeu.reste(COUCHES); Sons.jouer('popit', { v: .5 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Presse : huit images par objet, de l'objet entier à la crêpe
const PROIES = { canette: { h: .85, cs: ['#ff3f5f', '#dfe5ee', '#ffffff'], b: 'ecrase' }, burger: { h: .84, cs: ['#f0a043', '#6fd644', '#ff3f45', '#ffc21f'], b: 'slime' }, cadeau: { h: .88, cs: ['#2fb6ff', '#ffd21f', '#ff6fb0', '#8a5cff'], b: 'coquille' }, gateau: { h: .80, cs: ['#ff7fae', '#ffe2a8', '#fff8ec', '#ff2f4f'], b: 'slime' } }, SOLP = -.82, HAUTP = .275, BUT_PRESSE = 5;
class Presse {
  constructor(jeu, nom) { this.jeu = jeu; this.q = PROIES[nom]; this.doigts = new Set(); this.miettes = new Eclats(200); this.z = HAUTP; this.n = 0; this.arrivee(); charge(this, ['presse/bati', 'presse/piston', ...Array.from({ length: 8 }, (_, i) => `presse/${nom}-${i}`)], ([b, p, ...e]) => { this.bati = b; this.piston = p; this.e = e; jeu.reste(BUT_PRESSE); }); }
  arrivee() { this.k = 0; this.entre = 0; this.sort = 0; this.pas = 0; this.plat = false; }
  bas(id, x, y) { this.doigts.add(id); this.jeu.compter(); this.jeu.vibrer(10); }
  bouge() {} haut(id) { this.doigts.delete(id); this.remonte = false; }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux, dpr } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; const { h, cs, b } = this.q, touche = SOLP + h * (1 - .86 * this.k), presse = this.doigts.size > 0 && !this.remonte && !this.sort && this.entre >= 1; this.pauseP = Math.max(0, (this.pauseP || 0) - dt);
    if (presse) {
      if (this.z > touche + .002) this.z = Math.max(touche, this.z - dt * 1.15);
      else if (!this.pauseP && this.k < 1) { this.k = Math.min(1, this.k + dt * .55); this.z = SOLP + h * (1 - .86 * this.k); const p = Math.ceil(this.k * 9); if (p > this.pas) { this.pas = p; this.pauseP = doux ? 0 : alea(.05, .13); const y = .87 - h * (1 - this.k) * .4; this.jeu.son('ecrase', .5, y, { v: .55 + .4 * this.k, ton: alea(.8, 1.15) }); if (b !== 'ecrase') Sons.jouer(b, { v: .7, ton: alea(.7, .95) }); this.jeu.vibrer(18 + p * 2); this.secousse = .012; if (!doux) for (const s of [-1, 1]) this.miettes.jeter(.5 + s * (.17 + .09 * this.k), .85, 5 + p, cs, .45, .35, .008); } }
      if (this.k >= 1 && !this.plat) { this.plat = true; this.remonte = true; this.n++; if (this.n % BUT_PRESSE === 0) this.jeu.fini('presse'); else this.jeu.reste(BUT_PRESSE - this.n % BUT_PRESSE); Sons.jouer('mou', { v: .8, ton: .7 }); }
    } else this.z = Math.min(HAUTP, this.z + dt * 1.25);
    const mu = presse ? this.k < 1 : this.z < HAUTP; Sons.boucle('treuil', mu && this.pret ? (presse ? .42 : .24) : 0, presse ? 1 - .3 * this.k : 1.25); this.entre = Math.min(1, this.entre + dt * 2.2); if (this.plat && this.z > touche + .5) this.sort += dt * 2; if (this.sort > 1) this.arrivee(); this.secousse = (this.secousse || 0) * Math.exp(-dt * 12);
    const s = doux ? 0 : alea(-1, 1) * this.secousse * T * .5, X = ox + s, Y = oy + Math.abs(s); ombre(c, T, dpr, () => c.drawImage(this.bati, X, Y, T, T)); const S = .7818 * T, f = this.k * 7, i = Math.min(7, Math.round(f)), dx = doux ? 0 : (-(1 - lisse(0, 1, this.entre)) + this.sort ** 2) * .6;
    c.globalAlpha = Math.min(this.entre * 1.5, 1) * (1 - this.sort); c.save(); const cible = 1 - .86 * i / 7, e = (1 - .86 * this.k) / cible, sol = Y + (.5 + .82 * .9877 / 2.2) * T, y0 = Y + .6796 * T - S / 2; c.translate(0, sol); c.scale(1, e); c.translate(0, -sol); c.drawImage(this.e[i], X + (.5 + dx) * T - S / 2, y0, S, S); c.restore(); c.globalAlpha = 1;
    c.save(); c.beginPath(); c.rect(0, Y + .2125 * T, L, H); c.clip(); const dy = (HAUTP - this.z) * .9877 / 2.2 * T, pw = this.piston.width; if (dy > 0) c.drawImage(this.piston, 0, 2, pw, 6, X, Y, T, dy + 1); c.drawImage(this.piston, X, Y + (HAUTP - this.z) * .9877 / 2.2 * T, T, T); c.restore(); this.miettes.image(c, dt, X, Y, T);
  }
  geste() { return this.sort || this.entre < 1 || this.z < HAUTP ? null : { pts: [[.5, .6]], v: 1, tenir: 3.8, pause: .8 }; }
  neuf() { if (this.pret) { this.arrivee(); this.n = 0; this.z = HAUTP; this.jeu.reste(BUT_PRESSE); Sons.jouer('popit', { v: .5 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Sceaux de cire : la flaque grandit sous le doigt, puis le tampon s'abat
const BUT_CIRE = 12;
class Cire {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.S = []; this.compo = toile(1000); this.n = 0; this.pop = 0; charge(this, [`cire/${nom}`, `cire/${nom}-f`, ...[0, 1, 2, 3].map((k) => `cire/${nom}-${k}`), 'cire/tampon'], ([e, f, ...r]) => { this.env = e; this.flaque = f; this.t = r.pop(); this.m = r; jeu.reste(BUT_CIRE); }); }
  bas(id, x, y) {
    if (!this.pret) return; x = borne(x, .1, .9); y = borne(y, .17, .83); const s = { x, y, r: .018, but: .02, t: 0, m: (this.n + (this.n / 4 | 0)) % 4, a: alea(-.35, .35), tenu: true }; this.n++; this.S.push(s); this.doigts.set(id, s); this.jeu.son('slime', x, y, { v: .5, ton: .7 }); this.jeu.compter(); this.jeu.vibrer(6);
  }
  bouge(id, x, y) { const s = this.doigts.get(id); if (s && Math.hypot(x - s.x, y - s.y) > .19) { this.haut(id); this.bas(id, x, y); } }
  haut(id) { const s = this.doigts.get(id); this.doigts.delete(id); if (s) s.tenu = false; }
  sceau(c, s, X, Y, T) { const w = s.r * 2.38 * T * (s.fait ? 1.06 : 1); c.save(); c.translate(X + s.x * T, Y + s.y * T); c.rotate(s.a); c.shadowColor = 'rgba(50,10,50,.4)'; c.shadowBlur = w * .06; c.shadowOffsetY = w * .035; c.drawImage(s.fait ? this.m[s.m] : this.flaque, -w / 2, -w / 2, w, w); c.restore(); }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux, dpr } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; this.pop = Math.min(1, this.pop + dt * 2.4); let coule = 0;
    for (const s of this.S) {
      if (s.tenu) { s.but = Math.min(.125, s.but + dt * .062); if (s.but < .125) coule++; } else if (!s.t) s.but = Math.max(.068, s.but); s.r += (s.but - s.r) * Math.min(1, dt * 11);
      if (!s.tenu && s.r > .062) { s.t += dt; if (s.t > .3 && !s.fait) { s.fait = true; this.jeu.son('popit', s.x, s.y - .05, { v: .9, ton: .6 }); Sons.jouer('mou', { v: .7, x: s.x, ton: .85 }); this.jeu.vibrer(26); const k = BUT_CIRE - this.S0(); if (k > 0) this.jeu.reste(k); else if (k === 0) this.jeu.fini('cire'); } }
    }
    Sons.frotter(coule ? .2 : 0); const e = doux ? 1 : .85 + .15 * lisse(0, 1, this.pop), cc = this.compo.getContext('2d'); while (this.S.length && this.S[0].t > .95) { this.sceau(cc, this.S.shift(), 0, 0, 1000); }
    c.save(); c.globalAlpha = lisse(0, .6, this.pop); c.translate(ox + T / 2, oy + T / 2); c.scale(e, e); c.translate(-ox - T / 2, -oy - T / 2); ombre(c, T, dpr, () => c.drawImage(this.env, ox, oy, T, T)); c.drawImage(this.compo, ox, oy, T, T); for (const s of this.S) this.sceau(c, s, ox, oy, T); c.restore();
    for (const s of this.S) if (s.t > 0 && s.t < .95) { const w = Math.max(.085, s.r) * 6.6 * T, h = doux ? 0 : s.t < .3 ? 1 - (s.t / .3) ** 2 : s.t > .58 ? ((s.t - .58) / .37) ** 2 : 0; c.globalAlpha = s.t < .3 ? Math.min(1, s.t * 6) : s.t > .58 ? 1 - (s.t - .58) / .37 : 1; c.drawImage(this.t, ox + s.x * T - w / 2, oy + (s.y - h * .22) * T - w / 2, w, w); c.globalAlpha = 1; }
  }
  S0() { return (this.faits = (this.faits || 0) + 1); }
  geste() { if (this.S.length) return null; if (this.faits >= BUT_CIRE + 2) { this.neuf(); return null; } const k = this.n; return { pts: [[.18 + .213 * (k % 4) + alea(-.02, .02), .25 + .25 * ((k / 4 | 0) % 3) + alea(-.02, .02)]], v: 1, tenir: alea(.9, 1.3), pause: 1.2 }; }
  neuf() { if (!this.pret) return; this.S = []; this.doigts.clear(); this.compo.getContext('2d').clearRect(0, 0, 1000, 1000); this.n = 0; this.faits = 0; this.pop = 0; this.jeu.reste(BUT_CIRE); Sons.jouer('papier', { v: .5, i: 12 }); }
  detruire() { this.mort = true; Sons.arreterFrottement(); }
}
