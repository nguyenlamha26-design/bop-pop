// BÓP POP — papier bulle, pop-it, clavier, savon, billes d'eau et œuf surprise (images Blender, toile 2D).
const cacheImages = {};
function image(url) { return cacheImages[url] ||= new Promise((ok, ko) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => { delete cacheImages[url]; ko(new Error(url)); }; i.src = url; }); }
// Cadre carré autour du jouet (d'après sa transparence) : le jouet remplit la scène, posé sur « base ».
const cadres = new Map();
function cadre(im, marge = 1.12) {
  if (cadres.has(im)) return cadres.get(im); const n = 128, t = toile(n), c = t.getContext('2d', { willReadFrequently: true }); c.drawImage(im, 0, 0, n, n); const d = c.getImageData(0, 0, n, n).data; let x0 = n, x1 = 0, y0 = n, y1 = 0;
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (d[(y * n + x) * 4 + 3] > 60) { x0 = Math.min(x0, x); x1 = Math.max(x1, x + 1); y0 = Math.min(y0, y); y1 = Math.max(y1, y + 1); }
  const s = Math.max(x1 - x0, y1 - y0) / n * marge, r = { s, x: (x0 + x1) / 2 / n - s / 2, y: (y0 + y1) / 2 / n - s / 2, base: .5 + (y1 - y0) / n / s / 2 }; cadres.set(im, r); return r;
}
const alea = (a, b) => a + Math.random() * (b - a);
function toile(n) { const c = document.createElement('canvas'); c.width = c.height = n; return c; }

