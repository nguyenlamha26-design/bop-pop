# BÓP POP — thé aux perles, crème brûlée, pop-corn, ballons, fermeture éclair, toupie, boutons, poterie, carillon, taille-crayon.
# blender -b --factory-startup -P douceurs.py -- <dossier rendus> [the-taro brulee-vanille popcorn-arc ballon-chat zip-jean …]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
from machines import face, plat, ecrit, O
def dessus(o=O, e=1): camera((0, 0, 6), (0, 0, 0), ortho=o); lampe((-2.4, 2.6, 3.2), 1.2, 170 * e, '#fff6e8'); lampe((2.8, -2, 2.6), 2.2, 45 * e, '#ffe0f0'); lampe((0, 0, 5), 3, 40 * e, '#ffffff'); monde('#ffffff', .48)
def cercle(r, n=64): return [(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, TAU, n, endpoint=False)]
def tranche3(o, a):                                                  # tourne autour de l'axe x un objet déjà posé
    bpy.context.view_layer.update(); o.matrix_world = Matrix.Rotation(a, 4, 'X') @ o.matrix_world

# ---- thé aux perles : gobelet transparent, boisson (découpée au niveau voulu), surface, paille, perle
THE = {'brun': ['#6b3516', '#b8743c', '#e8bd8a', '#fff0d8'], 'matcha': ['#fff6e2', '#e3efb0', '#a5cc5a', '#7fb53a'], 'taro': ['#7a4fc0', '#a57fe0', '#cfb4f2', '#f3e6ff'], 'fraise': ['#ff4f74', '#ff86a4', '#ffc0cf', '#fff0f2']}
Z0, Z1, R0, R1 = -.95, .55, .50, .68                                  # fond et bord du gobelet
rayon = lambda z: R0 + (R1 - R0) * (z - Z0) / (Z1 - Z0)
def boisson(nom):
    n = 90; k = 40; vs, fs, col = [], [], []; zs = np.linspace(Z0 + .04, Z1, k); C = degrade(np.linspace(0, 1, k)[:, None], THE[nom])[:, 0]; rng = np.random.default_rng(2)
    for j, z in enumerate(zs):
        r = (rayon(z) - .03) * (.94 if j == 0 else 1)
        for i in range(n): vs.append((r * math.cos(i * TAU / n), r * math.sin(i * TAU / n), z)); u = min(k - 1, max(0, j + 2.6 * math.sin(i * TAU / n * 5 + 1) * math.sin(j * .3))); col.append(C[int(u)])
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)] + [tuple(range(n - 1, -1, -1))]
    me = bpy.data.meshes.new('l'); me.from_pydata(vs, [], fs); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(vs), 4), np.float32); c[:, :3] = np.array(col); a.data.foreach_set('color', c.ravel()); pose(relier(bpy.data.objects.new('l', me)), mat('#ffffff', .35, coat=.3, sss=.12, attr='Col'))
def the(d, nom):
    vider(); boisson(nom); face(10); rendre(f'{d}/the/{nom}.webp', 1000, spp=36)
    vider(); m = mat(THE[nom][3], .25, coat=.5, sss=.1); cyl(0, 0, -.05, 1, .1, m, bev=.03, v=128); tore(0, 0, .0, .95, .05, m); [bille(q * math.cos(t), q * math.sin(t), .0, r, m, (1, 1, .5)) for q, t, r in ((.8, .4, .07), (.7, 1.2, .05), (.82, 2.4, .08), (.6, 3.4, .06), (.78, 4.2, .07), (.5, 5.3, .05), (.85, 5.6, .05))]; face(10); rendre(f'{d}/the/{nom}-haut.webp', 600, spp=30)
def verre():
    v = mat('#eafaff', .05, coat=1, alpha=.13); tour(0, 0, 0, [(0, Z0 - .03), (R0 - .06, Z0 - .03), (R0, Z0)] + [(rayon(z), z) for z in np.linspace(Z0 + .1, Z1, 8)], v, 96); g = mat('#ffffff', .15, coat=1, alpha=.75); tore(0, 0, Z1 + .02, R1 + .01, .035, g); tore(0, 0, Z0 + .0, R0 - .02, .03, mat('#ffffff', .15, coat=1, alpha=.45))
    e = cyl(0, 0, -.18, .62, .9, mat('#ffffff', .5, alpha=0), R1 - .03); visage(e, -.2, 1.25, .24, 'calme')
    w = mat('#ffffff', .1, coat=0, alpha=.28, emi=.9)
    for a, l in ((-.95, .07), (-.72, .03)): fil([((rayon(z) + .01) * math.sin(a), -(rayon(z) + .01) * math.cos(a), z) for z in np.linspace(-.7, .38, 6)], l * .5, w)
def gobelet(d, _):
    vider(); verre(); face(10); rendre(f'{d}/the/gobelet.webp', 1000, spp=50)
