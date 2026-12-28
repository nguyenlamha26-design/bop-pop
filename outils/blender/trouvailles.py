# BÓP POP — machine à pince, tape-taupes, peinture tourbillon, broderie diamant, maïs à égrener.
# blender -b --factory-startup -P trouvailles.py -- <dossier rendus> [pince-rose taupes-lapin peinture-arc diamants-chat mais-nuit …]
import os, re, sys; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from base import *
from base import arguments
from machines import face, O
from douceurs import dessus, cercle
from fantaisies import uv, tourner

# ---- machine à pince : le fond, la façade (fenêtre transparente), la pince ouverte ou fermée
PINCE = {'rose': ('#ff5f9e', '#ffd21f', ['#ffe3f0', '#ffb3d4']), 'menthe': ('#2fc79a', '#ff7fa8', ['#e6fff2', '#a8ecd0']), 'nuit': ('#6a4bff', '#35d0f0', ['#4a3aa8', '#2a1f70'])}
def pince_fond_(nom):
    c, a, d = PINCE[nom]; n = 200; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); o = champ(np.zeros((n, n)), degrade(.5 - .5 * Y, d), 1 - np.maximum(abs(X), abs(Y)), 1, mat('#ffffff', .8, coat=0, attr='Col')); o.rotation_euler = (PI / 2, 0, 0); o.scale = (.95, .72, 1); o.location = (0, .32, .26)
    random.seed(4); [plaque([etoile(.08, .5), coeur(.075), fleur(.08)][k % 3], .02, mat(d[1] if nom != 'nuit' else '#8f7fff', .5), (x, .28, z), (0, random.uniform(-.4, .4), 0), .006) for k, (x, z) in enumerate((x + (j % 2) * .16, .82 - j * .27) for j in range(5) for x in (-.72, -.36, 0, .36, .66))]
    bloc(0, .1, .83, 1.76, .12, .05, mat('#c9d2e4', .2, metal=.7, coat=1), .02); bloc(.19, .05, -.42, 1.4, .5, .1, laque(a), .03)
def pince_avant_(nom):
    c, a, d = PINCE[nom]; m = laque(c); w = laque('#ffffff'); [bloc(s * .98, -.1, .28, .17, .5, 1.5, m, .06, seg=6) for s in (-1, 1)]; bloc(0, -.1, .985, 2.12, .56, .2, m, .08, seg=8); bloc(0, -.12, -.74, 2.12, .62, .74, m, .1, seg=8); bloc(0, -.4, -.395, 1.86, .06, .05, laque(a), .02)
    for k in range(9): bille((k - 4) * .225, -.4, .985, .05, mat(['#ffe14d', '#ffffff'][k % 2], .2, emi=.55, coat=1))
    plaque(arrondi(.6, .44, .1), .06, laque(a), uv3(.235, .84, -.43), bev=.025); plaque(arrondi(.48, .32, .07), .04, mat('#3a2340', .5), uv3(.235, .84, -.46), bev=.015)
    o = bloc(.30, -.41, -.70, .62, .1, .46, w, .12, seg=8); visage(o, -.66, .8, .2, 'calme', x0=.30, joue=None); [bille(.30 + s * .235, -.465, -.77, .045, mat('#ff9cc0', .6), (1.2, .3, .8)) for s in (-1, 1)]
    cyl(.80, -.46, -.86, .1, .06, laque(a), rot=(PI / 2, 0, 0)); cyl(.80, -.5, -.72, .025, .26, mat('#dfe6f2', .2, metal=.8, coat=1)); bille(.80, -.52, -.56, .085, laque('#ff3f5f')); [cyl(x, -.45, -.98, .045, .06, laque(k), rot=(PI / 2, 0, 0)) for x, k in ((.66, '#ffd21f'), (.94, '#35c9f0'))]
    v = mat('#eaf8ff', .05, coat=1, alpha=.28); bloc(-.45, -.05, -.16, .025, .4, .5, v, .01); r = mat('#ffffff', .3, coat=0, alpha=.2, emi=.8); [plaque([(x, .0), (x + e, 0), (x + e + .32, .74), (x + .32, .74)], .004, r, (0, -.3, .1), bev=0) for x, e in ((.3, .12), (.48, .05))]
