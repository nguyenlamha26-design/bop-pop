# BÓP POP — carte à gratter, tondeuse à gazon, perceuse et vis, poupées gigognes, feux d'artifice.
# blender -b --factory-startup -P merveilles.py -- <dossier rendus> [gratter-coeur gazon-lune vis-robot gigogne-chat artifice-lac …]
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from base import *
from base import arguments
from machines import face, O
from douceurs import dessus
from fantaisies import uv, tourner
import ateliers as at, squishies as sq

def panneau(dx, dz, y, cs, emi=0, n=160):                              # fond dégradé vertical, dans le plan de face
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); o = champ(np.zeros((n, n)), degrade(.5 - .5 * Y, cs), 1 - np.maximum(abs(X), abs(Y)), 1, mat('#ffffff', .75, coat=0, attr='Col', emi=emi)); o.rotation_euler = (PI / 2, 0, 0); o.scale = (dx, dz, 1); o.location = (0, y, 0); return o
def cadre_f(c, demi=.85, y=-.06, ep=.22, r=.13, ext=1.05, R=.2):       # cadre arrondi percé d'une fenêtre
    m = laque(c); P, Q = arrondi(2 * ext, 2 * ext, R, 12), arrondi(2 * demi, 2 * demi, r, 12); n = len(P); vs = [(x, yy, z) for yy in (y - ep / 2, y + ep / 2) for L in (P, Q) for x, z in L]; fs = []
    for i in range(n): j = (i + 1) % n; fs += [(i, j, n + j, n + i), (2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j), (i, 2 * n + i, 2 * n + j, j), (n + i, n + j, 3 * n + j, 3 * n + i)]
    me = bpy.data.meshes.new('cadre'); me.from_pydata(vs, [], fs); me.update(); o = relier(bpy.data.objects.new('cadre', me)); b = o.modifiers.new('b', 'BEVEL'); b.width = .035; b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = .9; return pose(o, m)

def mine(o, z, e, ecart, dj, bouche='sourire', x0=0):                  # visage dont les joues restent bien posées sur l'objet
    visage(o, z, e, ecart, 'calme', bouche=bouche, joue=None, x0=x0)
    for s in (-1, 1): p, n = sur_face(o, x0 + s * dj * e, z - .16 * e); bille(*p, .075 * e, mat('#ff7f9c', .6), (1.2, .2, .8), n.to_track_quat('-Y', 'Z').to_euler())

# ---- carte à gratter : la carte révélée (a), la pellicule métallisée (b), la pièce
GRATTER = {'coeur': ('#ff5f8f', ['#ffd9e8', '#ff9cc4'], '#c3c9d6', 'chat', 'coeur', ['#ff4f7f', '#ffffff', '#ff86b0']), 'ocean': ('#2f9be8', ['#a8f0ff', '#3fb4ee'], '#68cbe4', 'pieuvre', 'bulle', ['#ffffff', '#d4f8ff', '#ffe14d']),
    'espace': ('#5a3fd0', ['#3a2a9c', '#7a4dd8'], '#9c8ce6', 'axolotl', 'etoile', ['#ffe14d', '#ffffff', '#ff9cc4']), 'gourmand': ('#ff9a2e', ['#fff0b8', '#ffc95a'], '#eebb45', 'toast', 'fleur', ['#ff6f8f', '#ffffff', '#6fd04a'])}
def forme(q, r): return {'coeur': coeur(r), 'etoile': etoile(r, .5), 'fleur': fleur(r), 'bulle': [(r * .8 * math.cos(t), r * .8 * math.sin(t)) for t in np.linspace(0, TAU, 40, endpoint=False)]}[q]
def carte_(nom, etat):
    c, fond, pel, perso, q, cs = GRATTER[nom]; cadre_f(c); [plaque(forme('etoile' if q == 'bulle' else q, .075), .05, laque('#ffffff'), (s * .95, -.18, t * .95), (0, s * t * .4, 0), .012) for s in (-1, 1) for t in (-1, 1)]
    if etat == 'a':
        panneau(.9, .9, .03, fond, .15); random.seed(3)
        for k in range(26):
            a = k * 2.39996; r = .3 + .62 * math.sqrt(k / 26); x, z = r * 1.12 * math.cos(a), r * 1.12 * math.sin(a)
            if max(abs(x), abs(z)) < .78 and math.hypot(x, z * 1.1) > .56: plaque(forme(q, random.uniform(.05, .1)), .03, laque(cs[k % 3]), (x, .0, z), (0, random.uniform(-.5, .5), 0), .008)
        at.groupe(lambda: getattr(sq, perso)('calme'), (0, -.16, -.02), .48 if perso == 'axolotl' else .56)
    else: pellicule(nom)
