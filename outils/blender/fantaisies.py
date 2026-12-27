# BÓP POP — tonte du mouton, cascade de billes, pendule de Newton, boule à neige, jardin zen, piñata.
# blender -b --factory-startup -P fantaisies.py -- <dossier rendus> [mouton-arc cascade-espace newton-chats neige-sapin zen-nuit pinata-lama …]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
from machines import face, O
from douceurs import dessus, cercle, gonflee, NOTES
from ateliers import groupe
import squishies as sq
uv = lambda u, v: ((u - .5) * O, (.5 - v) * O)                        # position dans l'image du jeu → monde vu de face
def tourner(a, axe='Y'):
    for o in bpy.data.objects: o.matrix_world = Matrix.Rotation(a, 4, axe) @ o.matrix_basis

# ---- mouton tondu, touffes de laine, tondeuse
LAINE = {'creme': ['#fffaf0', '#fff1dc', '#ffffff'], 'rose': ['#ffb3d1', '#ff9cc4', '#ffd0e2'], 'arc': ['#ff6b7f', '#ffab4a', '#ffe15a', '#74dd6c', '#5cc0ff', '#b48bff'], 'nuit': ['#5a4bb8', '#4a3da0', '#7565d8']}
PEAU = {'creme': ('#ffdcc4', '#b98468'), 'rose': ('#fff0ea', '#ffe3dc'), 'arc': ('#fff2e4', '#fff7ee'), 'nuit': ('#c9b8f0', '#8f7fe0')}
def mouton_(nom):
    p, t = PEAU[nom]; m = mou(p); h = mou(t); s = mat('#4a3448', .35, coat=.6); bille(0, .1, -.12, .70, m, (1.08, .8, .88))
    for x in (-1, 1):
        for y in (-.18, .3): cyl(x * .36, y, -.78, .1, .36, h, bev=.03); cyl(x * .36, y, -.94, .115, .12, s, bev=.04)
        bille(x * .46, -.46, .2, .17, h, (1.35, .5, .62), (0, x * .35, 0)); bille(x * .47, -.53, .19, .1, mou('#ff9db8'), (1.35, .4, .55), (0, x * .35, 0))
    o = bille(0, -.5, .12, .40, h, (1, .8, 1.02)); visage(o, .13, .85, .22, 'calme', c='#24142e')
def touffe_(c, g):
    rng = np.random.default_rng(g); m = mat(c, .85, coat=0, sss=.25); L = [bille(0, 0, 0, .52, None, (1, 1, .7))]
    for k in range(9): t = k * TAU / 9 + rng.uniform(-.15, .15); L.append(bille(.56 * math.cos(t), .56 * math.sin(t), rng.uniform(-.1, .1), rng.uniform(.24, .33), None))
    for k in range(5): t = k * TAU / 5 + rng.uniform(-.3, .3); L.append(bille(.27 * math.cos(t), .27 * math.sin(t), .34, rng.uniform(.18, .25), None))
    fondre(L, .035, 4, m)
    for k in range(3): t = rng.uniform(0, TAU) + k * 2.1; x, y = .3 * math.cos(t), .3 * math.sin(t); fil([(x + r * math.cos(a), y + r * math.sin(a), .56) for a, r in zip(np.linspace(0, 8, 14), np.linspace(.02, .15, 14))], .03, m)
def mouton(d, nom):
    vider(); mouton_(nom); face(6); rendre(f'{d}/mouton/{nom}.webp', 1000, spp=50); cs = LAINE[nom]
    for k in range(6): vider(); touffe_(cs[k % len(cs)], k + 2); dessus(1.9); rendre(f'{d}/mouton/{nom}-t{k}.webp', 200, spp=44)
def tondeuse(d, _):                                                  # la lame est en haut à gauche
    vider(); c = laque('#ff4f8d'); g = mat('#dfe6f2', .16, metal=.85, coat=1); bloc(0, 0, -.25, .56, .46, 1.35, c, .2, seg=8); bloc(0, -.02, .5, .74, .34, .22, laque('#ffd21f'), .07, seg=6); bloc(0, 0, .68, .78, .2, .2, g, .02)
    for k in range(9): plaque([(-.032, 0), (.032, 0), (.012, .2), (-.012, .2)], .1, g, ((k - 4) * .087, 0, .76), bev=.008)
    bloc(0, -.25, -.05, .2, .08, .34, laque('#ffffff'), .035, seg=5); plaque(coeur(.13), .06, laque('#ffffff'), (0, -.24, -.55), bev=.02); fil([(0, 0, -.9), (.05, 0, -1.2), (.3, 0, -1.35)], .055, mat('#4a3448', .4, coat=.4))
    tourner(-.78); face(0, 2.5, e=1.1); rendre(f'{d}/mouton/tondeuse.webp', 440, spp=50)