def paille(d, _):
    vider(); cyl(0, 0, 0, .1, 2.6, mat('#ff6fae', .15, coat=1, alpha=.42), bev=.004); [cyl(0, 0, z, .103, .11, mat('#ffffff', .2, coat=1, alpha=.6), bev=.002) for z in np.arange(-1.2, 1.3, .3)]; face(0, 2.7); rendre(f'{d}/the/paille.webp', 96, 1200, spp=36)
def perle(d, _): vider(); bille(0, 0, 0, 1, mat('#3a1c12', .12, coat=1, sss=.05)); face(10, 2.1, e=6); rendre(f'{d}/the/perle.webp', 110, spp=50)

# ---- crème brûlée : ramequin vu de dessus, sucre, caramel, chalumeau, cuillère
BRULEE = {'vanille': ('#ff7a59', '#ffe9a8'), 'choco': ('#3fb8e8', '#8a5230'), 'matcha': ('#ff8fc0', '#b5d56a'), 'fraise': ('#8a5cff', '#ffb0c6')}
def ramequin(nom):
    c, k = BRULEE[nom]; m = laque(c); tour(0, 0, 0, [(0, -.3), (.9, -.3), (.96, -.2), (.98, .1), (1.0, .2), (.97, .24), (.92, .22), (.89, .1), (.88, -.1)], m, 128)
    for i in range(44): a = i * TAU / 44; bille(.985 * math.cos(a), .985 * math.sin(a), .03, .05, m, (1, 1, 2.4))
    n = 420; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); D = .9 - np.hypot(X, Y); champ(.03 * bruit(n, 1, 2, 4, 2) + .02, np.ones((n, n, 3)) * np.array(lin(k)[:3]), D, 1, mat('#ffffff', .4, coat=.35, sss=.15, attr='Col'))
    if nom == 'vanille': random.seed(4); [bille(.8 * math.sqrt(random.random()) * math.cos(t), .8 * math.sqrt(random.random()) * math.sin(t), .05, .008, mat('#4a2c14', .6)) for t in np.linspace(0, TAU, 90)]
def brulee(d, nom):
    vider(); ramequin(nom); dessus(); rendre(f'{d}/brulee/{nom}.webp', 1000, spp=44)
def croute_(sucre, coupe=None):
    n = 640; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); D = .875 - np.hypot(X, Y); D = np.minimum(D, -dist_poly(X, Y, coupe)) if coupe else D; rng = np.random.default_rng(3)
    if sucre: z = .05 + .022 * bruit(n, 1, 38, 1, 1) + .02 * bruit(n, 1, 3, 2, 2); C = degrade(.5 + .5 * bruit(n, 1, 40, 5, 1), ['#f3e6d2', '#ffffff', '#ffffff']); m = mat('#ffffff', .55, coat=.5, attr='Col')
    else:
        t = np.clip(.5 + .42 * bruit(n, 1, 2.4, 9, 3), 0, 1); z = .07 + .03 * bruit(n, 1, 2.6, 12, 2)
        for _ in range(70): x, y, r = *rng.uniform(-.85, .85, 2), rng.uniform(.012, .045); q = np.hypot(X - x, Y - y) / r; z += .45 * r * np.sqrt(np.clip(1 - q * q, 0, 1)); t = np.where(q < 1.1, np.clip(t - .2, 0, 1), t)
        C = degrade(t, ['#8a3c0c', '#c0621a', '#ea9426', '#ffc04c']); m = mat('#ffffff', .1, coat=1, sss=.08, attr='Col')
    champ(z * np.clip(D / .04, 0, 1), C, D, 1, m)
def croute(d, sucre): vider(); croute_(sucre); dessus(); rendre(f'{d}/brulee/{"sucre" if sucre else "caramel"}.webp', 1000, spp=44)
def chalumeau(d, _):                                                 # la buse est en haut à gauche
    vider(); c = laque('#ff4f6d'); n = mat('#33283f', .4, coat=.4); g = mat('#cfd6e4', .2, metal=.8); cyl(0, 0, .62, .07, .5, g, bev=.02); cyl(0, 0, .3, .13, .22, n, bev=.04); bloc(0, 0, 0, .34, .34, .5, laque('#ffd21f'), .1, seg=6); cyl(0, 0, -.62, .27, .85, c, bev=.1); plaque(coeur(.14), .05, laque('#ffffff'), (0, -.28, -.6), bev=.015); fil([(.12, 0, .1), (.32, 0, .02), (.32, 0, -.2)], .04, n)
    for o in bpy.data.objects: o.matrix_world = Matrix.Rotation(-.75, 4, 'Y') @ o.matrix_basis
    face(0, 2.4, e=1.1); rendre(f'{d}/brulee/chalumeau.webp', 440, spp=50)
def cuillere_():                                                     # le bout est en bas
    g = mat('#e6ebf5', .16, metal=.85, coat=1); bille(0, 0, -.62, .3, g, (.82, .35, 1.2)); fil([(0, .02, -.3), (0, .05, 0), (0, .02, .9)], .06, g, rayons=[1.3, .8, 1.2]); plaque(coeur(.17), .1, laque('#ff5f9e'), (0, 0, 1.0), bev=.03)