def pellicule(nom, coupe=None, n=360, pel=None):
    q = GRATTER[nom][4]; pel = pel or GRATTER[nom][2]; g = np.linspace(-.9, .9, n); X, Y = np.meshgrid(g, g); d = .87 - np.maximum(abs(X), abs(Y)); u = (X + Y) * 7; t = .5 + .5 * np.sin(u) * .6 + .1 * bruit(n, 1, 9, 4, 2); b = np.array(lin(pel)[:3]); col = b * (.95 + .55 * np.clip(t, 0, 1))[..., None]
    if coupe is not None: d = np.minimum(d, coupe(X, Y))
    o = champ(.012 * np.sin(u), np.clip(col, 0, 1), d, .9, mat('#ffffff', .3, metal=.45, coat=.7, attr='Col')); o.rotation_euler = (PI / 2, 0, 0); o.location = (0, -.03, 0)
    m = mat('#ffffff', .3, metal=.25, coat=.8); [plaque(forme('etoile' if q == 'bulle' else q, .085), .02, m, (x, -.05, z), (0, .3 * (-1) ** (i + j), 0), .008) for i in range(5) for j in range(5) for x, z in [((i - 2) * .36 + (j % 2) * .16 - .08, (j - 2) * .35)] if max(abs(x), abs(z)) < .8 and (coupe is None or coupe(x, z) > .1)]
def gratter(d, nom):
    for e in 'ab': vider(); carte_(nom, e); face(0); rendre(f'{d}/gratter/{nom}-{e}.webp', 1100, spp=50)
def piece_(): j = mat('#ffc62e', .2, metal=.55, coat=1); cyl(0, 0, 0, .95, .2, j, rot=(PI / 2, 0, 0), bev=.06); tore(0, -.1, 0, .82, .06, mat('#ffdc6a', .18, metal=.5, coat=1), rot=(PI / 2, 0, 0)); o = cyl(0, -.08, 0, .74, .08, j, rot=(PI / 2, 0, 0), bev=.03); mine(o, .08, 1.9, .2, .29)
def piece(d, _): vider(); piece_(); tourner(.35); face(6); rendre(f'{d}/gratter/piece.webp', 380, spp=48)

# ---- gazon : herbe haute (a), herbe tondue avec un dessin (b), tondeuse vue de dessus
GAZON = {'prairie': (['#4fb52f', '#76d23f', '#a4e855'], ['#62c43e', '#93e05c'], '#c98a4a', 'coeur'), 'fleurs': (['#35b06a', '#5ccf86', '#8ae8a6'], ['#4cc47c', '#86e6a8'], '#ff9cc4', 'fleur'), 'automne': (['#e0692a', '#f39a35', '#ffcb52'], ['#f0a040', '#ffd06a'], '#8f5a34', 'etoile'), 'lune': (['#4a3fc0', '#6a62ee', '#9a8bff'], ['#5a55d8', '#8f86ff'], '#2a2170', 'patte')}
def herbe(n, h, pench, large, couleur, graine, coupe=None):             # n brins en un seul maillage ; couleur(x, y, hasard) → (n, 3) linéaire
    r = np.random.default_rng(graine); x, y = r.uniform(-.915, .915, n), r.uniform(-.915, .915, n)
    if coupe is not None: k = coupe(x, y); x, y = x[k], y[k]; n = len(x)
    a = r.uniform(0, TAU, n); H = h * r.uniform(.65, 1.15, n); L = pench * r.uniform(.4, 1.2, n); w = large * r.uniform(.7, 1.3, n); px, py = -np.sin(a) * w, np.cos(a) * w; V = np.zeros((n, 5, 3)); V[:, 0] = np.stack([x - px, y - py, 0 * x], 1); V[:, 1] = np.stack([x + px, y + py, 0 * x], 1)
    mx, my = x + np.cos(a) * L * .4, y + np.sin(a) * L * .4; V[:, 2] = np.stack([mx + px * .8, my + py * .8, H * .65], 1); V[:, 3] = np.stack([mx - px * .8, my - py * .8, H * .65], 1); V[:, 4] = np.stack([x + np.cos(a) * L, y + np.sin(a) * L, H], 1)
    i = np.arange(n)[:, None] * 5; f = np.concatenate([i + [0, 1, 2], i + [0, 2, 3], i + [3, 2, 4]], 1).reshape(-1, 3); me = bpy.data.meshes.new('h'); me.vertices.add(n * 5); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 3, dtype=np.int32)); me.update()
    c = couleur(x, y, r.random(n)); C = np.ones((n, 5, 4), np.float32); C[:, :, :3] = c[:, None] * np.array([.42, .42, .85, .85, 1.12])[None, :, None]; me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.clip(C, 0, 1).ravel()); me.materials.append(mat('#ffffff', .6, coat=.1, attr='Col', emi=.12)); return relier(bpy.data.objects.new('h', me))