def uv3(u, v, y): x, z = uv(u, v); return (x, y, z)
def griffe_(ferme):
    g = mat('#dfe6f2', .16, metal=.85, coat=1); j = laque('#ffd21f'); cyl(0, 0, .84, .3, .22, j, .24, .05); bille(0, 0, .70, .22, g); cyl(0, 0, .98, .1, .12, g)
    for s in (-1, 1): P = [(s * .12, 0, .68), (s * .62, 0, .48), (s * .84, 0, -.02), (s * .66, 0, -.5), (s * .30, 0, -.82)] if ferme else [(s * .12, 0, .68), (s * .74, 0, .52), (s * 1.0, 0, .02), (s * .98, 0, -.44), (s * .74, 0, -.84)]; fil(P, .075, g, rayons=[1, 1.1, 1.1, 1, .7]); bille(*P[-1], .085, laque('#ff5f7e')); bille(*P[1], .1, j)
def pince(d, nom):
    vider(); pince_fond_(nom); face(0); rendre(f'{d}/pince/{nom}-fond.webp', 1100, spp=46); vider(); pince_avant_(nom); face(0); rendre(f'{d}/pince/{nom}-avant.webp', 1100, spp=50)
def griffe(d, _):
    for k in range(2): vider(); griffe_(k); face(6); rendre(f'{d}/pince/griffe-{k}.webp', 420, spp=48)

# ---- tape-taupes : plateau vu de trois quarts (42°), une bestiole par modèle, maillet
TAUPES = {'taupe': ('#7fd05a', '#a8703f', '#9a6a4a'), 'lapin': ('#ffb0cf', '#ff7fae', '#fff6ee'), 'chat': ('#ffd05a', '#ff8a2e', '#ffab4a'), 'monstre': ('#8f7bff', '#5a45d0', '#5fe0b0')}; PENTE_T = 42
def plateau_taupes(nom):
    h, t, _ = TAUPES[nom]; s = math.sin(math.radians(PENTE_T)); bloc(0, .11, -.17, 2.12, 2.46, .34, mat(h, .5, coat=.3), .14, seg=8); bloc(0, .11, -.34, 2.16, 2.50, .12, laque('#fff3d6' if nom != 'monstre' else '#ffd21f'), .07, seg=6)
    for j in range(3):
        for i in range(3): x, y = (i - 1) * .64, (1 - j) * .25 * O / s; cyl(x, y, .004, .265, .02, mat('#3a1f2c', .9, coat=0), bev=.004); tore(x, y, .012, .272, .036, mat(t, .7, coat=.1), e=(1, 1, .8))
    random.seed(6)
    for k in range(34):
        x, y = random.uniform(-.96, .96), random.uniform(-1.04, 1.26)
        if any(math.hypot(x - (i - 1) * .64, y - (1 - j) * .25 * O / s) < .37 for i in range(3) for j in range(3)): continue
        if nom == 'taupe': [fil([(x + q * .03, y, 0), (x + q * .06, y, .11)], .014, laque('#4fae3a')) for q in (-1, 0, 1)] if k % 3 else (plaque(fleur(.07), .02, laque('#ffffff'), (x, y, .03), A_PLAT, .006), bille(x, y, .045, .024, laque('#ffd21f')))
        else: plaque([coeur(.07), etoile(.075, .5), etoile(.08, .5)][('lapin', 'chat', 'monstre').index(nom)], .03, laque(['#ffffff', '#ffe14d', '#ff8fc0'][k % 3]), (x, y, .01), (-PI / 2, 0, random.uniform(-.5, .5)), .01)