def cuillere(d, _):
    vider(); cuillere_()
    for o in bpy.data.objects: o.matrix_world = Matrix.Rotation(.7, 4, 'Y') @ o.matrix_basis
    face(0, 2.4, e=1.1); rendre(f'{d}/brulee/cuillere.webp', 440, spp=50)

# ---- pop-corn : poêle vue de dessus, grain, quatre flocons par parfum
POPCORN = {'beurre': ['#fff6d8', '#ffe08a'], 'caramel': ['#e89a3c', '#b8621a'], 'fraise': ['#ffc2d8', '#ff7fae'], 'arc': None}
def flocon(c1, c2, g):
    rng = np.random.default_rng(g); L = [bille(0, 0, 0, .38, None)]
    for k in range(9): t = k * 2.4 + rng.uniform(-.4, .4); z = 1 - 2 * (k + .5) / 9; q = math.sqrt(1 - z * z); L.append(bille(.38 * q * math.cos(t), .38 * q * math.sin(t), .3 * z, rng.uniform(.24, .37), None))
    fondre(L, .04, 5, mat(c1, .6, coat=.15, sss=.2)); [bille(.42 * math.cos(t), .42 * math.sin(t), .36, .1, mat(c2, .4, coat=.4, sss=.1), (1.2, 1, .5)) for t in rng.uniform(0, TAU, 3)]; bille(0, 0, .5, .12, mat(c2, .4, coat=.4), (1.3, 1, .5))
def popcorn(d, nom):
    arc = [('#ff8fae', '#ff4f7d'), ('#ffe27a', '#ffb01f'), ('#9fe88f', '#45c05a'), ('#9fd4ff', '#3f9bff')]
    for k in range(4): vider(); flocon(*(POPCORN[nom] or arc[k]), k + 3); dessus(2.0); rendre(f'{d}/popcorn/{nom}-{k}.webp', 240, spp=44)
def poele(d, _):
    vider(); r = laque('#ff4a3d'); n = mat('#3a3346', .35, coat=.5); tour(-.08, .08, 0, [(0, -.16), (.8, -.16), (.9, -.06), (.96, .12), (.94, .17), (.9, .15), (.84, 0), (.78, -.1), (0, -.1)], r, 128); cyl(-.08, .08, -.09, .8, .02, n, bev=.005, v=128); [tore(-.08, .08, -.08, q, .008, mat('#554c66', .3, coat=.5)) for q in (.25, .45, .65)]
    fil([(.58, -.58, .05), (.8, -.8, .08), (1.02, -1.02, .06)], .1, laque('#ffd21f'), rayons=[.8, 1.1, 1.2]); dessus(); rendre(f'{d}/popcorn/poele.webp', 1000, spp=44)
def grain(d, _): vider(); m = mat('#ffb01f', .2, coat=.9, sss=.1); fondre([bille(0, .15, 0, .62, None, (1, 1, .7)), bille(0, -.5, 0, .3, None, (.9, 1.1, .7))], .04, 12, m); bille(0, -.72, .05, .14, mat('#fff0c0', .5), (1.2, .7, .6)); dessus(2.0); rendre(f'{d}/popcorn/grain.webp', 100, spp=44)

# ---- ballons : quatre formes, quatre couleurs
BALLON = ['fete', 'chat', 'coeur', 'etoile']; TEINTES = ['#ff3f6d', '#ffb81f', '#2f9bff', '#a35cff']
def gonflee(pts, ep, m, lis=30):                                     # contour bombé comme un ballon métallisé
    n = 240; g = np.linspace(-1.05, 1.05, n); X, Y = np.meshgrid(g, g); D = dist_poly(X, Y, pts); t = np.clip(D / .52, 0, 1); z = ep * np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)); o = champ(z, np.ones((n, n, 3)), D, 1.05, m); o.rotation_euler = (PI / 2, 0, 0); s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = lis; return o
def ballon_(nom, c):
        m = mat(c, .1, coat=1, sss=.12); f = mat(c, .3, coat=.6)
        if nom == 'fete': o = tour(0, 0, .1, [(0, -.98), (.14, -.93), (.42, -.7), (.68, -.32), (.78, .1), (.72, .48), (.48, .78), (.2, .9), (0, .92)], m, 96); visage(o, .1, 1.1, .27, 'calme')
        elif nom == 'chat': o = bille(0, 0, .08, .82, m, (1.06, .9, .95)); [plaque([(-.26, 0), (0, .46), (.26, 0)], .3, m, (s * .47, 0, .62), (0, s * .42, 0), .11, 8) for s in (-1, 1)]; visage(o, .1, 1.2, .3, 'calme', bouche='chat')
        else: o = gonflee([(x, y + .08) for x, y in (coeur(1.0, 90) if nom == 'coeur' else etoile(1.02, .56))], .42, m, 30 if nom == 'coeur' else 60); visage(o, .05, 1.0, .25, 'calme')
        zb = {'fete': -.9, 'chat': -.74, 'coeur': -.86, 'etoile': -.62}[nom]; cyl(0, .02, zb - .06, .1, .12, f, .04, .02)
