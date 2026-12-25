// BÓP POP — sable magique, crème fouettée, gelées à trancher et dominos (images Blender : outils/blender/ateliers.py).
const borne = (v, a, b) => Math.max(a, Math.min(b, v)), lisse = (a, b, x) => { const t = borne((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };

// ---- Sable magique : un relief n×n que le doigt ratisse ; les creux dévoilent la couche cachée
const NS = 320, DENTS = .036, RATEAU = .076, BAC = .0714;
class Sable {
  constructor(jeu, nom) {
    this.jeu = jeu; this.h = new Float32Array(NS * NS); this.doigts = new Map(); this.sale = true; this.bruit = 0; this.lissage = 0; this.gl = jeu.toileGL.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false });
    Promise.all(['a', 'b'].map((e) => image(`rendus/sable/${nom}-${e}.webp`))).then((im) => { if (this.mort) return; this.im = im; if (this.gl) this.monter(im); this.pret = true; jeu.pret(); });
  }
  monter(im) {
    const gl = this.gl, sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; }, p = this.p = gl.createProgram();
    gl.attachShader(p, sh(gl.VERTEX_SHADER, `#version 300 es
      in vec2 a; uniform vec4 cadre; out vec2 p; void main(){ p = cadre.xy + (a*.5+.5)*cadre.zw; gl_Position = vec4(a.x,-a.y,0.,1.); }`));
    gl.attachShader(p, sh(gl.FRAGMENT_SHADER, `#version 300 es
      precision highp float; in vec2 p; out vec4 o; uniform sampler2D A,B,F;
      float h(vec2 u){ return texture(F,u).r; }
      void main(){
        vec2 q = abs(p-vec2(.5,.522))-.355; float d = length(max(q,0.))-.12, om = .34*(1.-smoothstep(-.03,.05,d)); vec2 dans = step(vec2(0.),p)*step(p,vec2(1.));
        vec4 c = vec4(0.);
        if (dans.x*dans.y > 0.) {
          float e = 1./${NS}., z = h(p); vec2 g = vec2(h(p+vec2(e,0.))-h(p-vec2(e,0.)), h(p+vec2(0.,e))-h(p-vec2(0.,e)))/(2.*e);
          vec2 u = p+g*.00012; c = mix(texture(A,u),texture(B,u),smoothstep(-.12,-.55,z));
          float l = dot(g,vec2(.6,.8)); c.rgb *= clamp(1.+l*.0052+z*.10,.55,1.32);
        }
        o = c + vec4(vec3(.18,.05,.18)*om,om)*(1.-c.a);
      }`));
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); gl.useProgram(p);
    this.tampon = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.tampon); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const a = gl.getAttribLocation(p, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); const reg = (mi) => { gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mi); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); for (const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, w, gl.CLAMP_TO_EDGE); };
    this.tex = im.map((i, k) => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + k); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, i); gl.generateMipmap(gl.TEXTURE_2D); reg(gl.LINEAR_MIPMAP_LINEAR); return t; });
    const f = gl.createTexture(); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, f); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, NS, NS, 0, gl.RED, gl.FLOAT, this.h); reg(gl.LINEAR); this.tex.push(f);
    ['A', 'B', 'F'].forEach((n, k) => gl.uniform1i(gl.getUniformLocation(p, n), k)); this.cadre = gl.getUniformLocation(p, 'cadre');
  }
  // applique un profil autour de (x, y) : f(dx, dy) → [hauteur, force 0 à 1] ou rien
  graver(x, y, R, f) {
    const H = this.h, i0 = Math.max(0, (x - R) * NS | 0), i1 = Math.min(NS - 1, Math.ceil((x + R) * NS)), j0 = Math.max(0, (y - R) * NS | 0), j1 = Math.min(NS - 1, Math.ceil((y + R) * NS));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const X = (i + .5) / NS, Y = (j + .5) / NS, r = f(X - x, Y - y); if (!r) continue; const b = Math.min(X, Y, 1 - X, 1 - Y) - BAC, w = r[1] * lisse(.004, .022, b); if (w > 0) H[j * NS + i] += (r[0] - H[j * NS + i]) * w;
    }
    this.sale = true;
  }
  bas(id, x, y) { this.doigts.set(id, { x, y, r: 0, trait: false }); this.jeu.son('sable', x, y, { v: .8 }); this.jeu.vibrer(8); this.jeu.compter(); }
  bouge(id, x, y) {
    const d = this.doigts.get(id); if (!d) return; const l = Math.hypot(x - d.x, y - d.y); if (l < (d.trait ? .004 : .02)) return; d.trait = true;
    const ux = (x - d.x) / l, uy = (y - d.y) / l, n = Math.min(60, Math.ceil(l / .009));
    for (let k = 1; k <= n; k++) this.graver(d.x + (x - d.x) * k / n, d.y + (y - d.y) * k / n, RATEAU + .012, (dx, dy) => {
      const v = Math.abs(dx * ux + dy * uy), u = Math.abs(dx * uy - dy * ux); if (v > .013 || u > RATEAU) return; return [-.28 - .72 * Math.cos(u / DENTS * 6.2832), (1 - lisse(.004, .013, v)) * (1 - lisse(RATEAU - .014, RATEAU, u))];
    });
    d.x = x; d.y = y; this.bruit += l; if (this.bruit > .055) { this.bruit = 0; this.jeu.son('sable', x, y, { v: alea(.4, .75), ton: alea(.85, 1.25) }); this.jeu.vibrer(5); }
  }
  haut(id) { this.doigts.delete(id); }
  image(dt) {
    if (!this.pret) return;
    for (const d of this.doigts.values()) if (!d.trait && d.r < .2) {    // appui long : des ronds s'agrandissent, comme dans un jardin zen
      const a = d.r; d.r = Math.min(.2, d.r + dt * (this.jeu.doux ? .1 : .17)); const b = d.r; if ((a / DENTS | 0) !== (b / DENTS | 0)) { this.jeu.son('sable', d.x, d.y, { v: .6, ton: 1.2 - b * 2 }); this.jeu.vibrer(6); }
      this.graver(d.x, d.y, b + .01, (dx, dy) => { const q = Math.hypot(dx, dy); if (q > b || q < a - .02) return; return [-.28 - .72 * Math.cos(q / DENTS * 6.2832), 1 - lisse(b - .01, b, q)]; });
    }
    if (this.lissage > 0) { this.lissage -= dt; const f = this.lissage <= 0 ? 0 : Math.exp(-dt * 7), H = this.h; for (let k = 0; k < H.length; k++) H[k] *= f; this.sale = true; }
    const { L, H, cote, ox, oy, dpr } = this.jeu, gl = this.gl;
    if (!gl) { const c = this.jeu.ctx; c.clearRect(0, 0, L, H); c.drawImage(this.im[0], ox, oy, cote, cote); if (this.sale) { this.sale = false; const m = this.masque ||= toile(NS), x = m.getContext('2d'), d = x.createImageData(NS, NS); for (let k = 0; k < this.h.length; k++) d.data[k * 4 + 3] = 255 * lisse(.12, .55, -this.h[k]); x.globalCompositeOperation = 'copy'; x.putImageData(d, 0, 0); x.globalCompositeOperation = 'source-in'; x.drawImage(this.im[1], 0, 0, NS, NS); } c.drawImage(this.masque, ox, oy, cote, cote); return; }
    gl.viewport(0, 0, L * dpr, H * dpr); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.useProgram(this.p); if (this.sale) { this.sale = false; gl.activeTexture(gl.TEXTURE2); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, NS, NS, gl.RED, gl.FLOAT, this.h); }
    gl.uniform4f(this.cadre, -ox / cote, -oy / cote, L / cote, H / cote); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  geste() {
    const s = this.k = (this.k || 0) + 1; if (s % 9 === 0) { this.neuf(); return null; } if (s % 3 === 0) return { pts: [[alea(.25, .75), alea(.25, .75)]], v: 1, tenir: 1.2, pause: .5 };
    const p = [], y = alea(.18, .82), a = alea(.03, .09), f = alea(5, 11), v = s % 2; for (let k = 0; k <= 50; k++) { const u = .12 + .76 * k / 50, w = borne(y + a * Math.sin(u * f), .12, .88); p.push(v ? [u, w] : [w, u]); } return { pts: p, v: .32, pause: .6 };
  }
  neuf() { this.lissage = .7; for (let k = 0; k < 3; k++) Sons.jouer('sable', { v: .6, ton: .8, delai: k * .1 }); }
  detruire() { this.mort = true; const gl = this.gl; if (gl && this.p) { this.tex.forEach((t) => gl.deleteTexture(t)); gl.deleteBuffer(this.tampon); gl.deleteProgram(this.p); gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); } }
}