def motif_g(q, X, Y):
    X, Y = np.atleast_2d(X), np.atleast_2d(Y)
    if q == 'patte': d = np.maximum.reduce([.34 - np.hypot(X, (Y + .2) * 1.15)] + [.15 - np.hypot(X - a, Y - b) for a, b in ((-.42, .12), (-.16, .38), (.16, .38), (.42, .12))]); return d.ravel() > 0
    return dist_poly(X, Y, {'coeur': coeur(.62), 'fleur': [((.36 + .32 * abs(math.cos(3 * t))) * math.sin(t), (.36 + .32 * abs(math.cos(3 * t))) * math.cos(t)) for t in np.linspace(0, TAU, 144, endpoint=False)], 'etoile': etoile(.7, .5)}[q]).ravel() > 0
def gazon_(nom, etat, coupe=None):
    haut, bas, bois, q = GAZON[nom]; sol = mat(haut[0], .95, coat=0); bloc(0, 0, -.12, 2.12, 2.12, .2, laque(bois), .1, seg=8); bloc(0, 0, -.06, 1.86, 1.86, .12, sol, .08)
    def tapis(k, H, n):
        o = cadre_f(bois, .915, 0, .26, .1); o.rotation_euler = (-PI / 2, 0, 0); o.location = (0, 0, .04)
        cb = [lin(c)[:3] for c in bas]; ch = np.array([lin(c)[:3] for c in haut])
        def cb_(x, y, r): m = motif_g(q, x, y); s = (np.floor((x + 1) / .183).astype(int) % 2) == 0; t = np.where(m, 1.0, np.where(s, .30, .0)) + r * .14; return np.array(cb[0]) * (.86 - .0 * t)[:, None] + (np.array(cb[1]) * 1.12 - np.array(cb[0]) * .86) * np.clip(t, 0, 1)[:, None]
        return cb_, lambda x, y, r: ch[np.minimum((r * 3).astype(int), 2)]
    cb_, ch_ = tapis(0, 0, 0); f1 = None if coupe is None else (lambda x, y: ~coupe(x, y))
    if etat == 'b' or coupe is not None: herbe(60000, .05, .03, .0085, cb_, 5, f1)
    if etat == 'a': herbe(26000, .25, .15, .012, ch_, 6, coupe); fleurettes(nom, coupe)
    for s in (-1, 1):
        for t in (-1, 1): plaque(fleur(.105), .05, laque('#ffffff' if nom != 'lune' else '#ffe14d'), (s * .98, t * .98, .19), A_PLAT, .015); bille(s * .98, t * .98, .22, .038, laque('#ffd21f' if nom != 'lune' else '#ffffff'))
def fleurettes(nom, coupe):
    random.seed(8); cs = {'prairie': ['#ffffff', '#ffe14d'], 'fleurs': ['#ff7fb4', '#ffffff', '#ffd23a', '#c79bff'], 'automne': ['#ff5a3a', '#ffe08a'], 'lune': ['#7ff0ff', '#ffe14d']}[nom]
    for k in range(70 if nom == 'fleurs' else 26):
        x, y = random.uniform(-.84, .84), random.uniform(-.84, .84)
        if coupe is not None and not coupe(np.array([x]), np.array([y]))[0]: continue
        c = cs[k % len(cs)]; plaque(etoile(.055, .5) if nom in ('lune', 'automne') else fleur(.06), .02, mat(c, .4, emi=.35 if nom == 'lune' else .05), (x, y, .25), (-PI / 2 + random.uniform(-.3, .3), 0, random.uniform(0, 3)), .006); nom in ('lune', 'automne') or bille(x, y, .265, .018, laque('#ffb81f'))