def ballon(d, nom):
    for k, c in enumerate(TEINTES): vider(); ballon_(nom, c); face(4, 2.2); rendre(f'{d}/ballon/{nom}-{k}.webp', 440, spp=44)

# ---- fermeture éclair : tissu, dent, curseur
ZIP = {'jean': ('#3f6fb8', '#ffb84a', '#e8c05a'), 'bonbon': ('#ff7fb4', '#ffffff', '#ffe14d'), 'monstre': ('#5fcf5a', '#2f8f4a', '#ffffff'), 'nuit': ('#4a3fb0', '#ffe27a', '#8fe0ff')}
def zip_(d, nom):
    c, fil_, dt = ZIP[nom]; vider(); n = 620; g = np.linspace(-1.1, 1.1, n); X, Y = np.meshgrid(g, g); tr = .5 + .5 * np.sin((X + Y) * 150) if nom == 'jean' else .5 + .5 * np.sin(X * 120) * np.sin(Y * 120); k1, k2 = np.array(lin(c)[:3]), np.array(lin(c, .62)[:3]); C = k1 * (1 - .4 * tr[..., None]) + k2 * .4 * tr[..., None]; C *= (1 + .12 * bruit(n, 1.1, 3, 2, 3))[..., None]
    champ(.008 * bruit(n, 1.1, 2, 5, 2) + .006 * tr, np.clip(C, 0, 1), np.ones((n, n)), 1.1, mat('#ffffff', .85, coat=0, attr='Col')); s = mat(fil_, .6, coat=.1)
    for x in (-.2, .2, -.26, .26): [bloc(x, y, .035, .016, .05, .02, s, .006) for y in np.arange(-1.06, 1.1, .085)]
    for sx in (-1, 1):
        bloc(sx * .075, 0, .02, .11, 2.3, .02, mat(dt if nom != 'monstre' else '#2f8f4a', .8, coat=0), .004)
        if nom == 'jean':
            P = [(sx * .42, .75), (sx * .95, .75), (sx * .95, .2), (sx * .68, .05), (sx * .42, .2)]; plat(P if sx > 0 else P[::-1], .03, mat('#3563a8', .85, coat=0), 0, 0, .03, 0, .01); [bille(x, y, .06, .035, laque('#e8b04a'), (1, 1, .5)) for x, y in ((sx * .42, .75), (sx * .95, .75))]
        elif nom == 'bonbon': [plat(coeur(r) if k % 2 else fleur(r), .05, laque(q), sx * x, y, .04, .3 * k, .015) for k, (x, y, r, q) in enumerate(((.55, .75, .17, '#fff3a8'), (.88, .4, .13, '#ffffff'), (.5, .1, .14, '#a8e8ff'), (.85, -.25, .18, '#fff3a8'), (.52, -.6, .16, '#ffffff'), (.92, -.8, .11, '#a8e8ff')))]
        elif nom == 'monstre': [bille(sx * x, y, .02, r, mat('#a5ec7a', .6), (1, 1, .25)) for x, y, r in ((.5, .8, .1), (.9, .55, .15), (.55, .3, .13), (.92, 0, .1), (.6, -.3, .16), (.9, -.65, .12), (.48, -.8, .09))]
        else: [plat(etoile(r, .5), .04, mat('#ffe27a', .3, emi=.25), sx * x, y, .04, .4 * k, .01) for k, (x, y, r) in enumerate(((.5, .85, .12), (.9, .6, .17), (.6, .35, .08), (.88, .1, .1), (.5, -.15, .15), (.92, -.4, .09), (.65, -.65, .16), (.95, -.9, .1)))]
    dessus(); rendre(f'{d}/zip/{nom}.webp', 1000, spp=30, transparent=False, q=84)
    vider(); m = mat(dt, .2, metal=.7 if nom in ('jean',) else 0, coat=1); bloc(-.1, 0, 0, 1.2, .5, .5, m, .16, seg=6); bille(.55, 0, .05, .36, m, (1, .95, .8)); dessus(2.1); rendre(f'{d}/zip/{nom}-dent.webp', 80, spp=44)      # pointe à droite
    vider(); m = mat(dt if nom != 'monstre' else '#ff5f7e', .18, metal=.7 if nom == 'jean' else 0, coat=1); plat([(-.42, .4), (.42, .4), (.3, -.3), (.16, -.42), (-.16, -.42), (-.3, -.3)], .34, m, 0, .45, 0, 0, .09); fil([(-.12, .5, .16), (-.12, .3, .4), (.12, .3, .4), (.12, .5, .16)], .05, m); tore(0, .12, .36, .15, .045, m)
    p = [plat(arrondi(.44, .95, .2), .12, laque('#ff5f7e' if nom != 'bonbon' else '#8a5cff'), 0, -.45, .34, 0, .045)]; plat({'jean': etoile(.15), 'bonbon': coeur(.15), 'monstre': fleur(.15), 'nuit': etoile(.15, .5)}[nom], .05, laque('#fff3c0'), 0, -.52, .42, 0, .015); dessus(2.2); rendre(f'{d}/zip/{nom}-curseur.webp', 420, spp=50)