def bestiole_(nom, etat='calme'):
    m = mou(TAUPES[nom][2]); o = fondre([bille(0, 0, .16, .56, None, (1, .9, 1)), cyl(0, 0, -.5, .55, 1.1, None, bev=.05)], .03, 6, m)
    if nom == 'taupe': visage(o, .26, 1.05, .26, etat, bouche=''); bille(0, -.56, .12, .13, laque('#ff8fae'), (1.2, .8, .85)); bille(0, -.5, .0, .2, mou('#f4d8bc'), (1.1, .5, .62)); [bille(s * .5, -.32, -.24, .15, mou('#ffc4a8'), (.85, .7, 1.1)) for s in (-1, 1)]; [bloc(s * .055, -.6, -.09, .095, .05, .13, laque('#ffffff'), .025) for s in (-1, 1)]; cyl(0, -.02, .69, .3, .16, laque('#ffd21f'), .2, .05); cyl(0, -.04, .62, .42, .05, laque('#ffd21f'), bev=.02)
    elif nom == 'lapin': visage(o, .16, 1.1, .26, etat, bouche='chat'); [(bille(s * .2, .04, .80, .15, m, (.85, .6, 1.9), (0, s * .16, 0)), bille(s * .2, -.05, .80, .1, mou('#ff9cc4'), (.8, .4, 1.9), (0, s * .16, 0))) for s in (-1, 1)]; plaque(coeur(.12), .06, laque('#ff5f9e'), (.33, -.38, .52), (0, .3, 0), .02)
    elif nom == 'chat': visage(o, .14, 1.15, .27, etat, bouche='chat'); [(plaque([(-.19, 0), (0, .33), (.19, 0)], .2, m, (s * .33, 0, .52), (0, s * .35, 0), .06, 8), plaque([(-.09, .03), (0, .2), (.09, .03)], .21, mou('#ff9cc4'), (s * .33, -.02, .53), (0, s * .35, 0), .03, 6)) for s in (-1, 1)]; [fil([(x, -.36 - .0 * x, .67 - abs(x) * .3), (x * .9, -.47, .5 - abs(x) * .2)], .03, laque('#d8701e')) for x in (-.13, 0, .13)]
    else: visage(o, .18, 1.15, .27, etat, bouche='sourire'); [(fil([(s * .24, 0, .6), (s * .33, 0, .82), (s * .30, 0, .94)], .035, laque('#ffd21f')), bille(s * .30, 0, .96, .09, laque('#ff5f9e'))) for s in (-1, 1)]; [bille(x, -.44, z, r, laque('#2fb88a'), (1, .35, 1)) for x, z, r in ((-.34, -.3, .08), (.3, -.38, .1), (0, -.5, .07))]
def taupes(d, nom):
    vider(); plateau_taupes(nom); face(PENTE_T); rendre(f'{d}/taupes/{nom}.webp', 1100, spp=50)
    for e, t in (('a', 'calme'), ('b', 'presse')): vider(); bestiole_(nom, t); face(10); rendre(f'{d}/taupes/{nom}-{e}.webp', 520, spp=50)
def maillet_(): r = laque('#ff4f6d'); j = laque('#ffd21f'); cyl(0, 0, -.25, .085, 1.9, laque('#ffe0a8'), bev=.03); cyl(0, 0, .72, .36, .74, r, rot=(0, PI / 2, 0), bev=.06); [cyl(s * .40, 0, .72, .40, .14, j, rot=(0, PI / 2, 0), bev=.05) for s in (-1, 1)]; plaque(coeur(.2), .06, laque('#ffffff'), (0, -.36, .70), bev=.02); bille(0, 0, -1.2, .13, r)
def maillet(d, _): vider(); maillet_(); tourner(-.785); face(0, 2.6, e=1.1); rendre(f'{d}/taupes/maillet.webp', 520, spp=48)

# ---- peinture tourbillon : la machine vue de dessus et ses cinq pots, un flacon par couleur
ENCRES = ['#ff3f6d', '#ff8a1f', '#ffd21f', '#3fc95a', '#18c5c9', '#2f86ff', '#7a4dff', '#ff7fc4', '#ffffff', '#2a1f5c']; PEINTURE = {'arc': ('#ff7ab0', [0, 2, 3, 5, 6]), 'ocean': ('#2fb8e8', [5, 4, 8, 9, 3]), 'bonbon': ('#b48bff', [7, 8, 0, 4, 2]), 'galaxie': ('#3a2f8c', [9, 6, 7, 5, 8])}
def machine_peinture(nom):
    c, P = PEINTURE[nom]; m = laque(c); bloc(0, 0, -.2, 2.12, 2.12, .4, m, .18, seg=10); y = .07 * O; tore(0, y, .0, .83, .085, laque('#ffffff')); cyl(0, y, .01, .80, .04, mat('#e9e4f2', .4), bev=.01); cyl(0, y, .03, .737, .03, mat('#fffdf8', .7, coat=0), bev=.01)
    for k, q in enumerate(P): x, z = uv(.18 + .16 * k, .908); cyl(x, z, .02, .135, .1, laque('#ffffff'), bev=.035); bille(x, z, .055, .115, mat(ENCRES[q], .1, coat=1), (1, 1, .3))
    for s in (-1, 1):
        for t, y0 in ((.86, .9), (.93, -.62)): plaque([etoile(.1, .5), coeur(.09)][t > .9], .06, laque('#ffe14d' if t < .9 else '#ffffff'), (s * t, y0, .02), (-PI / 2, 0, s * .2), .02)