# ---- cascade : tableau à picots, huit cases de couleur (mêmes positions que fantaisies.js)
CASCADE = {'bonbon': ('#ffe3ee', '#ff5f9e', ['#ff4f7d', '#ffb81f', '#35b0ff', '#5fd04a']), 'espace': ('#2f2a78', '#8a6bff', ['#ffe14d', '#ff8fc8', '#7fe8ff']), 'foret': ('#d8f0b0', '#8a5a34', ['#ff4a4a', '#ff9a2e', '#ff6fa8'])}
def cascade_(nom):
    f, c, cs = CASCADE[nom]; bloc(0, .12, 0, 2.08, .12, 2.08, mat(f, .55, coat=.2), .055, seg=6); fil([(x, 0, z) for x, z in arrondi(2.05, 2.05, .16, 4)], .055, laque(c), True); random.seed(3)
    for k in range(26):                                              # décor très léger au fond
        x, z = random.uniform(-.92, .92), random.uniform(-.55, .95); m = mat({'bonbon': '#ffcade', 'espace': '#4d46a8', 'foret': '#bfe08a'}[nom], .6); plaque([etoile(.07, .5), coeur(.07), fleur(.07)][{'bonbon': 1, 'espace': 0, 'foret': 2}[nom]], .02, m, (x, .055 - .0012 * k, z), (0, random.uniform(-.5, .5), 0), .006)
    k = 0
    for j in range(7):
        for i in range(8 if j % 2 else 7):
            x, z = uv(.05 + .1125 * (i + .5 if j % 2 else i + 1), .215 + j * .08); m = laque(cs[k % len(cs)]); k += 1
            if nom == 'espace': cyl(x, .02, z, .034, .1, m, rot=(PI / 2, 0, 0), bev=.012); plaque(etoile(.052, .58), .05, m, (x, -.05, z), bev=.014)
            elif nom == 'foret': cyl(x, .02, z - .01, .02, .1, laque('#fff3e0'), rot=(PI / 2, 0, 0)); bille(x, -.05, z, .043, m, (1, .7, 1)); [bille(x + a, -.075, z + b, .009, laque('#ffffff'), (1, .5, 1)) for a, b in ((-.015, .012), (.017, .004), (-.002, -.02))]
            else: cyl(x, .02, z, .024, .1, laque('#ffffff'), rot=(PI / 2, 0, 0)); bille(x, -.05, z, .043, m)
    for k in range(8):
        x, z = uv(.05 + .1125 * (k + .5), .88); o = bloc(x, .03, z, .232, .1, .33, laque(NOTES[k]), .04, seg=6); visage(o, z + .02, .42, .15, 'calme', x0=x, joue=None)
        if k: x, z = uv(.05 + .1125 * k, .875); bloc(x, -.03, z, .026, .16, .35, laque('#ffffff'), .012)
def cascade(d, nom): vider(); cascade_(nom); face(0); rendre(f'{d}/cascade/{nom}.webp', 1100, spp=50)

# ---- pendule de Newton : cadre et cinq billes par modèle
NEWTON = {'perles': ('#8a5cff', '#ffd21f'), 'chats': ('#ff8fc0', '#ffffff'), 'planetes': ('#33307a', '#ffe14d'), 'fruits': ('#4fc06a', '#fff3d6')}
def cadre_newton(nom):
    c, a = NEWTON[nom]; z = uv(0, .145)[1]; bloc(0, 0, -.88, 1.86, .9, .2, laque(c), .09, seg=8); bloc(0, 0, -.765, 1.6, .68, .05, laque(a), .02)
    r = .18; C = [(-.84 + r - r * math.cos(t), 0, z - r + r * math.sin(t)) for t in np.linspace(0, PI / 2, 7)]; V = [(-.84, 0, q) for q in np.linspace(-.8, z - r - .05, 9)]; H = [(x, 0, z) for x in np.linspace(-.84 + r + .05, .84 - r - .05, 9)]; fil(V + C + H + [(-x, y, q) for x, y, q in (V + C)[::-1]], .05, mat('#e6ebf5', .15, metal=.8, coat=1))
    [bille((i - 2) * .12 * O, 0, z, .034, laque(a)) for i in range(5)]; [plaque(coeur(.075) if nom != 'planetes' else etoile(.085, .5), .04, laque(a), (x, -.46, -.89), bev=.012) for x in (-.6, -.3, 0, .3, .6)]