def gazon(d, nom):
    for e in 'ab': vider(); gazon_(nom, e); dessus(); rendre(f'{d}/gazon/{nom}-{e}.webp', 1100, spp=46)
def tondeuse_():                                                       # dessinée debout, l'avant en haut
    r, w, n = laque('#ff4f5f'), laque('#ffffff'), mat('#3a2f4a', .6); [(cyl(s * .60, .05, z, .2, .16, n, rot=(0, PI / 2, 0), bev=.05), cyl(s * .69, .05, z, .1, .04, laque('#ffd21f'), rot=(0, PI / 2, 0))) for s in (-1, 1) for z in (.62, -.32)]
    bloc(0, 0, .16, 1.08, .5, 1.3, r, .24, seg=10); o = bloc(0, -.26, .28, .86, .3, .82, w, .2, seg=10); mine(o, .32, 1.3, .17, .25); bloc(0, -.2, -.36, .66, .22, .2, laque('#ffd21f'), .08); cyl(0, -.34, -.36, .1, .1, n, rot=(PI / 2, 0, 0))
    m = mat('#dfe6f2', .2, metal=.7, coat=1); fil([(-.36, -.02, -.42), (-.36, -.1, -.86), (0, -.12, -.93), (.36, -.1, -.86), (.36, -.02, -.42)], .045, m); fil([(-.2, -.13, -.925), (0, -.13, -.935), (.2, -.13, -.925)], .07, n)
def tondeuse(d, _): vider(); tondeuse_(); face(0, 2.3); rendre(f'{d}/gazon/tondeuse.webp', 460, spp=50)

# ---- perceuse : la planche vue à 42°, les vis (tête et tige en six positions), la perceuse
VIS = {'bois': ('#e0a060', '#b87640', '#ff5f6e'), 'robot': ('#8fb4d8', '#5f86b4', '#ffc21f'), 'bonbon': ('#ff9cc8', '#ff6fa8', '#35c9f0'), 'nuit': ('#6a55e0', '#4a35b8', '#ffe14d')}; P_VIS = 42; S42 = math.sin(math.radians(P_VIS))
TROUS_V = [(.16, .25), (.387, .25), (.613, .25), (.84, .25), (.12, .52), (.88, .52), (.16, .80), (.387, .80), (.613, .80), (.84, .80)]
def sol_v(u, v): return (u - .5) * O, (.5 - v) * O / S42
def planche_(nom):
    c, a, _ = VIS[nom]; m = mat(c, .45, coat=.5); bloc(0, .06, -.15, 2.12, 2.72, .3, laque(a), .2, seg=10); bloc(0, .06, -.03, 1.98, 2.58, .1, m, .16, seg=10)
    if nom == 'bois': [bloc(0, y, .022, 1.86, .018, .012, mat('#b4713a', .9, coat=0), .004) for y in (-.68, .0, .68) if abs(y) > .1]; [fil([(x, y, .02), (x + .16, y + .03, .022), (x + .34, y, .02)], .008, mat('#c4854a', .9, coat=0)) for x, y in ((-.62, 1.08), (.1, 1.12), (.42, .4), (-.72, .34), (-.4, -.42), (.3, -.5), (-.2, -1.18), (.5, -1.2))]
    elif nom == 'robot': cyl(0, 0, .03, .60, .06, laque('#dff0ff'), bev=.03); [bloc(s * .72, y, .03, .22, .05, .04, laque(q), .02) for s in (-1, 1) for y, q in ((.47, '#ff5f7e'), (.36, '#ffd21f'), (-.36, '#4fd08a'), (-.47, '#3fb0ff'))]
    elif nom == 'bonbon': random.seed(5); [bloc(x, y, .03, .13, .045, .045, laque(q), .02, (0, 0, random.uniform(0, 3))) for k in range(70) for x, y, q in [(random.uniform(-.88, .88), random.uniform(-1.24, 1.24), ['#ffffff', '#ffe14d', '#7fe0f4', '#b48bff'][k % 4])] if math.hypot(x, y) > .56 and all(math.hypot(x - p, y - r) > .22 for p, r in (sol_v(*t) for t in TROUS_V))]
    else: random.seed(9); [plaque(etoile(random.uniform(.04, .08), .5), .03, mat('#ffe14d' if k % 2 else '#ffffff', .4, emi=.3), (x, y, .03), (-PI / 2, 0, random.uniform(0, 2)), .008) for k in range(44) for x, y in [(random.uniform(-.88, .88), random.uniform(-1.24, 1.24))] if math.hypot(x, y) > .6 and all(math.hypot(x - p, y - r) > .23 for p, r in (sol_v(*t) for t in TROUS_V))]
    n = mat('#3a2340', .12, coat=1); w = mat('#ffffff', .3, emi=.6); [(bille(s * .25, .02, .06, .125, n, (1, 1.45, .4)), bille(s * .25 - .04, .11, .115, .042, w, (1, 1.4, .4)), bille(s * .25 + .035, -.06, .11, .02, w, (1, 1.4, .4)), bille(s * .46, -.2, .055, .1, mat('#ff7f9c', .6), (1.25, 1.1, .2))) for s in (-1, 1)]; fil([(-.1, -.2, .065), (0, -.31, .065), (.1, -.2, .065)], .025, n)
    for u, v in TROUS_V: x, y = sol_v(u, v); tore(x, y, .02, .115, .028, laque(a), e=(1, 1, .7)); cyl(x, y, .021, .105, .012, mat('#3a1f2c', .9, coat=0), bev=.003)