def tourbillon(n, C, graine=2):                                      # peinture étirée par la rotation : couleurs C (k, 3) sur un disque n × n
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); r = np.hypot(X, Y); rng = np.random.default_rng(graine); N = 44; idx = rng.integers(0, len(C), N); b = bruit(n, 1, 5, graine, 3); a = (np.arctan2(Y, X) / TAU + .16 * r + .012 * b) % 1; w = np.cumsum(rng.uniform(.3, 1.7, N)); w /= w[-1]; k = np.minimum(np.searchsorted(w, a), N - 1); c = C[idx[k]] * (.93 + .1 * np.sin(a * 420 + idx[k] * 3))[..., None]
    for q, R in ((1, .42), (2, .26), (0, .13)): m = r < R + .16 * np.interp(a, np.linspace(0, 1, 41), np.append(v := rng.uniform(-.6, 1, 40), v[0])) * (R + .2); c = np.where(m[..., None], C[(q * 2 + 1) % len(C)], c)
    return np.clip(c, 0, 1), 1 - r
def disque_peint(nom): c, d = tourbillon(420, np.array([lin(ENCRES[q])[:3] for q in PEINTURE[nom][1]])); o = champ(np.zeros((420, 420)), c, d, .737, mat('#ffffff', .15, coat=.8, attr='Col')); o.location = (0, .07 * O, .055)
def peinture(d, nom): vider(); machine_peinture(nom); dessus(); rendre(f'{d}/peinture/{nom}.webp', 1100, spp=50)
def flacon_(k):                                                      # le bec est en bas à gauche de l'image
    c = laque(ENCRES[k]); cyl(0, 0, .42, .36, 1.1, c, bev=.12); cyl(0, 0, -.2, .3, .16, laque('#ffffff'), .34, .04); cyl(0, 0, -.62, .06, .8, laque('#ffffff'), .2, .02); cyl(0, 0, -1.1, .035, .3, c, .06, .01); o = cyl(0, 0, .42, .368, .56, mat('#fff8ea' if k != 8 else '#ffd6e8', .4, coat=.4), bev=.01); visage(o, .46, .72, .2, 'calme')
def flacons(d, _):
    for k in range(10): vider(); flacon_(k); tourner(.785); face(0, 2.4, e=1.1); rendre(f'{d}/peinture/flacon-{k}.webp', 460, spp=48)