// ---- Planches à deux états : l'image « a » (intacte) et l'image « b » (écrasée) sont découpées case par case.
class Planche {
  constructor(jeu, nom, mode) {
    this.jeu = jeu; this.nom = nom; this.mode = mode; const c = CASES[`${mode}-${nom}`]; this.r = c.r; this.carre = c.forme === 'carre'; this.cases = c.c; this.etat = new Uint8Array(c.c.length); this.effets = []; this.doigts = new Map(); this.tour = 0; this.entree = 0; this.attente = 0;
    Promise.all(['a', 'b'].map((e) => image(`rendus/${mode}/${nom}-${e}.webp`))).then((im) => { if (this.mort) return; this.im = im; this.n = im[0].width; this.compo = toile(this.n); this.compo.getContext('2d').drawImage(im[0], 0, 0); this.pret = true; jeu.pret(); });
  }
  trouver(x, y, marge = 1.25) { let m = -1, d = this.r * marge; this.cases.forEach(([a, b], i) => { const q = Math.hypot(a - x, b - y); if (q < d) { d = q; m = i; } }); return m; }
  peindre(i, etat) {
    this.etat[i] = etat; const c = this.compo.getContext('2d'), n = this.n, [x, y] = this.cases[i], r = this.r * (this.carre ? 1 : 1.1); c.save(); c.beginPath();
    if (this.carre && etat) { c.drawImage(this.fondue(x, y, r), Math.round((x - r) * n), Math.round((y - r) * n)); c.restore(); return; }
    if (this.carre) c.rect((x - r) * n, (y - r) * n, 2 * r * n, 2 * r * n); else c.arc(x * n, y * n, r * n, 0, 7); c.clip(); if (!etat) c.clearRect((x - r) * n, (y - r) * n, 2 * r * n, 2 * r * n); c.drawImage(this.im[etat], 0, 0); c.restore();
  }
  fondue(x, y, r) {                                                   // touche enfoncée, bords adoucis pour se fondre dans la planche
    const n = this.n, t = Math.round(2 * r * n), o = toile(t), c = o.getContext('2d'), f = t * .09; c.drawImage(this.im[1], -Math.round((x - r) * n), -Math.round((y - r) * n)); c.globalCompositeOperation = 'destination-out';
    for (const [x0, y0, x1, y1] of [[0, 0, f, 0], [t, 0, t - f, 0], [0, 0, 0, f], [0, t, 0, t - f]]) { const g = c.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, '#000'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, t, t); }
    return o;
  }
  appuyer(i) {
    if (!this.pret || i < 0 || this.attente) return; const [x, y] = this.cases[i], cl = this.mode === 'clavier'; if (this.etat[i] && !cl) return;
    this.peindre(i, 1); this.effets.push({ x, y, t: 0 }); this.jeu.vibrer(cl ? 7 : 14); this.jeu.compter();
    if (cl) this.jeu.son('clavier', x, y, { v: .9, ton: .72 + (i % 5) * .06, filtre: 6500 }); else this.jeu.son(this.mode === 'bulles' ? 'bulle' : 'popit', x, y, { ton: this.mode === 'bulles' ? alea(.9, 1.2) : 1 + (.5 - y) * .35 });
    if (!cl) { const reste = this.etat.length - this.etat.reduce((a, b) => a + b, 0); this.jeu.reste(reste); if (!reste) { this.attente = 1e-4; this.jeu.fini(this.mode); } }
  }
  relacher(i) { if (this.pret && this.mode === 'clavier' && i >= 0 && this.etat[i]) { this.peindre(i, 0); const [x] = this.cases[i]; Sons.jouer('clavier', { v: .3, ton: 1.25, x }); } }
  bas(id, x, y) { const i = this.trouver(x, y); this.doigts.set(id, { x, y, i }); this.appuyer(i); }
  bouge(id, x, y) {
    const d = this.doigts.get(id); if (!d) return; const n = Math.ceil(Math.hypot(x - d.x, y - d.y) / (this.r * .7)) || 1;
    for (let k = 1; k <= n; k++) { const i = this.trouver(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n, .95); if (i >= 0 && i !== d.i) { if (this.mode === 'clavier') this.relacher(d.i); d.i = i; this.appuyer(i); } }
    d.x = x; d.y = y;
  }
  haut(id) { const d = this.doigts.get(id); if (d) this.relacher(d.i); this.doigts.delete(id); }
  neuf() { if (!this.pret) return; this.etat.fill(0); const c = this.compo.getContext('2d'); c.clearRect(0, 0, this.n, this.n); c.drawImage(this.im[0], 0, 0); this.attente = 0; this.entree = this.mode === 'bulles' ? 1 : .35; this.jeu.reste(this.etat.length); }
  image(dt) {
    const { ctx: c, L, H, cote, ox, oy, doux } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return;
    let sx = 1, dy = 0; if (this.attente) { this.attente += dt; const t = Math.max(0, this.attente - .55); if (this.mode === 'popit') { sx = Math.cos(Math.min(1, t / .3) * Math.PI / 2); if (t > .3) this.neuf(); } else { dy = -Math.pow(t / .5, 2) * (H + cote) / 2; if (t > .5) this.neuf(); } }
    else if (this.entree > 0) { this.entree = Math.max(0, this.entree - dt * 2.4); if (this.mode === 'popit') sx = Math.cos(this.entree / .35 * Math.PI / 2); else if (this.mode === 'bulles') dy = Math.pow(this.entree, 2) * (H + cote) / 2; }
    if (doux) { c.globalAlpha = this.attente > .55 ? Math.max(0, 1 - (this.attente - .55) * 2) : 1; sx = 1; dy = 0; }
    const cho = doux ? 0 : Math.min(.012, this.effets.reduce((a, e) => a + Math.max(0, .09 - e.t), 0) * .1);
    c.save(); c.translate(ox + cote / 2, oy + cote / 2 + dy); c.scale(sx * (1 - cho), 1 - cho); c.shadowColor = 'rgba(50,10,50,.32)'; c.shadowBlur = cote * .035; c.shadowOffsetY = cote * .02 * this.jeu.dpr; c.drawImage(this.compo, -cote / 2, -cote / 2, cote, cote); c.restore(); c.globalAlpha = 1;
    this.effets = this.effets.filter((e) => (e.t += dt) < .32);
    if (this.mode !== 'clavier' && !doux) for (const e of this.effets) { const t = e.t / .32; c.strokeStyle = `rgba(255,255,255,${.75 * (1 - t)})`; c.lineWidth = cote * .008 * (1 - t); c.beginPath(); c.arc(ox + e.x * cote, oy + e.y * cote + dy, this.r * cote * (.9 + t * .7), 0, 7); c.stroke(); }
  }
  detruire() { this.mort = true; }
}