def tete_v(c, a): m = laque(c); tour(0, 0, 0, [(0, 0), (.15, 0), (.2, .012), (.205, .05), (.17, .10), (.09, .125), (0, .13)], m); n = mat('#3a2340', .5); [bloc(0, 0, .118, .20, .05, .05, n, .008, (0, 0, a + q)) for q in (0, PI / 2)]; cyl(0, 0, .12, .035, .046, n, bev=.004)
def tige_v(a):
    m = mat('#dbe3f0', .22, metal=.75, coat=1); cyl(0, 0, -.27, .05, .54, m, .058, .01); tour(0, 0, 0, [(0, -.64), (.02, -.6), (.05, -.54)], m)
    for q in range(4): fil([((.066 if z > -.5 else .04) * math.cos(t), (.066 if z > -.5 else .04) * math.sin(t), z) for i in range(25) for z in [-.03 - i * .0225] for t in [a + q * PI / 2 - z * TAU / .42]], .013, m)
def vis(d, nom):
    vider(); planche_(nom); face(P_VIS); rendre(f'{d}/vis/{nom}.webp', 1100, spp=50)
    for k in range(6): vider(); tete_v(VIS[nom][2], k * PI / 12); face(P_VIS, .5); rendre(f'{d}/vis/{nom}-t{k}.webp', 210, spp=44)
def tiges(d, _):
    for k in range(6): vider(); tige_v(k * PI / 12); face(P_VIS, .8, (0, 0, -.3)); rendre(f'{d}/vis/tige-{k}.webp', 260, spp=44)
def perceuse_():                                                       # la pointe est en bas de l'image, au centre
    j, n, g = laque('#ffc21f'), mat('#3a2f4a', .5, coat=.4), mat('#dfe6f2', .18, metal=.8, coat=1); cyl(0, 0, -.78, .045, .42, g, bev=.01); cyl(0, 0, -.5, .13, .2, n, .19, .03); cyl(0, 0, -.32, .22, .2, g, .24, .04); cyl(0, 0, -.18, .27, .1, laque('#ff5f7e'), bev=.03)
    o = cyl(0, 0, .22, .34, .8, j, bev=.12); mine(o, .30, 1.05, .15, .235); cyl(0, 0, .66, .30, .16, laque('#ff5f7e'), bev=.05); bloc(.52, .02, .34, .62, .3, .3, j, .12, (0, -.18, 0), 8); bloc(.86, .02, .30, .3, .4, .52, n, .1, (0, -.18, 0), 8); bloc(.46, -.02, .16, .12, .12, .16, laque('#ff5f7e'), .04)
def perceuse(d, _): vider(); perceuse_(); face(4); rendre(f'{d}/vis/perceuse.webp', 620, spp=50)

