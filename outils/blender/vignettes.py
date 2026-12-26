# BÓP POP — vignettes des modèles (choix en bas du jeu), image de partage en JPEG et rendus/cases.js.
# blender -b --factory-startup -P vignettes.py -- <dossier rendus>
import bpy, os, sys, glob, json, numpy as np
D = os.path.abspath(sys.argv[sys.argv.index('--') + 1]); T = 144; os.makedirs(f'{D}/vignettes', exist_ok=True)
MODELES = {'squishy': ('squishies', '-calme'), 'slime': ('slime', ''), 'bulles': ('bulles', '-a'), 'popit': ('popit', '-a'), 'clavier': ('clavier', '-a'), 'coquille': ('coquilles', ''), 'sable': ('sable', '-a'), 'gelee': ('gelee', ''), 'papier': ('papier', '-devant'), 'jet': ('jet', '-b'), 'film': ('film', ''), 'presse': ('presse', '-0'), 'cire': ('cire', '-0')}   # crème et dominos : ateliers.py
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
        if '-' in n or n.startswith('film'): continue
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
if os.path.exists(f'{D}/partage.png'): x = lire(f'{D}/partage.png'); s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.color_mode = 'RGB'; ecrire(x, f'{D}/partage.jpg'); os.remove(f'{D}/partage.png')
C = json.loads(open(f'{D}/cases.js', encoding='utf8').read().split('const CASES = ')[1].rstrip(';\n')) if os.path.exists(f'{D}/cases.js') else {}
C.update({os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f'{D}/cases/*.json')}); C = dict(sorted(C.items()))
if os.path.isdir(f'{D}/cases'): open(f'{D}/cases.js', 'w', encoding='utf8').write('// Créé par outils/blender : centre des cases de chaque planche, en fractions de l’image.\nconst CASES = ' + json.dumps(C, separators=(',', ':')) + ';\n'); [os.remove(f) for f in glob.glob(f'{D}/cases/*.json')]; os.rmdir(f'{D}/cases')
print('FINI', len(C))