# ---- toupie à main : pales, et centre qui reste immobile
TOUPIE = {'arc': ['#ff4d5e', '#ffc21f', '#35b0ff'], 'fleur': ['#ff7fc0'] * 5, 'patte': ['#ffb04a', '#ff8f3a', '#ffcf7a', '#ff8f3a'], 'galaxie': ['#7a4dff', '#2fc8e8', '#ff5fc0']}
def toupie_(nom):
    L = TOUPIE[nom]; n = len(L); q = .66 if n == 3 else .68; r = {3: .36, 4: .31, 5: .29}[n]; g = mat('#e6ebf5', .15, metal=.8, coat=1); pal = lambda k: (q * math.sin(k * TAU / n), q * math.cos(k * TAU / n)); base = {'arc': '#ffffff', 'fleur': '#ff7fc0', 'patte': '#ffe9c4', 'galaxie': '#3a2a8f'}[nom]
    corps = [cyl(*pal(k), 0, r, .26, None, bev=.001) for k in range(n)] + [cyl(0, 0, 0, .4, .26, None, bev=.001)] + [bloc(pal(k)[0] / 2, pal(k)[1] / 2, 0, .36, q, .26, None, .001, (0, 0, -k * TAU / n)) for k in range(n)]; fondre(corps, .022, 16, mat(base, .22, coat=.9, sss=.05))
    for k, c in enumerate(L):
        x, y = pal(k); tore(x, y, .13, r * .74, .035, g); cyl(x, y, .1, r * .66, .12, laque(c), bev=.04)
        if nom == 'patte': [bille(x + a * r, y + b * r, .17, s * r, laque('#7a3f1c'), (1, 1, .4)) for a, b, s in ((0, -.18, .27), (-.33, .12, .14), (-.12, .34, .14), (.12, .34, .14), (.33, .12, .14))]
        elif nom == 'galaxie': plat(etoile(r * .42, .5), .05, mat('#fff3a8', .3, emi=.5), x, y, .17, 0, .015)
        elif nom == 'fleur': bille(x, y, .16, r * .3, laque('#ffe14d'), (1, 1, .5))
        else: plat(coeur(r * .4), .05, laque('#ffffff'), x, y, .17, 0, .015)
def axe_(nom):
    g = mat('#e6ebf5', .15, metal=.8, coat=1); cyl(0, 0, 0, .37, .3, g, bev=.06); o = cyl(0, 0, .1, .31, .22, laque({'arc': '#8a5cff', 'fleur': '#ffe14d', 'patte': '#ff8fae', 'galaxie': '#ffd21f'}[nom]), bev=.07); o.rotation_euler = (0, 0, 0)
    noir = mat('#3a2340', .12, coat=1); [bille(s * .11, .03, .21, .036, noir, (1, 1.2, .5)) and bille(s * .11 - .01, .045, .232, .012, mat('#ffffff', .3, emi=.6)) and bille(s * .17, -.05, .2, .03, mat('#ff6f91', .6), (1.2, .8, .4)) for s in (-1, 1)]; fil([(-.035, -.045, .22), (0, -.075, .22), (.035, -.045, .22)], .009, noir)
def toupie(d, nom): vider(); toupie_(nom); dessus(); rendre(f'{d}/toupie/{nom}.webp', 900, spp=44); vider(); axe_(nom); dessus(.86); rendre(f'{d}/toupie/{nom}-axe.webp', 340, spp=50)

