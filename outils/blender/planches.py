# BÓP POP — planches à deux états (intact / écrasé) : papier bulle, pop-it, clavier, savon ; et billes d'eau.
# blender -b --factory-startup -P planches.py -- <dossier rendus> [noms…]   → images + <dossier>/cases/<nom>.json
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
L = 1.0; N = 520 if ESSAI else 1100                                 # la planche tient dans [-1, 1]², caméra à la verticale (cadre 2.1)
CADRE = 2.1
def grille(): g = np.linspace(-L, L, N); return np.meshgrid(g, g)
def hexa(pas):
    r = []; h = pas * .866; j = 0; k = int(1.2 / h)
    for j in range(-k, k + 1): r += [((i + (.5 if j % 2 else 0)) * pas, j * h) for i in range(-int(1.2 / pas) - 1, int(1.2 / pas) + 2)]
    return r
def dessus(): lampe((-2.6, 2.6, 3.0), 1.4, 90, '#fff6e8'); lampe((3, -2, 2.6), 2.4, 20, '#ffe0f0'); lampe((0, 0, 5), 3, 30, '#ffffff'); monde('#ffffff', .37); camera((0, 0, 6), (0, 0, 0), ortho=CADRE)
def cases(d, nom, c, r, forme='rond'):                              # centres et rayon en fractions de l'image (y vers le bas)
    os.makedirs(f'{d}/cases', exist_ok=True); json.dump({'r': round(r / CADRE, 4), 'forme': forme, 'c': [[round(.5 + x / CADRE, 4), round(.5 - y / CADRE, 4)] for x, y in c]}, open(f'{d}/cases/{nom}.json', 'w'), separators=(',', ':'))