# ---- poupées gigognes : cinq habits par modèle, moitié haute et moitié basse
GIGOGNE = {'poupee': [('#ff4f6d', '#ffd23a'), ('#ff8a2e', '#fff0c0'), ('#2fb88a', '#ffd9e8'), ('#3f9bff', '#fff3c0'), ('#a35cff', '#ffd0f0')], 'chat': [('#ff9a3f', '#fff2dc'), ('#7a86a8', '#f2f4ff'), ('#ffd9a8', '#ffffff'), ('#ff9cc4', '#fff0f6'), ('#fff6ea', '#ffd0dc')],
    'ours': [('#b87a4a', '#ffe2bc'), ('#5cc8f0', '#e6fbff'), ('#ff86b0', '#ffe9f2'), ('#8fd05a', '#f2ffdc'), ('#ffcf4a', '#fff8dc')], 'lapin': [('#c79bff', '#f6ecff'), ('#ffb3d1', '#fff2f8'), ('#8fe0cf', '#f0fffa'), ('#ffe08a', '#fffbe8'), ('#ffffff', '#ffd9e8')]}
Z_G = -.10; PROFIL = [(0, -1.0), (.50, -1.0), (.60, -.94), (.67, -.72), (.69, -.46), (.655, -.10), (.55, .16), (.49, .32), (.505, .48), (.50, .66), (.40, .84), (.22, .955), (0, .985)]
def r_prof(z): P = PROFIL[1:]; return float(np.interp(z, [p[1] for p in P], [p[0] for p in P]))
def tour_n(prof, m, v=96):                                             # profil lissé à la main : pas de subdivision, le bord reste net
    o = tour(0, 0, 0, prof, m, v); o.modifiers.clear(); return o
def lisser(P, n=40): z = np.array([p[1] for p in P]); r = np.array([p[0] for p in P]); t = np.r_[0, np.cumsum(np.hypot(np.diff(r), np.diff(z)))]; u = np.linspace(0, t[-1], n); K = np.array([1, 4, 6, 4, 1]) / 16; a, b = np.interp(u, t, r), np.interp(u, t, z); A = np.r_[[a[0]] * 2, a, [a[-1]] * 2]; B = np.r_[[b[0]] * 2, b, [b[-1]] * 2]; return list(zip(np.convolve(A, K, 'valid'), np.convolve(B, K, 'valid')))
def moitie(nom, k, h):
    c, a = GIGOGNE[nom][k]; m, w = laque(c), laque(a); ro = r_prof(Z_G)
    if h:
        P = [(r, z) for r, z in lisser(PROFIL, 90) if z > Z_G + .01]; P[-1] = (0, P[-1][1]); o = tour_n([(ro - .05, Z_G + .03), (ro - .03, Z_G), (ro + .004, Z_G + .012)] + P, m); tore(0, 0, Z_G + .05, ro - .012, .032, w)
        peau = mou('#ffe0c4' if nom == 'poupee' else a); f = bille(0, -.23, .56, .33, peau, (1.12, .92, .98)); mine(f, .57, .9, .16, .26, 'chat' if nom == 'chat' else 'sourire')
        if nom == 'poupee': ch = laque(['#6b3a2a', '#3a2340', '#b8622a', '#f0b23a', '#5a3a8c'][k]); [bille(s * .13, -.47, .80, .15, ch, (1.15, .5, .62), (0, s * .5, 0)) for s in (-1, 1)]; [bille(s * .1, -.52, .16, .1, w, (1.2, .5, .8), (0, s * .5, 0)) for s in (-1, 1)]; bille(0, -.56, .16, .055, w); plaque(fleur(.11), .05, w, (.30, -.38, .84), (-.3, .5, 0), .015)
        elif nom == 'chat': [(plaque([(-.17, 0), (0, .30), (.17, 0)], .16, m, (s * .30, 0, .80), (0, s * .32, 0), .05, 8), plaque([(-.08, .03), (0, .19), (.08, .03)], .17, mou('#ff9cc4'), (s * .30, -.015, .81), (0, s * .32, 0), .03, 6)) for s in (-1, 1)]
        elif nom == 'ours': [(bille(s * .36, 0, .86, .17, m, (1, .7, 1)), bille(s * .36, -.08, .86, .1, mou(a), (1, .6, 1))) for s in (-1, 1)]; bille(0, -.54, .555, .034, mat('#3a2340', .2, coat=1), (1.3, .7, .9))
        else: [(bille(s * .47, -.06, .60, .155, m, (.62, .6, 1.9), (0, -s * .42, 0)), bille(s * .49, -.13, .57, .1, mou('#ff9cc4'), (.55, .45, 1.9), (0, -s * .42, 0))) for s in (-1, 1)]
        bille(0, 0, .985, .03, m)
    else:
        P = [(r, z) for r, z in lisser(PROFIL, 90) if z < Z_G - .01]; P[0] = (0, -1.0); o = tour_n(P + [(ro, Z_G - .006), (ro - .03, Z_G + .004), (ro - .06, Z_G - .03), (ro - .07, -.4), (0, -.42)], m); tore(0, 0, Z_G - .045, ro + .002, .03, w); bille(0, -.33, -.52, .36, mou(a), (1.05, .98, 1.02)); q = [coeur(.15), etoile(.17, .5), fleur(.16), coeur(.15), etoile(.17, .5)][k]; plaque(q, .06, m if (nom, k) not in (('lapin', 4), ('chat', 4)) else laque('#ff86b0'), (0, -.69, -.50), (-.06, 0, 0), .02)
        for s in (-1, 1): p, n = sur_face(o, s * .5, -.42); bille(p.x, p.y - .02, p.z, .13, mou('#ffe0c4') if nom == 'poupee' else m, (.8, .7, 1.15), (0, s * .5, 0))