def bille_newton(nom, k):                                            # rayon .8 dans une image de 2,4
    g = mat('#e6ebf5', .18, metal=.8, coat=1); tore(0, 0, .84, .08, .028, g, (PI / 2, 0, 0))
    if nom == 'perles': o = bille(0, 0, 0, .8, mat(['#ff4d6d', '#ffa92e', '#4fd07a', '#35a8ff', '#a35cff'][k], .14, metal=.35, coat=1)); visage(o, .02, 1.15, .28, 'calme')
    elif nom == 'chats':
        c = ['#ffb04a', '#8f8aa8', '#fff3e0', '#5a4a5e', '#ff9cc0'][k]; m = mat(c, .3, coat=.6, sss=.1); o = bille(0, 0, 0, .8, m); [plaque([(-.25, 0), (0, .4), (.25, 0)], .26, m, (s * .48, .02, .55), (0, s * .5, 0), .09, 8) for s in (-1, 1)]; visage(o, .0, 1.25, .3, 'calme', bouche='chat', c='#3a2340' if k != 3 else '#1a0e20')
    elif nom == 'planetes':
        n = 220; cs = [['#ff8a4a', '#d8502e', '#ffc08a'], ['#ffe08a', '#e8a84a', '#fff0c8'], ['#2f8fe8', '#3fb85a', '#5fc8ff'], ['#c98aff', '#8a5cff', '#ffc0f0'], ['#5fe0d0', '#2fa8c8', '#c8fff4']][k]; o = bille(0, 0, 0, .8, None); b = bruit(256, 1, 2.2, k + 5, 3); a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3) / .8
        i = np.clip(((v[:, 0] + 1) * 127).astype(int), 0, 255); j = np.clip(((v[:, 2] + 1) * 127).astype(int), 0, 255); t = .5 + .5 * b[j, i] if k in (0, 2) else .5 + .5 * np.sin(v[:, 2] * 9 + 1.6 * b[j, i]); C = np.ones((len(v), 4), np.float32); C[:, :3] = degrade(np.clip(t, 0, 1)[:, None], cs)[:, 0]; a.data.foreach_set('color', C.ravel()); pose(o, mat('#ffffff', .3, coat=.6, attr='Col')); visage(o, .0, 1.15, .28, 'calme')
    else:
        c = ['#ff3b4e', '#ff9a1f', '#8fd63f', '#ffd21f', '#5a6cf0'][k]; o = bille(0, 0, 0, .8, mat(c, .22, coat=.8, sss=.12), (1, 1, .98)); visage(o, -.02, 1.15, .28, 'calme'); cyl(0, 0, .8, .04, .16, laque('#7a4a2a'), bev=.02); [bille(s * .19, 0, .82, .17, laque('#3fae4b'), (1.2, .5, .4), (0, s * -.35, 0)) for s in (-1, 1)]
def newton(d, nom):
    vider(); cadre_newton(nom); face(6); rendre(f'{d}/newton/{nom}.webp', 1000, spp=50)
    for k in range(5): vider(); bille_newton(nom, k); face(4, 2.4); rendre(f'{d}/newton/{nom}-{k}.webp', 300, spp=50)

# ---- boule à neige : socle et décor, verre par-dessus, flocons
NEIGE = {'chat': ('#ff6f91', ['#bfe8ff', '#6fb4f5']), 'sapin': ('#d8364a', ['#4a5bc0', '#1f2a78']), 'maison': ('#8a5cff', ['#ffd0e6', '#b48bff']), 'ocean': ('#ffb81f', ['#8ff0f0', '#1f8fd0'])}
def sapin_(x, y, z, e, deco=False):
    v = mat('#2f9f5a', .6, sss=.1); b = mat('#ffffff', .6, sss=.2); cyl(x, y, z + .08 * e, .07 * e, .2 * e, laque('#8a5a34'))
    for k, (r, h) in enumerate(((.42, .32), (.33, .6), (.22, .86))): cyl(x, y, z + h * e, r * e, .42 * e, v, .03 * e, .03 * e); tore(x, y, z + (h - .19) * e, r * .93 * e, .035 * e, b)
    if deco:
        for k in range(16): t = k * 2.4; i = k % 3; r, h = ((.36, .22), (.28, .5), (.19, .77))[i]; bille(x + r * e * math.cos(t), y + r * e * math.sin(t), z + h * e, .045 * e, mat(['#ff4f6d', '#ffd21f', '#5fc8ff', '#ff8fc8'][k % 4], .1, coat=1, emi=.25))
        plaque(etoile(.15 * e, .5), .07 * e, mat('#ffe14d', .2, emi=.7, coat=1), (x, y, z + 1.14 * e), bev=.02 * e)
