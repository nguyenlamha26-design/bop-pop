# BÓP POP — vignettes des modèles (choix en bas du jeu), image de partage en JPEG et rendus/cases.js.
# blender -b --factory-startup -P vignettes.py -- <dossier rendus>
import bpy, os, sys, glob, json, numpy as np
D = os.path.abspath(sys.argv[sys.argv.index('--') + 1]); T = 144; os.makedirs(f'{D}/vignettes', exist_ok=True)
MODELES = {'squishy': ('squishies', '-calme'), 'slime': ('slime', ''), 'bulles': ('bulles', '-a'), 'popit': ('popit', '-a'), 'clavier': ('clavier', '-a'), 'coquille': ('coquilles', ''), 'sable': ('sable', '-a'), 'gelee': ('gelee', ''), 'papier': ('papier', '-devant'), 'jet': ('jet', '-b'), 'film': ('film', ''), 'presse': ('presse', '-0'), 'cire': ('cire', '-0'), 'ballon': ('ballon', '-0'), 'zip': ('zip', ''), 'boutons': ('boutons', '-b'), 'carillon': ('carillon', '-0'), 'pinata': ('pinata', ''), 'taupes': ('taupes', '-a')}   # crème et dominos : ateliers.py
s = bpy.context.scene; s.view_settings.view_transform = 'Standard'; s.render.image_settings.file_format = 'WEBP'; s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.quality = 86
def lire(f): im = bpy.data.images.load(f); im.alpha_mode = 'STRAIGHT'; w, h = im.size; x = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(x); return x.reshape(h, w, 4)
def ecrire(x, f):
    h, w = x.shape[:2]; im = bpy.data.images.new('v', w, h, alpha=True); im.pixels.foreach_set(x.astype(np.float32).ravel()); im.update(); im.save_render(f, scene=s)
def reduire(x, t):                                                  # moyenne par blocs, alpha prémultiplié
    h, w = x.shape[:2]; p = np.concatenate([x[..., :3] * x[..., 3:], x[..., 3:]], 2); k = h // t; c = (h - k * t) // 2; p = p[c:c + k * t, c:c + k * t].reshape(t, k, t, k, 4).mean((1, 3)); a = p[..., 3:]; return np.concatenate([p[..., :3] / np.maximum(a, 1e-4), a], 2)
def cadrer(x):                                                      # recadre sur l'objet
    a = x[..., 3] > .1; l = np.where(a.any(1))[0]; c = np.where(a.any(0))[0]; t = max(l[-1] - l[0], c[-1] - c[0]) + 7; y0 = (l[0] + l[-1] - t) // 2; x0 = (c[0] + c[-1] - t) // 2; o = np.zeros((t, t, 4), np.float32)
    for i in range(max(0, -y0), min(t, x.shape[0] - y0)): u, v = max(0, -x0), min(t, x.shape[1] - x0); o[i, u:v] = x[y0 + i, x0 + u:x0 + v]
    n = T * (3 if t > T * 2 else 2); q = (np.arange(n) + .5) * t / n - .5; i = np.clip(q.astype(int), 0, t - 2); f = (q - i).astype(np.float32); p = np.concatenate([o[..., :3] * o[..., 3:], o[..., 3:]], 2)
    p = p[i] * (1 - f)[:, None, None] + p[i + 1] * f[:, None, None]; p = p[:, i] * (1 - f)[None, :, None] + p[:, i + 1] * f[None, :, None]; return np.concatenate([p[..., :3] / np.maximum(p[..., 3:], 1e-4), p[..., 3:]], 2)
for j, (d, fin) in MODELES.items():
    for f in glob.glob(f'{D}/{d}/*{fin}.webp'):
        n = os.path.basename(f)[:-5]; n = n[:len(n) - len(fin)] if fin else n
        if '-' in n or n.startswith('film') or n in ('tringle', 'barres', 'baton'): continue
        ecrire(reduire(cadrer(lire(f)), T), f'{D}/vignettes/{j}-{n}.webp')
for n in ('pasteque', 'ocean', 'glace'):                            # savon : trois cubes empilés
    o = np.zeros((288, 288, 4), np.float32)
    for f, (px, py) in zip([f'{D}/savon/{n}-cube{i}.webp' for i in range(3)], ((0, 0), (120, 0), (60, 112))):
        c = cadrer(lire(f)); c = reduire(c, T)
        c = np.concatenate([c, np.zeros((T, 288 - T, 4), np.float32)], 1); c = np.concatenate([c, np.zeros((288 - T, 288, 4), np.float32)], 0); c = np.roll(c, (py + 16, px + 12), (0, 1)); a = c[..., 3:]; o[..., :3] = c[..., :3] * a + o[..., :3] * (1 - a); o[..., 3:] = a + o[..., 3:] * (1 - a)
    ecrire(reduire(o, T), f'{D}/vignettes/savon-{n}.webp')
