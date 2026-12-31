// BÓP POP — carte à gratter, tondeuse à gazon, perceuse et vis, poupées gigognes, feux d'artifice
// (images Blender : outils/blender/merveilles.py). Aides communes : machines.js, ateliers.js, douceurs.js, fantaisies.js et trouvailles.js.
const melodie = (N, v = .4, d = .2, pas = .12) => N.forEach((i, k) => Sons.jouer('note', { v, i, delai: d + k * pas, juste: true }));

// ---- Carte à gratter : la pièce enlève la pellicule, le personnage caché apparaît
const F_G = .115, L_G = .77, GG = 26, R_G = .05, COPEAUX = { coeur: ['#c9ced9', '#eef1f6', '#9aa2b2'], ocean: ['#7fd6ec', '#c8f2fb', '#3fa6c8'], espace: ['#a99bea', '#d9d2ff', '#7463c6'], gourmand: ['#f0c65a', '#ffe9a8', '#c79330'] };
class Gratter {
  constructor(jeu, nom) { this.jeu = jeu; this.nom = nom; this.doigts = new Map(); this.s = toile(1100); this.M = []; charge(this, [`gratter/${nom}-a`, `gratter/${nom}-b`, 'gratter/piece'], (im) => { [this.a, this.b, this.pi] = im; this.couvrir(); }); }
  couvrir() { const c = this.s.getContext('2d'), a = F_G * 1100, l = L_G * 1100; c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, 1100, 1100); c.save(); c.beginPath(); c.roundRect(a, a, l, l, 60); c.clip(); c.drawImage(this.b, 0, 0, 1100, 1100); c.restore(); this.g = uns(GG * GG, () => 0); this.dit = 10; this.fin = 0; this.entree = 0; this.jeu.reste('100 %'); }
  gratter(d, x, y) {
    const q = Math.hypot(x - d.x, y - d.y), c = this.s.getContext('2d'); if (this.fin) { d.x = x; d.y = y; return; } c.globalCompositeOperation = 'destination-out'; c.lineCap = 'round'; const n = Math.max(1, Math.min(40, Math.ceil(q / .012)));
    for (let k = 1; k <= n; k++) {
      const u = d.x + (x - d.x) * k / n, v = d.y + (y - d.y) * k / n; c.beginPath(); for (let i = 0; i < 11; i++) { const a = i / 11 * 6.283, r = R_G * alea(.72, 1.12) * 1100; c.lineTo(u * 1100 + r * Math.cos(a), v * 1100 + r * Math.sin(a)); } c.fill();
      const dans = u > F_G && u < F_G + L_G && v > F_G && v < F_G + L_G; let neuf = 0; if (dans) for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const o = Math.floor((u - F_G) / L_G * GG) + i, p = Math.floor((v - F_G) / L_G * GG) + j; if (o < 0 || p < 0 || o >= GG || p >= GG || this.g[p * GG + o]) continue; if (Math.hypot(F_G + (o + .5) / GG * L_G - u, F_G + (p + .5) / GG * L_G - v) < R_G * .92) { this.g[p * GG + o] = 1; neuf++; } }
      if (neuf && this.M.length < 170 && Math.random() < .55) this.M.push({ x: u + alea(-.03, .03), y: v + alea(-.03, .03), vx: alea(-.25, .25), vy: alea(-.35, .02), a: alea(0, 6), va: alea(-9, 9), r: alea(.006, .014), c: COPEAUX[this.nom][Math.random() * 3 | 0], t: 0 }); d.neuf += neuf;
    }
    d.x = x; d.y = y; d.q += q; const r = Math.ceil(10 * (1 - this.g.reduce((s, v) => s + v, 0) / this.g.length) - .4); if (r < this.dit) { this.dit = r; if (r > 0) this.jeu.reste(`${r * 10} %`); else { this.fin = 1e-4; this.jeu.fini('gratter'); melodie([0, 2, 4, 7]); Sons.jouer('couine', { v: .4, i: 2, delai: .5 }); } }
  }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.jeu.vibrer(8); const d = { x, y, q: 0, neuf: 0, vit: 0, a: 0 }; this.doigts.set(id, d); this.gratter(d, x + .001, y); this.jeu.son('sable', x, y, { v: .5, ton: 1.5 }); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.vit += Math.hypot(x - d.x, y - d.y); this.gratter(d, x, y); } }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; let v = 0; if (this.fin) this.fin += dt;
    for (const d of this.doigts.values()) { v = Math.max(v, d.vit / dt); if (d.q > .11) { d.q = 0; this.jeu.son('sable', d.x, d.y, { v: d.neuf ? .5 : .2, ton: alea(1.35, 1.8) }); if (d.neuf) { Sons.jouer('papier', { v: .16, ton: alea(1.4, 1.9), x: d.x }); this.jeu.vibrer(5); } d.neuf = 0; } d.vit = 0; } this.vit = (this.vit || 0) + (v - (this.vit || 0)) * Math.min(1, dt * 12); Sons.frotter(this.vit > .03 ? Math.min(.4, .08 + this.vit * .3) : 0);
    const e = this.fin && !doux && this.fin < 1.2 ? 1 + .03 * Math.sin(this.fin * 9) * (1 - this.fin / 1.2) : 1; c.save(); c.translate(X + T / 2, Y + T / 2); c.scale(e, e); c.translate(-T / 2, -T / 2); ombre(c, T, dpr, () => c.drawImage(this.a, 0, 0, T, T)); if (!this.fin || this.fin < .6) { c.globalAlpha = this.fin ? 1 - this.fin / .6 : 1; c.save(); c.shadowColor = 'rgba(30,10,50,.5)'; c.shadowBlur = T * .008 * dpr; c.shadowOffsetY = T * .004 * dpr; c.drawImage(this.s, 0, 0, T, T); c.restore(); } c.restore(); c.globalAlpha = 1;
    this.M = this.M.filter((m) => { m.t += dt; m.vy += 1.5 * dt; m.x += m.vx * dt; m.y += m.vy * dt; m.a += m.va * dt; c.save(); c.translate(X + m.x * T, Y + m.y * T); c.rotate(m.a); c.globalAlpha = Math.max(0, Math.min(1, 2.2 - m.t * 1.6)); c.fillStyle = m.c; c.fillRect(-m.r * T, -m.r * T * .35, m.r * 2 * T, m.r * .7 * T); c.restore(); return m.t < 1.4; });
    for (const d of this.doigts.values()) { d.a += (Math.sin(performance.now() / 45) * Math.min(1, this.vit * 2) * .12 - d.a) * .4; const S = .24 * T; ombre(c, T * .6, dpr, () => poser(c, this.pi, X + (d.x + .055) * T, Y + (d.y - .055) * T, S, S, doux ? 0 : d.a)); } briller(c, X, Y, T, this.fin, 9);
  }
  geste() { if (this.fin) { if (this.fin > 5) this.neuf(); return null; } const L = []; this.g.forEach((v, k) => { if (!v) L.push(k); }); if (!L.length) return null; const k = L[Math.random() * L.length | 0], x = F_G + (k % GG + .5) / GG * L_G, y = F_G + ((k / GG | 0) + .5) / GG * L_G; return { pts: uns(9, (i) => [borne(x + (i % 2 ? .12 : -.12), .14, .86), borne(y + (i - 4) * .022, .14, .86)]), v: .75, tenir: .08, pause: .35 }; }
  neuf() { if (this.pret) { this.couvrir(); Sons.jouer('papier', { v: .6 }); } }
  detruire() { this.mort = true; Sons.arreterFrottement(); }
}