// ---- Savon : trois couches de cubes qui se détachent
class Savon {
  constructor(jeu, nom) {
    this.jeu = jeu; this.nom = nom; const c = CASES['savon-' + nom]; this.cases = c.c; this.r = c.r; this.k = Math.round(Math.sqrt(c.c.length)); this.prof = new Uint8Array(c.c.length); this.vols = []; this.doigts = new Map(); this.fin = 0;
    Promise.all([0, 1, 2].flatMap((i) => [image(`rendus/savon/${nom}-${i}.webp`), image(`rendus/savon/${nom}-cube${i}.webp`)]).concat(image('rendus/savon/plateau.webp'))).then((im) => { if (this.mort) return; this.couches = [im[0], im[2], im[4]]; this.cubes = [im[1], im[3], im[5]]; this.plateau = im[6]; this.n = im[0].width; this.compo = toile(this.n); this.pret = true; this.neuf(); jeu.pret(); });
  }
  neuf() { if (!this.pret) return; this.prof.fill(0); this.fin = 0; this.recomposer(); this.jeu.reste(this.prof.length * 3); }
  recomposer() { const c = this.compo.getContext('2d'); c.clearRect(0, 0, this.n, this.n); for (let i = 0; i < this.prof.length; i++) this.case(c, i); for (let i = 0; i < this.prof.length; i++) this.ombre(c, i); }
  case(c, i) { const p = this.prof[i]; if (p > 2) return; const n = this.n, [x, y] = this.cases[i], r = this.r; c.drawImage(this.couches[p], (x - r) * n, (y - r) * n, 2 * r * n, 2 * r * n, (x - r) * n, (y - r) * n, 2 * r * n, 2 * r * n); if (p) { c.fillStyle = `rgba(40,0,40,${p * .07})`; c.fillRect((x - r) * n, (y - r) * n, 2 * r * n, 2 * r * n); } }
  ombre(c, i) {                                                        // les cubes plus hauts font de l'ombre sur leurs voisins
    const k = this.k, l = i / k | 0, m = i % k, n = this.n, [x, y] = this.cases[i], r = this.r, X = (x - r) * n, Y = (y - r) * n, T = 2 * r * n;
    const v = (a, b) => (a < 0 || b < 0 || a >= k || b >= k ? 9 : this.prof[a * k + b]); const bord = (d, x0, y0, x1, y1) => { if (d <= 0) return; const g = c.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, `rgba(45,0,45,${Math.min(.5, .28 * d)})`); g.addColorStop(1, 'rgba(45,0,45,0)'); c.fillStyle = g; c.fillRect(X, Y, T, T); };
    const p = this.prof[i]; bord(p - v(l - 1, m), 0, Y, 0, Y + T * .55); bord(p - v(l, m - 1), X, 0, X + T * .45, 0); bord((p - v(l, m + 1)) * .5, X + T, 0, X + T * .75, 0); bord((p - v(l + 1, m)) * .4, 0, Y + T, 0, Y + T * .8);
  }
  casser(i, vx = 0, vy = 0) {
    if (i < 0 || !this.pret || this.fin || this.prof[i] > 2) return; const p = this.prof[i]++, [x, y] = this.cases[i]; this.recomposer();
    const n = this.jeu.doux ? 1 : 1 + (Math.random() * 3 | 0); this.vols.push({ x, y, vx: vx * .5 + alea(-.35, .35), vy: vy * .3 - alea(.3, .9), a: alea(0, 6), va: alea(-7, 7), t: this.r * 3.1, p }); for (let k = 1; k < n; k++) this.vols.push({ x, y, vx: alea(-.6, .6), vy: -alea(.1, .9), a: alea(0, 6), va: alea(-12, 12), t: this.r * alea(.4, .8), p });
    this.jeu.son('savon', x, y, { ton: alea(.85, 1.15) }); this.jeu.vibrer(9); this.jeu.compter();
    const reste = this.prof.reduce((a, q) => a + 3 - q, 0); this.jeu.reste(reste); if (!reste) { this.fin = 1e-4; this.jeu.fini('savon'); }
  }
  trouver(x, y) { return this.cases.findIndex(([a, b]) => Math.abs(a - x) <= this.r && Math.abs(b - y) <= this.r); }
  bas(id, x, y) { const i = this.trouver(x, y); this.doigts.set(id, { x, y, i }); this.casser(i); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (!d) return; const n = Math.ceil(Math.hypot(x - d.x, y - d.y) / this.r) || 1; for (let k = 1; k <= n; k++) { const i = this.trouver(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n); if (i !== d.i) { d.i = i; this.casser(i, (x - d.x) * 20, (y - d.y) * 20); } } d.x = x; d.y = y; }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, L, H, cote, ox, oy } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; if (this.fin && (this.fin += dt) > 1.6) this.neuf();
    c.save(); c.shadowColor = 'rgba(50,10,50,.35)'; c.shadowBlur = cote * .04; c.shadowOffsetY = cote * .02 * this.jeu.dpr; c.drawImage(this.plateau, ox, oy, cote, cote); c.restore(); c.drawImage(this.compo, ox, oy, cote, cote);
    this.vols = this.vols.filter((v) => { v.vy += 4.2 * dt; v.x += v.vx * dt; v.y += v.vy * dt; v.a += v.va * dt; return oy + v.y * cote < H + 80; }); const tour = this.vols.slice(-140);
    for (const v of tour) { const t = v.t * cote; c.save(); c.translate(ox + v.x * cote, oy + v.y * cote); c.rotate(v.a); c.drawImage(this.cubes[v.p], -t / 2, -t / 2, t, t); c.restore(); }
  }
  detruire() { this.mort = true; }
}