def scene_neige(nom):
    s, cs = NEIGE[nom]; m = laque(s); a = laque('#ffe9ae'); tour(0, 0, -.98, [(0, 0), (.80, 0), (.84, .04), (.82, .14), (.70, .24), (.62, .40), (.60, .46)], m, 96); tore(0, 0, -.50, .60, .045, a); tore(0, 0, -.94, .83, .04, a); [plaque(etoile(.09, .5), .04, a, (.76 * math.sin(t), -.76 * math.cos(t), -.78), (0, 0, t), .012) for t in (-.7, -.35, 0, .35, .7)]
    n = 260; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); D = .80 - np.hypot(X, Y); o = champ(np.zeros((n, n)), degrade(np.clip(.5 - .55 * Y, 0, 1), cs[::-1]), D, 1, mat('#ffffff', .9, coat=0, emi=.35, attr='Col')); o.rotation_euler = (PI / 2, 0, 0); o.location = (0, .7, .2)
    if nom == 'ocean':
        bille(0, 0, -.44, .66, mat('#ffe0a0', .8), (1, .8, .42)); groupe(lambda: sq.pieuvre('calme'), (0, -.1, .06), .38); [fil([(x, .1, -.3), (x + .05, .1, -.05), (x - .04, .1, .16), (x + .05, .1, .38 * e)], .04, mat(c, .4, coat=.4), rayons=[1.2, 1, .8, .4]) for x, e, c in ((-.52, 1, '#3fc07a'), (-.42, .3, '#5fe08a'), (.5, .8, '#ff6f91'), (.42, .1, '#ff9ab0'))]; plaque(etoile(.11, .55), .06, laque('#ff8a2e'), (.3, -.45, -.24), (-.8, .3, 0), .03)
    else:
        bille(0, 0, -.44, .66, mat('#ffffff', .7, sss=.2), (1, .8, .42)); bille(-.35, .25, -.34, .3, mat('#ffffff', .7, sss=.2), (1.1, .8, .7)); bille(.4, .25, -.34, .28, mat('#ffffff', .7, sss=.2), (1.1, .8, .6))
        if nom == 'chat': groupe(lambda: sq.chat('calme'), (.02, -.12, .07), .34); sapin_(-.48, .2, -.2, .52); sapin_(.5, .25, -.2, .44)
        elif nom == 'sapin': sapin_(0, 0, -.2, .82, True); [(bloc(x, -.3, -.13, w, w, w, laque(c), .02), bloc(x, -.3, -.13, w * 1.03, w * .25, w * 1.03, a, .01), bloc(x, -.3, -.13, w * .25, w * 1.03, w * 1.03, a, .01)) for x, w, c in ((-.42, .17, '#ff4f8d'), (.4, .2, '#35b0ff'), (-.24, .11, '#ffb81f'))]
        else:
            c = laque('#fff0d8'); bloc(.02, 0, .02, .56, .4, .42, c, .03); t = laque('#ff5f7e'); plaque([(-.4, 0), (0, .36), (.4, 0)], .54, t, (.02, 0, .2), bev=.03); plaque([(-.42, .03), (0, .40), (.42, .03), (.30, .05), (0, .32), (-.30, .05)], .56, mat('#ffffff', .6, sss=.2), (.02, 0, .22), bev=.015); bloc(.2, .1, .46, .1, .1, .22, t, .015)
            j = mat('#ffd84a', .3, emi=1.1); [bloc(x + .02, -.2, .08, .12, .03, .14, j, .02) for x in (-.17, .17)]; bloc(.02, -.2, -.06, .13, .04, .25, laque('#8a5a34'), .03); plaque(coeur(.05), .04, laque('#ff5f9e'), (.02, -.24, .02), bev=.01); sapin_(-.5, .15, -.22, .5); bille(.48, -.2, -.14, .12, mat('#ffffff', .6, sss=.2)); q = bille(.48, -.2, .02, .09, mat('#ffffff', .6, sss=.2)); visage(q, .02, .3, .12, 'calme', x0=.48)