# ---- planche de boutons : tout éteint (a), tout allumé (b) ; 4 × 4 cases, pas de .46
PAS = .46; BOUTONS = {'fusee': ('#3f4fc8', ['#ff4d5e', '#ffd21f', '#35e08a', '#35c8ff'], 'LRBLCLSRSRLCLCRB'), 'bonbon': ('#ff8fc4', ['#8a5cff', '#fff3a8', '#35d0c0', '#ff4f7d'], 'CRLBSCRLLSCRBLSC'), 'ferme': ('#7fd05a', ['#ff5a3f', '#ffc21f', '#2fc0ff', '#ff6fb8'], 'BLCRRSLCCRSLLCRB')}
def interrupteur(t, x, z, c, on, k):
    g = mat('#e6ebf5', .18, metal=.75, coat=1); n = mat('#2f2740', .4, coat=.4); vif = mat(c, .2, coat=.9, emi=.9 if on else 0) if on else mat(c, .3, coat=.6); eteint = laque(c) if on else mat('#d8d2e6', .4, coat=.4)
    if t == 'L': cyl(x, -.02, z, .12, .1, g, rot=(PI / 2, 0, 0), bev=.03); s = 1 if on else -1; fil([(x, -.05, z), (x, -.22, z + s * .1)], .035, g); bille(x, -.26, z + s * .125, .066, vif); bille(x + .15, -.03, z - .13, .03, vif if on else mat('#6b6480', .4))
    elif t == 'R': bloc(x, -.02, z, .2, .08, .33, n, .03); bloc(x, -.07, z, .15, .1, .28, vif if on else mat('#fff6e8', .3, coat=.6), .03, (.32 if on else -.32, 0, 0)); bille(x, -.13 if on else -.13, z + (.07 if on else -.07), .02, mat('#ffffff' if on else '#b0a8c0', .3, emi=.8 if on else 0))
    elif t == 'C': cyl(x, -.01, z, .175, .08, n if k % 2 else mat('#ffffff', .3, coat=.6), rot=(PI / 2, 0, 0), bev=.03); p = (.05 if on else .13); plaque([cercle(.13), coeur(.15), etoile(.17, .6), fleur(.15)][k % 4], .14, vif if on else laque(c), (x, .02 - p, z), bev=.035)
    elif t == 'S': bloc(x, -.01, z, .36, .07, .17, n, .08); s = 1 if on else -1; bloc(x, -.03, z, .3, .06, .1, vif if on else mat('#6b6480', .5), .045); cyl(x + s * .085, -.08, z, .085, .1, mat('#ffffff', .25, coat=.8), rot=(PI / 2, 0, 0), bev=.03)
    else:                                                               # sonnette dorée
        cyl(x, -.01, z, .19, .06, n, rot=(PI / 2, 0, 0), bev=.02); bille(x, -.03, z, .16, mat('#ffc83a', .16, metal=.7, coat=1, emi=.25 if on else 0), (1, .8, 1)); cyl(x, -.17 if on else -.2, z, .045, .06, laque('#ff4f6d'), rot=(PI / 2, 0, 0), bev=.015)
def boutons_(nom, e):
        c, cs, plan = BOUTONS[nom]; plaque(arrondi(2.06, 2.06, .3, 12), .16, laque(c), (0, .1, 0), bev=.06, seg=8); clair = mat(c, .5, coat=.2); [bille(s * .95, .02, t * .95, .035, mat('#ffffff', .25, metal=.5, coat=.6), (1, .5, 1)) for s in (-1, 1) for t in (-1, 1)]; W = mat('#ffffff', .5, alpha=.22)
        for i in range(16): x, z = (i % 4 - 1.5) * PAS, (1.5 - i // 4) * PAS; plaque(arrondi(.42, .42, .09), .02, W, (x, .015, z), bev=.006); interrupteur(plan[i], x, z, cs[(i * 5 + i // 4) % 4], e == 'b', i)
def boutons(d, nom):
    for e in 'ab': vider(); boutons_(nom, e); face(0); rendre(f'{d}/boutons/{nom}-{e}.webp', 1000, spp=50)

# ---- poterie : matières enroulées (cylindre plein cadre), bords, tour
POTERIE = {'ocean': ['#0f4f8a', '#1f9fc8', '#8fe8e8', '#fff3d8'], 'corail': ['#ff5f6d', '#ff9a7a', '#ffd9b0', '#fff6ea'], 'jade': ['#1f7a5a', '#3fb88a', '#a8e8b8', '#fff7dc'], 'nuit': ['#2a1f6a', '#6a3fc0', '#ff8fc8', '#ffe27a']}
def rouleau(d, nom, cs, brillant):
    vider(); n = 128; k = 300; zs = np.linspace(-1, 1, k); B = bruit(k, 1, 6, 3, 2)[:, 0]; rs = 1 + .012 * np.sin(zs * 62) + .010 * B; vs = [(r * math.cos(i * TAU / n), r * math.sin(i * TAU / n), z) for r, z in zip(rs, zs) for i in range(n)]; fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]
    me = bpy.data.meshes.new('r'); me.from_pydata(vs, [], fs); V = np.array(vs); a = np.arctan2(V[:, 1], V[:, 0]); t = (V[:, 2] + 1) / 2; coul = np.zeros(len(vs))
    if brillant: coul = .07 * np.sin(a * 6) + .05 * np.sin(a * 13 + 2) + .03 * np.sin(a * 23)
    C = degrade(np.clip(1 - t + coul, 0, 1) if brillant else np.clip(.5 + .35 * np.repeat(B, n) + .1 * np.sin(a * 3), 0, 1), cs[::-1] if brillant else cs)
    if brillant: C = np.where((np.random.default_rng(1).random(len(vs)) > .985)[:, None], C * .55, C)
    at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(vs), 4), np.float32); c[:, :3] = C; at.data.foreach_set('color', c.ravel()); pose(relier(bpy.data.objects.new('r', me)), mat('#ffffff', .14 if brillant else .42, coat=1 if brillant else .35, sss=.04, attr='Col')); face(0, 1.98); rendre(f'{d}/poterie/{nom}.webp', 600, spp=40, q=88)
    vider(); m = mat(cs[0] if brillant else cs[1], .14 if brillant else .42, coat=1 if brillant else .35); bord = mat(cs[0], .16, coat=1) if brillant else m; tore(0, 0, 0, .93, .07, bord); cyl(0, 0, -.05, .93, .02, mat('#4a2a1e' if not brillant else '#%02x%02x%02x' % tuple(int(int(cs[0][i:i + 2], 16) * .6) for i in (1, 3, 5)), .7, coat=0), bev=.002, v=96); face(16, 2.06); rendre(f'{d}/poterie/{nom}-bord.webp', 500, spp=36)