def gigogne(d, nom):
    for k in range(5):
        for h in (1, 0): vider(); moitie(nom, k, h); face(9); rendre(f"{d}/gigogne/{nom}-{k}{'bh'[h]}.webp", [900, 780, 640, 520, 420][k], spp=48)

# ---- feux d'artifice : quatre nuits et cinq fusées
CIEL = {'ville': ['#1a1050', '#3a2390', '#8a4fc0'], 'lac': ['#0c1a4a', '#1f3f8c', '#5a7fd0'], 'neige': ['#141a52', '#33459c', '#8fa4e6'], 'lanternes': ['#1c0f3c', '#4a2068', '#c05a6a']}
def fenetre(c): return mat(c, .4, emi=1.1)
def nuit_(nom):
    panneau(.98, .98, .5, CIEL[nom], .55); cadre_f({'ville': '#ff6fae', 'lac': '#3fb0ee', 'neige': '#ff5f6e', 'lanternes': '#ffb52e'}[nom], .955, -.3, .16, .12, 1.06, .2); random.seed(11); j = fenetre('#ffd76a')
    for k in range(46): x, z = random.uniform(-.92, .92), random.uniform(-.1, .93); bille(x, .45, z, random.choice([.007, .010, .014]), mat('#ffffff', .4, emi=1.4))
    if nom == 'ville':
        for i in range(9):
            x = -.88 + i * .22; h = [.62, .84, .5, .74, .96, .58, .88, .66, .78][i]; bloc(x, .2 + .04 * (i % 2), -.95 + h / 2, .2, .2, h, mat(['#4a35a0', '#5f3fb8', '#38307e'][i % 3], .5), .03)
            for a in range(3):
                for b in range(int(h / .11) - 1): (i * 7 + a * 5 + b * 3) % 4 and bloc(x + (a - 1) * .055, .08, -.86 + b * .105, .032, .03, .05, fenetre(['#ffd76a', '#ffb0d8', '#8fe8ff'][(i + b) % 3]), .006)
    elif nom == 'lac':
        [bille(x, .34, -.55, r, mat(c, .8, coat=0), (1.4, .3, e)) for x, r, c, e in ((-.47, .35, '#24407e', 1.1), (.44, .38, '#1c346c', 1.15), (0, .4, '#2c4c90', .7))]; bloc(0, .05, -.80, 1.94, .5, .46, mat('#2f63b4', .12, coat=1), .01); [bloc(random.uniform(-.85, .85), -.21, -.62 - k * .03, random.uniform(.1, .3), .01, .008, mat('#a8d4ff', .4, emi=.5), .003) for k in range(9)]
        for x in (-.86, -.7, .74, .88): [cyl(x, -.12, -.56 + q * .10, .12 - q * .03, .16, mat('#1f6a5a', .7), .01, .01) for q in range(3)]
    elif nom == 'neige':
        b = mat('#eef4ff', .7, sss=.1); [bille(x, .3, -.80, r, b, (1.5, .5, .52)) for x, r in ((-.4, .38), (.38, .39), (0, .36))]; bloc(.42, .0, -.52, .36, .2, .26, mat('#8f5a3a', .7), .03); plaque([(-.27, 0), (0, .24), (.27, 0)], .3, b, (.42, -.02, -.41), bev=.04); bloc(.36, -.11, -.52, .08, .02, .09, j, .01); bloc(.50, -.11, -.55, .08, .02, .16, laque('#ff5f6e'), .01); bloc(.55, .02, -.24, .06, .08, .16, mat('#b8604a', .7), .01)
        for x, e in ((-.72, 1), (-.46, .75), (.82, .85)): [cyl(x, .0, -.60 + q * .13 * e, (.19 - q * .045) * e, .2 * e, mat('#2f8f6a', .7), .01, .01) for q in range(4)]; plaque(etoile(.06 * e, .5), .03, fenetre('#ffe14d'), (x, -.02, -.60 + .56 * e), bev=.008)
        for k in range(26): bille(random.uniform(-.92, .92), .1, random.uniform(-.4, .9), .011, mat('#ffffff', .4, emi=.7))
    else:
        for i, (x, c) in enumerate(((-.70, '#e8a43a'), (-.24, '#f0c05a'), (.24, '#e08a3a'), (.70, '#f0b84a'))): h = [.52, .62, .56, .5][i]; bloc(x, .15, -.95 + h / 2, .44, .3, h, mat(c, .7), .02); plaque([(-.30, 0), (-.2, .16), (.2, .16), (.30, 0)], .42, mat('#8a3a3a', .6), (x, .12, -.95 + h), bev=.03); [bloc(x + s * .11, -.01, -.95 + h * .62, .1, .03, .16, j, .015) for s in (-1, 1)]; bloc(x, -.01, -.78, .13, .03, .26, mat('#5a2f34', .7), .015)
        for r, (z0, y) in enumerate(((.02, -.05), (-.16, -.12))): fil([(x, y, z0 - .10 * math.cos(x * 1.6) + .06) for x in np.linspace(-.97, .97, 9)], .006, mat('#5a2f4a', .8)); [(bille(x, y, z0 - .10 * math.cos(x * 1.6) - .02, .068, mat(['#ff5a4a', '#ffc23a', '#ff8fc0', '#7fe06a', '#5fc8ff'][(i + r * 2) % 5], .4, emi=.75), (1, 1, .85)), cyl(x, y, z0 - .10 * math.cos(x * 1.6) - .085, .03, .02, laque('#ffd21f'), bev=.004)) for i, x in enumerate(np.linspace(-.8 + r * .1, .8 - r * .1, 7 - r))]
    l = mat('#fff3c4', .5, emi=.7); o = bille(-.62, .3, .62, .17, l); mine(o, .62, .45, .17, .27, x0=-.62); bloc(0, -.15, -.93, 1.96, .3, .1, mat({'ville': '#2c1f6a', 'lac': '#c98a4a', 'neige': '#ffffff', 'lanternes': '#7a3f3a'}[nom], .6), .02)