def verre_neige():
    bille(0, 0, .2, .82, mat('#eaf8ff', .03, coat=1, alpha=.12)); w = mat('#ffffff', .1, coat=0, alpha=.55, emi=.9)
    for a0, a1, r, e in ((1.9, 2.75, .68, .045), (2.95, 3.15, .68, .04), (-.95, -.45, .70, .02)): fil([(r * math.cos(t), -.5, .2 + r * math.sin(t)) for t in np.linspace(a0, a1, 6)], e, w, rayons=[.3, .9, 1, 1, .9, .3])
    tore(0, 0, .2, .80, .018, mat('#ffffff', .1, coat=1, alpha=.55), (PI / 2, 0, 0))
def neige(d, nom): vider(); scene_neige(nom); face(3); rendre(f'{d}/neige/{nom}.webp', 1000, spp=56)
def verre(d, _): vider(); verre_neige(); face(3); rendre(f'{d}/neige/verre.webp', 1000, spp=50)
def flocons(d, _):
    for k in range(3):
        vider(); m = mat('#ffffff', .6, sss=.2, emi=.25)
        if k == 0: bille(0, 0, 0, .8, m)
        elif k == 1: [fil([(-.85 * math.cos(t), -.85 * math.sin(t), 0), (0, 0, 0), (.85 * math.cos(t), .85 * math.sin(t), 0)], .13, m) for t in (0, PI / 3, 2 * PI / 3)]
        else: fondre([bille(0, 0, 0, .5, None)] + [bille(.42 * math.cos(t), .42 * math.sin(t), 0, .3, None) for t in (.3, 1.7, 2.9, 4.3, 5.4)], .05, 4, m)
        dessus(2.0); rendre(f'{d}/neige/flocon-{k}.webp', 64, spp=40)
        vider(); m = mat(['#ffe14d', '#ff9ad0', '#ffffff'][k], .15, metal=.3, coat=1, emi=.3); plaque([etoile(.9, .5), coeur(.8), etoile(.95, .35, 4)][k], .2, m, rot=A_PLAT, bev=.06); dessus(2.0); rendre(f'{d}/neige/paillette-{k}.webp', 64, spp=40)

# ---- jardin zen : plateau de sable, pierres souriantes, râteau
ZEN = {'blanc': (['#e9d9bd', '#f8edd8'], '#a8683a'), 'sakura': (['#ffb9cc', '#ffd6e0'], '#fff3e6'), 'lagon': (['#7fd6dc', '#b0ecec'], '#e8b070'), 'nuit': (['#5a4db0', '#7667cc'], '#2f2650')}
def plateau(nom):
    s, b = ZEN[nom]; m = mat(b, .4, coat=.6); n = 640; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); D = .97 - np.maximum(abs(X), abs(Y)); champ(.012 * bruit(n, 1, 3, 4, 2) + .006 * bruit(n, 1, 90, 7, 1), degrade(.5 + .5 * bruit(n, 1, 110, 5, 1), s), D, 1, mat('#ffffff', .85, coat=0, attr='Col'))
    for k in range(4): a = k * PI / 2; bloc(-.985 * math.sin(a), .985 * math.cos(a), .06, 2.13, .17, .22, m, .06, (0, 0, a), 6)
    [cyl(x * .985, y * .985, .16, .07, .06, laque('#ffd21f' if nom != 'sakura' else '#ff7fa8'), bev=.02) for x in (-1, 1) for y in (-1, 1)]; random.seed(5)
    for x, y in ((-.62, .985), (.985, -.55), (.3, -.985)):           # petits décors posés sur le cadre
        for q in range(3):
            u, v, r = x + random.uniform(-.09, .09) * (abs(y) > .9), y + random.uniform(-.09, .09) * (abs(x) > .9), random.uniform(0, 6)
            if nom == 'sakura': plaque(fleur(.075), .02, laque(['#ff9cc0', '#ffc4d8', '#ff7fa8'][q]), (u, v, .185 + .01 * q), (-PI / 2, 0, r), .006); bille(u, v, .2 + .01 * q, .018, laque('#ffe14d'))
            elif nom == 'lagon': plaque(etoile(.075, .55), .035, laque(['#ff8a5a', '#fff3d6', '#ff6f91'][q]), (u, v, .19 + .01 * q), (-PI / 2, 0, r), .015)
            elif nom == 'nuit': plaque(etoile(.07, .5), .03, mat('#ffe27a', .2, emi=.4, coat=1), (u, v, .19 + .01 * q), (-PI / 2, 0, r), .012)
            else: bille(u, v, .18, .07, mat(['#6fae4a', '#8fc85a', '#5a9a40'][q], .9), (1, 1, .55))
