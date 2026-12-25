// BÓP POP — matière molle : squishies et slimes. L'image rendue dans Blender est déformée en direct (WebGL 2).
// Un champ G×G garde, pour chaque point, le déplacement de la matière (x, y) et le creux (z).
const G = 72, BORD = .3, ETENDUE = 1 + 2 * BORD;                      // le champ dépasse un peu du carré [0, 1]²
class Pate {
  constructor(jeu, nom, mode) {
    this.jeu = jeu; this.nom = nom; this.mode = mode; this.champ = new Float32Array(G * G * 4); this.tmp = new Float32Array(G * G * 4); this.doigts = new Map();
    this.ecrase = 0; this.vit = 0; this.humeur = 0; this.fin = 0; this.t = 0; this.pret = false; this.bruit = 0;
    this.rebond = ['pieuvre', 'grenouille', 'nuage', 'canard', 'axolotl'].includes(nom);
    this.couine = ['canard', 'grenouille', 'pieuvre', 'axolotl'].includes(nom);
    this.gl = jeu.toileGL.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false });
    const src = mode === 'squishy' ? [`squishies/${nom}-calme`, `squishies/${nom}-presse`] : [`slime/${nom}`, `slime/${nom}`];
    Promise.all(src.map((s) => image(`rendus/${s}.webp`))).then((im) => { if (this.mort) return; this.im = im; this.boite = cadre(im[0], mode === 'slime' ? 1.06 : 1.1); if (this.gl) this.monter(im); this.pret = true; jeu.pret(); });
  }
  monter(im) {
    const gl = this.gl, sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
    const p = this.p = gl.createProgram();
    gl.attachShader(p, sh(gl.VERTEX_SHADER, `#version 300 es
      in vec2 a; uniform vec4 cadre; out vec2 p; void main(){ p = cadre.xy + (a*.5+.5)*cadre.zw; gl_Position = vec4(a.x,-a.y,0.,1.); }`));
    gl.attachShader(p, sh(gl.FRAGMENT_SHADER, `#version 300 es
      precision highp float; in vec2 p; out vec4 o; uniform sampler2D A,B,F; uniform float humeur, brille, slime; uniform vec2 echelle; uniform vec4 boite;
      vec4 lire(vec2 u){ u = boite.xy+u*boite.z; vec4 c = mix(textureLod(A,u,0.),textureLod(B,u,0.),smoothstep(.35,.65,humeur)); vec2 e = step(vec2(0.),u)*step(u,vec2(1.)); return c*e.x*e.y; }
      vec4 ch(vec2 q){ return textureLod(F,(q+${BORD})/${ETENDUE.toFixed(2)},0.); }
      void main(){
        vec2 an = slime>.5 ? vec2(.5) : vec2(.5,boite.w); vec2 q = an+(p-an)/echelle; vec4 f = ch(q); float e = .022;
        vec2 g = vec2(ch(q+vec2(e,0.)).z-ch(q-vec2(e,0.)).z, ch(q+vec2(0.,e)).z-ch(q-vec2(0.,e)).z)/(2.*e);
        vec2 u = q-f.xy+g*.010; vec4 c = lire(u);
        float l = dot(g,vec2(.6,.8)); float o1 = slime>.5 ? clamp(1.+l*.34+f.z*.45,.45,1.5) : clamp(1.+l*.06+f.z*.12,.8,1.14); c.rgb *= mix(vec3(o1), vec3(o1, pow(o1,1.25), pow(o1,1.1)), step(o1,1.));
        float s = pow(clamp(dot(normalize(vec3(g*.9,1.)),normalize(vec3(.42,.55,1.))),0.,1.),46.); float s0 = pow(.80,46.);
        c.rgb += brille*max(0.,s-s0)*smoothstep(.02,.35,length(g))*c.a;
        float om; if(slime>.5){ om=0.; for(int i=0;i<8;i++){ float a=float(i)*.785; vec2 v=q-vec2(.0,.022)+vec2(cos(a),sin(a))*.014; om+=lire(v-ch(v).xy).a; } om=om/8.*.30; }
        else { vec2 v=(p-vec2(.5,boite.w-.005))/vec2(.36*echelle.x,.04); om=.34*exp(-dot(v,v)*1.6); }
        o = c + vec4(vec3(.16,.05,.16)*om,om)*(1.-c.a);
      }`));
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); gl.useProgram(p);
    this.tampon = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.tampon); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const a = gl.getAttribLocation(p, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    const u = this.u = {}; for (const n of ['cadre', 'A', 'B', 'F', 'humeur', 'brille', 'slime', 'echelle', 'boite']) u[n] = gl.getUniformLocation(p, n);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    const tex = (i, f) => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); f(); return t; };
    this.tex = [0, 1].map((i) => tex(i, () => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im[i])));
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    this.tex.push(tex(2, () => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, G, G, 0, gl.RGBA, gl.FLOAT, this.champ)));
    const b = this.boite; gl.uniform4f(u.boite, b.x, b.y, b.s, b.base); gl.uniform1i(u.A, 0); gl.uniform1i(u.B, 1); gl.uniform1i(u.F, 2); gl.uniform1f(u.slime, this.mode === 'slime' ? 1 : 0); gl.uniform1f(u.brille, this.mode === 'slime' ? (this.nom === 'matcha' ? .25 : .75) : .12);
  }
  bas(id, x, y) {
    const dedans = Math.hypot(x - .5, y - .5) < .56; this.doigts.set(id, { x, y, gx: x, gy: y, px: x, py: y, t: 0, dedans }); if (!dedans) return;
    if (this.mode === 'squishy') { this.jeu.son('mou', x, y, { v: .95 }); if (this.couine && Math.random() < .6) Sons.jouer('couine', { v: .32, ton: 1.15, x, delai: .05 }); } else this.jeu.son('slime', x, y, { v: .9 });
    this.jeu.vibrer(12); this.jeu.compter();
  }
  bouge(id, x, y) { const d = this.doigts.get(id); if (d) { d.x = x; d.y = y; } }
  haut(id) {
    const d = this.doigts.get(id); this.doigts.delete(id); if (!d || !d.dedans) return; this.fin = .55;
    if (this.mode === 'squishy') { Sons.jouer('mou', { v: .4, ton: .72, x: d.x, filtre: 3200 }); this.vit -= this.rebond ? 3.5 : 0; } else if (Math.random() < .7) Sons.jouer('slime', { v: .45, ton: 1.2, x: d.x });
  }
  image(dt) {
    if (!this.pret) return; this.t += dt; const F = this.champ, sq = this.mode === 'squishy', actifs = [...this.doigts.values()].filter((d) => d.dedans); let vitesse = 0;
    if (!sq) for (const d of actifs) vitesse += this.tirer(d, dt);
    const lent = this.rebond ? 6 : 1.5, pose = 1 - Math.exp(-dt * 16), relDep = 1 - Math.exp(-dt * (sq ? lent : .16)), relCreux = 1 - Math.exp(-dt * (sq ? lent * .9 : .85));
    for (const d of actifs) { d.t += dt; d.px = d.x; d.py = d.y; }
    for (let j = 0, k = 0; j < G; j++) for (let i = 0; i < G; i++, k += 4) {
      const x = (i + .5) / G * ETENDUE - BORD, y = (j + .5) / G * ETENDUE - BORD; let tx = 0, ty = 0, tz = 0, w = 0;
      for (const d of actifs) {
        const dx = x - d.x, dy = y - d.y, r2 = dx * dx + dy * dy;
        if (sq) {
          let ex = d.x - d.gx, ey = d.y - d.gy; const l = Math.hypot(ex, ey), m = l > .001 ? .24 * Math.tanh(l / .24) / l : 1; ex *= m; ey *= m;
          const c = Math.exp(-r2 / .013), g = Math.exp(-r2 / .07), pr = Math.min(1, .45 + d.t * 1.3); tx += ex * g - dx * .62 * c * pr; ty += ey * g - dy * .62 * c * pr; tz -= c * .75 * pr; w = Math.max(w, g);
        } else { const c = Math.exp(-r2 / .006); tz -= c * .55; w = Math.max(w, c); }
      }
      if (w > .02) { const a = pose * Math.min(1, w * 1.6); if (sq) { F[k] += (tx - F[k]) * a; F[k + 1] += (ty - F[k + 1]) * a; } F[k + 2] += (tz - F[k + 2]) * a; }
      const lib = 1 - Math.min(1, w * 1.5); F[k] -= F[k] * relDep * (sq ? lib : 1); F[k + 1] -= F[k + 1] * relDep * (sq ? lib : 1); F[k + 2] -= F[k + 2] * relCreux * lib;
    }
    // écrasement général : ressort amorti ; la mousse remonte lentement
    const n = actifs.length, but = sq && n ? Math.min(1, .45 + .2 * n + Math.min(.45, Math.max(...actifs.map((d) => d.t)) * .4)) : 0, k = but > this.ecrase ? 190 : this.rebond ? 120 : 9, am = but > this.ecrase ? 20 : this.rebond ? (this.jeu.doux ? 20 : 7) : 5.6;
    this.vit += ((but - this.ecrase) * k - this.vit * am) * dt; this.ecrase += this.vit * dt; this.fin -= dt;
    this.humeur += ((n || this.fin > 0 ? 1 : 0) - this.humeur) * Math.min(1, dt * 14);
    if (!sq) { Sons.frotter(Math.min(.42, vitesse * .16)); this.bruit += vitesse * dt; if (this.bruit > .22 && n) { this.bruit = 0; const d = actifs[0]; this.jeu.son('slime', d.x, d.y, { v: .35 + Math.min(.5, vitesse * .3), ton: .85 + Math.random() * .3 }); } }
    this.dessiner();
  }
  tirer(d, dt) {                                                       // le doigt emporte la matière : le champ glisse avec lui
    const dx = d.x - d.px, dy = d.y - d.py, l = Math.hypot(dx, dy); if (l < 1e-5) return 0;
    const n = Math.min(6, Math.ceil(l / .02)), F = this.champ, T = this.tmp, vx = dx / n, vy = dy / n, e = G / ETENDUE;
    for (let s = 1; s <= n; s++) {
      T.set(F); const cx = d.px + vx * s, cy = d.py + vy * s;
      for (let j = 1; j < G - 1; j++) for (let i = 1; i < G - 1; i++) {
        const x = (i + .5) / e - BORD, y = (j + .5) / e - BORD, r2 = (x - cx) ** 2 + (y - cy) ** 2; if (r2 > .11) continue;
        const w = Math.exp(-r2 / .017), mx = vx * w, my = vy * w, fi = Math.min(G - 1.01, Math.max(0, i - mx * e)), fj = Math.min(G - 1.01, Math.max(0, j - my * e)), i0 = fi | 0, j0 = fj | 0, a = fi - i0, b = fj - j0, o = (j * G + i) * 4, q = (j0 * G + i0) * 4;
        for (let c = 0; c < 3; c++) { const v = (T[q + c] * (1 - a) + T[q + 4 + c] * a) * (1 - b) + (T[q + G * 4 + c] * (1 - a) + T[q + G * 4 + 4 + c] * a) * b; F[o + c] = c === 2 ? v : Math.max(-.6, Math.min(.6, v + (c ? my : mx))); }
        F[o + 2] += w * .03 * Math.min(1, l * 30);
      }
    }
    return l / Math.max(dt, .008);
  }
  dessiner() {
    const { L, H, cote, ox, oy, dpr } = this.jeu, resp = this.jeu.doux || this.mode === 'slime' ? 0 : Math.sin(this.t * 1.7) * .006, e = [1 + .17 * this.ecrase - resp, 1 - .25 * this.ecrase + resp];
    if (!this.gl) {                                                    // sans WebGL 2 : simple écrasement de l'image
      const c = this.jeu.ctx; c.clearRect(0, 0, L, H); c.save(); const b = this.boite; c.translate(ox + cote / 2, oy + cote * b.base); c.scale(...e); c.drawImage(this.im[this.humeur > .5 ? 1 : 0], -cote * (.5 + b.x / b.s), -cote * (b.base + b.y / b.s), cote / b.s, cote / b.s); c.restore(); return;
    }
    const gl = this.gl, u = this.u; gl.viewport(0, 0, L * dpr, H * dpr); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.useProgram(this.p);
    gl.activeTexture(gl.TEXTURE2); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, G, G, gl.RGBA, gl.FLOAT, this.champ);
    gl.uniform4f(u.cadre, -ox / cote, -oy / cote, L / cote, H / cote); gl.uniform1f(u.humeur, this.humeur); gl.uniform2f(u.echelle, ...e); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  neuf() { this.champ.fill(0); this.vit = -3; }
  detruire() { this.mort = true; Sons.arreterFrottement(); if (this.gl && this.p) { this.tex.forEach((t) => this.gl.deleteTexture(t)); this.gl.deleteBuffer(this.tampon); this.gl.deleteProgram(this.p); this.gl.viewport(0, 0, this.gl.drawingBufferWidth, this.gl.drawingBufferHeight); this.gl.clear(this.gl.COLOR_BUFFER_BIT); } }
}