// ---- Tondeuse à gazon : elle suit le doigt, l'herbe coupée laisse apparaître un dessin
const BG = .085, LG = .83, GH = 28, R_H = .066, BRINS = { prairie: ['#7fd34a', '#4fae35', '#b6ea6a'], fleurs: ['#6fcf6a', '#ff8fc0', '#ffffff'], automne: ['#f09a35', '#d9662a', '#ffcf55'], lune: ['#6a6af0', '#9a8bff', '#4fd0e0'] };
class Gazon {
  constructor(jeu, nom) { this.jeu = jeu; this.nom = nom; this.doigts = new Map(); this.s = toile(1100); this.M = []; this.p = { x: .5, y: .9, a: -Math.PI / 2, v: 0 }; charge(this, [`gazon/${nom}-a`, `gazon/${nom}-b`, 'gazon/tondeuse'], (im) => { [this.a, this.b, this.to] = im; this.base = toile(1100); this.base.getContext('2d').drawImage(this.b, 0, 0, 1100, 1100); this.semer(); }); }
  semer() { const c = this.s.getContext('2d'); c.clearRect(0, 0, 1100, 1100); this.motif = c.createPattern(this.base, 'no-repeat'); this.g = uns(GH * GH, () => 0); this.dit = 10; this.fin = 0; this.q = 0; this.jeu.reste('100 %'); }
  tondre(x0, y0, x, y) {
    const c = this.s.getContext('2d'), a = BG * 1100; c.save(); c.beginPath(); c.roundRect(a, a, LG * 1100, LG * 1100, 46); c.clip(); c.lineCap = 'round'; c.beginPath(); c.moveTo(x0 * 1100, y0 * 1100); c.lineTo(x * 1100 + .01, y * 1100); c.strokeStyle = this.motif; c.lineWidth = R_H * 2200; c.stroke(); c.restore(); let n = 0;
    for (let k = 0; k < GH * GH; k++) { if (this.g[k]) continue; if (Math.hypot(BG + (k % GH + .5) / GH * LG - x, BG + ((k / GH | 0) + .5) / GH * LG - y) < R_H) { this.g[k] = 1; n++; } }
    if (n) { for (let i = 0; i < Math.min(5, n + 1) && this.M.length < 220; i++) { const b = this.p.a + Math.PI / 2 + alea(-.5, .5); this.M.push({ x: x + .05 * Math.cos(b), y: y + .05 * Math.sin(b), vx: Math.cos(b) * alea(.2, .55), vy: Math.sin(b) * alea(.2, .55), a: alea(0, 6), va: alea(-10, 10), r: alea(.009, .018), c: BRINS[this.nom][Math.random() * 3 | 0], t: 0 }); } this.coupe = .16; }
    const r = Math.ceil(10 * (1 - this.g.reduce((s, v) => s + v, 0) / this.g.length) - .35); if (r < this.dit && !this.fin) { this.dit = r; if (r > 0) this.jeu.reste(`${r * 10} %`); else { this.fin = 1e-4; this.jeu.fini('gazon'); melodie([0, 1, 2, 4, 7]); } } return n;
  }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.jeu.vibrer(10); this.doigts.set(id, { x, y }); mot(this.jeu, 'tonte', x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.x = x; d.y = y; } }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; if (this.fin) this.fin += dt; const d = [...this.doigts.values()].at(-1), p = this.p; let cible = 0;
    if (d) { const bx = borne(d.x, BG + .045, 1 - BG - .045), by = borne(d.y, BG + .045, 1 - BG - .045), dx = bx - p.x, dy = by - p.y, q = Math.hypot(dx, dy); if (q > .008) { let e = Math.atan2(dy, dx) - p.a; e = Math.atan2(Math.sin(e), Math.cos(e)); p.a += e * Math.min(1, dt * 11); cible = Math.min(1.05, q * 9); } p.v += (cible - p.v) * Math.min(1, dt * 9); const l = Math.min(q, p.v * dt); if (l > 1e-5) { const x = p.x + dx / q * l, y = p.y + dy / q * l; const n = this.tondre(p.x, p.y, x, y); p.x = x; p.y = y; if ((this.q += l) > .14) { this.q = 0; if (n || this.coupe > 0) { mot(this.jeu, 'tonte', x, y); Sons.jouer('papier', { v: .2, ton: alea(1.1, 1.6), x }); this.jeu.vibrer(6); } } } } else p.v *= Math.exp(-dt * 6);
    this.coupe = Math.max(0, (this.coupe || 0) - dt); Sons.boucle('moteur', d ? .26 + (this.coupe > 0 ? .16 : 0) : this.fin ? 0 : .05, (d ? .95 + p.v * .3 : .62) * (this.coupe > 0 ? .9 : 1));
    ombre(c, T, dpr, () => c.drawImage(this.a, X, Y, T, T)); c.drawImage(this.s, X, Y, T, T); if (this.fin) { c.globalAlpha = Math.min(1, this.fin * 2); c.drawImage(this.b, X, Y, T, T); c.globalAlpha = 1; }
    this.M = this.M.filter((m) => { m.t += dt; const f = Math.exp(-dt * 3.4); m.vx *= f; m.vy *= f; m.x += m.vx * dt; m.y += m.vy * dt; m.a += m.va * dt * f; const h = Math.sin(Math.min(1, m.t / .5) * Math.PI); c.save(); c.translate(X + m.x * T, Y + (m.y - .02 * h) * T); c.rotate(m.a); c.globalAlpha = Math.min(1, 2.4 - m.t * 1.7); c.fillStyle = m.c; c.beginPath(); c.ellipse(0, 0, m.r * T * (1 + .3 * h), m.r * T * .3, 0, 0, 6.3); c.fill(); c.restore(); return m.t < 1.4; });
    const j = doux || !d ? 0 : alea(-1, 1) * T * .0016, S = .30 * T; ombre(c, T * .7, dpr, () => poser(c, this.to, X + p.x * T + j, Y + p.y * T + j, S, S, p.a + Math.PI / 2)); briller(c, X, Y, T, this.fin, 9);
  }
  geste() { if (this.fin) { if (this.fin > 5) this.neuf(); return null; } const L = []; this.g.forEach((v, k) => { if (!v) L.push([BG + (k % GH + .5) / GH * LG, BG + ((k / GH | 0) + .5) / GH * LG]); }); if (!L.length) return null; let [x, y] = L.reduce((m, q) => (Math.hypot(q[0] - this.p.x, q[1] - this.p.y) < Math.hypot(m[0] - this.p.x, m[1] - this.p.y) ? q : m)); const s = x < .5 ? 1 : -1, P = [[x, y]]; y = borne(y, .13, .87); P.push([s > 0 ? .88 : .12, y], [s > 0 ? .88 : .12, borne(y + .11, .13, .87)], [s > 0 ? .12 : .88, borne(y + .11, .13, .87)]); return { pts: P, v: .62, tenir: .35, pause: .5 }; }
  neuf() { if (this.pret) { this.semer(); this.jeu.son('papier', .5, .5, { v: .5 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Perceuse : on reste appuyé sur une vis, elle tourne et s'enfonce
const V_VIS = [[.16, .25], [.387, .25], [.613, .25], [.84, .25], [.12, .52], [.88, .52], [.16, .80], [.387, .80], [.613, .80], [.84, .80]], H_VIS = .5, K_VIS = Math.cos(42 * Math.PI / 180) / 2.2, S_VIS = Math.sin(42 * Math.PI / 180);
class Visser {
  constructor(jeu, nom) { this.jeu = jeu; this.cases = V_VIS; this.doigts = new Map(); this.dr = { x: .5, y: .3, a: 0 }; this.E = []; this.tour = 0; this.sortir(true); charge(this, [`vis/${nom}`, 'vis/perceuse', ...uns(6, (k) => `vis/tige-${k}`), ...uns(6, (k) => `vis/${nom}-t${k}`)], (im) => { [this.p, this.pe] = im; this.ti = im.slice(2, 8); this.te = im.slice(8); jeu.reste(V_VIS.length); }); }
  sortir(vite) { this.V = V_VIS.map(([x, y], i) => ({ x, y, h: vite ? 1 : 0, w: vite ? 1 : 0, a: i * 1.7, t: vite ? 0 : .06 * i, sort: !vite })); this.n = V_VIS.length; this.fin = 0; }
  trouver(x, y) { let m = -1, d = .13; this.V.forEach((v, i) => { const q = Math.hypot(v.x - x, v.y - v.h * H_VIS * K_VIS * .7 - y); if (q < d) { d = q; m = i; } }); return m; }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); const i = this.trouver(x, y); this.doigts.set(id, { x, y, i, m: 0 }); if (i >= 0 && this.V[i].h > 0) { this.jeu.vibrer(10); Sons.jouer('bouton', { v: .5, x }); } }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; d.x = x; d.y = y; const i = this.trouver(x, y); if (i >= 0 && i !== d.i && (d.i < 0 || this.V[d.i].h <= 0 || Math.hypot(this.V[d.i].x - x, this.V[d.i].y - y) > .14)) d.i = i; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; let D = null, force = 0; if (this.fin && (this.fin += dt) > 3.6) { this.sortir(false); this.jeu.reste(this.n); }
    for (const d of this.doigts.values()) {
      const v = this.V[d.i]; D = { x: v ? v.x : d.x, y: v ? v.y - (Math.max(0, v.h) * H_VIS + .1) * K_VIS : d.y }; if (!v || v.sort || v.h <= 0) continue; force = 1; v.h -= dt / .95; v.a += dt * 24; d.m -= dt; if (d.m <= 0) { d.m = .34; mot(this.jeu, 'tonte', v.x + .08, v.y - .1); this.jeu.vibrer(8); } if (Math.random() < dt * 26 && !doux) this.E.push({ x: v.x + alea(-.02, .02), y: v.y, vx: alea(-.25, .25), vy: alea(-.5, -.15), t: 0 });
      if (v.h <= 0) { v.h = 0; v.pose = 1e-4; this.n--; this.jeu.son('domino', v.x, v.y - .06, { v: .8, ton: .8 }); Sons.jouer('bouton', { v: .5, x: v.x, ton: .8 }); Sons.jouer('note', { v: .28, i: 9 - this.n > 7 ? 7 : 9 - this.n, juste: true, delai: .05 }); this.jeu.vibrer(22); if (this.n) this.jeu.reste(this.n); else { this.fin = 1e-4; this.jeu.fini('vis'); melodie([0, 2, 4, 7, 4, 7]); } }
    }
    this.f = (this.f || 0) + (force - (this.f || 0)) * Math.min(1, dt * 14); Sons.boucle('moteur', this.f > .02 ? this.f * .42 : 0, 1.25 + .5 * this.f);
    const S1 = .8 / 2.2 * T, S2 = .5 / 2.2 * T; const sec = this.fin && !doux && this.fin < .9 ? Math.sin(this.fin * 34) * .006 * (1 - this.fin / .9) : 0; c.save(); c.translate(sec * T, 0); ombre(c, T, dpr, () => c.drawImage(this.p, X, Y, T, T));
    for (const v of this.V) {
      if (v.sort) { v.t -= dt; if (v.t <= 0) { if (!v.son) { v.son = 1; Sons.jouer('popit', { v: .45, x: v.x, ton: 1.2 }); } v.h = Math.min(1, v.h + dt * 3.2); v.a -= dt * 14; if (v.h >= 1) v.sort = false; } } if (v.pose) v.pose += dt;
      const z = v.h * H_VIS, x = X + v.x * T, y = Y + v.y * T, k = ((Math.round(v.a / (Math.PI / 12)) % 6) + 6) % 6, r = .034 * T; c.fillStyle = `rgba(40,10,40,${.26 * v.h})`; c.beginPath(); c.ellipse(x + .05 * v.h * T, y + .02 * T, .07 * T, .035 * T, .25, 0, 6.3); c.fill();
      if (z > .01) { c.save(); c.beginPath(); c.rect(x - .2 * T, y - .6 * T, .4 * T, .6 * T); c.ellipse(x, y, r, r * S_VIS, 0, 0, Math.PI); c.clip(); c.drawImage(this.ti[k], x - S1 / 2, y - (z - .3) * K_VIS * T - S1 / 2, S1, S1); c.restore(); }
      const e = v.pose && v.pose < .25 && !doux ? 1 + .16 * Math.sin(v.pose / .25 * Math.PI) : 1; poser(c, this.te[k], x, y - z * K_VIS * T, S2 * e); if (v.pose && v.pose < .5) etincelle(c, x + .05 * T, y - .05 * T, .035 * T, Math.sin(v.pose / .5 * Math.PI));
    } c.restore();
    this.E = this.E.filter((m) => { m.t += dt; m.vy += 2 * dt; m.x += m.vx * dt; m.y += m.vy * dt; c.globalAlpha = Math.max(0, 1 - m.t * 1.8); c.strokeStyle = '#ffe9a8'; c.lineWidth = T * .006; c.lineCap = 'round'; c.beginPath(); c.arc(X + m.x * T, Y + m.y * T, T * .008, 0, 4); c.stroke(); c.globalAlpha = 1; return m.t < .55; });
    this.dv = borne((this.dv || 0) + (D ? dt * 7 : -dt * 2.5), 0, 1); if (D) { const k = this.dv < .3 ? 1 : Math.min(1, dt * 18); this.dr.x += (D.x - this.dr.x) * k; this.dr.y += (D.y - this.dr.y) * k; } if (this.dv > 0) { const S = .56 * T, j = force && !doux ? alea(-1, 1) * T * .0022 : 0; c.globalAlpha = Math.min(1, this.dv * 1.6); ombre(c, T * .6, dpr, () => c.drawImage(this.pe, X + this.dr.x * T - .5 * S + j, Y + (this.dr.y - (D ? 0 : .05 * (1 - this.dv))) * T - .955 * S, S, S)); c.globalAlpha = 1; } briller(c, X, Y, T, this.fin, 8);
  }
  geste() { const L = this.V.filter((v) => v.h > 0 && !v.sort); if (this.fin || !L.length) return null; const v = L[Math.random() * L.length | 0]; return { pts: [[v.x, v.y - .05]], v: 1, tenir: .98 * v.h + .1, pause: .45 }; }
  neuf() { if (this.pret) { this.sortir(true); this.jeu.reste(this.n); Sons.jouer('popit', { v: .6 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Poupées gigognes : un tour, un coup, et la suivante sort de la précédente
const T_GI = [.86, .70, .56, .44, .33], SOL_GI = .955, PLACE_GI = [[.135, .80], [.865, .80], [.275, .955], [.735, .955], [.5, .955]], REDUIT = .5;
class Gigogne {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Set(); this.temps = 0; this.emboiter(); charge(this, uns(5, (k) => [`gigogne/${nom}-${k}h`, `gigogne/${nom}-${k}b`]).flat(), (im) => { this.i = uns(5, (k) => [im[k * 2], im[k * 2 + 1]]); jeu.reste(4); }); }
  emboiter() { this.k = 0; this.coup = 0; this.ouvre = 0; this.fin = 0; this.sec = 9; this.saut = uns(5, () => 9); this.chante = new Set(); this.rentre = 0; }
  toucher(x) {
    if (this.ouvre || this.rentre) return; if (this.fin) { let m = 4, d = 9; PLACE_GI.forEach(([a, b], k) => { const q = Math.hypot(a - x[0], (b - .15 - x[1]) * .7); if (q < d) { d = q; m = k; } }); this.saut[m] = 0; this.chante.add(m); this.jeu.son('note', PLACE_GI[m][0], .55, { v: .6, i: [0, 2, 4, 5, 7][m], juste: true }); Sons.jouer('mou', { v: .3, x: PLACE_GI[m][0], ton: .8 + m * .15 }); this.jeu.vibrer(10); return; }
    this.sec = 0; if (this.coup++ < 1) { this.jeu.son('bouton', x[0], x[1], { v: .7, ton: .8 + this.k * .1 }); Sons.jouer('domino', { v: .4, ton: .7 + this.k * .12 }); this.jeu.vibrer(12); return; }
    this.coup = 0; this.ouvre = 1e-4; this.jeu.son('popit', .5, .45, { v: .9, ton: .75 + this.k * .16 }); Sons.jouer('coquille', { v: .3, ton: 1.2 }); Sons.jouer('mou', { v: .4, delai: .3, ton: .9 + this.k * .15 }); this.jeu.vibrer(24);
  }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.doigts.add(id); this.toucher([x, y]); }
  bouge() {}
  haut(id) { this.doigts.delete(id); }
  poupee(k, x, sol, e, { h = 0, a = 0, sx = 1, sy = 1, rot = 0, haut = true, bas = true, al = 1 } = {}) {
    const { ctx: c, cote: T, ox: X, oy: Y } = this.jeu, S = T_GI[k] * e * T; c.save(); c.globalAlpha = al; c.translate(X + x * T, Y + sol * T); c.rotate(rot); c.scale(sx, sy); if (bas) c.drawImage(this.i[k][1], -S / 2, -.9545 * S, S, S); if (haut) { c.translate(0, -h * S - .55 * S); c.rotate(a); c.drawImage(this.i[k][0], -S / 2, -.9545 * S + .55 * S, S, S); } c.restore();
  }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; this.sec += dt; const om = (x, sol, w, al = .3) => { const g = c.createRadialGradient(0, 0, 0, 0, 0, 1); g.addColorStop(0, `rgba(40,8,50,${al})`); g.addColorStop(1, 'rgba(40,8,50,0)'); c.save(); c.translate(X + x * T, Y + (sol - .006) * T); c.scale(w * T, w * .26 * T); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore(); };
    if (this.rentre) { this.rentre += dt; const n = Math.min(4, this.rentre / .42 | 0); if (n >= 4 && this.rentre > 2) { this.emboiter(); this.jeu.reste(4); } else if (n !== this.dn) { this.dn = n; Sons.jouer('popit', { v: .6, ton: 1.4 - n * .17 }); Sons.jouer('domino', { v: .35 }); } }
    const cote_ = []; for (let k = 0; k < (this.fin ? 5 : this.k); k++) cote_.push(k); if (this.fin) { this.fin += dt; if (this.chante.size >= 5 && !this.rentre && this.saut.every((s) => s > .7)) this.rentre = 1e-4; }
    for (const k of cote_.sort((a, b) => PLACE_GI[a][1] - PLACE_GI[b][1])) { let [x, y] = PLACE_GI[k], e = k === 4 ? 1 : REDUIT; if (this.rentre) { const q = lisse(.42 * (3 - k), .42 * (3 - k) + .5, this.rentre); if (k < 4) { x += (.5 - x) * q; y += (SOL_GI - y) * q; e += (1 - e) * q; } else if (this.rentre > .25) continue; if (this.rentre > .42 * (4 - k) + .5 && k > 0) continue; } const s = this.saut[k] += dt, h = s < .55 && !doux ? Math.sin(s / .55 * Math.PI) * .09 : 0, b = doux ? 0 : .035 * Math.sin(this.temps * 2.4 + k * 1.3) * (this.fin ? 1 : .4), u = s > .5 && s < .8 && !doux ? 1 - .1 * Math.sin((s - .5) / .3 * Math.PI) : 1; om(x, y, T_GI[k] * e * .36, .34 - h); this.poupee(k, x, y - h, e, { rot: b, sx: 2 - u, sy: u }); }
    if (!this.fin) {
      const k = this.k; om(.5, SOL_GI, T_GI[k] * .37);
      if (this.ouvre) {
        const t = this.ouvre += dt, u = lisse(0, .4, t), q = lisse(.55, 1.05, t), [px, py] = PLACE_GI[k], x = .5 + (px - .5) * q, y = SOL_GI + (py - SOL_GI) * q - Math.sin(q * Math.PI) * .05, e = 1 - (1 - REDUIT) * q, h = .37 * u * (1 - q), sort = .1 * Math.sin(lisse(.15, .8, t) * Math.PI), at = lisse(.8, 1.05, t), sy = doux ? 1 : 1 - .09 * Math.sin(at * Math.PI);
        if (q < .5) { this.poupee(k + 1, .5, SOL_GI - sort - .03 * (1 - q), 1, { sx: 2 - sy, sy }); this.poupee(k, x, y, e, { h, a: doux ? 0 : .22 * u * (1 - q) }); } else { this.poupee(k, x, y, e, { h, a: 0 }); this.poupee(k + 1, .5, SOL_GI - sort, 1, { sx: 2 - sy, sy }); }
        if (t > 1.08) { this.ouvre = 0; this.k++; this.sec = 9; if (this.k < 4) this.jeu.reste(4 - this.k); else { this.fin = 1e-4; this.saut[4] = 0; this.jeu.fini('gigogne'); Sons.jouer('couine', { v: .45, i: 2 }); melodie([0, 2, 4, 5, 7], .35); } }
      } else { const s = this.sec, a = s < .5 && !doux ? Math.sin(s * 30) * .06 * (1 - s / .5) : 0, l = this.coup ? .025 + (s < .25 ? .02 * Math.sin(s / .25 * Math.PI) : 0) : 0, r = doux ? 1 : 1 + .008 * Math.sin(this.temps * 2.6); this.poupee(k, .5, SOL_GI, 1, { rot: a, h: l, a: this.coup ? .05 : 0, sy: r, sx: 2 - r }); }
    } briller(c, X, Y, T, this.fin, 8);
  }
  geste() { if (this.ouvre || this.rentre) return null; if (this.fin) { const L = uns(5, (k) => k).filter((k) => !this.chante.has(k)); if (!L.length || this.fin < 1.5) return null; const [x, y] = PLACE_GI[L[0]]; return { pts: [[x, y - .15]], v: 1, tenir: .1, pause: .45 }; } return { pts: [[.5, .6]], v: 1, tenir: .12, pause: this.coup ? .5 : 1 }; }
  neuf() { if (this.pret) { this.emboiter(); this.jeu.reste(4); Sons.jouer('domino', { v: .6 }); } }
  detruire() { this.mort = true; }
}

// ---- Feux d'artifice : on touche le ciel, une fusée monte et s'ouvre à cet endroit
const FU = [['#ff4f7a', '#ffd0dc'], ['#ffc21f', '#fff3c0'], ['#35d06a', '#d6ffe0'], ['#3fa9ff', '#d4ecff'], ['#b06bff', '#ecd8ff']], XFU = (k) => .18 + k * .16, YFU = .875, BUT_FEU = 20;
const FORMES_FEU = [
  () => uns(110, (i) => { const a = i * 2.39996, r = Math.sqrt((i + .5) / 110); return [r * Math.cos(a), r * Math.sin(a), i % 3 ? 0 : 1]; }),
  () => uns(96, (i) => { const e = i % 3 === 2 ? .55 : 1, a = i / 96 * 6.283, s = Math.sin(a), y = 13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a); return [e * s * s * s, -e * (y + 2) / 16, e < 1 ? 1 : 0]; }),
  () => uns(100, (i) => { const a = i / 100 * 6.283; if (i % 4 === 3) return [.45 * Math.cos(a), .45 * Math.sin(a), 1]; const k = (a / 6.283 * 5) % 1, r = .5 + .5 * Math.abs(2 * k - 1); return [r * Math.sin(a), -r * Math.cos(a), 0]; }),
  () => uns(90, (i) => { const a = i * 2.39996, r = .3 + .7 * Math.sqrt(Math.random()); return [r * Math.cos(a), r * Math.sin(a) - .25, 2]; }),
  () => [...uns(56, (i) => { const a = i / 56 * 6.283; return [.82 * Math.cos(a), .7 * Math.sin(a) + .15, 0]; }), ...uns(24, (i) => { const s = i < 12 ? -1 : 1, u = (i % 12) / 11, v = u < .5 ? u * 2 : 2 - u * 2; return [s * (.35 + .5 * u), -.55 - .5 * v + .22 * u, 0]; }), ...uns(16, (i) => { const s = i < 8 ? -1 : 1, a = i / 8 * 6.283; return [s * .34 + .08 * Math.cos(a), .02 + .1 * Math.sin(a), 1]; }), ...uns(9, (i) => { const x = (i - 4) / 4 * .26; return [x, .34 + .1 * Math.abs(Math.sin(x * 12)), 1]; })],
];
class Artifice {
  constructor(jeu, nom) { this.jeu = jeu; this.nom = nom; this.doigts = new Map(); this.F = []; this.B = []; this.temps = 0; this.k = 0; this.n = BUT_FEU; this.fin = 0; this.r = uns(5, () => 1); this.lueur = uns(5, (k) => { const t = toile(32), c = t.getContext('2d'), g = c.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, '#fff'); g.addColorStop(.25, FU[k][0]); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, 32, 32); return t; }); charge(this, [`artifice/${nom}`, ...uns(5, (k) => `artifice/fusee-${k}`)], (im) => { this.p = im.shift(); this.fu = im; jeu.reste(this.n); }); }
  lancer(x, y, k = this.k, seul) { if (this.F.length + this.B.length > (this.jeu.doux ? 3 : 9)) return; this.F.push({ k, x0: XFU(k), y0: YFU - .06, x: borne(x, .16, .84), y: borne(y, .15, .62), t: 0 }); this.r[k] = 0; this.k = (k + 1) % 5; Sons.jouer('souffle', { v: .22, ton: alea(1.5, 1.9), x: XFU(k) }); Sons.jouer('zip', { v: .1, ton: 1.5, x: XFU(k) }); this.jeu.vibrer(8); if (seul || this.fin) return; if (--this.n > 0) this.jeu.reste(this.n); else { this.fin = 1e-4; this.jeu.fini('artifice'); this.bouquet = 0; } }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); this.doigts.set(id, { x, y }); if (y > .78) { const k = borne(Math.round((x - .18) / .16), 0, 4); this.lancer(XFU(k) + alea(-.08, .08), alea(.2, .45), k); } else this.lancer(x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d && Math.hypot(x - d.x, y - d.y) > .17) { d.x = x; d.y = y; this.lancer(x, y); } }
  haut(id) { this.doigts.delete(id); }
  ouvrir(f) { const R0 = alea(.42, .52) * (f.k === 3 ? .85 : 1), a = f.k === 1 || f.k === 4 ? alea(-.15, .15) : alea(0, 6), P = FORMES_FEU[f.k]().map(([x, y, q]) => { const u = x * Math.cos(a) - y * Math.sin(a), v = x * Math.sin(a) + y * Math.cos(a), z = f.k === 3 || f.k === 0 ? alea(.9, 1.1) : 1; return { x: f.x, y: f.y, vx: u * R0 * z, vy: v * R0 * z, q, h: [], l: alea(.85, 1.1), s: Math.random() * 6 }; }); this.B.push({ k: f.k, x: f.x, y: f.y, t: 0, P, d: f.k === 3 ? 2.6 : 1.9 }); this.jeu.son('eclate', f.x, f.y, { v: .5, ton: alea(.5, .68), filtre: 1500 }); for (let i = 0; i < 5; i++) Sons.jouer('popcorn', { v: .1, ton: alea(1.3, 2), x: f.x + alea(-.2, .2), delai: .35 + i * alea(.05, .12) }); this.jeu.vibrer(18); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt;
    if (this.fin) { this.fin += dt; if (this.fin < 4.4 && (this.bouquet -= dt) <= 0) { this.bouquet = doux ? .95 : .34; this.lancer(alea(.18, .82), alea(.17, .5), Math.random() * 5 | 0, true); } if (this.fin > 7) { this.fin = 0; this.n = BUT_FEU; this.jeu.reste(this.n); } }
    ombre(c, T, dpr, () => c.drawImage(this.p, X, Y, T, T)); c.save(); c.beginPath(); c.roundRect(X + .055 * T, Y + .055 * T, .89 * T, .89 * T, .06 * T); c.clip(); c.globalCompositeOperation = 'lighter';
    for (const b of this.B) { const g = c.createRadialGradient(X + b.x * T, Y + b.y * T, 0, X + b.x * T, Y + b.y * T, .55 * T), a = (doux ? .1 : .24) * Math.min(1, b.t * 7) * Math.max(0, 1 - b.t / 1.1); if (a > .004) { c.globalAlpha = a; g.addColorStop(0, FU[b.k][0]); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(X, Y, T, T); } } c.globalAlpha = 1; c.lineCap = 'round';
    this.F = this.F.filter((f) => { const d = .75; f.t += dt; const u = Math.min(1, f.t / d), e = 1 - (1 - u) * (1 - u), x = f.x0 + (f.x - f.x0) * e * e + Math.sin(u * 14) * .004, y = f.y0 + (f.y - f.y0) * e; (f.h ||= []).push([x, y]); if (f.h.length > 13) f.h.shift(); f.h.forEach(([a, b], i) => { const s = T * .05 * (i + 1) / 13; c.globalAlpha = (i + 1) / 13 * .8; c.drawImage(this.lueur[1], X + a * T - s / 2, Y + (b + .03) * T - s / 2, s, s); }); c.globalAlpha = 1; f.px = x; f.py = y; if (u >= 1) { this.ouvrir(f); return false; } return true; });
    const eau = this.nom === 'lac'; this.B = this.B.filter((b) => {
      b.t += dt; const fr = Math.exp(-dt * (b.k === 3 ? 1.5 : 2.3)); for (const col of [0, 1]) { c.strokeStyle = FU[b.k][col]; for (const p of b.P) { if ((p.q === 1 ? 1 : 0) !== col) continue; if (!p.fait || p.fait !== b.t) { p.fait = b.t; p.vx *= fr; p.vy = p.vy * fr + (b.k === 3 ? .16 : .075) * dt; p.h.push([p.x, p.y]); if (p.h.length > (b.k === 3 ? 20 : 9)) p.h.shift(); p.x += p.vx * dt; p.y += p.vy * dt; }
        const v = 1 - b.t / (b.d * p.l); if (v <= 0) continue; const sc = v < .45 && !doux ? .55 + .45 * Math.sin(b.t * 22 + p.s) : 1, al = Math.min(1, v * 1.7) * sc; const [a, d] = p.h[0]; c.globalAlpha = al * .55; c.lineWidth = T * .0045 * (.5 + v); c.beginPath(); c.moveTo(X + a * T, Y + d * T); c.lineTo(X + p.x * T, Y + p.y * T); c.stroke(); c.globalAlpha = al; const s = T * .021 * (.6 + .5 * v); c.drawImage(this.lueur[b.k], X + p.x * T - s / 2, Y + p.y * T - s / 2, s, s); if (eau) { const m = 1.0 + (.66 - p.y) * .32 - .28; if (m > .70 && m < .87) { c.globalAlpha = al * .3; c.drawImage(this.lueur[b.k], X + (p.x + .004 * Math.sin(m * 180 + this.temps * 5)) * T - s, Y + m * T - s * .3, s * 2, s * .6); } } } } return b.t < b.d * 1.1; });
    c.restore(); c.globalAlpha = 1; for (const f of this.F) { const S = .11 * T, e = f.h.length > 1 ? f.h.at(-2) : [f.x0, f.y0 + 1]; poser(c, this.fu[f.k], X + f.px * T, Y + f.py * T, S, S, Math.atan2(f.py - e[1], f.px - e[0]) + Math.PI / 2); }
    for (let k = 0; k < 5; k++) { const r = this.r[k] = Math.min(1, this.r[k] + dt * 1.3), e = lisse(.35, 1, r), S = .15 * T, b = doux ? 0 : .008 * Math.abs(Math.sin(this.temps * 3 + k)); if (e <= 0) continue; if (k === this.k && !this.fin) { c.save(); c.globalAlpha = .55; c.fillStyle = '#fff'; c.beginPath(); c.ellipse(X + XFU(k) * T, Y + (YFU + .066) * T, .05 * T, .013 * T, 0, 0, 6.3); c.fill(); c.restore(); } ombre(c, T * .3, dpr, () => poser(c, this.fu[k], X + XFU(k) * T, Y + (YFU - b + .1 * (1 - e)) * T, S * e)); }
  }
  geste() { if (this.fin || this.F.length > 1) return null; return { pts: [[alea(.18, .82), alea(.17, .55)]], v: 1, tenir: .08, pause: this.jeu.doux ? 1.8 : 1.05 }; }
  neuf() { if (this.pret) { this.F = []; this.B = []; this.fin = 0; this.n = BUT_FEU; this.k = 0; this.r.fill(0); this.jeu.reste(this.n); Sons.jouer('souffle', { v: .4 }); } }
  detruire() { this.mort = true; }
}