// ---- Crème fouettée : des rosettes naissent sous le doigt ; un appui long se termine par une garniture
const DESSUS = { x: .5, y: .45, rx: .375, ry: .342 }, BUT_CREME = 130;
class Creme {
  constructor(jeu, nom) {
    this.jeu = jeu; this.doigts = new Map(); this.vifs = []; this.n = 0; this.pluie = []; this.souffle = 0; this.pop = 1;
    Promise.all([nom, ...[0, 1, 2, 3].map((k) => `${nom}-r${k}`), `${nom}-g`].map((f) => image(`rendus/creme/${f}.webp`))).then((im) => { if (this.mort) return; [this.fond] = im; this.r = im.slice(1, 5); this.g = im[5]; this.compo = toile(1000); this.pret = true; jeu.reste(BUT_CREME); jeu.pret(); });
  }
  sur(x, y) { return ((x - DESSUS.x) / DESSUS.rx) ** 2 + ((y - DESSUS.y) / DESSUS.ry) ** 2 < 1; }
  ajouter(d, x, y) {
    if (!this.sur(x, y)) { d.b = null; return; } d.b = { x, y, s: .02, but: alea(.047, .055), k: this.n % 4, t: 0 }; this.vifs.push(d.b); this.n++; d.n++; this.jeu.compter(); if (this.n % 3 === 0) this.jeu.vibrer(5);
    if (this.n % 14 === 1 && R.bruits) this.jeu.ecrire('mousse', x, y); if (this.n < BUT_CREME) this.jeu.reste(BUT_CREME - this.n); else if (this.n === BUT_CREME) this.feter();
  }
  feter() { this.jeu.fini('creme'); for (let k = 0; k < 110; k++) { const a = alea(0, 6.283), q = Math.sqrt(Math.random()) * .95; this.pluie.push({ x: DESSUS.x + DESSUS.rx * q * Math.cos(a), y: DESSUS.y - .015 + DESSUS.ry * q * Math.sin(a), t: -k * .014, a: alea(0, 3.14), c: ['#ff4f7d', '#ffd23a', '#35b6ff', '#5fd86a', '#a35cff', '#ffffff'][k % 6] }); } }
  bas(id, x, y) { if (!this.pret) return; const d = { x, y, n: 0, b: null, lx: x, ly: y }; this.doigts.set(id, d); this.ajouter(d, x, y); if (d.b) Sons.jouer('mousse', { v: .25, x, i: 2 }); }
  bouge(id, x, y) {
    const d = this.doigts.get(id); if (!d) return; let l = Math.hypot(x - d.lx, y - d.ly); d.x = x; d.y = y;
    while (l > .036) { const k = .036 / l; d.lx += (x - d.lx) * k; d.ly += (y - d.ly) * k; if (d.b) d.b.tenu = false; this.ajouter(d, d.lx, d.ly); l = Math.hypot(x - d.lx, y - d.ly); }
  }
  haut(id) { const d = this.doigts.get(id); this.doigts.delete(id); if (d?.b && d.b.s > .07) { d.b.garni = 1e-4; this.jeu.son('popit', d.b.x, d.b.y - .03, { ton: 1.2 }); this.jeu.vibrer(16); } }
  tracer(c, b, X, Y, T) {
    const w = 2.6 * b.s * T; c.drawImage(this.r[b.k], X + b.x * T - w / 2, Y + b.y * T - w * .56, w, w);
    if (b.garni) { const t = Math.min(1, b.garni / .28), g = b.s * 1.75 * T * (this.jeu.doux ? 1 : t < 1 ? .6 + .4 * t + .25 * Math.sin(t * Math.PI) : 1); c.drawImage(this.g, X + b.x * T - g / 2, Y + (b.y - b.s * .44 - (1 - t) * (this.jeu.doux ? 0 : .1)) * T - g * .5, g, g); }
  }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; let actif = 0;
    for (const d of this.doigts.values()) if (d.b) { actif++; if (d.b.t > .12) d.b.but = Math.min(.125, d.b.but + dt * .05); }
    Sons.frotter(actif ? .34 : 0); const tenus = new Set([...this.doigts.values()].map((d) => d.b)); this.pop = Math.min(1, this.pop + dt * 3);
    for (const b of this.vifs) { b.t += dt; b.s += (b.but - b.s) * Math.min(1, dt * 13); if (b.garni) b.garni += dt; }
    const cc = this.compo.getContext('2d'); while (this.vifs.length && !tenus.has(this.vifs[0]) && this.vifs[0].t > .5 && !(this.vifs[0].garni < .3)) this.tracer(cc, this.vifs.shift(), 0, 0, 1000);
    for (const p of this.pluie) { p.t += dt; if (p.t > .3 && !p.fait) { p.fait = true; this.vermicelle(cc, p, 0, 0, 1000, 0); if (Math.random() < .2) Sons.jouer('billes', { v: .25, ton: 1.6, x: p.x }); } } this.pluie = this.pluie.filter((p) => !p.fait);
    c.save(); const e = doux ? 1 : .8 + .2 * lisse(0, 1, this.pop) + .06 * Math.sin(this.pop * Math.PI); c.translate(ox + T / 2, oy + T / 2); c.scale(e, e); c.translate(-ox - T / 2, -oy - T / 2);
    c.save(); c.shadowColor = 'rgba(50,10,50,.35)'; c.shadowBlur = T * .05; c.shadowOffsetY = T * .025 * this.jeu.dpr; c.drawImage(this.fond, ox, oy, T, T); c.restore(); c.drawImage(this.compo, ox, oy, T, T);
    for (const b of this.vifs) this.tracer(c, b, ox, oy, T); for (const p of this.pluie) if (p.t > 0 && !doux) this.vermicelle(c, p, ox, oy, T, (1 - p.t / .3) * .3); c.restore();
  }
  vermicelle(c, p, X, Y, T, h) { c.save(); c.translate(X + p.x * T, Y + (p.y - h) * T); c.rotate(p.a); c.lineCap = 'round'; for (const [s, l, d] of [['rgba(60,20,50,.3)', .0085, .003], [p.c, .008, 0]]) { c.strokeStyle = s; c.lineWidth = l * T; c.beginPath(); c.moveTo(-.007 * T, d * T); c.lineTo(.007 * T, d * T); c.stroke(); } c.restore(); }
  geste() {
    const k = this.k = (this.k || 0) + 1; if (this.n > BUT_CREME + 12) { this.neuf(); this.k = 0; return null; } if (k % 4 === 0) { const a = alea(0, 6.283); return { pts: [k % 8 ? [DESSUS.x + .2 * Math.cos(a), DESSUS.y + .18 * Math.sin(a)] : [DESSUS.x, DESSUS.y]], v: 1, tenir: 1.5, pause: .7 }; }
    const q = [.86, .58, .3][k % 4 - 1], p = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * 6.1 - 1.5; p.push([DESSUS.x + DESSUS.rx * q * Math.cos(a), DESSUS.y + DESSUS.ry * q * Math.sin(a)]); } return { pts: p, v: .42, pause: .6 };
  }
  neuf() { if (!this.pret) return; this.compo.getContext('2d').clearRect(0, 0, 1000, 1000); this.vifs = []; this.pluie = []; this.n = 0; this.pop = 0; for (const d of this.doigts.values()) d.b = null; this.jeu.reste(BUT_CREME); Sons.jouer('mou', { v: .5 }); }
  detruire() { this.mort = true; Sons.arreterFrottement(); }
}