def poterie(d, nom): rouleau(d, nom, POTERIE[nom], True)
def argile(d, _): rouleau(d, 'argile', ['#9a5436', '#c47850', '#dd9a70'], False)
def tour_():
    cyl(0, 0, -.52, .98, .1, mat('#cfd6e4', .3, metal=.5, coat=.6), bev=.03, v=128); [tore(0, 0, -.465, q, .008, mat('#9aa3b8', .3, metal=.5)) for q in (.35, .6, .85)]; b = tour(0, 0, -.88, [(0, 0), (.62, 0), (.68, .05), (.66, .24), (.5, .31), (0, .31)], laque('#ff7a59'), 96); visage(b, -.76, .62, .3, 'calme')
def tour_potier(d, _): vider(); tour_(); face(16); rendre(f'{d}/poterie/tour.webp', 1000, spp=50)

# ---- carillon : huit notes par modèle, tringle
NOTES = ['#ff4d5e', '#ff8a2e', '#ffc81f', '#5fd04a', '#1fc8b8', '#2f9bff', '#7a5cff', '#ff6fc0']; CARILLON = ['barres', 'chats', 'etoiles', 'cloches']
def note_(nom, k):
        m = mat(NOTES[k], .16, coat=1, sss=.05); g = mat('#e6ebf5', .18, metal=.8, coat=1)
        if nom == 'barres': h = 1.94 - k * .13; plaque(arrondi(.23, h, .1), .1, m, (0, 0, 1.0 - h / 2), bev=.035); [bille(0, -.06, z, .035, g, (1, .6, 1)) for z in (.88, 1.12 - h)]
        else:
            if nom == 'chats': o = bille(0, 0, -.05, .78, m, (1.1, .8, .95)); [plaque([(-.25, 0), (0, .42), (.25, 0)], .24, m, (s * .5, 0, .42), (0, s * .45, 0), .09, 8) for s in (-1, 1)]; visage(o, -.02, 1.2, .3, 'calme', bouche='chat')
            elif nom == 'etoiles': o = gonflee(etoile(.98, .6), .34, m, 50); visage(o, -.02, 1.0, .25, 'calme')
            else: o = tour(0, 0, -.72, [(0, .1), (.72, .02), (.84, 0), (.86, .08), (.72, .28), (.6, .7), (.5, 1.15), (.3, 1.42), (0, 1.5)], m, 96); bille(0, -.1, -.74, .17, g); tore(0, 0, -.6, .77, .045, g); visage(o, -.12, .95, .25, 'calme')
            tore(0, 0, .86 if nom != 'cloches' else .84, .09, .03, g, (PI / 2, 0, 0))
def carillon(d, nom):
    for k in range(8): vider(); note_(nom, k); face(5, 2.1); rendre(f'{d}/carillon/{nom}-{k}.webp', *((120, 900) if nom == 'barres' else (420, 420)), spp=40)
def tringle(d, _): vider(); m = mat('#a8662f', .4, coat=.7); cyl(0, 0, 0, .055, 2.0, m, rot=(0, PI / 2, 0), bev=.02); [bille(s * 1.02, 0, 0, .1, laque('#ffd21f')) for s in (-1, 1)]; face(5, 2.3); rendre(f'{d}/carillon/tringle.webp', 1000, 110, spp=44)