def artifice(d, nom): vider(); nuit_(nom); face(0); rendre(f'{d}/artifice/{nom}.webp', 1100, spp=54)
FUSEES = [('#ff4f7a', '#ffffff'), ('#ffc21f', '#ff6f4a'), ('#35c96a', '#ffe14d'), ('#3fa9ff', '#ffffff'), ('#b06bff', '#ffd0f0')]
def fusee_(k): c, a = FUSEES[k]; cyl(.0, .2, -.62, .045, .9, mat('#ffe0a8', .6), bev=.02); o = cyl(0, 0, .05, .40, 1.1, laque(c), bev=.06); [tore(0, 0, z, .40, .05, laque(a)) for z in (-.42, .52)]; cyl(0, 0, .78, .50, .5, laque(a), .03, .05); bille(0, 0, 1.0, .08, laque(c)); mine(o, .12, 1.2, .15, .25); [plaque([(0, 0), (s * .28, -.22), (s * .28, -.42), (0, -.3)], .08, laque(a), (s * .36, 0, -.18), bev=.03) for s in (-1, 1)]
def fusees(d, _):
    for k in range(5): vider(); fusee_(k); face(4, 2.3); rendre(f'{d}/artifice/fusee-{k}.webp', 300, spp=48)

TOUT = {**{n: (f, 0) for n, f in (('piece', piece), ('tondeuse', tondeuse), ('tiges', tiges), ('perceuse', perceuse), ('fusees', fusees))}, **{f'{j}-{n}': (f, n) for j, f, L in (('gratter', gratter, GRATTER), ('gazon', gazon, GAZON), ('vis', vis, VIS), ('gigogne', gigogne, GIGOGNE), ('artifice', artifice, CIEL)) for n in L}}
if __name__ == '__main__':
    for n in arguments()[1:] or TOUT: TOUT[n][0](arguments()[0], TOUT[n][1])