def zen(d, nom): vider(); plateau(nom); dessus(); rendre(f'{d}/zen/{nom}.webp', 1100, spp=50)
def pierre_(k):
    c, e = [('#9aa3b8', (1.12, .95, .78)), ('#e8d8c8', (1, .95, .82)), ('#7f8798', (1.2, .95, .7)), ('#c8b0d8', (1.02, .95, .86))][k]; o = bille(0, 0, 0, .85, mat(c, .45, coat=.35), e); t = o.data; b = bruit(128, 1, 2, k + 1, 2)
    for v in t.vertices: x, y, z = v.co; f = 1 + .035 * b[int((z / .85 + 1) * 63), int((x / .85 + 1) * 63)]; v.co = (x * f, y * f, z * f)
    visage(o, -.02, 1.1, .27, 'calme', bouche=['sourire', 'chat', 'sourire', 'o'][k])
    if k in (0, 2): [bille(x, -.3, .85 * e[2] - .02, .13, mat('#7fc05a', .9), (1.2, 1, .45)) for x in (-.12, .1)]; [bille(x, -.42, .85 * e[2] + .04, .035, laque('#ff8fc0')) for x in (-.12, .12)]
def pierres(d, _):
    for k in range(4): vider(); pierre_(k); face(22, 2.35); rendre(f'{d}/zen/pierre-{k}.webp', 360, spp=50)
def rateau_():                                                       # vu de dessus : la tête est au centre, le manche part vers le bas de l'image
    b = mat('#e0a85a', .4, coat=.6); n = laque('#ff5f7e'); bloc(0, 0, .1, .36, .07, .07, b, .025); [cyl((k - 2.5) * .0525, .0, .04, .012, .1, b, .006, .003) for k in range(6)]; cyl(0, -.5, .16, .036, 1.0, b, rot=(PI / 2, 0, 0), bev=.01); [cyl(0, y, .16, .041, .035, n, rot=(PI / 2, 0, 0), bev=.008) for y in (-.12, -.85, -.92)]; bille(0, -1.0, .16, .055, n)
def rateau(d, _): vider(); rateau_(); dessus(2.2); rendre(f'{d}/zen/rateau.webp', 640, spp=44)

# ---- piñatas : papier à franges en rangées, bonbons, bâton
PINATA = {'lama': ['#ff4f8d', '#ffb81f', '#35c9e8', '#fff3d6', '#8a5cff'], 'etoile': ['#ffd21f', '#ff7a2e', '#ff4f8d', '#ffd21f', '#35b0ff'], 'licorne': ['#ffffff', '#ffe3f2', '#ffffff', '#ffd0e8'], 'cactus': ['#3fb85a', '#5fd06a', '#2f9f55', '#8fe07a']}
def franges(o, cs, pas=.135, relief=.035):                           # décale chaque rangée de papier et la colore
    bpy.context.view_layer.update(); me = o.data; M = o.matrix_world.copy(); me.transform(M); o.matrix_world = Matrix(); me.update(); n = len(me.vertices); v = np.empty(n * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); k = np.empty(n * 3); me.vertices.foreach_get('normal', k); k = k.reshape(-1, 3)
    a = np.arctan2(v[:, 1], v[:, 0] + 1e-6) * np.hypot(v[:, 0], v[:, 1]) + v[:, 0]; s = v[:, 2] / pas + .22 * np.abs((a * 9) % 1 - .5) + 40; b = np.floor(s).astype(int); f = s - b; v2 = v + k * (relief * (1 - f) ** 1.5)[:, None]; me.vertices.foreach_set('co', v2.ravel()); C = np.ones((n, 4), np.float32); P = np.array([lin(c)[:3] for c in cs]); C[:, :3] = P[b % len(cs)] * (.72 + .28 * np.clip(f * 1.0 + .35, 0, 1) - .22 * (f > .93))[:, None]
    if 'Col' in me.color_attributes: me.color_attributes.remove(me.color_attributes['Col'])
    t = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); t.data.foreach_set('color', C.ravel()); me.update(); return pose(o, mat('#ffffff', .7, coat=.08, sss=.05, attr='Col'))