# ---- taille-crayon : corps, crayon (six angles), copeaux
CRAYON = {'soleil': ['#ffc21f', '#ffc21f', '#ffa81f'], 'rose': ['#ff6fae', '#ffffff', '#ff6fae'], 'menthe': ['#1fc0a0', '#8ff0d0', '#1fc0a0'], 'arc': ['#ff4d5e', '#ffd21f', '#35b0ff']}
MINES = {'soleil': '#3a3340', 'rose': '#ff3f8d', 'menthe': '#0f9a7a', 'arc': '#7a4dff'}
def crayon_(nom, f):                                                 # la pointe est à gauche
        cs = CRAYON[nom]; a0 = f * math.radians(10); R = .1; bois = mat('#ffd9a0', .7, coat=0)
        for k in range(6):                                              # six faces
            t = a0 + k * PI / 3; me = bpy.data.meshes.new('h'); p = [(math.cos(t) * R, math.sin(t) * R), (math.cos(t + PI / 3) * R, math.sin(t + PI / 3) * R)]; me.from_pydata([(-1.0, *p[0]), (-1.0, *p[1]), (1.05, *p[1]), (1.05, *p[0])], [], [(0, 1, 2, 3)]); pose(relier(bpy.data.objects.new('h', me)), laque(cs[k % 3] if nom == 'arc' else cs[k % 2 * 1]), False)
        g = mat('#d8dfec', .2, metal=.75, coat=1); R90 = (0, PI / 2, 0); cyl(1.13, 0, 0, .104, .17, g, rot=R90, bev=.01); [tore(x, 0, 0, .104, .008, g, R90) for x in (1.09, 1.13, 1.17)]; cyl(1.28, 0, 0, .1, .15, mat('#ff8fae', .6, coat=.1), rot=R90, bev=.04)
        cyl(-1.11, 0, 0, .092, .26, bois, .035, .001, (0, -PI / 2, 0)); cyl(-1.285, 0, 0, .035, .09, mat(MINES[nom], .4), .004, .001, (0, -PI / 2, 0))
def copeau_(nom, k):                                                  # éventail ondulé au bord coloré
        cs = CRAYON[nom]; n = 90; m = 7; A = [2.6, 3.8, 4.8][k]; vs, col = [], []; c1, c2 = np.array(lin('#ffe0ae')[:3]), np.array(lin(cs[k % 3])[:3]); kk = np.array(lin(MINES[nom])[:3])
        for i in range(n):
            t = A * (i / (n - 1) - .5)
            for j in range(m + 1): u = j / m; r = .22 + .66 * u; w = .13 * u * math.sin(i * .62 + k); vs.append((r * math.sin(t), -r * math.cos(t) * .9 + .25, .28 * (1 - u) + w)); col.append(c2 if j >= m - 1 else kk if j == 0 else c1)
        me = bpy.data.meshes.new('c'); me.from_pydata(vs, [], [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n - 1) for j in range(m)]); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(vs), 4), np.float32); c[:, :3] = np.array(col); a.data.foreach_set('color', c.ravel()); o = pose(relier(bpy.data.objects.new('c', me)), mat('#ffffff', .7, coat=0, attr='Col')); s = o.modifiers.new('e', 'SOLIDIFY'); s.thickness = .02
def crayon(d, nom):
    for f in range(6): vider(); crayon_(nom, f); face(0, 2.74); rendre(f'{d}/crayon/{nom}-{f}.webp', 1200, 110, spp=36)
    for k in range(3): vider(); copeau_(nom, k); dessus(2.1); rendre(f'{d}/crayon/{nom}-c{k}.webp', 200, spp=40)
def taille_():                                                       # taille-crayon à oreilles, entrée à droite
    m = laque('#8a5cff'); o = bloc(0, 0, -.05, 1.5, .9, 1.25, m, .22, seg=8); [plaque([(-.24, 0), (0, .4), (.24, 0)], .3, m, (s * .46, 0, .5), (0, s * .3, 0), .09, 8) for s in (-1, 1)]; visage(o, .0, 1.35, .28, 'calme', bouche='chat'); cyl(.76, 0, -.05, .26, .1, mat('#33283f', .4, coat=.4), rot=(0, PI / 2, 0), bev=.03)
    g = mat('#e6ebf5', .15, metal=.85, coat=1); bloc(-.05, -.1, .60, .74, .5, .05, g, .015, (.0, .0, 0)); bille(-.05, -.12, .64, .07, mat('#ffd21f', .2, metal=.6, coat=1), (1, 1, .5))
def taille(d, _): vider(); taille_(); face(8); rendre(f'{d}/crayon/taille.webp', 640, spp=50)

COMMUNS = {'gobelet': (gobelet, 0), 'paille': (paille, 0), 'perle': (perle, 0), 'sucre': (croute, 1), 'caramel': (croute, 0), 'chalumeau': (chalumeau, 0), 'cuillere': (cuillere, 0), 'poele': (poele, 0), 'grain': (grain, 0), 'argile': (argile, 0), 'tour': (tour_potier, 0), 'tringle': (tringle, 0), 'taille': (taille, 0)}
TOUT = {**COMMUNS, **{f'{j}-{n}': (f, n) for j, f, L in (('the', the, THE), ('brulee', brulee, BRULEE), ('popcorn', popcorn, POPCORN), ('ballon', ballon, BALLON), ('zip', zip_, ZIP), ('toupie', toupie, TOUPIE), ('boutons', boutons, BOUTONS), ('poterie', poterie, POTERIE), ('carillon', carillon, CARILLON), ('crayon', crayon, CRAYON)) for n in L}}
if __name__ == '__main__':
    for n in arguments()[1:] or TOUT: TOUT[n][0](arguments()[0], TOUT[n][1])