B = {'tout': [0, 2, 3, 5], 'lagon': [4, 5, 3], 'bonbons': [7, 0, 6], 'soleil': [1, 2, 0]}
for n, L in B.items():
    o = np.zeros((288, 288, 4), np.float32); P = [(4, 4), (140, 4), (72, 124)] if len(L) == 3 else [(4, 4), (140, 4), (4, 140), (140, 140)]
    for i, (px, py) in zip(L, P):
        c = reduire(cadrer(lire(f'{D}/billes/{i}.webp')), T); a = c[..., 3:]; z = o[py:py + T, px:px + T]; z[..., :3] = c[..., :3] * a + z[..., :3] * (1 - a); z[..., 3:] = a + z[..., 3:] * (1 - a)
    ecrire(reduire(o, T), f'{D}/vignettes/billes-{n}.webp')
# ---- jeux de douceurs.py : petites compositions
def mettre(x, w, h):                                                 # change la taille (moyenne par blocs puis bilinéaire), alpha prémultiplié
    p = np.concatenate([x[..., :3] * x[..., 3:], x[..., 3:]], 2); ky, kx = max(1, p.shape[0] // h), max(1, p.shape[1] // w); p = p[:p.shape[0] // ky * ky, :p.shape[1] // kx * kx]; p = p.reshape(p.shape[0] // ky, ky, p.shape[1] // kx, kx, 4).mean((1, 3))
    for ax, t in ((0, h), (1, w)): n = p.shape[ax]; q = np.clip((np.arange(t) + .5) * n / t - .5, 0, n - 1); i = np.minimum(q.astype(int), max(0, n - 2)); f = (q - i).astype(np.float32); f = f[:, None, None] if ax == 0 else f[None, :, None]; p = np.take(p, i, ax) * (1 - f) + np.take(p, np.minimum(i + 1, n - 1), ax) * f
    return p
def sur(o, x, cx, cy, w, h):                                         # pose x centré en (cx, cy), fractions depuis le haut ; o prémultiplié 432 × 432
    N = o.shape[0]; w, h = int(w * N), int(h * N); p = mettre(x, w, h); x0, y0 = int(cx * N - w / 2), int((1 - cy) * N - h / 2); a, b, c, d = max(0, y0), min(N, y0 + h), max(0, x0), min(N, x0 + w); q = p[a - y0:b - y0, c - x0:d - x0]; o[a:b, c:d] = q + o[a:b, c:d] * (1 - q[..., 3:])
def finir(o, f): ecrire(reduire(np.concatenate([o[..., :3] / np.maximum(o[..., 3:], 1e-4), o[..., 3:]], 2), T), f'{D}/vignettes/{f}.webp')
def vide(): return np.zeros((432, 432, 4), np.float32)
g = lambda f: lire(f'{D}/{f}.webp')
for n in ('brun', 'matcha', 'taro', 'fraise'): o = vide(); [sur(o, x, .5, .53, 1.22, 1.22) for x in (g(f'the/{n}'), g('the/gobelet'))]; finir(o, f'the-{n}')
for n in ('vanille', 'choco', 'matcha', 'fraise'): o = vide(); sur(o, g(f'brulee/{n}'), .5, .5, 1.08, 1.08); k = g('brulee/caramel'); Y, X = np.mgrid[0:1000, 0:1000]; k[..., 3] *= (X - 500) * .5 - (Y - 500) < 40 + 18 * np.sin(X / 26) + 9 * np.sin(X / 9); sur(o, k, .5, .5, 1.08, 1.08); finir(o, f'brulee-{n}')
for n in ('beurre', 'caramel', 'fraise', 'arc'): o = vide(); [sur(o, g(f'popcorn/{n}-{k}'), x, y, .6, .6) for k, x, y in ((0, .27, .3), (1, .73, .28), (2, .3, .72), (3, .72, .7))]; finir(o, f'popcorn-{n}')
for n in ('arc', 'fleur', 'patte', 'galaxie'): o = vide(); sur(o, g(f'toupie/{n}'), .5, .5, 1, 1); sur(o, g(f'toupie/{n}-axe'), .5, .5, .391, .391); finir(o, f'toupie-{n}')
for n in ('ocean', 'corail', 'jade', 'nuit'):
    o = vide(); t = g(f'poterie/{n}')[8:592, 8:592]
    for i in range(84): u = (i + .5) / 84; r = .16 + .19 * np.sin(np.clip(u * 1.32, 0, 1) * np.pi) ** 1.0 + (.12 * max(0, u - .78) / .22); sur(o, t[int(u * 580):int(u * 580) + 7], .5, .95 - .84 * u, 2 * r, .0125)
    sur(o, g(f'poterie/{n}-bord'), .5, .11, .58, .58); finir(o, f'poterie-{n}')
o = vide(); [sur(o, g(f'carillon/barres-{k}'), .14 + i * .18, .53, .135, 1.0) for i, k in enumerate((0, 2, 3, 5, 7))]; finir(o, 'carillon-barres')
for n in ('soleil', 'rose', 'menthe', 'arc'): o = vide(); sur(o, g(f'crayon/{n}-c1'), .5, .3, .92, .92); sur(o, g(f'crayon/{n}-1')[:, 30:400], .5, .76, .98, .98 * 110 / 370); finir(o, f'crayon-{n}')
# ---- jeux de fantaisies.py
for n in ('creme', 'rose', 'arc', 'nuit'):
    o = vide(); sur(o, g(f'mouton/{n}'), .5, .5, 1.22, 1.22); r = np.random.default_rng(4); P = []
    while len(P) < 46:
        a, q = r.uniform(0, 6.283), np.sqrt(r.random()); x, y = .5 + .42 * q * np.cos(a), .56 + .34 * q * np.sin(a)
        if np.hypot(x - .5, y - .44) > .25: P.append((x, y))
    for i, (x, y) in enumerate(sorted(P, key=lambda p: p[1]) + [(.42, .24), (.58, .24), (.5, .21)]): sur(o, g(f'mouton/{n}-t{min(5, int(x * 6)) if n == "arc" else i % 6}'), x, y, .21, .21)
    finir(o, f'mouton-{n}')
for n in ('bonbon', 'espace', 'foret'): o = vide(); sur(o, g(f'cascade/{n}'), .5, .5, 1, 1); finir(o, f'cascade-{n}')
for n in ('perles', 'chats', 'planetes', 'fruits'): o = vide(); [sur(o, g(f'newton/{n}-{k}'), x, y, .72, .72) for k, x, y in ((1, .26, .3), (3, .74, .3), (0, .5, .7))]; finir(o, f'newton-{n}')
for n in ('chat', 'sapin', 'maison', 'ocean'): o = vide(); [sur(o, g(f'neige/{x}'), .5, .5, 1.06, 1.06) for x in (n, 'verre')]; finir(o, f'neige-{n}')
for n, k in (('blanc', 0), ('sakura', 3), ('lagon', 1), ('nuit', 2)): o = vide(); sur(o, g(f'zen/{n}'), .5, .5, 1, 1); sur(o, g(f'zen/pierre-{k}'), .5, .5, .78, .78); finir(o, f'zen-{n}')
# ---- jeux de trouvailles.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import trouvailles as tv
for n, L in (('rose', ('chat', 'fraise', 'axolotl')), ('menthe', ('grenouille', 'canard', 'panda')), ('nuit', ('pieuvre', 'boba', 'toast'))):
    o = vide(); sur(o, g(f'pince/{n}-fond'), .5, .5, 1, 1); [sur(o, cadrer(g(f'squishies/{q}-calme')), x, y, .27, .27) for q, x, y in zip(L, (.34, .66, .5), (.54, .54, .33))]; sur(o, g(f'pince/{n}-avant'), .5, .5, 1, 1); finir(o, f'pince-{n}')
for n, (c, P) in tv.PEINTURE.items():
    o = vide(); sur(o, g(f'peinture/{n}'), .5, .5, 1, 1); c, d = tv.tourbillon(400, np.array([[int(tv.ENCRES[q][i:i + 2], 16) / 255 for i in (1, 3, 5)] for q in P])); sur(o, np.concatenate([c, np.clip(d * 200, 0, 1)[..., None]], 2).astype(np.float32), .5, .43, .67, .67); finir(o, f'peinture-{n}')
for n in tv.CADRES_D: o = vide(); sur(o, g(f'diamants/{n}'), .5, .5, 1, 1); G = {l: g(f'diamants/gemme-{l}') for l in set(tv.MOTIFS[n]) - {' '}}; [sur(o, G[l], .11 + .78 / 14 * (k % 14 + .5), .11 + .78 / 14 * (k // 14 + .5), .0602, .0602) for k, l in enumerate(tv.MOTIFS[n].replace(' ', ''))]; finir(o, f'diamants-{n}')
for n in tv.MAIS:
    o = vide(); e = lambda u: (u - .5) * 1.12 + .5; sur(o, g(f'mais/{n}'), .5, .5, 1.12, 1.12); G = [g(f'mais/{n}-g{k}') for k in range(6)]; Q = [(abs(i - 3), i, j) for j in range(14) for i in range(7)]
    for z, i, j in sorted(Q, reverse=True): a = (i - 3) * .42; v = .125 + j * .0455; r = tv.rayon_m(v); w = max(.3, np.cos(a)) * r / .186; sur(o, G[j * 6 // 14 if n == 'arc' else (i * 5 + j * 3) % 6], e(.5 + r * np.sin(a)), e(v), .11 * w, .076)
    sur(o, g('mais/feuilles'), .5, .5, 1.12, 1.12); finir(o, f'mais-{n}')
# ---- jeux de merveilles.py
import merveilles as me
def melange(a, b, m): return a * (1 - m[..., None]) + b * m[..., None]
for n in me.GRATTER:
    A, B = g(f'gratter/{n}-a'), g(f'gratter/{n}-b'); k = A.shape[0]; Y, X = np.mgrid[0:k, 0:k] / k; o = vide(); sur(o, melange(A, B, np.clip((X + .75 * (1 - Y) - 1.08 + .025 * np.sin(Y * 60)) * 90, 0, 1) * (np.maximum(abs(X - .5), abs(Y - .5)) < .385)), .5, .5, 1, 1); sur(o, g('gratter/piece'), .74, .42, .26, .26); finir(o, f'gratter-{n}')
for n in me.GAZON:
    A, B = g(f'gazon/{n}-a'), g(f'gazon/{n}-b'); k = A.shape[0]; Y, X = np.mgrid[0:k, 0:k] / k; o = vide(); sur(o, melange(B, A, np.clip((X - .62) * 90, 0, 1)), .5, .5, 1, 1); sur(o, g('gazon/tondeuse'), .58, .46, .36, .36); finir(o, f'gazon-{n}')
for n in me.VIS: o = vide(); sur(o, g(f'vis/{n}'), .5, .5, 1, 1); [sur(o, g(f'vis/{n}-t{i % 6}'), x, y, .245, .245) for i, (x, y) in enumerate(me.TROUS_V)]; finir(o, f'vis-{n}')
for n in me.GIGOGNE: o = vide(); [(sur(o, g(f'gigogne/{n}-{k}b'), x, y, e, e), sur(o, g(f'gigogne/{n}-{k}h'), x, y, e, e)) for k, x, y, e in ((0, .36, .5, .98), (2, .76, .69, .6))]; finir(o, f'gigogne-{n}')
for n, q in zip(me.CIEL, (0, 3, 2, 1)):
    o = vide(); sur(o, g(f'artifice/{n}'), .5, .5, 1, 1); c = [int(me.FUSEES[q][0][i:i + 2], 16) / 255 for i in (1, 3, 5)]; p = np.zeros((40, 40, 4), np.float32); Y, X = np.mgrid[0:40, 0:40]; p[..., :3] = c; p[..., 3] = np.clip(1.25 - np.hypot(X - 19.5, Y - 19.5) / 16, 0, 1)
    for k in range(14):
        for r in (.09, .16, .235): t = k * 6.2832 / 14; sur(o, p, .58 + r * np.cos(t), .36 + r * np.sin(t), .02 + r * .1, .02 + r * .1)
    finir(o, f'artifice-{n}')
if os.path.exists(f'{D}/partage.png'): x = lire(f'{D}/partage.png'); s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.color_mode = 'RGB'; ecrire(x, f'{D}/partage.jpg'); os.remove(f'{D}/partage.png')
C = json.loads(open(f'{D}/cases.js', encoding='utf8').read().split('const CASES = ')[1].rstrip(';\n')) if os.path.exists(f'{D}/cases.js') else {}
C.update({os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f'{D}/cases/*.json')}); C = dict(sorted(C.items()))
if os.path.isdir(f'{D}/cases'): open(f'{D}/cases.js', 'w', encoding='utf8').write('// Créé par outils/blender : centre des cases de chaque planche, en fractions de l’image.\nconst CASES = ' + json.dumps(C, separators=(',', ':')) + ';\n'); [os.remove(f) for f in glob.glob(f'{D}/cases/*.json')]; os.rmdir(f'{D}/cases')
print('FINI', len(C))