def rang(Y, h, n): return np.clip(np.round((n // 2 - np.round(Y / h)) * 5 / (n - 1)).astype(int), 0, 5)   # une couleur par rangée
def ordre(c): return sorted(c, key=lambda p: (-round(p[1], 2), p[0]))

# ---- pop-it en silicone
def contour(nom, X, Y):
    if nom == 'arc': return .97 - np.hypot(X, Y)
    if nom == 'chat':
        d = fondu_max(.80 - np.hypot(X * .92, (Y + .16) * 1.02), dist_poly(X, Y, [(-.70, .74), (-.70, .1), (-.18, .42)]) + .1, .09); return fondu_max(d, dist_poly(X, Y, [(.70, .74), (.18, .42), (.70, .1)]) + .1, .09)
    if nom == 'coeur': return dist_poly(X, Y - .03, coeur(.92, 90)) + .06
    if nom == 'fleur':
        d = .55 - np.hypot(X, Y)
        for i in range(6): d = fondu_max(d, .36 - np.hypot(X - .6 * math.sin(i * TAU / 6), Y - .6 * math.cos(i * TAU / 6)), .03)
        return d
POPIT = {'arc': (['#ff4d5e', '#ff9a2e', '#ffdf3a', '#4fd35a', '#35b0ff', '#9b6bff'], .245), 'chat': (['#ff4f97', '#ff7fb0', '#ffb3a0'], .245), 'coeur': (['#ff2d6f', '#ff6a4d', '#ffb03b'], .235), 'fleur': (['#7b5cff', '#ff5fb0', '#ffd23a'], .23)}
def popit(d, nom):
    cs, pas = POPIT[nom]; X, Y = grille(); D = contour(nom, X, Y); r = pas * .40
    decal = (0, 0) if nom != 'chat' else (0, -.1)
    pts = ordre([(x + decal[0], y + decal[1]) for x, y in hexa(pas)]); g = (N - 1) / 2; P = []
    for x, y in pts:
        i, j = int(round((y + 1) * g)), int(round((x + 1) * g))
        if 0 <= i < N and 0 <= j < N and D[i, j] > r + .045: P.append((x, y))
    cases(d, 'popit-' + nom, P, r + .012)
    if nom == 'fleur': a = np.hypot(X, Y); T = 1 - np.clip(a, 0, 1)
    elif nom == 'arc': T = np.clip((1 - Y) / 2, 0, .999); T = (np.floor(T * 6) + .5) / 6
    else: T = np.clip((1 - Y) / 2, 0, 1)
    col = degrade(T, cs) if nom != 'arc' else np.array([lin(c)[:3] for c in cs])[rang(Y, pas * .866, 7)]
    e = .06; t = np.clip(D / e, 0, 1); base = .11 * np.sqrt(1 - (1 - t) ** 2)
    for etat, s in (('a', 1), ('b', -1)):
        vider(); z = base.copy()
        for x, y in P:
            q = np.hypot(X - x, Y - y) / r; b = q < 1.18; dome = np.sqrt(np.clip(1 - (q / 1.0) ** 2, 0, 1)); an = np.exp(-((q - 1.06) / .08) ** 2)
            z = np.where(b, z + s * dome * r * (.82 if s > 0 else .62) - .010 * an, z)
        champ(z, col, D, L, mat('#ffffff', .36, coat=.25, sss=.08, attr='Col')); 
        if nom == 'chat':
            noir = mat('#46263a', .2, coat=.8)
        dessus(); rendre(f'{d}/popit/{nom}-{etat}.webp', 1000, spp=40)

# ---- papier bulle
BULLES = {'rond': (['#ff6b6b', '#ffa63d', '#ffe14d', '#5fd86a', '#3fb8ff', '#9d7bff'], .222), 'coeur': (['#ff6fb0', '#ff2f7f'], .25), 'etoile': (['#3a49d6', '#6d3fe0', '#c94fe0'], .262), 'patte': (['#3fe0c0', '#35c8ee'], .262)}
def forme_bulle(nom, u, v):                                         # profil 0..1 autour du centre, u v en rayons
    if nom == 'rond': return 1 - np.hypot(u, v)
    if nom == 'coeur': return dist_poly(u, v, coeur(1.02, 40)) * 1.7
    if nom == 'etoile': return dist_poly(u, v, fleur(1.02, 5, 60)) * 1.5
    d = .56 - np.hypot(u, (v + .38) * 1.12)
    for x, y in ((-.72, .12), (-.27, .56), (.27, .56), (.72, .12)): d = np.maximum(d, .30 - np.hypot(u - x, (v - y) * .85))
    return d * 2.2
def bulles(d, nom):
    cs, pas = BULLES[nom]; X, Y = grille(); r = pas * .455; rng = np.random.default_rng(5); h = pas * .866 if nom == 'rond' else pas * .96
    nj = int(.88 / h); P = []
    for j in range(-nj, nj + 1):
        for i in range(-9, 10):
            x = (i + (.5 if j % 2 else 0)) * pas
            if abs(x) < .985 - r: P.append((x, j * h))
    P = ordre(P); cases(d, 'bulles-' + nom, P, r * 1.04); D = dist_poly(X, Y, arrondi(1.98, 1.98, .07))
    T = np.clip((1 - Y) / 2, 0, .999); fond = degrade(np.clip(T + .06 * bruit(N, L, .8, 3), 0, 1), cs) if nom != 'rond' else np.array([lin(c)[:3] for c in cs])[rang(Y, pas * .866, 9)]
    for etat in 'ab':
        vider(); z = .006 * bruit(N, L, 3, 1) + .0; col = fond * .82; rid = bruit(N, L, 16, 9, 2)
        for x, y in P:
            j0, j1 = np.searchsorted(X[0], [x - r * 1.15, x + r * 1.15]); i0, i1 = np.searchsorted(Y[:, 0], [y - r * 1.15, y + r * 1.15]); s = (slice(i0, i1), slice(j0, j1))
            u, v = (X[s] - x) / r, (Y[s] - y) / r; p = forme_bulle(nom, u, v); q = np.clip(p, 0, 1); m = np.clip(p * 9, 0, 1)[..., None]
            if etat == 'a': z[s] += np.sqrt(1 - (1 - np.clip(q * 1.35, 0, 1)) ** 2) * r * .62; col[s] = col[s] * (1 - m) + np.minimum(1, fond[s] * .92 + .10) * m
            else:
                a = rng.uniform(0, TAU); w = np.abs(np.sin((u * math.cos(a) + v * math.sin(a)) * rng.uniform(4, 6) + rid[s] * 2.2)); rx = np.abs(rid[s])
                z[s] += np.clip(p * 6, 0, 1) * r * (.05 + .17 * (1 - w) ** 2 + .12 * rx) * np.clip(1.25 - .55 * q, 0, 1) - 0; col[s] = col[s] * (1 - m) + fond[s] * .62 * m
        champ(z, col, D, L, mat('#ffffff', .13, coat=1, attr='Col', trans=.0)); dessus(); lampe((-1.2, 1.6, 2.2), .25, 26, '#ffffff')
        rendre(f'{d}/bulles/{nom}-{etat}.webp', 1000, spp=40)

# ---- clavier de grosses touches
CLAV = {'fruits': ('#ff7a59', ['#ffd23a', '#ff5f7e', '#7fd957', '#ff9a3d', '#fff3d6']), 'mer': ('#2a7de1', ['#7fe3f0', '#ffffff', '#ffcf5a', '#4fc3f7', '#ff9fb2']), 'bonbon': ('#8f5bff', ['#ffb3e0', '#c9b6ff', '#8ff0d8', '#fff0a0', '#ff86c0'])}
def picto(nom, i, m):                                               # petit relief sur la touche, posé à plat (z vers la caméra)
    k = {'fruits': ['pomme', 'cerise', 'orange', 'feuille', 'fleur'], 'mer': ['poisson', 'etoile', 'vague', 'coquille', 'goutte'], 'bonbon': ['coeur', 'etoile', 'fleur', 'lune', 'rond']}[nom][i % 5]; R = (PI / 2, 0, 0); o = []
    p = lambda pts, x=0, y=0, mm=None: o.append((plaque(pts, .05, mm or m, bev=.016), x, y, .016 if mm else 0)); c = lambda r, n=36, ex=1, ey=1: [(r * ex * math.cos(a), r * ey * math.sin(a)) for a in np.linspace(0, TAU, n, endpoint=False)]
    if k == 'coeur': p(coeur(.125))
    elif k == 'etoile': p(etoile(.135, .55))
    elif k == 'fleur': p(fleur(.13)); p(c(.04), mm=mat('#ffffff', .3, coat=.6))
    elif k == 'lune': p([(.13 * math.cos(a), .13 * math.sin(a)) for a in np.linspace(.7, TAU - .7, 26)] + [(.0756 + .0865 * math.cos(a), .0865 * math.sin(a)) for a in np.linspace(TAU - 1.4, 1.4, 18)])
    elif k == 'rond': p(c(.115)); p(c(.05), mm=mat('#ffffff', .3, coat=.6))
    elif k == 'pomme': p([(x * 1.0, y - .02) for x, y in coeur(.125)]); p(c(.05, 24, 1, .45), .04, .11, mat('#3fa34a', .3, coat=.5))
    elif k == 'cerise': p(c(.062), -.065, -.045); p(c(.062), .065, -.06); p([(-.07, 0), (.02, .13), (.075, 0), (.055, 0), (.02, .09), (-.05, 0)], mm=mat('#3fa34a', .3))
    elif k == 'orange': p(c(.12)); p(etoile(.095, .35, 6), mm=mat('#ffffff', .3, coat=.6))
    elif k == 'feuille': p([(.13 * math.sin(a) ** 1 * abs(math.sin(a)) ** .4 * .62, .14 * math.cos(a)) for a in np.linspace(0, TAU, 40, endpoint=False)])
    elif k == 'poisson': p(c(.1, 36, 1.05, .68), .025, 0); p([(-.06, 0), (-.14, .075), (-.125, 0), (-.14, -.075)])
    elif k == 'vague': [p([(x, y0 + .028 * math.sin(x * 38) + .018) for x in np.linspace(-.13, .13, 30)] + [(x, y0 + .028 * math.sin(x * 38) - .018) for x in np.linspace(.13, -.13, 30)]) for y0 in (.05, -.05)]
    elif k == 'coquille': p([(0, -.11)] + [(.13 * (1 + .09 * math.cos(9 * a)) * math.cos(a), .13 * (1 + .09 * math.cos(9 * a)) * math.sin(a) - .02) for a in np.linspace(-.15, PI + .15, 60)])
    elif k == 'goutte': p([(.085 * math.sin(a) * math.sin(a / 2) ** 1.1, .125 * math.cos(a)) for a in np.linspace(0, TAU, 44, endpoint=False)])
    return o
def clavier(d, nom):
    base, cs = CLAV[nom]; nx, ny, pas, cote = 5, 5, .385, .325; inc = math.radians(24); P = [((i - 2) * pas, (2 - j) * pas) for j in range(ny) for i in range(nx)]
    for etat, h in (('a', .16), ('b', .035)):
        vider(); bloc(0, 0, -.09, 2.04, 2.04, .18, mat(base, .3, coat=.6), .085, seg=8); bloc(0, 0, .0, 1.95, 1.95, .03, mat(base, .5), .01)
        for k, (x, y) in enumerate(P):
            i = (k * 2 + k // 5) % 5; c = cs[i]; o = maille(lambda b: (bmesh.ops.create_cube(b, size=1), [setattr(v, 'co', Vector((v.co.x * cote * (1 if v.co.z < 0 else .8), v.co.y * cote * (1 if v.co.z < 0 else .8), v.co.z * .15))) for v in b.verts]), (x, y, h), (0, 0, 0), mat(c, .3, coat=.55, sss=.08), .042, 6)
            nuit = mat(['#ff4f6d', '#5a3df0', '#ff7a1f', '#1f8fe0', '#e0408f'][(i + 2) % 5], .3, coat=.5)
            for q, dx, dy, dz in picto(nom, i, nuit): q.rotation_euler = A_PLAT; q.location = (x + dx * .9, y + dy * .9, h + .078 + dz); q.scale = (.9, 1, .9)
        lampe((-2.6, 2.2, 3.2), 1.2, 92, '#fff6e8'); lampe((3, -2.5, 2.6), 2.4, 26, '#ffe0f0'); lampe((0, 0, 5), 3, 34, '#ffffff'); monde('#ffffff', .38)
        cam = camera((0, .05 - 6 * math.sin(inc), 6 * math.cos(inc)), (0, .05, 0), ortho=2.16); rendre(f'{d}/clavier/{nom}-{etat}.webp', 1000, spp=40)
    # centre projeté de chaque touche haute : y écran = y·cos + z·sin
    cases(d, 'clavier-' + nom, [(x * 2.1 / 2.16, ((y - .05) * math.cos(inc) + .10 * math.sin(inc)) * 2.1 / 2.16) for x, y in P], .186, 'carre')

# ---- savon prédécoupé en cubes : une image par couche + un cube seul par couleur
SAVON = {'pasteque': ['#38b35a', '#fff4e0', '#ff4560'], 'ocean': ['#7ce7f2', '#2fa4ee', '#2750c8'], 'glace': ['#ffb3d1', '#fff0c4', '#8a5230']}
def matiere_savon(c, i):
    m = mat(c, .42 - i * .001, coat=.35, sss=.15); n = m.node_tree
    if 'Noise' not in ''.join(x.name for x in n.nodes):
        t = n.nodes.new('ShaderNodeTexCoord'); a = n.nodes.new('ShaderNodeTexNoise'); a.name = 'Noise'; a.inputs['Scale'].default_value = 2.4; a.inputs['Distortion'].default_value = 1.6; r = n.nodes.new('ShaderNodeValToRGB'); g = lin(c)
        r.color_ramp.elements[0].position = .42; r.color_ramp.elements[0].color = g; r.color_ramp.elements[1].position = .62; r.color_ramp.elements[1].color = tuple(min(1, v * .8 + .2) for v in g[:3]) + (1,)
        geo = n.nodes.new('ShaderNodeNewGeometry'); n.links.new(geo.outputs['Position'], a.inputs['Vector']); n.links.new(a.outputs['Fac'], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    return m
def savon(d, nom):
    k = 9; pas = 1.9 / k; P = [((i - (k - 1) / 2) * pas, ((k - 1) / 2 - j) * pas) for j in range(k) for i in range(k)]; cases(d, 'savon-' + nom, P, pas / 2, 'carre')
    for i, c in enumerate(SAVON[nom]):
        vider(); m = matiere_savon(c, i); random.seed(i)
        for x, y in P: bloc(x, y, random.uniform(-.006, .006), pas * .985, pas * .985, pas, m, .014, (random.uniform(-.012, .012), random.uniform(-.012, .012), 0), 3)
        dessus(); rendre(f'{d}/savon/{nom}-{i}.webp', 900, spp=40)
        vider(); m = matiere_savon(c, i); bloc(0, 0, 0, 1, 1, 1, m, .07, seg=5); studio(); camera((3.6, -7.6, 5), (0, 0, 0), 190); rendre(f'{d}/savon/{nom}-cube{i}.webp', 200, spp=40)
def plateau(d, nom):                                                # porte-savon et bassine, vus du dessus
    vider()
    if nom == 'savon': bloc(0, 0, -.1, 2.04, 2.04, .1, mat('#ffcf4a', .35, coat=.5), .05, seg=8); [bloc(0, y, -.03, 1.8, .13, .08, mat('#ffb52e', .35, coat=.5), .04, seg=6) for y in np.linspace(-.75, .75, 6)]
    else: tour(0, 0, -.35, [(0, 0), (.62, 0), (.82, .06), (.92, .3), (.955, .5), (1.0, .53), (1.03, .47), (1.0, .3), (.9, 0)], mat('#ff7bac', .28, coat=.7), 96)
    dessus(); rendre(f'{d}/{"savon/plateau" if nom == "savon" else "billes/bassine"}.webp', 1000, spp=48)
def billes(d):
    for i, c in enumerate(['#ff4d6d', '#ff9a2e', '#ffe03a', '#5ade5a', '#2fd3e8', '#3f7bff', '#a35cff', '#ff7fd0']):
        vider(); bille(0, 0, 0, 1, mat(c, .04, coat=1, sss=.5, trans=.35, ior=1.33)); bille(.12, -.12, -.1, .5, mat(c, .4, emi=.55)); dessus(); lampe((-2, 2, 3), .6, 60, '#ffffff'); camera((0, 0, 7), (0, 0, 0), ortho=2.06); rendre(f'{d}/billes/{i}.webp', 200, spp=48)

TOUT = {**{'popit-' + n: (popit, n) for n in POPIT}, **{'bulles-' + n: (bulles, n) for n in BULLES}, **{'clavier-' + n: (clavier, n) for n in CLAV}, **{'savon-' + n: (savon, n) for n in SAVON}, 'plateau-savon': (plateau, 'savon'), 'plateau-billes': (plateau, 'billes'), 'billes': (lambda d, _: billes(d), 0)}
if __name__ == '__main__':
    a = arguments()
    for n in a[1:] or TOUT: TOUT[n][0](a[0], TOUT[n][1])