def pompon(x, y, z, cs, e=1): [fil([(x, y, z), (x + .05 * e * math.sin(t), y - .02, z - .12 * e), (x + .10 * e * math.sin(t), y - .03, z - .26 * e)], .016 * e, laque(cs[k % len(cs)])) for k, t in enumerate(np.linspace(-1.5, 1.5, 8))]
def pinata_(nom):
    cs = PINATA[nom]; rose = laque('#ff4f8d'); tore(0, 0, .98, .07, .025, laque('#ffd21f'), (PI / 2, 0, 0)); vx = .022
    if nom == 'lama':
        L = [bille(.16, 0, -.22, .5, None, (1.12, .72, .82))] + [cyl(x, y, -.72, .13, .55, None, bev=.04) for x in (-.18, .5) for y in (-.12, .12)] + [cyl(-.36, -.04, .28, .22, .8, None, .19, .04, (0, -.12, 0)), bille(-.42, -.12, .62, .3, None, (1.05, 1, .92)), bille(.68, 0, .02, .13, None)]; o = fondre(L, vx, 4); franges(o, cs); q = laque('#fff3d6')
        [plaque([(-.09, 0), (0, .3), (.09, 0)], .1, laque(cs[0]), (-.42 + s * .18, -.06, .82), (0, s * .15, 0), .035, 5) for s in (-1, 1)]; m = bille(-.42, -.36, .52, .16, q, (1.15, .7, .85)); visage(o, .66, .72, .22, 'calme', bouche='', x0=-.42); trous = mat('#3a2340', .3, coat=.6); [bille(-.42 + s * .05, -.475, .55, .018, trous) for s in (-1, 1)]; fil([(-.48, -.47, .475), (-.42, -.485, .455), (-.36, -.47, .475)], .012, trous)
        bloc(.18, -.02, .12, .5, .8, .1, laque('#ff4f8d'), .04); [pompon(x, -.42, .1, ['#ffd21f', '#35c9e8'], .8) for x in (.0, .18, .36)]; [fil([(0, 0, .93), (x * .5, 0, (.93 + w) / 2), (x, 0, w)], .02, laque('#ffd21f')) for x, w in ((-.27, .72), (.2, .1), (.42, .1))]
    elif nom == 'etoile':
        o = gonflee([(x, z) for x, z in etoile(.92, .52)], .42, mat('#ffffff', .6), 24); bpy.context.view_layer.update(); franges(o, cs, .13, .03); visage(o, .02, 1.05, .22, 'calme')
        for k in range(5): a = k * TAU / 5; x, z = .92 * math.sin(a), .92 * math.cos(a); k and pompon(x, -.05, z + .02, ['#ff4f8d', '#35c9e8', '#ffffff'], .75); bille(x, -.04, z, .06, rose)
    elif nom == 'licorne':
        o = fondre([bille(0, 0, -.12, .72, None, (1, .85, .95)), bille(0, -.42, -.34, .36, None, (1.15, .8, .8))], vx, 5); franges(o, cs, .12, .028); g = mat('#ffc93a', .2, metal=.4, coat=1); cyl(0, -.22, .78, .13, .52, g, .012, .01); [tore(0, -.22, .58 + .09 * k, .125 - .021 * k, .02, laque('#fff3c0'), (.25, 0, 0)) for k in range(5)]
        [(plaque([(-.13, 0), (0, .36), (.13, 0)], .12, laque('#ffffff'), (s * .42, 0, .46), (0, s * .35, 0), .04, 6), plaque([(-.07, .03), (0, .24), (.07, .03)], .13, laque('#ff9cc4'), (s * .42, -.02, .47), (0, s * .35, 0), .03, 6)) for s in (-1, 1)]; M = ['#ff6fae', '#ffb81f', '#6fd8ff', '#b48bff', '#7fe08a']
        [bille(s * (.24 + .11 * k), .05 - .02 * k, .58 - .05 * k * k, .17, laque(M[(k + (s > 0) * 2) % 5])) for s in (-1, 1) for k in range(5) if k != 2]; [bille(x, -.34, z, r, laque(M[i])) for i, (x, z, r) in enumerate(((-.17, .5, .12), (.0, .55, .11), (.17, .5, .12)))]; visage(o, .08, 1.05, .32, 'calme', bouche=''); trous = mat('#3a2340', .3, coat=.6)
        for s in (-1, 1): p, n = sur_face(o, s * .1, -.3); bille(*p, .028, trous, (1, .5, 1.2))
        fil([(p + n * .012) for p, n in (sur_face(o, x, z) for x, z in ((-.12, -.44), (0, -.49), (.12, -.44)))], .016, trous)
    else:
        o = fondre([cyl(0, 0, .0, .36, 1.1, None, bev=.05), bille(0, 0, .52, .36, None), cyl(-.52, 0, .1, .15, .4, None, bev=.04), bille(-.52, 0, .3, .15, None), cyl(-.38, 0, -.1, .15, .34, None, rot=(0, PI / 2, 0)), bille(-.52, 0, -.1, .15, None), cyl(.52, 0, .28, .15, .4, None, bev=.04), bille(.52, 0, .48, .15, None), cyl(.38, 0, .08, .15, .34, None, rot=(0, PI / 2, 0)), bille(.52, 0, .08, .15, None)], vx, 6); franges(o, cs); visage(o, .28, 1.0, .2, 'calme')
        tour(0, 0, -.98, [(0, 0), (.38, 0), (.42, .04), (.5, .4), (.54, .42), (.54, .52), (.48, .54), (0, .5)], laque('#ff7a4a')); [plaque(etoile(.07, .5), .03, laque('#ffe14d'), (x, -.47 + abs(x) * .25, -.75), (0, 0, x), .01) for x in (-.26, 0, .26)]
        for x, z, e in ((.12, .87, 1), (-.52, .46, .7), (.52, .64, .7)): plaque(fleur(.16 * e), .06, laque('#ff5fa8'), (x, -.12, z), (-.4, 0, 0), .025); bille(x, -.17, z + .01, .05 * e, laque('#ffe14d'))