// ---- Billes d'eau : elles roulent, se poussent et s'écrasent un peu
const COULEURS_BILLES = { tout: [0, 1, 2, 3, 4, 5, 6, 7], lagon: [4, 5, 3], bonbons: [7, 0, 6], soleil: [1, 2, 0] };
class Billes {
  constructor(jeu, nom) {
    this.jeu = jeu; this.cs = COULEURS_BILLES[nom]; this.R = .395; this.r = .0335; this.b = []; this.doigts = new Map(); this.son = 0; this.acc = 0; this.neuf(true);
    Promise.all([image('rendus/billes/bassine.webp'), ...this.cs.map((i) => image(`rendus/billes/${i}.webp`))]).then(([f, ...b]) => { if (this.mort) return; this.fond = f; this.im = b; this.pret = true; jeu.pret(); });
  }
  neuf(debut) { this.b = Array.from({ length: 128 }, (_, i) => { const a = i * 2.39996, q = this.R * .95 * Math.sqrt((i + .5) / 128); return { x: .5 + q * Math.cos(a), y: .5 + q * Math.sin(a), vx: debut ? 0 : alea(-1, 1), vy: debut ? 0 : alea(-1, 1), k: Math.random() * this.cs.length | 0, e: 0, s: alea(.92, 1.12), a: alea(-.5, .5) }; }); if (!debut) this.jeu.son('billes', .5, .5, { v: .8 }); }
  bas(id, x, y) { this.doigts.set(id, { x, y, px: x, py: y, t: 0 }); if (Math.hypot(x - .5, y - .5) < .46) { this.jeu.son('billes', x, y, { v: .8 }); this.jeu.vibrer(10); this.jeu.compter(); } }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.x = x; d.y = y; } }
  haut(id) { this.doigts.delete(id); }
  pas(dt) {
    const B = this.b, D = this.r * 2; let choc = 0;
    for (const d of this.doigts.values()) {
      const vx = (d.x - d.px) / dt, vy = (d.y - d.py) / dt; d.px = d.x; d.py = d.y;
      for (const b of B) { const dx = b.x - d.x, dy = b.y - d.y, l = Math.hypot(dx, dy) || 1e-4, R = .082; if (l < R) { const p = R - l; b.x += dx / l * p * .5; b.y += dy / l * p * .5; b.vx += dx / l * p * 14 + vx * .16; b.vy += dy / l * p * 14 + vy * .16; b.e = Math.min(1, b.e + p * 6); choc += Math.hypot(vx, vy) * .02; } }
    }
    for (const b of B) { b.vx += (.5 - b.x) * .9 * dt; b.vy += (.5 - b.y) * .9 * dt; const f = Math.exp(-dt * 2.6); b.vx *= f; b.vy *= f; const v = Math.hypot(b.vx, b.vy); if (v > 2.4) { b.vx *= 2.4 / v; b.vy *= 2.4 / v; } b.x += b.vx * dt; b.y += b.vy * dt; b.e *= Math.exp(-dt * 5); }
    for (let it = 0; it < 3; it++) {
      for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) { const a = B[i], b = B[j], dx = b.x - a.x; if (dx > D || dx < -D) continue; const dy = b.y - a.y, q = dx * dx + dy * dy; if (q >= D * D || !q) continue; const l = Math.sqrt(q), p = (D - l) * .42, nx = dx / l, ny = dy / l; a.x -= nx * p; a.y -= ny * p; b.x += nx * p; b.y += ny * p; const rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny; if (rv < 0) { const m = rv * .55; a.vx += m * nx; a.vy += m * ny; b.vx -= m * nx; b.vy -= m * ny; if (!it) choc -= rv * .02; } }
      for (const b of B) { const dx = b.x - .5, dy = b.y - .5, l = Math.hypot(dx, dy), m = this.R; if (l > m) { const nx = dx / l, ny = dy / l; b.x = .5 + nx * m; b.y = .5 + ny * m; const v = b.vx * nx + b.vy * ny; if (v > 0) { b.vx -= 1.5 * v * nx; b.vy -= 1.5 * v * ny; } } }
    }
    return choc;
  }
  image(dt) {
    const { ctx: c, L, H, cote, ox, oy } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; this.acc += this.pas(Math.max(.004, dt)); this.son -= dt;
    if (this.acc > .55 && this.son < 0) { const d = [...this.doigts.values()][0] || { x: .5, y: .5 }; this.jeu.son('billes', d.x, d.y, { v: Math.min(.85, .25 + this.acc * .2), ton: alea(.85, 1.35) }); this.acc = 0; this.son = .085; } this.acc *= Math.exp(-dt * 3);
    c.save(); c.shadowColor = 'rgba(50,10,50,.35)'; c.shadowBlur = cote * .05; c.shadowOffsetY = cote * .025 * this.jeu.dpr; c.drawImage(this.fond, ox, oy, cote, cote); c.restore();
    for (const b of this.b) { const t = this.r * 2.75 * b.s * cote * (1 + b.e * .14); c.fillStyle = 'rgba(70,0,50,.16)'; c.beginPath(); c.arc(ox + b.x * cote, oy + (b.y + .009) * cote, t * .5, 0, 7); c.fill(); c.drawImage(this.im[b.k], ox + b.x * cote - t / 2, oy + b.y * cote - t / 2, t, t); }
  }
  detruire() { this.mort = true; }
}