# ---- broderie diamant : cadre et cases pâles (motifs lus dans trouvailles.js), gemmes, stylo
MOTIFS = dict(re.findall(r"^\s+(\w+): '([a-z ]{209})'", open(f'{ICI}/../../trouvailles.js', encoding='utf8').read(), re.M)); GEMMES = {'r': '#ff2f55', 'o': '#ff9422', 'j': '#ffd52e', 'v': '#35c25a', 'b': '#3f7bff', 'i': '#8a5cff', 'p': '#ff8fc0', 'w': '#ffffff', 'n': '#3a2348', 'c': '#7fdcff', 'm': '#8ff0cc'}; CADRES_D = {'coeur': '#ff5f8f', 'chat': '#ffb03a', 'fraise': '#4fc06a', 'arc': '#7a5cff'}
pale = lambda c: '#' + ''.join(f'{int(255 - (255 - int(c[i:i + 2], 16)) * .34):02x}' for i in (1, 3, 5))
def cases_d(nom, f):
    for k, l in enumerate(MOTIFS[nom].replace(' ', '')): x, y = uv(.11 + .78 / 14 * (k % 14 + .5), .11 + .78 / 14 * (k // 14 + .5)); f(x, y, l)
def cadre_d(nom):
    m = laque(CADRES_D[nom]); [bloc(-.98 * math.sin(a), .98 * math.cos(a), .02, 2.14, .2, .24, m, .08, (0, 0, a), 6) for a in (0, PI / 2, PI, PI * 1.5)]; bloc(0, 0, -.1, 1.9, 1.9, .1, mat('#fffaf2', .8, coat=0), .02)
    [plaque(coeur(.1), .06, laque('#ffffff'), (x * .98, y * .98, .15), (-PI / 2, 0, 0), .02) for x in (-1, 1) for y in (-1, 1)]
def tableau(nom): cadre_d(nom); w = 1.716 / 14; cases_d(nom, lambda x, y, l: (bloc(x, y, -.045, w * .93, w * .93, .02, mat(pale(GEMMES[l]), .8, coat=0), .008, seg=2), cyl(x, y, -.034, .016, .006, mat(GEMMES[l] if l != 'w' else '#d8cfe0', .7, coat=0), bev=.001, v=16)))
def gemme_(l, x=0, y=0, z=0, w=1.86, n=4): m = mat(GEMMES[l], .08, coat=1, sss=.08); cyl(x, y, z + w * .13, w * .7071, w * .26, m, w * .44, .02 * w, (0, 0, PI / 4), 4); return m
def diamants(d, nom): vider(); tableau(nom); dessus(); rendre(f'{d}/diamants/{nom}.webp', 1100, spp=46)
def gemmes(d, _):
    for l in GEMMES: vider(); gemme_(l); plaque([(-.3, .5), (.1, .5), (-.02, .4), (-.34, .4)], .01, mat('#ffffff', .2, emi=.6, coat=0), (0, 0, .5), A_PLAT, .002); dessus(2.0); rendre(f'{d}/diamants/gemme-{l}.webp', 120, spp=48)
def stylo_(): c = laque('#ff7fb8'); w = laque('#ffffff'); cyl(0, 0, .25, .15, 1.7, c, bev=.04); [cyl(0, 0, z, .156, .1, w, bev=.02) for z in (-.35, .55)]; cyl(0, 0, -.78, .05, .4, mat('#dfe6f2', .2, metal=.8, coat=1), .14, .01); cyl(0, 0, -1.08, .035, .24, mat('#dfe6f2', .2, metal=.8, coat=1), bev=.01); bille(0, 0, 1.12, .2, laque('#ffd21f')); plaque(coeur(.1), .05, w, (0, -.16, .12), bev=.015)
def stylo(d, _): vider(); stylo_(); tourner(.785); face(0, 2.12, e=1.1); rendre(f'{d}/diamants/stylo.webp', 460, spp=48)

# ---- maïs : l'épi nu et souriant, ses feuilles, six grains par modèle
MAIS = {'jaune': ['#ffd21f', '#ffc21a', '#ffdc45', '#ffca2e', '#ffe066', '#ffbb12'], 'arc': ['#ff5a6e', '#ffa13a', '#ffe04a', '#6fd860', '#4fb8ff', '#a87bff'], 'rose': ['#ff8fc0', '#ffb8d8', '#ff6fa8', '#ffd6e8', '#ff9ccc', '#fff0f6'], 'nuit': ['#5a4bd8', '#3a2f9c', '#8a6bff', '#2f86e8', '#c98aff', '#4a3ab8']}
def rayon_m(v): t = max(.02, min(1, (v - .085) / .68)); u = max(0, min(1, (t - .65) / .35)); return .186 * min(1, math.sqrt(t / .3)) * (1 - .14 * u * u * (3 - 2 * u))
def feuille(pts, m, y0, bombe=.12, n=26):                            # pts : axe (x, z, largeur) ; feuille creuse et nervurée
    P = np.array(pts, float); t = np.linspace(0, len(P) - 1, n); A = np.stack([np.interp(t, range(len(P)), P[:, k]) for k in range(3)], 1); K = np.ones(5) / 5
    for k in range(3): A[2:-2, k] = np.convolve(A[:, k], K, 'valid')
    T = np.gradient(A[:, :2], axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; vs = []; q = 15
    for i in range(n):
        for j in range(q): s = j / (q - 1) * 2 - 1; w = A[i, 2] * s; vs.append((A[i, 0] - T[i, 1] * w, y0 + bombe * s * s * A[i, 2] * 3 + .010 * math.cos(s * 22), A[i, 1] + T[i, 0] * w))
    fs = [(i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j) for i in range(n - 1) for j in range(q - 1)]; me = bpy.data.meshes.new('f'); me.from_pydata(vs, [], fs); o = relier(bpy.data.objects.new('f', me)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .035; b = o.modifiers.new('b', 'SUBSURF'); b.levels = b.render_levels = 1; return pose(o, m)
def epi_(nom):
    v1, v2 = mat('#5fc84a', .5, coat=.3, sss=.1), mat('#8fe068', .5, coat=.3, sss=.1); [feuille([(s * .05, -.95, .05), (s * .38, -.62, .2), (s * .66, -.1, .2), (s * .84, .42, .1), (s * 1.0, .62, .01)], v1, .3) for s in (-1, 1)]; [feuille([(s * .03, -.95, .06), (s * .26, -.4, .22), (s * .38, .2, .2), (s * .42, .82, .02)], v2, .22) for s in (-1, 1)]
    pr = [(0, uv(0, .098)[1])] + [(rayon_m(v) * O * .90, uv(0, v)[1]) for v in np.linspace(.105, .80, 26)] + [(0, uv(0, .81)[1])]; o = tour(0, 0, 0, pr[::-1], mou('#ffe9b0' if nom != 'nuit' else '#e8dcff'), 72)
    for j in range(14):
        for i in range(7): a = (i - 3) * .42; v = .125 + j * .0455 + .006 * math.cos(a); r = rayon_m(v) * O * .885; x, z = r * math.sin(a), uv(0, v)[1]; (abs(x) > .3 or z > .52 or z < -.16) and bille(x, -r * math.cos(a), z, .03, mat('#f0c878' if nom != 'nuit' else '#b8a0e8', .8, coat=0), (1, .4, .8), (0, 0, a))
    visage(o, .2, 1.0, .19, 'calme', joue=None)
    for s in (-1, 1): p, n = sur_face(o, s * .285, .04); bille(*p, .07, mat('#ff9aa8', .6), (1.1, .25, .75), n.to_track_quat('-Y', 'Z').to_euler())
def feuilles_(): v = mat('#6fd055', .5, coat=.3, sss=.1); v2 = mat('#a0e878', .5, coat=.3, sss=.1); [feuille([(s * .04, -.97, .05), (s * .26, -.80, .19), (s * .44, -.55, .15), (s * .62, -.40, .01)], v, -.42) for s in (-1, 1)]; feuille([(0, -.98, .06), (0, -.80, .23), (0, -.62, .17), (0, -.42, .01)], v2, -.5); cyl(0, -.3, -.98, .12, .16, v, bev=.04)
def mais(d, nom):
    vider(); epi_(nom); face(0); rendre(f'{d}/mais/{nom}.webp', 1100, spp=50)
    for k, c in enumerate(MAIS[nom]): vider(); bloc(0, 0, 0, 1.86, 1.3, 1.86, mat(c, .14, coat=1, sss=.22), .62, seg=12); face(0, 2.0); rendre(f'{d}/mais/{nom}-g{k}.webp', 130, spp=48)
def feuilles(d, _): vider(); feuilles_(); face(0); rendre(f'{d}/mais/feuilles.webp', 1100, spp=48)

COMMUNS = {n: (f, 0) for n, f in (('griffe', griffe), ('maillet', maillet), ('flacons', flacons), ('gemmes', gemmes), ('stylo', stylo), ('feuilles', feuilles))}
TOUT = {**COMMUNS, **{f'{j}-{n}': (f, n) for j, f, L in (('pince', pince, PINCE), ('taupes', taupes, TAUPES), ('peinture', peinture, PEINTURE), ('diamants', diamants, CADRES_D), ('mais', mais, MAIS)) for n in L}}
if __name__ == '__main__':
    for n in arguments()[1:] or TOUT: TOUT[n][0](arguments()[0], TOUT[n][1])