def pinata(d, nom): vider(); pinata_(nom); face(4); rendre(f'{d}/pinata/{nom}.webp', 1000, spp=50)
def bonbon_(k):
    if k in (0, 1, 5):
        c = ['#ff4f8d', '#35b0ff', 0, 0, 0, '#ffc21f'][k]; m = laque(c); b = laque('#ffffff'); bille(0, 0, 0, .46, m, (1.1, 1, .9)); [tore(x, 0, 0, .43 if not x else .37, .045, b, (0, PI / 2, 0), (.9, 1, 1)) for x in (-.24, 0, .24)]
        for s in (-1, 1): plaque([(.38 * s, -.05), (.95 * s, -.36), (.86 * s, -.12), (.98 * s, 0), (.86 * s, .12), (.95 * s, .36), (.38 * s, .05)][::s], .12, m, rot=A_PLAT, bev=.03)
    elif k == 2: cyl(0, -.5, -.05, .06, 1.0, laque('#ffffff'), rot=(PI / 2, 0, 0)); cyl(0, .35, 0, .56, .24, laque('#ff6f4f'), bev=.1); fil([(r * math.cos(a), .35 + r * math.sin(a), .13) for a, r in zip(np.linspace(0, 13, 30), np.linspace(.03, .46, 30))], .05, laque('#fff3d6'))
    else: plaque([0, 0, 0, etoile(.92, .6), coeur(.9)][k], .5, mat(['', '', '', '#7fe04f', '#b06bff'][k], .12, coat=1, sss=.35), rot=A_PLAT, bev=.16, seg=8)
def bonbons(d, _):
    for k in range(6): vider(); bonbon_(k); dessus(2.1); rendre(f'{d}/pinata/bonbon-{k}.webp', 200, spp=48)
def baton(d, _):                                                     # le bout qui frappe est en haut à gauche
    vider(); cyl(0, 0, 0, .13, 2.3, laque('#ffffff'), bev=.06); c = [laque('#ff4f8d'), laque('#ffd21f'), laque('#35c9e8')]
    for k in range(9): cyl(0, 0, .95 - k * .235, .137, .11, c[k % 3], bev=.01)
    pompon(0, -.1, -1.05, ['#ff4f8d', '#ffd21f', '#35c9e8'], .8); tourner(-.785); face(0, 2.4, e=1.1); rendre(f'{d}/pinata/baton.webp', 500, spp=48)

COMMUNS = {'tondeuse': (tondeuse, 0), 'verre': (verre, 0), 'flocons': (flocons, 0), 'pierres': (pierres, 0), 'rateau': (rateau, 0), 'bonbons': (bonbons, 0), 'baton': (baton, 0)}
TOUT = {**COMMUNS, **{f'{j}-{n}': (f, n) for j, f, L in (('mouton', mouton, LAINE), ('cascade', cascade, CASCADE), ('newton', newton, NEWTON), ('neige', neige, NEIGE), ('zen', zen, ZEN), ('pinata', pinata, PINATA)) for n in L}}
if __name__ == '__main__':
    for n in arguments()[1:] or TOUT: TOUT[n][0](arguments()[0], TOUT[n][1])