// ---- Œuf surprise : la coquille est découpée en éclats (Voronoï)
class Coquille {
  constructor(jeu, nom) { this.jeu = jeu; this.nom = nom; this.doigts = new Map(); this.neuf(); image(`rendus/coquilles/${nom}.webp`).then((i) => { if (this.mort) return; this.im = i; const n = 500, e = cadre(i), c = (this.dedans = toile(n)).getContext('2d'); c.drawImage(i, -e.x / e.s * n, -e.y / e.s * n, n / e.s, n / e.s); c.globalCompositeOperation = 'source-atop'; const g = c.createRadialGradient(n * .5, n * .62, n * .1, n * .5, n * .5, n * .5); g.addColorStop(0, 'rgba(150,62,84,.93)'); g.addColorStop(1, 'rgba(58,18,52,.93)'); c.fillStyle = g; c.fillRect(0, 0, n, n); this.pret = true; jeu.pret(); }); }
  neuf() {
    const libre = SQUISHIES.filter((s) => !this.jeu.trouves.has(s)), L = libre.length ? libre : SQUISHIES; this.qui = L[Math.random() * L.length | 0]; this.ouvert = 0; this.t = 0; this.eclats = null; this.im2 = null; const qui = this.qui;
    Promise.all(['calme', 'presse'].map((e) => image(`rendus/squishies/${qui}-${e}.webp`))).then((i) => { if (this.qui === qui) this.im2 = i; });
    const g = []; while (g.length < 54) { let m = null, md = -1; for (let k = 0; k < 14; k++) { const a = alea(0, 6.283), q = .44 * Math.sqrt(Math.random()), p = [.5 + q * Math.cos(a), .49 + q * 1.05 * Math.sin(a)], d = Math.min(9, ...g.map((s) => Math.hypot(s[0] - p[0], s[1] - p[1]))); if (d > md) { md = d; m = p; } } g.push(m); }
    this.pieces = g.map((s, i) => {
      let P = [[0, 0], [1, 0], [1, 1], [0, 1]];
      g.forEach((t, j) => { if (i === j) return; const mx = (s[0] + t[0]) / 2, my = (s[1] + t[1]) / 2, nx = t[0] - s[0], ny = t[1] - s[1], f = (p) => (p[0] - mx) * nx + (p[1] - my) * ny, N = []; for (let k = 0; k < P.length; k++) { const a = P[k], b = P[(k + 1) % P.length], fa = f(a), fb = f(b); if (fa <= 0) N.push(a); if (fa * fb < 0) { const u = fa / (fa - fb); N.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]); } } P = N; });
      return { c: s, P, e: 0, dx: 0, dy: 0, a: 0, vx: 0, vy: 0, va: 0 };
    });
  }
  taper(x, y) {
    if (!this.pret || this.ouvert) { if (this.ouvert > .8) { this.jeu.son('mou', x, y, {}); this.saut = 1; } return; }
    const L = this.pieces.filter((p) => p.e < 2).map((p) => [Math.hypot(p.c[0] - x, p.c[1] - y), p]).sort((a, b) => a[0] - b[0]); if (!L.length || L[0][0] > .13) return;
    const p = L[0][1]; if (p.e === 1) this.tomber(p, x, y); else p.e = 1; for (const [d, q] of L.slice(1, 5)) if (d < .15 && !q.e) q.e = 1;
    this.jeu.son('coquille', x, y, { v: p.e === 2 ? 1 : .7, ton: alea(.85, 1.2) }); if (p.e === 2) Sons.jouer('savon', { v: .4, x, ton: .8, delai: .04 }); this.jeu.vibrer(p.e === 2 ? 22 : 10); this.jeu.compter();
    const reste = this.pieces.filter((q) => q.e < 2).length; if (reste <= 12) { this.pieces.forEach((q) => q.e < 2 && this.tomber(q, .5, .5)); this.ouvert = .001; for (let k = 0; k < 4; k++) Sons.jouer('coquille', { v: .7, delai: k * .06, x: alea(0, 1) }); this.jeu.fini('coquille', this.qui); }
  }
  tomber(p, x, y) { p.e = 2; p.vx = (p.c[0] - .5) * 1.6 + alea(-.2, .2); p.vy = -alea(.2, .9); p.va = alea(-5, 5); }
  bas(id, x, y) { this.doigts.set(id, { x, y }); this.taper(x, y); }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d && Math.hypot(x - d.x, y - d.y) > .085) { d.x = x; d.y = y; this.taper(x, y); } }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    const { ctx: c, L, H, cote, ox, oy, doux } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; this.t += dt; this.saut = Math.max(0, (this.saut || 0) - dt * 2.5); if (this.ouvert) this.ouvert += dt;
    c.save(); c.translate(ox, oy); c.scale(cote, cote);
    c.fillStyle = 'rgba(50,10,50,.22)'; c.beginPath(); c.ellipse(.5, .945, .3, .03, 0, 0, 7); c.fill();
    if (this.ouvert < .35) { c.globalAlpha = 1 - this.ouvert / .35; c.drawImage(this.dedans, .008, .008, .984, .984); c.globalAlpha = 1; }
    if (this.im2) { const k = cadre(this.im2[0]), o = Math.min(1, this.ouvert / .5), g = .62 + .32 * o + (doux ? 0 : Math.sin(Math.min(1, this.ouvert / .7) * Math.PI) * .07), s = this.saut * .12, w = g * (1 + s), h = g * (1 - s); c.drawImage(this.im2[(this.ouvert > .1 && this.ouvert < 1.2) || this.saut > .2 ? 1 : 0], .5 - w * (.5 + k.x / k.s), .93 - h * (k.base + k.y / k.s), w / k.s, h / k.s); }
    const e = cadre(this.im); for (const p of this.pieces) {
      if (p.e === 2) { p.vy += 4 * dt; p.dx += p.vx * dt; p.dy += p.vy * dt; p.a += p.va * dt; if (p.dy * cote > H) continue; }
      c.save(); c.translate(p.c[0] + p.dx, p.c[1] + p.dy); c.rotate(p.a); c.translate(-p.c[0], -p.c[1]); c.beginPath(); const g = p.e === 2 ? 1 : 1.02; p.P.forEach((q, i) => { const x = p.c[0] + (q[0] - p.c[0]) * g, y = p.c[1] + (q[1] - p.c[1]) * g; if (i) c.lineTo(x, y); else c.moveTo(x, y); }); c.closePath(); c.clip(); c.drawImage(this.im, -e.x / e.s, -e.y / e.s, 1 / e.s, 1 / e.s); c.restore();
    }
    // fissures, seulement là où il y a de la coquille
    c.globalCompositeOperation = 'source-atop'; c.lineJoin = 'round';
    for (const [l, s, d] of [[.0075, 'rgba(60,15,40,.55)', 0], [.0028, 'rgba(255,255,255,.75)', .0035]]) { c.lineWidth = l; c.strokeStyle = s; for (const p of this.pieces) if (p.e === 1) { c.beginPath(); p.P.forEach((q, i) => (i ? c.lineTo(q[0] + d, q[1] + d) : c.moveTo(q[0] + d, q[1] + d))); c.closePath(); c.stroke(); } }
    c.restore();
  }
  detruire() { this.mort = true; }
}
