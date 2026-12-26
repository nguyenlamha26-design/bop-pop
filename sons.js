// BÓP POP — lecture des vrais enregistrements (banques découpées par outils/sons.py) et des ambiances.
const Sons = (() => {
  let ctx, sortie, busAmb, muet = false, vol = .85, volAmb = .5, amb = null, erreur = () => {};
  const tampons = {}, dernier = {}, attente = {};
  function reveiller() {
    if (!ctx) {
      const C = window.AudioContext || window.webkitAudioContext; if (!C) return null;
      ctx = new C(); const comp = ctx.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; comp.connect(ctx.destination);
      sortie = ctx.createGain(); busAmb = ctx.createGain(); sortie.connect(comp); busAmb.connect(comp); regler();
    }
    if (ctx.state !== 'running') ctx.resume().catch(() => {});
    return ctx;
  }
  function regler() { if (!ctx) return; sortie.gain.value = muet ? 0 : vol; busAmb.gain.setTargetAtTime(muet ? 0 : volAmb * .7, ctx.currentTime, .1); }
  function charger(nom, ext = 'wav') {
    if (tampons[nom]) return Promise.resolve(tampons[nom]);
    if (attente[nom]) return attente[nom];
    if (!reveiller()) return Promise.resolve(null);
    return attente[nom] = fetch(`sons/${nom}.${ext}`).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })
      .then((b) => new Promise((ok, ko) => ctx.decodeAudioData(b, ok, ko))).then((t) => (tampons[nom] = t)).catch(() => { delete attente[nom]; erreur(); return null; });
  }
  // x : position gauche-droite (0 à 1) ; grave < 1 < aigu
  function jouer(banque, { v = 1, ton = 1, x = .5, delai = 0, i = -1, filtre = 0, juste = false } = {}) {
    if (!reveiller()) return;
    const t = tampons[banque]; if (!t) { charger(banque); return; }
    if (muet) return;
    const L = BANQUES[banque]; let k = i;
    if (k < 0) { k = Math.floor(Math.random() * L.length); if (k === dernier[banque]) k = (k + 1) % L.length; dernier[banque] = k; }
    const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = t; s.playbackRate.value = juste ? 1 : ton * (.94 + Math.random() * .12); g.gain.value = v;
    let n = s; if (filtre) { const f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = filtre; n.connect(f); n = f; }
    n.connect(g);
    if (ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = Math.max(-.8, Math.min(.8, (x - .5) * 1.5)); g.connect(p); p.connect(sortie); } else g.connect(sortie);
    s.start(ctx.currentTime + delai, L[k][0], L[k][1]);
  }
  // Frottement continu : un son long dont le volume suit la vitesse du doigt.
  let frot = null;
  async function frotter(force, x = .5) {
    if (!ctx || !tampons.mousse) { if (force > 0) charger('mousse'); return; }
    if (!frot) {
      const s = ctx.createBufferSource(), g = ctx.createGain(), [d, l] = BANQUES.mousse[3]; s.buffer = tampons.mousse; s.loop = true; s.loopStart = d + .15; s.loopEnd = d + l - .2; g.gain.value = 0; s.connect(g); g.connect(sortie); s.start(0, d + .15); frot = { s, g };
    }
    frot.g.gain.setTargetAtTime(Math.min(.5, force), ctx.currentTime, .06); frot.s.playbackRate.setTargetAtTime(.7 + Math.min(.5, force) * .7, ctx.currentTime, .1);
  }
  function arreterFrottement() { if (frot) { const f = frot; frot = null; f.g.gain.setTargetAtTime(0, ctx.currentTime, .05); f.s.stop(ctx.currentTime + .4); } }
  // Boucles des machines (moteur, jet d'eau…) : une seule lecture par son, dont on règle la force et la hauteur.
  const boucles = {};
  function boucle(nom, force, ton = 1) {
    if (!ctx || !tampons[nom]) { if (force > 0) charger(nom); return; }
    let b = boucles[nom]; if (!b) { if (!force) return; const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = tampons[nom]; s.loop = true; g.gain.value = 0; s.connect(g); g.connect(sortie); s.start(); b = boucles[nom] = { s, g }; }
    b.g.gain.setTargetAtTime(force, ctx.currentTime, .05); b.s.playbackRate.setTargetAtTime(ton, ctx.currentTime, .08);
  }
  function arreterBoucles() { for (const n in boucles) { const b = boucles[n]; delete boucles[n]; b.g.gain.setTargetAtTime(0, ctx.currentTime, .05); b.s.stop(ctx.currentTime + .4); } }
  // Ambiance en boucle : deux lectures qui se fondent l'une dans l'autre.
  async function ambiance(nom) {
    if (amb) { const a = amb; amb = null; clearTimeout(a.t); a.g.gain.setTargetAtTime(0, ctx.currentTime, .3); a.src.forEach((s) => { try { s.stop(ctx.currentTime + 2); } catch { /* déjà arrêté */ } }); }
    if (!nom || nom === 'rien' || !reveiller()) return;
    const a = amb = { nom, src: [], g: ctx.createGain(), t: 0 }; a.g.connect(busAmb);
    const b = await charger(nom, 'mp3'); if (!b || amb !== a) return;
    const F = 2.5, tour = (quand) => {
      if (amb !== a) return;
      const s = ctx.createBufferSource(), g = ctx.createGain(), d = b.duration - .1; s.buffer = b; s.connect(g); g.connect(a.g);
      g.gain.setValueAtTime(0.0001, quand); g.gain.linearRampToValueAtTime(1, quand + F); g.gain.setValueAtTime(1, quand + d - F); g.gain.linearRampToValueAtTime(0.0001, quand + d);
      s.start(quand, .05, d); a.src = [...a.src.slice(-1), s]; const suite = quand + d - F; a.t = setTimeout(() => tour(suite), Math.max(0, (suite - ctx.currentTime - 1) * 1000));
    };
    tour(ctx.currentTime + .05);
  }
  document.addEventListener('visibilitychange', () => { if (!ctx) return; if (document.hidden) ctx.suspend(); else ctx.resume().catch(() => {}); });
  return { reveiller, charger, jouer, frotter, arreterFrottement, boucle, arreterBoucles, ambiance, tampons, etat: () => ctx && ctx.state, surErreur: (f) => (erreur = f),
    set muet(m) { muet = m; regler(); }, set volume(v) { vol = v; regler(); }, set volumeAmbiance(v) { volAmb = v; regler(); } };
})();