// ---- Gelées : chaque trait de couteau coupe les morceaux (polygones convexes) en deux
const BUT_GELEE = 48, aire = (P) => Math.abs(P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2;
class Gelee {
  constructor(jeu, nom) {
    this.jeu = jeu; this.doigts = new Map(); this.traits = []; this.rayon = nom === 'thanhlong' ? .485 : .45; this.angle = 0; this.neuf(true);
    image(`rendus/gelee/${nom}.webp`).then((i) => { if (this.mort) return; this.im = i; const teinte = (s, a) => { const t = toile(500), c = t.getContext('2d'); c.drawImage(i, 0, 0, 500, 500); c.globalCompositeOperation = 'source-atop'; c.fillStyle = s; c.fillRect(0, 0, 500, 500); if (a < 1) { c.globalCompositeOperation = 'destination-in'; c.fillStyle = `rgba(0,0,0,${a})`; c.fillRect(0, 0, 500, 500); } return t; }; this.flanc = teinte('rgba(90,10,50,.38)', 1); this.ombre = teinte('rgb(50,10,50)', .24); this.pret = true; jeu.pret(); jeu.reste(BUT_GELEE - 1); });
  }
  piece(P, d = {}) { let x = 0, y = 0; for (const p of P) { x += p[0]; y += p[1]; } const c = [x / P.length, y / P.length]; return { P, c, dx: 0, dy: 0, a: 0, vx: 0, vy: 0, va: 0, g: 0, ...d }; }
  neuf(debut) { const n = 56; this.pieces = [this.piece(Array.from({ length: n }, (_, i) => [.5 + this.rayon * Math.cos(i / n * 6.2832), .5 + this.rayon * Math.sin(i / n * 6.2832), 0]))]; this.pieces[0].c = [.5, .5]; this.fin = 0; this.pop = debut ? 1 : 0; for (const d of this.doigts.values()) d.e.clear(); if (!debut) { this.jeu.reste(BUT_GELEE - 1); Sons.jouer('mou', { v: .7 }); } }
  local(p, x, y) { const X = x - p.c[0] - p.dx, Y = y - p.c[1] - p.dy, c = Math.cos(-p.a), s = Math.sin(-p.a); return [X * c - Y * s + p.c[0], X * s + Y * c + p.c[1]]; }
  monde(p, x, y) { const X = x - p.c[0], Y = y - p.c[1], c = Math.cos(p.a), s = Math.sin(p.a); return [X * c - Y * s + p.c[0] + p.dx, X * s + Y * c + p.c[1] + p.dy]; }
  dedans(p, [x, y]) { let r = false; const P = p.P; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) r = !r; return r; }
  couper(p, a, b) {                                                    // droite a→b, en coordonnées du morceau
    const nx = -(b[1] - a[1]), ny = b[0] - a[0], l = Math.hypot(nx, ny); if (l < 1e-5) return false; const f = (q) => ((q[0] - a[0]) * nx + (q[1] - a[1]) * ny) / l, A = [], B = [], P = p.P;
    P.forEach((q, i) => { const s = P[(i + 1) % P.length], u = f(q), v = f(s); (u >= 0 ? A : B).push(q); if (u * v < 0) { const t = u / (u - v), x = q[0] + (s[0] - q[0]) * t, y = q[1] + (s[1] - q[1]) * t; (u >= 0 ? A : B).push([x, y, 1]); (u >= 0 ? B : A).push([x, y, q[2]]); } });   // [2] : le côté qui part de ce point a été tranché
    if (A.length < 3 || B.length < 3 || aire(A) < .0011 || aire(B) < .0011) return false;
    const co = Math.cos(p.a), si = Math.sin(p.a), Nx = (nx * co - ny * si) / l, Ny = (nx * si + ny * co) / l, v = this.jeu.doux ? .06 : .11;
    const N = [[A, 1], [B, -1]].map(([Q, s]) => { const n = this.piece(Q, { a: p.a, g: 1 }), w = this.monde(p, ...n.c); n.dx = w[0] - n.c[0]; n.dy = w[1] - n.c[1]; n.vx = p.vx + Nx * v * s; n.vy = p.vy + Ny * v * s; n.va = alea(-.35, .35); return n; });
    this.pieces.splice(this.pieces.indexOf(p), 1, ...N); return true;
  }
  coupe(x, y, fort = 1) {
    this.jeu.son('tranche', x, y, { v: .9 * fort, ton: alea(.9, 1.15) }); Sons.jouer('slime', { v: .35, x, ton: 1.2, delai: .03 }); this.jeu.vibrer(14); this.jeu.compter(); const r = BUT_GELEE - this.pieces.length; this.jeu.reste(Math.max(0, r)); if (r <= 0 && !this.fin) { this.fin = 1e-4; this.jeu.fini('gelee'); }
  }
  bas(id, x, y) { this.doigts.set(id, { x, y, x0: x, y0: y, e: new Map(), n: 0 }); }
  bouge(id, x, y) {
    const d = this.doigts.get(id); if (!d || !this.pret || this.fin) { if (d) { d.x = x; d.y = y; } return; } if (Math.hypot(x - d.x, y - d.y) < .004) return; let fait = 0;
    for (const p of [...this.pieces]) {
      const a = this.local(p, d.x, d.y), b = this.local(p, x, y), ia = this.dedans(p, a), ib = this.dedans(p, b); if (ia && !d.e.has(p)) d.e.set(p, a);
      const T = []; p.P.forEach((q, i) => { const s = p.P[(i + 1) % p.P.length], rx = b[0] - a[0], ry = b[1] - a[1], sx = s[0] - q[0], sy = s[1] - q[1], k = rx * sy - ry * sx; if (Math.abs(k) < 1e-12) return; const t = ((q[0] - a[0]) * sy - (q[1] - a[1]) * sx) / k, u = ((q[0] - a[0]) * ry - (q[1] - a[1]) * rx) / k; if (t >= 0 && t <= 1 && u >= 0 && u <= 1) T.push(t); });
      if (!T.length) continue; T.sort((i, j) => i - j); const pt = (t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; if (!ia) d.e.set(p, pt(T[0]));
      if (!ib) { const e = d.e.get(p), s = pt(T[T.length - 1]); d.e.delete(p); if (e && Math.hypot(s[0] - e[0], s[1] - e[1]) > .012 && this.couper(p, e, s)) fait++; }
    }
    this.traits.push({ x0: d.x, y0: d.y, x, y, t: 0 }); if (fait) { d.n += fait; this.coupe(x, y); } d.x = x; d.y = y;
  }
  haut(id) {
    const d = this.doigts.get(id); this.doigts.delete(id); if (!d || !this.pret || this.fin || d.n) return; const l = Math.hypot(d.x - d.x0, d.y - d.y0); let u = [d.x - d.x0, d.y - d.y0]; if (l < .03) { this.angle += 1.9; u = [Math.cos(this.angle), Math.sin(this.angle)]; }   // simple appui : un coup de couteau
    const p = [...this.pieces].reverse().find((q) => this.dedans(q, this.local(q, d.x, d.y))); if (p && this.couper(p, this.local(p, d.x, d.y), this.local(p, d.x + u[0], d.y + u[1]))) { const k = .12 / Math.hypot(...u); this.traits.push({ x0: d.x - u[0] * k, y0: d.y - u[1] * k, x: d.x + u[0] * k, y: d.y + u[1] * k, t: 0 }); this.coupe(d.x, d.y); }
  }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return; this.pop = Math.min(1, this.pop + dt * 2.6); const f = Math.exp(-dt * 4.2);
    if (this.fin && (this.fin += dt) > (doux ? 1.4 : 1.7)) this.neuf(); const part = this.fin > .8;
    for (const p of this.pieces) { if (part && !doux) { p.vx += (p.c[0] - .5) * 7 * dt; p.vy += 5 * dt; } else { p.vx *= f; p.vy *= f; p.va *= f; } p.dx += p.vx * dt; p.dy += p.vy * dt; p.a += p.va * dt; p.g = Math.max(0, p.g - dt * 1.7); }
    c.save(); const e = doux ? 1 : 1 - Math.pow(1 - this.pop, 2) * .8 + Math.sin(this.pop * Math.PI) * .06; c.translate(ox + T / 2, oy + T / 2); c.scale(T * e, T * e); c.translate(-.5, -.5); if (part && doux) c.globalAlpha = Math.max(0, 1 - (this.fin - .8) * 2);
    const poser = (p, im, dy) => { const s = p.g > 0 && !doux ? Math.sin(p.g * 22) * .045 * p.g : 0; c.save(); c.translate(p.c[0] + p.dx, p.c[1] + p.dy + dy); c.rotate(p.a); c.scale(1 + s, 1 - s); c.translate(-p.c[0], -p.c[1]); c.beginPath(); p.P.forEach((q, i) => (i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); c.closePath(); c.clip(); c.drawImage(im, 0, 0, 1, 1); if (im === this.im) this.lisere(c, p); c.restore(); };
    for (const p of this.pieces) poser(p, this.ombre, .034); for (const p of [...this.pieces].sort((a, b) => a.c[1] + a.dy - b.c[1] - b.dy)) { poser(p, this.flanc, .017); poser(p, this.flanc, .009); poser(p, this.im, 0); }
    c.lineCap = 'round'; this.traits = this.traits.filter((t) => (t.t += dt) < .22); if (!doux) for (const t of this.traits) { c.strokeStyle = `rgba(255,255,255,${.9 * (1 - t.t / .22)})`; c.lineWidth = .012 * (1 - t.t / .22); c.beginPath(); c.moveTo(t.x0, t.y0); c.lineTo(t.x, t.y); c.stroke(); } c.restore();
  }
  lisere(c, p) { c.globalCompositeOperation = 'source-atop'; c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = .009; c.beginPath(); p.P.forEach((q, i) => { if (q[2]) { const s = p.P[(i + 1) % p.P.length]; c.moveTo(q[0], q[1]); c.lineTo(s[0], s[1]); } }); c.stroke(); }
  geste() { if (this.fin || this.pop < 1) return null; const a = alea(0, 3.1416), x = alea(.3, .7), y = alea(.3, .7), k = .6; return { pts: [[x - k * Math.cos(a), y - k * Math.sin(a)], [x + k * Math.cos(a), y + k * Math.sin(a)]], v: 2.6, pause: .75 }; }
  detruire() { this.mort = true; }
}

// ---- Dominos : 16 directions × 6 inclinaisons par couleur ; chacun pousse le suivant
const FILES_DOMINOS = { arc: ['rouge', 'orange', 'jaune', 'vert', 'bleu', 'violet'], chat: ['roux', 'creme', 'gris'], coeur: ['rose', 'menthe', 'lilas'] }, CHUTE = [0, 15, 35, 55, 73, 90].map((d) => d * Math.PI / 180), U = .082, PENTE = .819, PAS_D = .5 * U;
class Dominos {
  constructor(jeu, nom) {
    this.jeu = jeu; this.cs = FILES_DOMINOS[nom]; this.d = []; this.doigts = new Map(); this.fig = 0; this.ordre = 0; this.compte = 0; this.calme = 0; this.prevus = [];
    Promise.all(['tapis', ...this.cs].map((n) => image(`rendus/dominos/${n}.webp`))).then(([t, ...a]) => { if (this.mort) return; this.tapis = t; this.im = a; this.pret = true; this.neuf(true); jeu.pret(); });
  }
  neuf(debut) {                                                       // spirale, cœur ou serpentin tout prêt
    if (!this.pret) return; this.d = []; this.prevus = []; this.compte = 0; for (const d of this.doigts.values()) d.file = []; const f = this.fig++ % 3, p = [];
    for (let k = 0; k <= 700; k++) { const t = k / 700; if (f === 0) { const a = Math.sqrt(t) * 21.5, r = .03 + .0165 * a; p.push([.5 + r * Math.cos(a), .5 + r * Math.sin(a) * PENTE]); } else if (f === 1) { const a = .12 + t * 6.04; p.push([.5 + .0235 * 16 * Math.sin(a) ** 3, .47 - .0235 * (13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a))]); } else { const T = t * 4.999, i = T | 0, u = T - i, s = i % 2 ? -1 : 1, y = .185 + i * .155, d = u * 1; if (d < .7 || i === 4) p.push([.5 + s * (-.29 + .58 * Math.min(1, d / .7)), y]); else { const a = (d - .7) / .3 * Math.PI; p.push([.5 + s * (.29 + .095 * Math.sin(a)), y + .0775 * (1 - Math.cos(a))]); } } }
    let [x, y] = p[0]; for (const [X, Y] of p) if (Math.hypot(X - x, (Y - y) / PENTE) >= PAS_D) { this.poser(x, y, X - x, (Y - y) / PENTE, true); x = X; y = Y; }
    if (!this.jeu.doux) this.d.forEach((d, i) => (d.n = -i * .006)); if (!debut) for (let k = 0; k < 4; k++) Sons.jouer('domino', { v: .35, delai: k * .07 });
  }
  poser(x, y, ux, uy, libre) { if (x < .07 || x > .93 || y < .08 || y > .93 || this.d.length > 190) return null; if (!libre && this.d.some((e) => e.e === 0 && Math.hypot(e.x - x, (e.y - y) / PENTE) < U * .4)) return null; const d = { x, y, ux, uy, th: 0, v: 0, e: 0, c: this.d.length % this.cs.length, n: 0, f: 1 }; this.tourner(d, ux, uy); this.d.push(d); return d; }
  tourner(d, ux, uy) { const l = Math.hypot(ux, uy) || 1; d.ux = ux / l; d.uy = uy / l; }
  pousser(d, ux, uy) { if (d.e) return; if (d.ux * ux + d.uy * uy < 0) { d.ux *= -1; d.uy *= -1; } d.e = 1; d.v = 4.2; d.n = 1; d.o = ++this.ordre; this.compte++; this.jeu.son('domino', d.x, d.y, { v: alea(.55, .85), ton: 1 + (this.compte % 24) * .014 }); if (this.compte % 2) this.jeu.vibrer(5); this.jeu.compter(); }
  voisin(d, s) { return this.d.some((e) => e !== d && !e.e && ((e.x - d.x) * d.ux + (e.y - d.y) / PENTE * d.uy) * s > 0 && Math.hypot(e.x - d.x, (e.y - d.y) / PENTE) < U * .8); }
  lancer(d) { if (!d || d.e) return; const s = this.voisin(d, 1) ? 1 : this.voisin(d, -1) ? -1 : 1, ux = d.ux * s, uy = d.uy * s, a = this.d.find((e) => e !== d && !e.e && (e.x - d.x) * ux + (e.y - d.y) / PENTE * uy < 0 && Math.hypot(e.x - d.x, (e.y - d.y) / PENTE) < U * .7); this.pousser(d, ux, uy); if (a) this.pousser(a, -ux, -uy); }
  bas(id, x, y) {
    if (!this.pret) return; let m = null, q = U * .62; for (const e of this.d) { const l = Math.min(Math.hypot(e.x - x, e.y - y), Math.hypot(e.x - x, e.y - U * .28 - y)); if (!e.e && l < q) { q = l; m = e; } }
    if (m) { this.lancer(m); this.doigts.set(id, { pousse: true }); return; } this.doigts.set(id, { x, y, file: [] });
  }
  bouge(id, x, y) {
    const d = this.doigts.get(id); if (!d) return; if (d.pousse) return; let l;
    while ((l = Math.hypot(x - d.x, (y - d.y) / PENTE)) >= PAS_D) { const k = PAS_D / l, nx = d.x + (x - d.x) * k, ny = d.y + (y - d.y) * k, ux = nx - d.x, uy = (ny - d.y) / PENTE, p = d.file[d.file.length - 1]; if (p && !p.e) this.tourner(p, p.ux * PAS_D + ux, p.uy * PAS_D + uy); const n = this.poser(d.x, d.y, ux, uy); if (n) { d.file.push(n); this.jeu.son('domino', d.x, d.y, { v: .3, ton: .75 }); } d.x = nx; d.y = ny; }
  }
  haut(id) { const d = this.doigts.get(id); this.doigts.delete(id); if (!d || d.pousse) return; if (!d.file.length) { const n = this.poser(d.x, d.y, 1, .2); if (n) d.file.push(n); } if (d.file[0]) this.prevus.push({ d: d.file[0], t: .3 }); }
  image(dt) {
    const { ctx: c, L, H, cote: T, ox, oy, doux } = this.jeu; c.clearRect(0, 0, L, H); if (!this.pret) return;
    this.prevus = this.prevus.filter((p) => { if ((p.t -= dt) > 0) return true; if (this.d.includes(p.d)) this.lancer(p.d); return false; });
    for (let s = 0; s < 3; s++) for (const d of this.d) if (d.e === 1) {
      const h = dt / 3; d.v += Math.sin(d.th + .12) * 34 * h; d.th += d.v * h;
      if (!d.touche && d.th > .3) { d.touche = 1; for (const e of this.d) if (!e.e) { const dx = e.x - d.x, dy = (e.y - d.y) / PENTE, a = dx * d.ux + dy * d.uy; const q = Math.hypot(dx, dy); if ((a > 0 && Math.abs(dx * d.uy - dy * d.ux) < U * .42 && q < U * .95) || (q < U * .72 && a > -.1 * q)) { this.pousser(e, d.ux, d.uy); d.appui = 1; } } }
      if (d.th >= (d.appui ? CHUTE[4] : CHUTE[5])) { d.th = d.appui ? CHUTE[4] : CHUTE[5]; d.e = 2; }
    }
    const bouge = this.d.some((d) => d.e === 1); this.calme = bouge || !this.d.some((d) => d.e === 2) ? 0 : this.calme + dt; if (this.calme > .15 && this.compte) { if (this.compte > 7) this.jeu.fini('dominos', this.compte); this.compte = 0; }
    if (this.calme > 1.8) for (const d of this.d) if (d.e === 2) d.f -= dt * 2.5; this.d = this.d.filter((d) => d.f > 0);
    c.save(); c.shadowColor = 'rgba(50,10,50,.35)'; c.shadowBlur = T * .05; c.shadowOffsetY = T * .025 * this.jeu.dpr; c.drawImage(this.tapis, ox, oy, T, T); c.restore();
    const w = 2.2 * U * T, A = [...this.d].sort((a, b) => (a.e && b.e ? b.o - a.o : a.e || b.e ? (a.e ? -1 : 1) : a.y - b.y)), P = this.im[0].width / 16;
    for (const d of A) { d.n = Math.min(1, d.n + dt * 5); if (d.n <= 0) continue; const a = Math.atan2(-d.uy, d.ux), i = ((Math.round(a / (Math.PI / 8)) % 16) + 16) % 16; let j = 0; CHUTE.forEach((t, k) => { if (Math.abs(t - d.th) < Math.abs(CHUTE[j] - d.th)) j = k; }); const s = doux ? 1 : .5 + .5 * d.n; c.globalAlpha = Math.max(0, d.f) * Math.min(1, d.n * 2); c.drawImage(this.im[d.c], i * P, j * P, P, P, ox + d.x * T - w * s / 2, oy + d.y * T - w * s / 2 - (doux ? 0 : (1 - d.n) * T * .03), w * s, w * s); } c.globalAlpha = 1;
  }
  geste() { if (!this.pret || this.d.some((d) => d.e) || this.prevus.length) return null; if (!this.d.length) { this.neuf(); return null; } const d = this.d[0]; if (this.d[this.d.length - 1].n < 1) return null; return { pts: [[d.x, d.y]], v: 1, pause: .8 }; }
  detruire() { this.mort = true; }
}
