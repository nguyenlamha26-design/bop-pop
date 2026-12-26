// BÓP POP — thé aux perles, crème brûlée, pop-corn, ballons, fermeture éclair, toupie, boutons, poterie, carillon, taille-crayon
// (images Blender : outils/blender/douceurs.py). Aides communes : machines.js et ateliers.js.
const effacer = (j) => j.ctx.clearRect(0, 0, j.L, j.H), poser = (c, im, x, y, w, h = w, a = 0) => { c.save(); c.translate(x, y); if (a) c.rotate(a); c.drawImage(im, -w / 2, -h / 2, w, h); c.restore(); };
const uns = (n, f) => Array.from({ length: n }, (_, i) => f(i));

// ---- Thé aux perles : la paille aspire les perles et le niveau baisse
const FOND_THE = .905, HAUT_THE = .254, PERLES = 32, RP = .034, BOUT = .868, BEC = .04;
const largeurThe = (y) => { const u = borne((FOND_THE - y) / (FOND_THE - HAUT_THE), 0, 1); return (.47 + .18 * u) / 2.2; };
class The {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.px = .5; this.bu = 0; this.remplir(); charge(this, [`the/${nom}`, `the/${nom}-haut`, 'the/gobelet', 'the/paille', 'the/perle'], ([l, h, g, p, b]) => { this.im = { l, h, g, p, b }; jeu.reste(PERLES); }); }
  remplir() { this.P = uns(PERLES, (i) => ({ x: .5 + alea(-.17, .17), y: .28 - i * .022, vx: 0, vy: 0, tube: 0, a: alea(0, 6) })); this.niv = 0; this.plein = false; this.fin = 0; this.der = 0; }
  bas(id, x, y) { this.doigts.set(id, { x }); this.jeu.compter(); this.jeu.vibrer(8); }
  bouge(id, x) { const d = this.doigts.get(id); if (d) d.x = x; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; const d = [...this.doigts.values()][0], boit = d && this.plein && !this.fin;
    if (d) this.px += (borne(d.x, .33, .67) - this.px) * Math.min(1, dt * 9); if (!this.plein) { this.niv = Math.min(1, this.niv + dt * .9); if (this.niv >= 1) this.plein = true; } else if (boit) this.niv = Math.max(.05, this.niv - dt * .05);
    const surf = FOND_THE - (FOND_THE - .30) * this.niv, n = 2, h = dt / n; this.der += dt;
    for (let k = 0; k < n; k++) {
      for (const p of this.P) {
        if (p.tube) continue; const eau = p.y > surf; p.vy += (eau ? 1.1 : 2.6) * h; if (boit) { const dx = this.px - p.x, dy = BOUT - p.y, q = Math.hypot(dx, dy); if (q < .32) { const f = 9 * (1 - q / .32) * h / (q + .02); p.vx += dx * f; p.vy += dy * f; } }
        const f = Math.exp(-h * (eau ? 5 : 1)); p.vx *= f; p.vy *= f; p.x += p.vx * h; p.y += p.vy * h;
      }
      for (let i = 0; i < this.P.length; i++) for (let j = i + 1; j < this.P.length; j++) { const a = this.P[i], b = this.P[j]; if (a.tube || b.tube) continue; const dx = b.x - a.x, dy = b.y - a.y, q = Math.hypot(dx, dy) || 1e-4, r = RP * 1.86 - q; if (r > 0) { const u = dx / q * r / 2, v = dy / q * r / 2; a.x -= u; a.y -= v; b.x += u; b.y += v; } }
      for (const p of this.P) { if (p.tube) continue; const l = largeurThe(p.y) - RP * .9; if (Math.abs(p.x - .5) > l) { p.x = .5 + Math.sign(p.x - .5) * l; p.vx *= -.2; } if (p.y > FOND_THE - RP * .7) { p.y = FOND_THE - RP * .7; p.vy *= -.15; } }
    }
    for (const p of this.P) {
      if (!p.tube && boit && this.der > .15 && Math.hypot(p.x - this.px, p.y - BOUT) < .062) { p.tube = BOUT; this.der = 0; this.jeu.son('paille', this.px, .3, { v: .8, ton: alea(.85, 1.2) }); this.jeu.vibrer(12); }
      if (p.tube) { p.tube += (boit ? -1.35 : .45) * dt; if (p.tube > BOUT) { p.tube = 0; p.x = this.px; p.y = BOUT; p.vy = 0; } else if (p.tube < BEC + .03) { p.bue = true; Sons.jouer('billes', { v: .7, ton: alea(.8, 1.1), x: this.px }); } }
    }
    const av = this.P.length; this.P = this.P.filter((p) => !p.bue); if (av !== this.P.length) { this.bu++; if (this.P.length) this.jeu.reste(this.P.length); else { this.fin = 1e-4; this.jeu.fini('the'); } }
    if (this.fin) { this.niv = Math.max(.03, this.niv - dt * .8); if ((this.fin += dt) > 2.6) { this.remplir(); this.jeu.reste(PERLES); Sons.jouer('slime', { v: .7, ton: .7 }); } } Sons.boucle('aspire', boit ? .32 : this.fin && this.fin < .9 ? .6 : 0, boit ? 1.25 - .3 * this.niv : 1.1);
    const im = this.im, r = largeurThe(surf), y = Y + surf * T, px = X + this.px * T;
    c.save(); c.beginPath(); c.rect(X, y, T, T); c.ellipse(X + .5 * T, y, r * T, r * T * .174, 0, 0, 6.3); c.clip('nonzero'); c.drawImage(im.l, X, Y, T, T); c.restore();
    poser(c, im.h, X + .5 * T, y, r * 2.2 * T);
    const long = BOUT + .02 - BEC, sh = long * 2.2 / 2.7 * im.p.height, w = 96 / 1200 * 2.7 / 2.2 * T, bille2 = (p, x, yy) => poser(c, im.b, X + x * T, Y + yy * T, RP * 2.1 * T, RP * 2.1 * T, 0);
    c.save(); c.globalAlpha = .55; for (const p of this.P) if (!p.tube && p.y > surf - .02) bille2(p, p.x, p.y); c.restore(); c.save(); c.globalAlpha = .8; for (const p of this.P) if (!p.tube) bille2(p, p.x, p.y); c.restore();
    c.save(); c.shadowColor = 'rgba(50,10,50,.25)'; c.shadowBlur = T * .02; c.drawImage(im.p, 0, im.p.height - sh - 44, im.p.width, sh, px - w / 2, Y + BEC * T, w, long * T); c.restore(); for (const p of this.P) if (p.tube) bille2(p, this.px + (doux ? 0 : .002 * Math.sin(p.tube * 60)), p.tube);
    c.drawImage(im.g, X, Y, T, T);
  }
  geste() { return !this.plein || this.fin ? null : { pts: [[.5, .6], [alea(.36, .64), .6], [alea(.36, .64), .6]], v: .1, tenir: 2.2, pause: .8 }; }
  neuf() { if (this.pret) { this.remplir(); this.jeu.reste(PERLES); Sons.jouer('slime', { v: .7, ton: .7 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Crème brûlée : on dore le sucre au chalumeau, puis on casse la croûte
const RB = .398, GB = 40;
class Brulee {
  constructor(jeu, nom) {
    this.jeu = jeu; this.doigts = new Map(); this.eclats = new Eclats(160); this.masque = toile(700); this.brosse = toile(140); const b = this.brosse.getContext('2d'), g = b.createRadialGradient(70, 70, 0, 70, 70, 70); g.addColorStop(0, 'rgba(0,0,0,.6)'); g.addColorStop(.55, 'rgba(0,0,0,.3)'); g.addColorStop(1, 'rgba(0,0,0,0)'); b.fillStyle = g; b.fillRect(0, 0, 140, 140);
    this.couper(); charge(this, [`brulee/${nom}`, 'brulee/sucre', 'brulee/caramel', 'brulee/chalumeau', 'brulee/cuillere'], ([b, s, k, t, c]) => { this.im = { b, s, k, t, c }; this.commencer(); });
  }
  couper() {
    const S = []; while (S.length < 44) { let m = null, md = -1; for (let k = 0; k < 10; k++) { const a = alea(0, 6.283), q = RB * .96 * Math.sqrt(Math.random()), p = [.5 + q * Math.cos(a), .5 + q * Math.sin(a)], d = Math.min(9, ...S.map((o) => Math.hypot(o[0] - p[0], o[1] - p[1]))); if (d > md) { md = d; m = p; } } S.push(m); }
    const rond = uns(56, (i) => [.5 + RB * Math.cos(i * Math.PI / 28), .5 + RB * Math.sin(i * Math.PI / 28)]);
    this.K = S.map((p) => { let P = rond; for (const q of S) if (q !== p) { const dx = p[0] - q[0], dy = p[1] - q[1], l = Math.hypot(dx, dy); P = trancher(P, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, dx / l, dy / l); } return { c: p, P, e: 0, dx: 0, dy: 0, a: 0, t: 0 }; });
  }
  commencer() { const c = this.masque.getContext('2d'); c.globalCompositeOperation = 'copy'; c.drawImage(this.im.s, 0, 0, 700, 700); c.globalCompositeOperation = 'source-over'; this.g = uns(GB * GB, (k) => (Math.hypot((k % GB + .5) / GB - .5, ((k / GB | 0) + .5) / GB - .5) < RB * .96 ? 1 : 0)); this.total = this.g.reduce((a, b) => a + b, 0); this.phase = 0; this.fin = 0; this.dit = 11; this.pop = 0; this.coup = 9; this.lieu = [.5, .5]; for (const k of this.K) { k.e = 0; k.dx = k.dy = k.a = k.t = 0; } }
  dorer(x, y) { const c = this.masque.getContext('2d'), r = .085; c.save(); c.globalCompositeOperation = 'destination-out'; c.drawImage(this.brosse, (x - r) * 700, (y - r) * 700, r * 1400, r * 1400); c.restore(); this.g.forEach((v, k) => { if (v > 0 && Math.hypot((k % GB + .5) / GB - x, ((k / GB | 0) + .5) / GB - y) < r * .72) this.g[k] = Math.max(0, v - .34); }); }
  casser(x, y) {
    const L = this.K.filter((k) => k.e < 2); if (!L.length) return; this.coup = 0; this.lieu = [x, y]; const d = (k) => Math.hypot(k.c[0] - x, k.c[1] - y); L.sort((a, b) => d(a) - d(b)); if (d(L[0]) > .16) return; let dur = 0;
    L.forEach((k, i) => { const q = d(k); if (i === 0 || q < .062) { k.e++; dur++; } else if (q < .15 && !k.e && Math.random() < .75) k.e = 1; else return; if (k.e === 1) { k.dx = alea(-.005, .005); k.dy = alea(-.005, .005); k.a = alea(-.07, .07); } });
    this.jeu.son('coquille', x, y, { v: .85, ton: alea(1, 1.35) }); if (dur > 1) Sons.jouer('savon', { v: .6, ton: alea(.9, 1.2) }); this.jeu.vibrer(18); if (!this.jeu.doux) this.eclats.jeter(x, y, 9, ['#e08a1c', '#ffb83a', '#8a3c0c'], .4, .15, .006);
    const r = this.K.filter((k) => k.e < 2).length; if (r <= 4) { this.K.forEach((k) => (k.e = 2)); this.phase = 2; this.fin = 1e-4; this.jeu.fini('brulee'); } else this.jeu.reste(r);
  }
  bas(id, x, y) { if (!this.pret) return; this.doigts.set(id, { x, y, t: 0, ph: this.phase }); this.jeu.compter(); if (this.phase === 1) this.casser(x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; if (this.phase === 1 && d.ph === 1) { if (Math.hypot(x - d.x, y - d.y) > .11) { d.x = x; d.y = y; this.casser(x, y); } return; } const l = Math.hypot(x - d.x, y - d.y), n = Math.min(20, l / .03 | 0); if (!this.phase) for (let k = 1; k <= n; k++) this.dorer(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n); if (n || this.phase) { d.x = x; d.y = y; } }
  haut(id) { this.doigts.delete(id); }
  chemin(c, P) { P.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.closePath(); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; const D = [...this.doigts.values()], feu = !this.phase && D.length > 0; this.pop = Math.min(1, this.pop + dt * 2.5); this.coup += dt; Sons.boucle('jet', feu ? .4 : 0, .62);
    if (!this.phase) { for (const d of D) if ((d.t -= dt) <= 0) { d.t = .045; this.dorer(d.x, d.y); if (Math.random() < .12) Sons.jouer('savon', { v: .25, ton: 1.5 }); } const p = Math.ceil(this.g.reduce((s, v) => s + (v > .1 ? 1 : 0), 0) / this.total * 10); if (p < this.dit) { this.dit = p; if (p) this.jeu.reste(`${p * 10} %`); } if (this.g.filter((v) => v > .1).length < this.total * .05) { this.phase = 1; this.jeu.fini('dore'); Sons.jouer('billes', { v: .5, ton: 1.5 }); } }
    if (this.phase && this.voile !== 0) this.voile = Math.max(0, (this.voile ?? 1) - dt * 3); if (!this.phase) this.voile = 1; if (this.fin && (this.fin += dt) > 3.4) { this.couper(); this.commencer(); }
    const e = doux ? 1 : .92 + .08 * lisse(0, 1, this.pop), im = this.im; c.save(); c.globalAlpha = lisse(0, .7, this.pop); c.translate(X + T / 2, Y + T / 2); c.scale(e, e); c.translate(-X - T / 2, -Y - T / 2); ombre(c, T, dpr, () => c.drawImage(im.b, X, Y, T, T));
    c.save(); c.translate(X, Y); c.scale(T, T); const E = this.K.filter((k) => !k.e); if (E.length === this.K.length) c.drawImage(im.k, 0, 0, 1, 1); else if (E.length) { c.save(); c.beginPath(); E.forEach((k) => this.chemin(c, k.P)); c.clip(); c.drawImage(im.k, 0, 0, 1, 1); c.restore(); }
    for (const k of this.K) { if (!k.e) continue; if (k.e === 2 && (k.t += dt) > .28) continue; const z = 1 - k.t / .28; c.save(); c.translate(k.c[0] + k.dx, k.c[1] + k.dy - (doux ? 0 : k.t * .25)); c.rotate(k.a * (1 + k.t * 9)); c.scale(.95 + (doux ? 0 : k.t * .6), .95 + (doux ? 0 : k.t * .6)); c.translate(-k.c[0], -k.c[1]); c.globalAlpha *= z; c.beginPath(); this.chemin(c, k.P); c.save(); c.shadowColor = 'rgba(60,20,0,.6)'; c.shadowBlur = T * .012 * dpr; c.shadowOffsetY = T * .006 * dpr; c.fillStyle = '#7a3208'; c.fill(); c.restore(); c.save(); c.clip(); c.drawImage(im.k, 0, 0, 1, 1); c.restore(); c.strokeStyle = 'rgba(255,220,150,.75)'; c.lineWidth = .0028; c.stroke(); c.restore(); }
    c.globalAlpha *= this.voile; if (this.voile) c.drawImage(this.masque, 0, 0, 1, 1); c.restore(); c.restore(); this.eclats.image(c, dt, X, Y, T);
    if (feu) for (const d of D) {
      const x = X + d.x * T, y = Y + d.y * T, bx = x + .12 * T, by = y + .13 * T, S = .5 * T, v = doux ? 1 : alea(.85, 1.1), g = c.createRadialGradient(x, y, 0, x, y, .1 * T * v); g.addColorStop(0, 'rgba(255,225,130,.75)'); g.addColorStop(.5, 'rgba(255,140,30,.32)'); g.addColorStop(1, 'rgba(255,90,0,0)'); c.fillStyle = g; c.fillRect(x - T * .12, y - T * .12, T * .24, T * .24);
      for (const [w, col] of [[.03, 'rgba(70,150,255,.6)'], [.014, 'rgba(225,245,255,.95)']]) { c.fillStyle = col; const q = w * T * v; c.beginPath(); c.moveTo(bx + .012 * T, by - .012 * T); c.quadraticCurveTo((x + bx) / 2 + q, (y + by) / 2 - q, x + (bx - x) * (w < .02 ? .35 : 0), y + (by - y) * (w < .02 ? .35 : 0)); c.quadraticCurveTo((x + bx) / 2 - q, (y + by) / 2 + q, bx - .012 * T, by + .012 * T); c.fill(); } c.drawImage(im.t, bx - .253 * S, by - .235 * S, S, S);
    }
    if (this.phase && this.coup < .5) { const t = this.coup, h = doux ? 0 : t < .08 ? 0 : lisse(.08, .5, t), S = .55 * T; c.globalAlpha = 1 - lisse(.2, .5, t); c.drawImage(im.c, X + this.lieu[0] * T - .245 * S + h * .06 * T, Y + this.lieu[1] * T - .803 * S - h * .1 * T, S, S); c.globalAlpha = 1; }
  }
  geste() {
    if (this.fin || this.pop < 1) return null; if (this.phase) { const L = this.K.filter((k) => k.e < 2), F = L.filter((k) => k.e === 1), k = (Math.random() < .7 && F.length ? F : L)[Math.random() * (Math.random() < .7 && F.length ? F : L).length | 0] || L[0]; return { pts: [k.c], v: 1, tenir: .08, pause: .55 }; }
    const L = []; this.g.forEach((v, k) => { if (v > .1) L.push(k); }); if (!L.length) return null; const j = L[0] / GB | 0, y = (j + 2.5) / GB, X = L.filter((k) => Math.abs((k / GB | 0) - j - 2) < 3).map((k) => (k % GB + .5) / GB), a = Math.min(...X), b = Math.max(...X); return { pts: uns(5, (i) => [i % 2 ? b : a, y + i * .012]), v: .5, pause: .4 };
  }
  neuf() { if (this.pret) { this.couper(); this.commencer(); Sons.jouer('sable', { v: .7 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Pop-corn : la poêle chauffe tant qu'on appuie, chaque grain saute à son tour
const GRAINS = 42, CP = .4636, RPO = .315;
class Popcorn {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.miettes = new Eclats(); this.semer(); charge(this, ['popcorn/poele', 'popcorn/grain', ...uns(4, (k) => `popcorn/${nom}-${k}`)], ([p, g, ...f]) => { this.im = { p, g, f }; jeu.reste(GRAINS); }); }
  semer() { this.G = uns(GRAINS, (i) => { const a = i * 2.39996, q = RPO * .92 * Math.sqrt((i + .5) / GRAINS); return { x: CP + q * Math.cos(a) + alea(-.01, .01), y: CP + q * Math.sin(a) + alea(-.01, .01), a: alea(0, 6.3) }; }); this.F = []; this.chaud = 0; this.fin = 0; this.pop = 0; }
  sauter(i) { const g = this.G.splice(i, 1)[0], a = alea(0, 6.283), q = RPO * Math.sqrt(Math.random()); this.F.push({ x0: g.x, y0: g.y, x: CP + q * Math.cos(a), y: CP + q * Math.sin(a), t: 0, d: alea(.45, .7), k: Math.random() * 4 | 0, a: alea(0, 6.3), va: alea(-5, 5), s: alea(.135, .17), h: alea(.12, .24) }); this.jeu.son('popcorn', g.x, g.y, { v: alea(.7, 1), ton: alea(.85, 1.25) }); this.jeu.vibrer(14); if (!this.jeu.doux) this.miettes.jeter(g.x, g.y, 4, ['#ffe9a8', '#ffc84a'], .4, .2, .004); if (this.G.length) this.jeu.reste(this.G.length); }
  viser(x, y) { let m = -1, d = .07; this.G.forEach((g, i) => { const q = Math.hypot(g.x - x, g.y - y); if (q < d) { d = q; m = i; } }); if (m >= 0) this.sauter(m); }
  bas(id, x, y) { if (!this.pret || this.fin) return; this.doigts.set(id, { x, y }); this.jeu.compter(); this.viser(x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d && Math.hypot(d.x - x, d.y - y) > .05) { d.x = x; d.y = y; this.viser(x, y); } }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; const tenu = this.doigts.size > 0; this.pop = Math.min(1, this.pop + dt * 2.4); this.chaud = borne(this.chaud + (tenu ? dt * .55 : -dt * .5), 0, 1); Sons.boucle('jet', this.G.length ? this.chaud * .13 : 0, .55);
    if (tenu) for (let i = this.G.length - 1; i >= 0; i--) if (Math.random() < dt * (.05 + this.chaud ** 2 * (.25 + 1 / Math.sqrt(this.G.length)))) this.sauter(i);
    if (!this.G.length && !this.fin && this.F.every((f) => f.t >= 1)) { this.fin = 1e-4; this.jeu.fini('popcorn'); } if (this.fin && (this.fin += dt) > 3.6) { this.semer(); this.jeu.reste(GRAINS); Sons.jouer('billes', { v: .6 }); }
    const part = this.fin > 3 ? (this.fin - 3) / .6 : 0, X = ox, j = doux ? 0 : this.chaud * .0022, im = this.im; c.save(); c.globalAlpha = lisse(0, .7, this.pop) * (1 - part); ombre(c, T, dpr, () => c.drawImage(im.p, X, Y, T, T));
    if (this.chaud > .05) { const q = c.createRadialGradient(X + CP * T, Y + CP * T, 0, X + CP * T, Y + CP * T, .36 * T); q.addColorStop(0, `rgba(255,120,30,${.32 * this.chaud})`); q.addColorStop(1, 'rgba(255,120,30,0)'); c.fillStyle = q; c.beginPath(); c.arc(X + CP * T, Y + CP * T, .355 * T, 0, 6.3); c.fill(); }
    for (const g of this.G) poser(c, im.g, X + (g.x + alea(-j, j)) * T, Y + (g.y + alea(-j, j)) * T, .052 * T, .052 * T, g.a);
    for (const f of [...this.F].sort((a, b) => (a.t < 1) - (b.t < 1))) { const av = f.t; f.t = Math.min(1, f.t + dt / f.d); const u = f.t, h = doux ? 0 : 4 * u * (1 - u), e = f.s * T * Math.min(1, .3 + u * 3) * (1 + h * .55); if (av < 1 && u >= 1) Sons.jouer('mou', { v: .12, ton: 2 }); c.save(); c.shadowColor = 'rgba(40,10,40,.45)'; c.shadowBlur = T * .012 * (1 + h * 3); c.shadowOffsetY = T * (.006 + h * .06) * dpr; poser(c, im.f[f.k], X + (f.x0 + (f.x - f.x0) * u) * T, Y + (f.y0 + (f.y - f.y0) * u - h * f.h) * T, e, e, f.a + (doux ? 0 : f.va * u)); c.restore(); }
    this.miettes.image(c, dt, X, Y, T); c.restore();
  }
  geste() { return this.fin || this.pop < 1 || !this.G.length ? null : { pts: [[CP, CP]], v: 1, tenir: 5, pause: .6 }; }
  neuf() { if (this.pret) { this.semer(); this.jeu.reste(GRAINS); Sons.jouer('billes', { v: .7 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Ballons : appuyer gonfle, trop gonfler éclate, toucher un ballon l'éclate aussi
const BUT_BALLON = 12, RMAX = .162, COUL_B = ['#ff3f6d', '#ffb81f', '#2f9bff', '#a35cff'];
class Ballons {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.B = []; this.bouts = new Eclats(220); this.k = 0; this.n = 0; this.temps = 0; charge(this, uns(4, (k) => `ballon/${nom}-${k}`), (im) => { this.im = im; jeu.reste(BUT_BALLON); }); }
  eclater(b) { this.B = this.B.filter((q) => q !== b); for (const [i, q] of this.doigts) if (q === b) this.doigts.set(i, null); this.jeu.son('eclate', b.x, b.y, { v: .85, ton: 1.25 - b.r * 2.2 }); this.jeu.vibrer(30); this.bouts.jeter(b.x, b.y, this.jeu.doux ? 6 : 26, [COUL_B[b.k], '#ffffff', '#ffe14d'], .9, .15, .009); this.n++; if (this.n % BUT_BALLON === 0) this.jeu.fini('ballon'); else this.jeu.reste(BUT_BALLON - this.n % BUT_BALLON); }
  bas(id, x, y) { if (!this.pret) return; this.jeu.compter(); const L = this.B.filter((b) => !b.tenu && Math.hypot(b.x - x, b.y - y) < b.r * .98); if (L.length || this.B.length > 8) { this.eclater(L.pop() || this.B[0]); return; } const b = { x: borne(x, .1, .9), y: borne(y, .1, .86), r: .03, k: this.k++ % 4, tenu: true, vx: 0, vy: 0, p: alea(0, 6), a: 0 }; this.B.push(b); this.doigts.set(id, b); }
  bouge(id, x, y) { const b = this.doigts.get(id); if (b) { b.x = borne(x, .1, .9); b.y = borne(y, .1, .86); } }
  haut(id) { const b = this.doigts.get(id); this.doigts.delete(id); if (b) { b.tenu = false; Sons.jouer('couine', { v: .3, ton: 1.5, i: 6 }); } }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; const G = this.B.filter((b) => b.tenu); Sons.boucle('souffle', G.length ? .5 : 0, G.length ? 1.25 - G[0].r * 2.4 : 1);
    for (const b of G) { b.r += dt * .062; if (b.r > RMAX) this.eclater(b); }
    for (const b of this.B) { if (b.tenu) continue; b.r = Math.max(b.r, Math.min(.07, b.r + dt * .3)); b.vy += ((doux ? 0 : -.05) - b.vy) * dt * 1.5; b.vx *= Math.exp(-dt * 1.5); if (!doux) b.vx += Math.sin(this.temps * .8 + b.p) * .02 * dt; for (const q of this.B) { if (q === b) continue; const dx = b.x - q.x, dy = b.y - q.y, l = Math.hypot(dx, dy) || .01, m = (b.r + q.r) * .92 - l; if (m > 0) { b.vx += dx / l * m * 9 * dt; b.vy += dy / l * m * 9 * dt; } } b.x = borne(b.x + b.vx * dt, b.r, 1 - b.r); b.y = borne(b.y + b.vy * dt, b.r + .01, .93 - b.r); }
    for (const b of this.B) { const x = X + b.x * T, y = Y + b.y * T, w = b.r * 2.75 * T, o = doux ? 0 : Math.sin(this.temps * 1.6 + b.p), a = o * .05, tr = b.tenu && !doux ? alea(-1, 1) * T * .0016 * (b.r / RMAX) ** 3 * 2 : 0; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = Math.max(1.2, T * .003); c.beginPath(); c.moveTo(x, y + w * .4); c.quadraticCurveTo(x + o * T * .02, y + w * .5 + T * .05, x - o * T * .012, y + w * .42 + T * .12); c.stroke(); c.save(); c.shadowColor = 'rgba(50,10,50,.3)'; c.shadowBlur = T * .03; c.shadowOffsetY = T * .015 * dpr; poser(c, this.im[b.k], x + tr, y, w, w, a); c.restore(); }
    this.bouts.image(c, dt, X, Y, T);
    if (!this.B.length) { const r = (.05 + (doux ? 0 : .008 * Math.sin(this.temps * 3))) * T; c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = T * .006; c.setLineDash([T * .018, T * .014]); c.beginPath(); c.arc(X + .5 * T, Y + .5 * T, r, 0, 6.3); c.stroke(); c.setLineDash([]); }
  }
  geste() { this.g = (this.g || 0) + 1; const L = this.B.filter((b) => !b.tenu); if (L.length > 4 || (L.length && this.g % 3 === 0)) return { pts: [[L[0].x, L[0].y]], v: 1, tenir: .1, pause: .9 }; let p = [.5, .5]; for (let k = 0; k < 20; k++) { p = [alea(.2, .8), alea(.25, .75)]; if (L.every((b) => Math.hypot(b.x - p[0], b.y - p[1]) > b.r + .1)) break; } return { pts: [p], v: 1, tenir: alea(1.1, 2.4), pause: .7 }; }
  neuf() { if (this.pret) { this.B = []; this.doigts.clear(); this.n = 0; this.jeu.reste(BUT_BALLON); Sons.jouer('couine', { v: .4, i: 6 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Fermeture éclair : les deux pans s'écartent derrière le curseur, un squishy attend dedans
const RANGS = 90, DENTS_Z = 42, HAUT_Z = .1, BAS_Z = .9;
class Zip {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.s = HAUT_Z; this.v = 0; this.ouvert = false; this.saut = 9; this.trace = 0; this.file = [...SQUISHIES].sort(() => Math.random() - .5); this.inviter(); charge(this, [`zip/${nom}`, `zip/${nom}-dent`, `zip/${nom}-curseur`], ([t, d, c]) => { this.im = { t, d, c }; }); }
  inviter() { this.ami = this.file.shift(); this.file.push(this.ami); const q = this.ami; this.imAmi = null; image(`rendus/squishies/${q}-calme.webp`).then((i) => { if (this.ami === q) this.imAmi = i; }).catch(() => {}); }
  bas(id, x, y) { this.doigts.set(id, { y, y0: y, t: 0 }); this.jeu.compter(); this.jeu.vibrer(8); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.y = y; d.m = d.m || Math.abs(y - d.y0) > .02; } }
  haut(id) { this.doigts.delete(id); }
  ecart(y) { const d = this.s - y; return d <= 0 ? 0 : .33 * (1 - Math.exp(-d * 2.6)); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; const d = [...this.doigts.values()][0], av = this.s;
    if (d) { d.t += dt; const but = d.m || Math.abs(d.y - this.s) > .12 ? d.y : this.s + (this.ouvert ? -1 : 1) * dt * .32 / Math.min(1, dt * 16); this.s = borne(this.s + borne((but - this.s) * Math.min(1, dt * 16), -2.4 * dt, 2.4 * dt), HAUT_Z, BAS_Z); if (!d.m && Math.abs(d.y - this.s) <= .12) d.y = this.s; }
    const v = Math.abs(this.s - av) / Math.max(dt, .001); this.v += (v - this.v) * Math.min(1, dt * 14); Sons.boucle('zip', this.v > .02 ? Math.min(.9, .2 + this.v * .6) : 0, borne(.62 + this.v * .5, .6, 1.5)); this.trace += v * dt; if (this.trace > .14) { this.trace = 0; this.jeu.vibrer(7); if (R.bruits) this.jeu.ecrire('zip', .5, this.s); }
    if (!this.ouvert && this.s > .86) { this.ouvert = true; this.saut = 0; Sons.jouer('couine', { v: .7 }); this.jeu.fini('zip', TEXTES[langue].noms[this.ami]); } else if (this.ouvert && this.s < .14) { this.ouvert = false; this.inviter(); Sons.jouer('bouton', { v: .7, i: 0 }); this.jeu.vibrer(16); } this.saut += dt;
    const im = this.im, n = RANGS, h = T / n; ombre(c, T, dpr, () => { c.fillStyle = '#3a2340'; c.beginPath(); c.roundRect(X, Y, T, T, T * .09); c.fill(); }); c.save(); c.beginPath(); c.roundRect(X, Y, T, T, T * .09); c.clip();
    const g = c.createRadialGradient(X + .5 * T, Y + .38 * T, 0, X + .5 * T, Y + .38 * T, .6 * T); g.addColorStop(0, '#fff3c0'); g.addColorStop(.45, '#ffb37a'); g.addColorStop(1, '#5a2a6a'); c.fillStyle = g; c.fillRect(X, Y, T, T);
    if (this.imAmi) { const u = lisse(.12, .8, this.s), b = !doux && this.saut < .9 ? Math.abs(Math.sin(this.saut * 10.5)) * .05 * (1 - this.saut / .9) : 0, w = .56 * T; poser(c, this.imAmi, X + .5 * T, Y + (.52 - .14 * u - b) * T, w, w * this.imAmi.height / this.imAmi.width); }
    const bord = (sg, e = 0) => { c.moveTo(X + (.5 + sg * (this.ecart(0) + e)) * T, Y); for (let i = 0; i <= 40; i++) { const y = this.s * i / 40; c.lineTo(X + (.5 + sg * (this.ecart(y) + e)) * T, Y + y * T); } }; c.lineJoin = 'round'; for (const [w, a] of [[.07, .12], [.045, .16], [.022, .2]]) { c.strokeStyle = `rgba(40,5,50,${a})`; c.lineWidth = w * T; c.beginPath(); bord(-1); bord(1); c.stroke(); }
    const W = im.t.width, H = im.t.height; for (let i = 0; i < n; i++) { const y = (i + .5) / n, o = this.ecart(y), sy = i / n * H, sh = H / n, l = (.5 - o) * T; c.drawImage(im.t, 0, sy, W / 2, sh, X, Y + i * h, l + .5, h + .6); c.drawImage(im.t, W / 2, sy, W / 2, sh, X + T - l - .5, Y + i * h, l + .5, h + .6); }
    for (const sg of [-1, 1]) { const q = c.createLinearGradient(X + .5 * T, 0, X + (.5 + sg * .5) * T, 0); q.addColorStop(0, 'rgba(255,255,255,0)'); q.addColorStop(1, 'rgba(40,0,60,.16)'); c.fillStyle = q; c.fillRect(sg < 0 ? X : X + .5 * T, Y, .5 * T, T); }
    const td = .034 * T; for (let i = 0; i < DENTS_Z * 2; i++) { const sg = i % 2 ? 1 : -1, y = (i + .5) / (DENTS_Z * 2), o = this.ecart(y), p = (this.ecart(y - .006) - this.ecart(y + .006)) / .012; c.save(); c.translate(X + (.5 + sg * (o + .009)) * T, Y + y * T); c.scale(-sg, 1); c.rotate(-Math.atan(p) * .8); c.drawImage(im.d, -td / 2, -td / 2, td, td); c.restore(); }
    const S = .30 * T; c.shadowColor = 'rgba(40,5,50,.45)'; c.shadowBlur = T * .02; c.shadowOffsetY = T * .01 * dpr; c.drawImage(im.c, X + .5 * T - S / 2, Y + this.s * T - .30 * S, S, S); c.restore();
  }
  geste() { const o = this.ouvert; return this.saut < 2 && o ? null : { pts: [[.5, this.s], [.5, o ? .08 : .92]], v: alea(.45, .8), pause: 1.1 }; }
  neuf() { if (this.pret) { this.s = HAUT_Z; this.ouvert = false; this.inviter(); Sons.jouer('zip', { v: .7, i: 0 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}

// ---- Toupie à main : on la lance, elle ralentit toute seule (flou continu, jamais de clignotement)
class Toupie {
  constructor(jeu, nom) {
    this.jeu = jeu; this.doigts = new Map(); this.a = 0; this.w = 0; this.tours = 0; this.dit = 0;
    charge(this, [`toupie/${nom}`, `toupie/${nom}-axe`], ([t, x]) => { this.t = t; this.x = x; const f = this.flou = toile(520), c = f.getContext('2d'); for (let k = 0; k < 60; k++) { c.save(); c.globalAlpha = 1 / (k + 1); if (k) { c.globalCompositeOperation = 'source-over'; } c.translate(260, 260); c.rotate(k * Math.PI / 30); c.drawImage(t, -260, -260, 520, 520); c.restore(); } });
  }
  bas(id, x, y) { this.doigts.set(id, { b: Math.atan2(y - .5, x - .5), s: 0, w: 0, t: 0, m: 0 }); this.jeu.compter(); this.jeu.vibrer(8); Sons.jouer('bouton', { v: .25, ton: 1.3 }); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; const b = Math.atan2(y - .5, x - .5); let q = b - d.b; if (q > Math.PI) q -= 6.2832; if (q < -Math.PI) q += 6.2832; d.b = b; d.s += borne(q, -1, 1); d.m += Math.abs(q); }
  haut(id) { const d = this.doigts.get(id); this.doigts.delete(id); if (!d) return; const M = this.jeu.doux ? 5 : 44; if (d.m < .12) this.w += (this.w < 0 ? -1 : 1) * (this.jeu.doux ? 2 : 9); else this.w = d.w * 1.7; this.w = borne(this.w, -M, M); if (Math.abs(this.w) > 3 && R.bruits) this.jeu.ecrire('toupie', .5, .3); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; const d = [...this.doigts.values()][0];
    if (d && d.m >= .12) { d.w += (d.s / dt - d.w) * Math.min(1, dt * 16); this.a += d.s; d.s = 0; this.w = d.w; } else { this.a += this.w * dt; this.w *= Math.exp(-dt * .17); this.w -= Math.sign(this.w) * Math.min(Math.abs(this.w), dt * .5); }
    const w = Math.abs(this.w); this.tours += w * dt / 6.2832; const n = this.tours | 0; if (n >= this.dit + 10) { this.dit = n - n % 10; this.jeu.dire(T_tours(this.dit)); } if (w < .02 && !d && n) { if (n > 2) this.jeu.fini('toupie', n); this.tours = 0; this.dit = 0; Sons.jouer('bouton', { v: .3 }); }
    Sons.boucle('roue', w > .3 ? Math.min(.55, .06 + w * .016) : 0, borne(.45 + w * .03, .4, 1.8)); const u = lisse(7, 20, w), cx = X + T / 2, cy = Y + T / 2; ombre(c, T, dpr, () => { c.globalAlpha = 1 - u; if (u < 1) poser(c, this.t, cx, cy, T, T, this.a); }); if (u) { c.globalAlpha = u; poser(c, this.flou, cx, cy, T, T, this.a * .15); }
    if (u > .3) { c.globalAlpha = (u - .3) * .5; c.strokeStyle = '#fff'; c.lineWidth = T * .006; c.lineCap = 'round'; for (let k = 0; k < 3; k++) { c.beginPath(); c.arc(cx, cy, T * (.455 + .012 * k), this.a * .12 + k * 2.1, this.a * .12 + k * 2.1 + .7); c.stroke(); } } c.globalAlpha = 1; poser(c, this.x, cx, cy, .391 * T);
  }
  geste() { if (Math.abs(this.w) > (this.jeu.doux ? 1 : 6)) return null; const a = alea(0, 6.283); return { pts: uns(9, (k) => [.5 + .3 * Math.cos(a + k * .28), .5 + .3 * Math.sin(a + k * .28)]), v: this.jeu.doux ? .9 : 4.5, pause: 2.5 }; }
  neuf() { this.w = 0; this.tours = 0; this.dit = 0; this.a = 0; }
  detruire() { this.mort = true; Sons.arreterBoucles(); }
}
const T_tours = (n) => TEXTES[langue].tours(n);

// ---- Planche de boutons : chaque case bascule entre l'image éteinte et l'image allumée
const PLANS = { fusee: 'LRBLCLSRSRLCLCRB', bonbon: 'CRLBSCRLLSCRBLSC', ferme: 'BLCRRSLCCRSLLCRB' }, DEMI = .1045;
class Boutons {
  constructor(jeu, nom) { this.jeu = jeu; this.plan = PLANS[nom]; this.cases = uns(16, (i) => [.5 + (i % 4 - 1.5) * .46 / 2.2, .5 + ((i / 4 | 0) - 1.5) * .46 / 2.2]); this.etat = uns(16, () => 0); this.lum = uns(16, () => 0); this.b = uns(16, () => 0); this.doigts = new Map(); this.fin = 0; charge(this, [`boutons/${nom}-a`, `boutons/${nom}-b`], (im) => { this.im = im; jeu.reste(16); }); }
  trouver(x, y) { return this.cases.findIndex(([a, b]) => Math.abs(a - x) < DEMI && Math.abs(b - y) < DEMI); }
  clic(i, seul) { const [x, y] = this.cases[i], t = this.plan[i], on = this.etat[i] = this.etat[i] ? 0 : 1; this.b[i] = 1; const k = { L: 13, R: 0, C: 8, S: 4, B: 0 }[t] + (i % 4), o = { v: seul ? .4 : .9, ton: on ? 1.05 : .9, i: k }; if (t === 'B' && !seul) { this.jeu.son('sonnette', x, y, { v: .6, ton: 1 + (i % 4) * .12 }); Sons.jouer('bouton', o); } else if (seul) Sons.jouer('bouton', o); else this.jeu.son('bouton', x, y, o); this.jeu.vibrer(16); }
  appuyer(i) { if (i < 0 || this.fin) return; this.clic(i); this.jeu.compter(); const r = this.etat.filter((e) => !e).length; if (r) this.jeu.reste(r); else { this.fin = 1e-4; this.jeu.fini('boutons'); } }
  bas(id, x, y) { if (!this.pret) return; const i = this.trouver(x, y); this.doigts.set(id, i); this.appuyer(i); }
  bouge(id, x, y) { const a = this.doigts.get(id); if (a === undefined) return; const i = this.trouver(x, y); if (i >= 0 && i !== a) { this.doigts.set(id, i); this.appuyer(i); } }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return;
    if (this.fin) { const av = this.fin; this.fin += dt; const f = (t) => Math.floor((t - 1.8) / .11); for (let k = Math.max(0, f(av) + 1); k <= f(this.fin) && k < 16; k++) this.clic(k, true); if (this.fin > 3.9) { this.fin = 0; this.jeu.reste(16); } }
    const [A, B] = this.im, W = A.width; ombre(c, T, dpr, () => c.drawImage(A, X, Y, T, T));
    for (let i = 0; i < 16; i++) { this.lum[i] += (this.etat[i] - this.lum[i]) * Math.min(1, dt * 22); this.b[i] = Math.max(0, this.b[i] - dt * 5); const [x, y] = this.cases[i], l = this.lum[i], e = doux ? 1 : 1 - .07 * Math.sin(this.b[i] * Math.PI), d = DEMI * .92, D = d * e; if (l > .01 || this.b[i]) { const src = [(x - d) * W, (y - d) * W, 2 * d * W, 2 * d * W], dst = [X + (x - D) * T, Y + (y - D) * T, 2 * D * T, 2 * D * T]; if (l < 1) c.drawImage(A, ...src, ...dst); c.globalAlpha = l; c.drawImage(B, ...src, ...dst); c.globalAlpha = 1; } }
    if (this.fin && this.fin < 1.8) for (let k = 0; k < 8; k++) { const t = this.fin - k * .1; if (t > 0 && t < .9) etincelle(c, X + (.15 + .7 * ((k * .618) % 1)) * T, Y + (.15 + .7 * ((k * .382 + .1) % 1)) * T, T * .05, Math.sin(t / .9 * Math.PI)); }
  }
  geste() { if (this.fin) return null; const L = this.cases.filter((_, i) => !this.etat[i]); return L.length ? { pts: [L[Math.random() * L.length | 0]], v: 1, tenir: .08, pause: alea(.35, .7) } : null; }
  neuf() { if (this.pret) { this.fin = 0; this.etat = uns(16, () => 0); this.b = uns(16, () => 1); this.jeu.reste(16); Sons.jouer('bouton', { v: .8, i: 13 }); } }
  detruire() { this.mort = true; }
}

// ---- Poterie : profil en rangées, chaque doigt creuse ou élargit la terre qui tourne
const BASE_P = .703, RANGEES = 72, CUISSON = 11;
class Poterie {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.temps = 0; this.motte(); charge(this, ['poterie/argile', 'poterie/argile-bord', `poterie/${nom}`, `poterie/${nom}-bord`, 'poterie/tour'], ([a, ab, e, eb, t]) => { this.im = { a, ab, e, eb, t }; jeu.reste('100 %'); }); }
  motte() { this.r = uns(RANGEES, (i) => .15 - .02 * (i / RANGEES)); this.h = .34; this.travail = 0; this.dit = 10; this.email = 0; this.fini = 0; this.pop = 0; this.points = uns(7, () => [Math.random(), alea(0, 6.3), alea(.003, .007)]); }
  bas(id, x, y) { if (!this.pret) return; this.doigts.set(id, { x, y }); this.jeu.compter(); if (R.bruits) this.jeu.ecrire('poterie', x, y); this.jeu.vibrer(6); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.x = x; d.y = y; } }
  haut(id) { this.doigts.delete(id); }
  modeler(dt) {
    let f = 0; const n = RANGEES; for (const d of this.doigts.values()) {
      if (this.fini) continue; const haut = BASE_P - this.h, but = borne(Math.abs(d.x - .5), .05, .29); if (d.y < haut + .03 && d.y > .06 && Math.abs(d.x - .5) < .3) { const h = borne(this.h + borne(BASE_P - d.y - this.h, -.2, .2) * dt * 2.6, .16, .57), k = Math.sqrt(this.h / h); this.h = h; this.r = this.r.map((r, i) => (i < 6 ? r : borne(r * k, .05, .29))); f = 1; }
      for (let i = 0; i < n; i++) { const y = BASE_P - this.h * (i + .5) / n, w = Math.exp(-(((d.y - y) / .05) ** 2)) * Math.min(1, dt * 3.4); if (w > .001 && d.y < BASE_P + .06) { this.r[i] += (Math.max(i < 5 ? .08 : .05, but) - this.r[i]) * w; f = 1; } }
    }
    if (f) { this.r = this.r.map((r, i) => r + ((this.r[Math.max(0, i - 1)] + this.r[Math.min(n - 1, i + 1)]) / 2 - r) * .3); this.travail += dt; } return f;
  }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; this.pop = Math.min(1, this.pop + dt * 2); const f = this.modeler(dt), im = this.im, n = RANGEES, tour = !this.fini || this.fini < 1; Sons.boucle('roue', tour ? .1 : 0, .5); Sons.frotter(f ? .16 : 0); if (f && (this.tv = (this.tv || 0) + dt) > .25) { this.tv = 0; this.jeu.vibrer(4); }
    const p = Math.max(0, 10 - Math.floor(this.travail / CUISSON * 10)); if (p < this.dit) { this.dit = p; if (p) this.jeu.reste(`${p * 10} %`); else { this.fini = 1e-4; this.jeu.fini('poterie'); Sons.jouer('slime', { v: .7, ton: .8 }); } } if (this.fini) { this.fini += dt; this.email = lisse(0, 1.6, this.fini); if (this.fini > 7 && !this.doigts.size) { this.motte(); this.jeu.reste('100 %'); } }
    ombre(c, T, dpr, () => c.drawImage(im.t, X, Y, T, T)); const e = lisse(0, 1, this.pop), H = this.h * (doux ? 1 : e), rang = H * T / n, cx = X + .5 * T, yb = Y + BASE_P * T, os = f && !doux ? .0022 : .0006, phase = doux ? 0 : this.temps * 9; c.globalAlpha = e;
    const R0 = this.r[0]; c.fillStyle = 'rgba(50,15,40,.35)'; c.beginPath(); c.ellipse(cx, yb + T * .012, R0 * T * 1.12, R0 * T * .33, 0, 0, 6.3); c.fill();
    const couche = (A, y0, y1) => { const W = A.width; c.save(); c.beginPath(); c.rect(X, y0, T, y1 - y0); c.clip(); c.save(); c.beginPath(); c.ellipse(cx, yb, R0 * T, R0 * T * .276, 0, 0, Math.PI); c.clip(); c.drawImage(A, 0, W * .9, W, W * .1, cx - R0 * T, yb - 1, 2 * R0 * T, R0 * T * .28 + 2); c.fillStyle = 'rgba(40,10,20,.18)'; c.fillRect(cx - R0 * T, yb, 2 * R0 * T, T * .1); c.restore();
      for (let i = 0; i < n; i++) { const r = (this.r[i] + os * Math.sin(phase * (doux ? 0 : 1) + i * .35)) * T, y = yb - (i + 1) * rang, s = (this.r[Math.min(n - 1, i + 1)] - this.r[Math.max(0, i - 1)]) / (2 * H / n), a = borne(Math.abs(s) * .26, 0, .4); c.drawImage(A, 0, W * .98 - (i + 1) / n * W * .96, W, W * .96 / n + 1, cx - r, y, 2 * r, rang + .8); if (a > .01) { c.fillStyle = s > 0 ? `rgba(50,10,30,${a})` : `rgba(255,250,235,${a * .8})`; c.fillRect(cx - r, y, 2 * r, rang + .5); } } c.restore(); };
    const haut = yb - H * T, rt = this.r[n - 1] * T, bordure = (b) => poser(c, b, cx, haut, 2.06 * rt); couche(im.a, Y - T, Y + 2 * T);
    if (!this.email) for (const [u, a, r] of this.points) { const i = Math.min(n - 1, u * n | 0), q = Math.cos(a + phase * .5); if (q > 0) { c.fillStyle = `rgba(90,40,20,${.4 * q})`; c.beginPath(); c.ellipse(cx + this.r[i] * T * Math.sin(a + phase * .5) * .97, yb - u * H * T, r * T * q * 1.6, r * T * .7, 0, 0, 6.3); c.fill(); } }
    if (this.email) { couche(im.e, Y - T, haut + (H + .1) * T * this.email); bordure(im.eb); if (this.fini > 1.4) for (let k = 0; k < 6; k++) { const t = this.fini - 1.4 - k * .16; if (t > 0 && t < .9) { const u = (k * .618 + .15) % 1; etincelle(c, cx + this.r[u * n | 0] * T * (k % 2 ? .6 : -.55), yb - u * H * T, T * .05, Math.sin(t / .9 * Math.PI)); } } } else bordure(im.ab); c.globalAlpha = 1;
  }
  geste() { if (this.fini || this.pop < 1) return null; const s = Math.random() < .5 ? -1 : 1, h = BASE_P - this.h, L = []; let y = BASE_P - .03, r = alea(.09, .24); for (let k = 0; k < 7; k++) { L.push([.5 + s * r, y]); y -= this.h / 6.4; r = borne(r + alea(-.07, .07), .06, .27); } if (Math.random() < .5) L.push([.5 + s * .1, h - .05]); return { pts: L, v: .11, tenir: .3, pause: .4 }; }
  neuf() { if (this.pret) { this.motte(); this.jeu.reste('100 %'); Sons.jouer('slime', { v: .8, ton: .6 }); } }
  detruire() { this.mort = true; Sons.arreterBoucles(); Sons.arreterFrottement(); }
}

// ---- Carillon : vraies notes de boîte à musique ; l'étoile montre la prochaine note de la chanson
const AIRS = { etoiles: [0, 0, 4, 4, 5, 5, 4, 3, 3, 2, 2, 1, 1, 0], chats: [0, 0, 0, 1, 2, 1, 0, 2, 1, 1, 0], barres: [2, 2, 3, 4, 4, 3, 2, 1, 0, 0, 1, 2, 2, 1, 1], cloches: [2, 2, 2, 2, 2, 2, 2, 4, 0, 1, 2] }, COUL_N = ['#ff4d5e', '#ff8a2e', '#ffc81f', '#5fd04a', '#1fc8b8', '#2f9bff', '#7a5cff', '#ff6fc0'];
class Carillon {
  constructor(jeu, nom) {
    this.jeu = jeu; this.nom = nom; this.air = AIRS[nom]; this.barres = nom === 'barres'; this.doigts = new Map(); this.notes = []; this.temps = 0; this.pas = 0; this.a = uns(8, () => 0); this.v = uns(8, () => 0); this.l = uns(8, () => 0);
    this.cases = uns(8, (k) => (this.barres ? [.5 + (k - 3.5) * .116, .46 - k * .014] : [.14 + .24 * (k % 4), (k < 4 ? .31 : .74) + (k % 2 ? .035 : 0)])); charge(this, [...uns(8, (k) => `carillon/${nom}-${k}`), 'carillon/tringle'], (im) => { this.tringle = im.pop(); this.im = im; jeu.reste(this.air.length); });
  }
  trouver(x, y) { return this.cases.findIndex(([a, b], k) => (this.barres ? Math.abs(a - x) < .058 && y > .06 && y < .9 - k * .045 : Math.hypot(a - x, b - y) < .118)); }
  sonner(k, sens = 1) {
    if (k < 0) return; const [x, y] = this.cases[k]; this.jeu.compter(); this.jeu.son('note', x, y - .04, { v: .85, i: k, juste: true }); this.v[k] += sens * (this.jeu.doux ? .5 : 2.2); this.l[k] = 1; this.jeu.vibrer(10); if (this.notes.length < 14) this.notes.push({ x, y: y - .08, k, t: 0, p: alea(0, 6) });
    if (!this.fin && k === this.air[this.pas]) { this.pas++; if (this.pas >= this.air.length) { this.fin = 1e-4; this.jeu.fini('carillon', this.nom); } else this.jeu.reste(this.air.length - this.pas); }
  }
  bas(id, x, y) { if (!this.pret) return; const k = this.trouver(x, y); this.doigts.set(id, { k, x }); this.sonner(k, x > .5 ? 1 : -1); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; const k = this.trouver(x, y); if (k !== d.k) { if (k >= 0) this.sonner(k, Math.sign(x - d.x) || 1); d.k = k; } d.x = x; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr } = this.jeu; effacer(this.jeu); if (!this.pret) return; this.temps += dt; if (this.fin && (this.fin += dt) > 3) { this.fin = 0; this.pas = 0; this.jeu.reste(this.air.length); }
    const tr = this.tringle, ht = T * tr.height / tr.width, S = .262 * T, but = this.fin ? -1 : this.air[this.pas];
    for (let k = 0; k < 8; k++) {
      this.v[k] += (-70 * this.a[k] - 2.6 * this.v[k]) * dt; this.a[k] += this.v[k] * dt; this.l[k] = Math.max(0, this.l[k] - dt * 1.3); const [x, y] = this.cases[k], px = X + x * T, py = Y + (this.barres ? .07 : k < 4 ? .1 : .53) * T, cy = Y + y * T; c.save(); c.translate(px, py); c.rotate(this.a[k]); c.translate(-px, -py);
      if (this.l[k]) { const q = this.barres ? .16 : .19, g = c.createRadialGradient(px, cy, 0, px, cy, q * T); g.addColorStop(0, `rgba(255,255,255,${.75 * this.l[k]})`); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(px - q * T, cy - q * T, 2 * q * T, 2 * q * T); }
      c.strokeStyle = '#fff'; c.lineWidth = T * .005; c.beginPath(); c.moveTo(px, py); c.lineTo(px, this.barres ? Y + .13 * T : cy - S * .4); c.stroke(); c.shadowColor = 'rgba(50,10,50,.35)'; c.shadowBlur = T * .025; c.shadowOffsetY = T * .012 * dpr; const im = this.im[k]; if (this.barres) { const h = .84 * T, w = h * im.width / im.height; c.drawImage(im, px - w / 2, Y + .08 * T, w, h); } else { const e = 1 + (doux ? 0 : .06 * Math.sin(this.l[k] * Math.PI)); c.drawImage(im, px - S * e / 2, cy - S * e / 2, S * e, S * e); } c.restore();
      if (k === but) etincelle(c, px, this.barres ? Y + .03 * T : cy - .135 * T, T * (doux ? .042 : .038 + .008 * Math.sin(this.temps * 5)), 1);
    }
    for (const y of this.barres ? [.07] : [.1, .53]) ombre(c, T * .4, dpr, () => c.drawImage(tr, X, Y + y * T - ht / 2, T, ht));
    if (but >= 0) { const [x, y] = this.cases[but]; etincelle(c, X + x * T, Y + (this.barres ? .035 : y - .135) * T, T * .045, 1); }
    this.notes = this.notes.filter((n) => (n.t += dt) < 1.1); c.textAlign = 'center'; c.font = `800 ${T * .06}px "Baloo 2", sans-serif`; for (const n of this.notes) { const u = n.t / 1.1; c.globalAlpha = 1 - u * u; c.lineWidth = T * .01; c.strokeStyle = '#fff'; c.fillStyle = COUL_N[n.k]; const x = X + (n.x + (doux ? 0 : .02 * Math.sin(n.p + n.t * 6))) * T, y = Y + (n.y - (doux ? .05 : .16 * u)) * T; c.strokeText('♪', x, y); c.fillText('♪', x, y); } c.globalAlpha = 1;
  }
  geste() { return this.fin ? null : { pts: [this.cases[this.air[this.pas]]], v: 1, tenir: .1, pause: .42 }; }
  neuf() { if (this.pret) { this.pas = 0; this.fin = 0; this.jeu.reste(this.air.length); uns(8, (k) => { Sons.jouer('note', { v: .4, i: k, delai: k * .07, juste: true }); this.v[k] += .8; }); } }
  detruire() { this.mort = true; }
}

// ---- Taille-crayon : le crayon tourne, raccourcit, et les copeaux tombent
const ENTREE = .424, AXE_C = .5, LMAX = .82, LMIN = .2, KC = .365;
class Crayon {
  constructor(jeu, nom) { this.jeu = jeu; this.doigts = new Map(); this.C = []; this.tas = toile(1000); this.n = 0; this.nouveau(); charge(this, [...uns(6, (f) => `crayon/${nom}-${f}`), ...uns(3, (k) => `crayon/${nom}-c${k}`), 'crayon/taille'], (im) => { this.f = im.slice(0, 6); this.c = im.slice(6, 9); this.t = im[9]; jeu.reste('100 %'); }); }
  nouveau() { this.p = 0; this.a = 0; this.v = 0; this.entre = 0; this.sort = 0; this.acc = 0; this.dit = 10; }
  bas(id, x, y) { this.doigts.set(id, { x, y, e: 0 }); this.jeu.compter(); this.jeu.vibrer(8); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; d.e += Math.hypot(x - d.x, y - d.y); d.x = x; d.y = y; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, cote: T, ox: X, oy: Y, doux, dpr, L } = this.jeu; effacer(this.jeu); if (!this.pret) return; let but = 0; for (const d of this.doigts.values()) { but = Math.max(but, 1 + Math.min(1.4, d.e / dt * .7)); d.e = 0; } if (this.sort || this.entre < 1) but = 0; this.v += (but - this.v) * Math.min(1, dt * 7); this.entre = Math.min(1, this.entre + dt * 1.8); const av = this.p; this.p = Math.min(1, this.p + this.v * dt * .105); this.a += this.v * dt * 5.5; this.acc += this.v * dt;
    if (this.acc > .42 && this.p < 1) { this.acc = 0; this.jeu.son('taille', .24, .36, { v: alea(.7, .95), ton: alea(.9, 1.15) }); this.jeu.vibrer(9); this.C.push({ x: .235 + alea(-.03, .03), y: .355, vx: alea(-.3, .22), vy: -alea(.35, .7), a: alea(0, 6.3), va: alea(-5, 5), k: Math.random() * 3 | 0, s: alea(.10, .15), sol: alea(.82, .95), t: 0 }); }
    const q = Math.ceil((1 - this.p) * 10); if (q < this.dit) { this.dit = q; if (q) this.jeu.reste(`${q * 10} %`); } if (this.p >= 1 && av < 1) { this.sort = 1e-4; this.n++; this.jeu.fini('crayon'); Sons.jouer('billes', { v: .5, ton: 1.5 }); } if (this.sort && (this.sort += dt) > 3) { this.nouveau(); this.jeu.reste('100 %'); if (this.n % 3 === 0) this.tas.getContext('2d').clearRect(0, 0, 1000, 1000); }
    const tx = this.tas.getContext('2d'); this.C = this.C.filter((k) => { k.t += dt; k.vy += 2.1 * dt; k.vx *= Math.exp(-dt * 1.2); k.x += k.vx * dt; k.y += k.vy * dt; k.a += k.va * dt; if (k.y < k.sol) return true; tx.save(); tx.shadowColor = 'rgba(50,10,50,.35)'; tx.shadowBlur = 12; tx.shadowOffsetY = 6; poser(tx, this.c[k.k], borne(k.x, .07, .93) * 1000, k.sol * 1000, k.s * 1000, k.s * 1000, k.a); tx.restore(); return false; });
    c.drawImage(this.tas, X, Y, T, T); const F = this.f[Math.floor(this.a / .17453) % 6], W = F.width, wT = 2.74 * KC * T, hT = wT * F.height / W, cone = .39 / 2.74, glisse = this.sort ? (doux ? .2 : .2 * lisse(.1, .7, this.sort)) + lisse(2.3, 3, this.sort) * 1.2 : 0, lon = LMAX + (LMIN - LMAX) * this.p, vient = (1 - lisse(0, 1, this.entre)) * (doux ? 0 : .9), g = X + (ENTREE + glisse + vient) * T, dr = g + lon * T, tr = this.v > .1 && !doux ? alea(-1, 1) * T * .0014 : 0, y = Y + AXE_C * T - hT / 2 + tr;
    c.save(); c.globalAlpha = doux ? Math.min(this.entre, 1 - lisse(2.3, 3, this.sort)) : 1; c.shadowColor = 'rgba(50,10,50,.3)'; c.shadowBlur = T * .02; c.shadowOffsetY = T * .012 * dpr; const src = W * (1 - lon * T / wT * 1) - W * .005; c.drawImage(F, Math.max(W * cone, src), 0, W - Math.max(W * cone, src), F.height, g, y, dr - g, hT); c.drawImage(F, 0, 0, W * cone, F.height, g - wT * cone + 1, y, wT * cone, hT); if (this.sort > .7 && this.sort < 1.8) etincelle(c, g - wT * cone, y + hT / 2, T * .05, Math.sin((this.sort - .7) / 1.1 * Math.PI)); c.restore();
    const S = .5 * T; ombre(c, T * .6, dpr, () => c.drawImage(this.t, X + .24 * T - S / 2 + tr, Y + (AXE_C - .011) * T - S / 2, S, S)); for (const k of this.C) poser(c, this.c[k.k], X + k.x * T, Y + k.y * T, k.s * T, k.s * T, k.a);
  }
  geste() { return this.sort || this.entre < 1 ? null : { pts: uns(14, (k) => [.68 + .05 * Math.cos(k * .9), .5 + .05 * Math.sin(k * .9)]), v: .35, tenir: .4, pause: .5 }; }
  neuf() { if (this.pret) { this.nouveau(); this.C = []; this.tas.getContext('2d').clearRect(0, 0, 1000, 1000); this.jeu.reste('100 %'); Sons.jouer('taille', { v: .6 }); } }
  detruire() { this.mort = true; }
}
