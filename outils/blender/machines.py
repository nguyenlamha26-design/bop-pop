# BÓP POP — déchiqueteuse, nettoyage au jet, film à peler, presse, sceaux de cire.
# blender -b --factory-startup -P machines.py -- <dossier rendus> [papier-lettre jet-cochon film-miroir presse-burger cire-rouge …]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
import planches as pl
O = 2.2                                                               # largeur de monde montrée par une image carrée
def face(el=0, o=O, v=(0, 0, 0), e=1): a = math.radians(el); camera((v[0], v[1] - 9 * math.cos(a), v[2] + 9 * math.sin(a)), v, ortho=o); lampe((-2.6, -4.4, 3.8), 1.8, 210 * e, '#fff6e8'); lampe((3.4, -3.6, .8), 2.6, 70 * e, '#ffe0f0'); lampe((1.5, 2.6, 3.4), 2, 110 * e, '#e4ecff'); monde('#ffffff', .48)
def plat(pts, ep, m, x=0, y=0, z=0, a=0, bev=.004): return plaque(pts, ep, m, (x, y, z), (-PI / 2, 0, a), bev, 3)
def ecrit(t, x, y, z, h, m, a=0, police='seguibl.ttf'): return texte(t, x, y, z, h, m, .004, .002, (-PI / 2, 0, a), police)

# ---- déchiqueteuse : fond du bac, devant (tête gourmande et cadre), et la feuille du modèle
PAPIER = {'lettre': '#ff6fa5', 'devoirs': '#2fb6ff', 'facture': '#35c98a', 'journal': '#ffb01f'}
def feuille(nom):                                                    # 1 × 1,36, à plat
    W, H = 1, 1.36; X, Y = np.meshgrid(np.linspace(-.75, .75, 420), np.linspace(-.75, .75, 420)); cf = {'lettre': '#ffd3e2', 'devoirs': '#ffffff', 'facture': '#f3fff0', 'journal': '#f6ecd6'}[nom]
    D = dist_poly(X, Y, arrondi(W, H, .02, 4)); champ(.012 * bruit(420, .75, 2.4, 3, 2), np.ones((420, 420, 3)) * np.array(lin(cf)[:3]), D, .75, mat('#ffffff', .75, coat=0, attr='Col')); z = .022
    r = lambda c: mat(c, .7, coat=0); barre = lambda x, y, w, h, c: plat(arrondi(w, h, min(w, h) * .45, 4), .006, r(c), x, y, z, 0, .001)
    if nom == 'lettre':
        plat(coeur(.25), .03, laque('#ff2f62'), 0, .30, z, 0, .012); [plat(coeur(.07), .02, laque('#ff6f9d'), x, y, z, a, .006) for x, y, a in ((-.36, .53, .3), (.36, .53, -.3), (-.36, .06, -.2), (.36, .08, .3))]
        for k in range(5): fil([(x, -.12 - k * .1 + .018 * math.sin(x * 40 + k), z) for x in np.linspace(-.36, .36 - (.3 if k == 4 else 0), 40)], .009, r('#a0366a'))
    elif nom == 'devoirs':
        [barre(0, y, .98, .006, '#a9d4ff') for y in np.linspace(-.6, .5, 12)]; barre(-.33, 0, .008, 1.3, '#ff8f9c'); [ecrit(t, .02, y, z, .17, r('#2b4fb8')) for t, y in (('2+2=5', .33), ('3×3=6', .08), ('7-4=2', -.17))]
        [fil([(.32, y - .05, z), (.42, y + .05, z)], .013, r('#ff2f45')) and fil([(.32, y + .05, z), (.42, y - .05, z)], .013, r('#ff2f45')) for y in (.33, .08, -.17)]; tore(.18, -.45, z, .13, .012, r('#ff2f45')); ecrit('0', .18, -.45, z, .17, r('#ff2f45'))
    elif nom == 'facture':
        barre(0, .56, .86, .12, '#2fae74'); ecrit('$ $ $', 0, .56, z + .008, .12, r('#ffffff'))
        for k in range(6): y = .38 - k * .12; barre(-.2, y, .42, .035, '#8fb8a2'); barre(.31, y, .2, .035, '#5b8f78')
        barre(0, -.36, .86, .012, '#2fae74'); ecrit('9999 $', .12, -.48, z, .17, r('#ff2f45'))
    else:
        ecrit('NEWS', 0, .53, z, .24, r('#2a2430')); barre(0, .40, .88, .014, '#2a2430'); plat(arrondi(.42, .36, .02), .006, r('#8a8f9c'), -.22, .17, z); bille(-.22, .13, z, .1, r('#e9e4da'), (1, 1, .1)); [plat([(-.06, 0), (0, .1), (.06, 0)], .008, r('#e9e4da'), -.22 + s * .06, .19, z) for s in (-1, 1)]
        for x, y0, n in ((.22, .32, 9), (-.22, -.09, 13), (.22, -.09, 13)): [barre(x + (-.05 if (k * 7) % 5 == 0 else 0), y0 - k * .042, .40 - (.1 if (k * 7) % 5 == 0 else 0), .018, '#8f8894') for k in range(n)]
def bac(c): m = mat(c, .3, coat=.6); bloc(0, .22, -.55, 1.34, .06, .98, mat('#5a3b6e', .8, coat=0), .02); [bloc(s * .66, 0, -.55, .06, .46, .98, m, .02) for s in (-1, 1)]; bloc(0, 0, -1.02, 1.38, .48, .06, m, .02)
def tete(c):
    m, som, cr = mat(c, .3, coat=.6), mat('#3a2340', .5), mat('#fff3d6', .35, coat=.5); t = bloc(0, 0, .13, 1.62, .56, .42, m, .11, seg=8); bloc(0, 0, .338, 1.14, .07, .012, som, .005); [bloc(0, y, .345, 1.22, .035, .03, cr, .012) for y in (-.06, .06)]; visage(t, .15, 1.05, .3, 'calme', bouche='o'); bille(.66, -.27, .17, .055, laque('#ffe14d'), (1, .5, 1)); bille(-.66, -.27, .17, .055, laque('#7dff9a'), (1, .5, 1))
    fil([(x, -.23, -.56 + z) for x, z in arrondi(1.36, 1.0, .12, 6)], .055, m, True);
    v = mat('#ffffff', .1, coat=0, alpha=.10, emi=.8); [plaque([(x, -.42), (x + w, -.42), (x + w + .3, .42), (x + .3, .42)], .004, v, (0, -.22, -.56), bev=0) for x, w in ((-.55, .12), (-.36, .05))]
def papier(d, nom):
    c = PAPIER[nom]; vider(); bac(c); face(12); rendre(f'{d}/papier/{nom}-fond.webp', 1000, spp=30)
    vider(); tete(c); face(12); rendre(f'{d}/papier/{nom}-devant.webp', 1000, spp=44)
    vider(); feuille(nom); lampe((-1.6, 1.6, 2.4), 1, 42, '#fff6e8'); lampe((0, 0, 4), 3, 38, '#ffffff'); monde('#ffffff', .55); camera((0, 0, 6), (0, 0, 0), ortho=1.36); rendre(f'{d}/papier/{nom}.webp', 500, 680, spp=40, q=86)

# ---- nettoyage au jet : le même objet, sale (a) puis propre (b)
JET = {'cochon': '#6b4426', 'voiture': '#7a5a38', 'tortue': '#4f7a34', 'carreaux': '#5c4a3a'}
def o_cochon():
    r = mou('#ff9fbe'); f = mou('#ff7fa6'); b = bille(0, 0, -.12, .8, r, (1.1, .95, .95)); [bille(s * .42, -.25, -.86, .2, r, (1, 1, 1.1)) for s in (-1, 1)]; [plaque([(-.24, 0), (0, .42), (.24, 0)], .16, f, (s * .5, -.05, .5), (0, s * .45, 0), .07) for s in (-1, 1)]
    visage(b, .12, 1.15, .36, 'calme', bouche=None); bille(0, -.74, -.12, .24, f, (1.15, .55, .85)); [bille(s * .09, -.88, -.12, .05, mat('#a8375f', .4), (.8, .4, 1.3)) for s in (-1, 1)]
def o_voiture():
    c = laque('#ff3f5f'); n = mat('#33283f', .5); bloc(0, 0, -.28, 1.96, .9, .52, c, .2, seg=8); k = bloc(-.08, 0, .16, 1.2, .8, .62, c, .22, seg=8); v = mat('#aeeaff', .08, coat=1); [bloc(x, -.4, .19, .44, .06, .32, v, .07) for x in (-.35, .19)]
    for x in (-.58, .58): cyl(x, -.4, -.55, .29, .2, n, rot=(PI / 2, 0, 0), bev=.06); cyl(x, -.51, -.55, .15, .06, laque('#ffe9b0'), rot=(PI / 2, 0, 0), bev=.02)
    bloc(0, -.455, -.25, 1.86, .04, .09, laque('#ffffff'), .015); bille(.93, -.3, -.2, .1, laque('#ffe14d'), (.6, 1, 1)); bille(-.95, -.3, -.2, .07, laque('#ff8a1f'), (.6, 1, 1)); plaque(etoile(.13), .05, laque('#ffd21f'), (.02, -.47, -.06), bev=.015); cyl(-.08, 0, .53, .1, .1, laque('#5fd8ff'), bev=.03)
def o_tortue():
    p = mou('#8fe07a'); e = tour(-.08, .02, -.42, [(.86, 0), (.85, .16), (.77, .42), (.60, .66), (.36, .82), (.12, .89), (0, .90)], mat('#ff9a3f', .3, coat=.7), 96); bloc(-.08, .02, -.42, 1.8, 1.3, .16, laque('#ffd98a'), .075); [bille(x, -.35, -.72, .23, p, (1, 1, 1.05)) for x in (-.62, .42)]; t = bille(.82, -.35, -.05, .33, p, (1, .95, 1.05)); bille(.72, -.25, -.4, .22, p, (.8, .8, 1.3)); bille(-.98, -.1, -.5, .12, p, (1.4, .8, .7)); visage(t, 0, .62, .24, 'calme', x0=.84)
    for x, z, r in ((-.08, .0, .19), (-.47, -.04, .14), (.31, -.04, .14), (-.28, -.24, .12), (.12, -.24, .12), (-.64, -.24, .09), (-.08, .28, .12)): P, n = sur_face(e, x, z); q = n.to_track_quat('-Y', 'Z').to_euler(); plaque([(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, TAU, 6, endpoint=False)], .07, laque('#ffe07a'), P, q, .025)
def o_carreaux():
    bloc(0, .08, 0, 2.02, .1, 2.02, mat('#f3efe6', .8), .02); cs = [('#ffffff', '#1f7ae0'), ('#ffd84a', '#ff5f6d'), ('#dff6ff', '#12a8a0'), ('#ffffff', '#ff5fa0')]
    for i in range(4):
        for j in range(4):
            a, b = cs[(i + j * 2 + (j // 2)) % 4]; x, z = (i - 1.5) * .5, (j - 1.5) * .5; bloc(x, 0, z, .47, .1, .47, laque(a), .025); k = (i + j) % 3; bm = laque(b)
            plaque([fleur(.17, 4), etoile(.19, .5, 8), [(.17, 0), (0, .17), (-.17, 0), (0, -.17)]][k], .02, bm, (x, -.055, z), bev=.006); [bille(x + s * .18, -.052, z + t * .18, .032, bm, (1, .3, 1)) for s in (-1, 1) for t in (-1, 1)]; bille(x, -.07, z, .05, laque(a), (1, .3, 1))
def salir(c):                                                        # boue ou mousse sur toutes les matières
    for m in list(MATS.values()):
        t = m.node_tree; L = t.links; b = t.nodes['Principled BSDF']; g = t.nodes.new('ShaderNodeNewGeometry'); n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.6; n.inputs['Detail'].default_value = 7; n.inputs['Roughness'].default_value = .62; L.new(g.outputs['Position'], n.inputs['Vector'])
        r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .33; r.color_ramp.elements[1].position = .43; L.new(n.outputs[0], r.inputs[0]); q = t.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 9; q.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], q.inputs['Vector'])
        s = t.nodes.new('ShaderNodeValToRGB'); k = lin(c); s.color_ramp.elements[0].color = tuple(v * .55 for v in k[:3]) + (1,); s.color_ramp.elements[1].color = tuple(min(1, v * 1.75) for v in k[:3]) + (1,); s.color_ramp.elements[0].position = .3; s.color_ramp.elements[1].position = .7; L.new(q.outputs[0], s.inputs[0])
        x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; A = [i for i in x.inputs if i.type == 'RGBA']; A[0].default_value = b.inputs['Base Color'].default_value; L.new(r.outputs[0], x.inputs[0]); L.new(s.outputs[0], A[1]); L.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
        u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .7; u.inputs['Distance'].default_value = .05; L.new(q.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal']); b.inputs['Coat Weight'].default_value = 0; b.inputs['Roughness'].default_value = .8; b.inputs['Metallic'].default_value = 0
def jet(d, nom):
    for e in 'ab':
        vider(); globals()['o_' + nom]()
        if e == 'a': salir(JET[nom])
        face(0 if nom == 'carreaux' else 9, 2.4 if nom == 'tortue' else O, v=(0, 0, 0 if nom == 'carreaux' else -.12)); rendre(f'{d}/jet/{nom}-{e}.webp', 1000, spp=44)
def lance(d, _):                                                     # pistolet du nettoyeur, pointe en haut à gauche
    vider(); j = laque('#ffc91f'); n = mat('#33283f', .4, coat=.4); cyl(0, 0, .5, .075, 1.0, mat('#c9d0dc', .25, metal=.8), bev=.02); cyl(0, 0, 1.02, .1, .2, n, .07, .03); bloc(0, 0, -.18, .3, .3, .6, j, .1, seg=6); bloc(.2, 0, -.5, .56, .24, .26, j, .1, (0, .5, 0), 6); fil([(.4, 0, -.62), (.62, 0, -.8), (.7, 0, -1.2)], .07, n); fil([(.1, 0, -.2), (.3, 0, -.26), (.3, 0, -.42)], .035, n)
    for o in bpy.data.objects:
        if o.type in ('MESH', 'CURVE'): o.matrix_world = Matrix.Rotation(-.7, 4, 'Y') @ o.matrix_basis
    face(0, 2.7, e=1.2); rendre(f'{d}/jet/lance.webp', 420, spp=50)

# ---- film à peler : trois objets brillants et trois films
FILM = {'miroir': (1.62, 1.62), 'tablette': (1.40, 1.86), 'tele': (1.70, 1.22)}
def image_plate(w, h, r, y, f, n=360):                               # surface colorée verticale, f(X, Y) → couleur linéaire
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); o = champ(np.zeros((n, n)), f(X, Y), dist_poly(X, Y, arrondi(w, h, r, 10)), 1, mat('#ffffff', .06, coat=1, attr='Col')); o.rotation_euler = (PI / 2, 0, 0); o.location = (0, y, 0); return o
def ecran(nom):
    w, h = FILM[nom]; ciel = lambda X, Y: degrade((Y + 1) / 2 + .05 * np.sin(X * 4), ['#ffd98a', '#ff9fc4', '#a98bff', '#6fc4ff'])
    if nom == 'miroir':
        fil([(x, 0, z) for x, z in arrondi(1.84, 1.84, .24, 8)], .12, mat('#ffc83a', .2, metal=.6, coat=1), True); image_plate(1.76, 1.76, .2, -.02, lambda X, Y: degrade(np.clip((X + Y + 2) / 4 + .10 * (np.sin((X - Y * .6) * 7) > .55), 0, 1), ['#7fd6ff', '#dff6ff', '#ffe0f2', '#c9b6ff'])); [plaque(coeur(.17), .12, laque('#ff4f8f'), (x, -.14, z), bev=.05) for x, z in ((-.9, .9), (.9, .9), (-.9, -.9), (.9, -.9))]
    elif nom == 'tablette':
        plaque(arrondi(1.56, 2.04, .18, 10), .12, laque('#ffffff'), (0, .08, 0), bev=.04); image_plate(1.44, 1.90, .13, -.02, ciel); cs = ['#ff5a5f', '#ffb01f', '#3fce7a', '#22aef0', '#9a5cff', '#ff6fb0']; [plaque(arrondi(.29, .29, .08), .05, laque(cs[(i + j * 2) % 6]), ((i - 1) * .42, -.05, .62 - j * .42), bev=.02) for i in range(3) for j in range(3)]
        W = laque('#ffffff'); [plaque(p, .03, W, ((i - 1) * .42, -.08, .62 - j * .42), bev=.008) for (i, j), p in zip([(i, j) for j in range(3) for i in range(3)], [coeur(.08), etoile(.09), fleur(.09), etoile(.09, .5, 8), coeur(.08), etoile(.09), fleur(.09), coeur(.08), etoile(.09, .5, 6)])]; bloc(0, -.04, -.78, .5, .03, .05, W, .012)
    else:
        plaque(arrondi(2.04, 1.6, .26, 10), .3, laque('#ff7a59'), (0, .17, -.06), bev=.1, seg=8); plaque(arrondi(1.82, 1.34, .2, 10), .06, mat('#3a2340', .4), (0, .0, -.02), bev=.02); image_plate(1.74, 1.26, .16, -.04, lambda X, Y: degrade((Y * 1.5 + 1) / 2, ['#5fe0a0', '#8fecff', '#5fb4ff'])); [fil([(0, .1, .72), (s * .32, .1, .98)], .025, mat('#c9d0dc', .25, metal=.7)) and bille(s * .32, .1, .98, .05, laque('#ffd21f')) for s in (-1, 1)]; [cyl(s * .6, .1, -.93, .06, .22, laque('#ffd98a'), .09) for s in (-1, 1)]
        b = bille(0, -.02, -.12, .36, mou('#ffd84a'), (1.1, .55, .95)); visage(b, -.05, .8, .28, 'calme', bouche='chat'); [plaque([(-.12, 0), (0, .24), (.12, 0)], .08, mou('#ffd84a'), (s * .2, -.1, .12), (0, s * .2, 0), .04) for s in (-1, 1)]
def film(d, nom): vider(); ecran(nom); face(0); rendre(f'{d}/film/{nom}.webp', 1000, spp=50)
def pellicule(d, k):
    vider(); n = 620; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); D = np.ones((n, n)); rng = np.random.default_rng(k); z = .02 * bruit(n, 1, 1.6, k + 4, 2); un = np.ones((n, n, 1))
    if k == 0:
        C = un * np.array(lin('#8fdcff')[:3])
        for _ in range(46): x, y, r = *rng.uniform(-.95, .95, 2), rng.uniform(.012, .06); q = np.hypot(X - x, Y - y) / r; z += .5 * r * np.sqrt(np.clip(1 - q * q, 0, 1))
        m = mat('#ffffff', .12, coat=1, attr='Col')
    elif k == 1: C = degrade((np.sin((X + Y * .7) * 5 + 1.6 * bruit(n, 1, 1.5, 7, 1)) + 1) / 2, ['#ffb0e0', '#fff3a8', '#a8f5d8', '#a9d0ff', '#d3b0ff']); C = np.clip(C + .5 * (rng.random((n, n, 1)) > .9965), 0, 1); m = mat('#ffffff', .22, metal=.35, coat=1, attr='Col')
    else:
        C = un * np.array(lin('#ff8fbf')[:3]); T = 1 / 3; i = np.round(Y / T); x = (X + (i % 2) * T / 2 + T / 2) % T - T / 2; y = Y - i * T; h = dist_poly(x, y, coeur(.085)); C = np.where((h > 0)[..., None], np.array(lin('#ffffff')[:3]), C); m = mat('#ffffff', .2, coat=1, attr='Col')
    champ(z, C, D, 1, m); lampe((-1.8, 1.8, 2.4), .7, 52, '#ffffff'); lampe((0, 0, 4), 3, 30, '#ffffff'); monde('#ffffff', .5); camera((0, 0, 6), (0, 0, 0), ortho=1.98); rendre(f'{d}/film/film{k}.webp', 700, spp=36, transparent=False, q=82)

# ---- presse : bâti, piston, et huit étapes d'écrasement par objet
SOL, VUE = -.82, 1.72                                                 # hauteur du socle ; largeur de monde des images d'objets
def cadre_presse():
    v = laque('#8a5cff'); j = laque('#ffd21f'); g = mat('#cfd6e4', .22, metal=.7, coat=.6); bloc(0, 0, -.93, 2.06, .8, .22, v, .08, seg=6); bloc(0, 0, SOL, 1.5, .66, .02, g, .008); [cyl(s * .88, .05, 0, .075, 1.75, g) for s in (-1, 1)]; b = bloc(0, 0, .86, 2.06, .6, .34, v, .12, seg=8); visage(b, .88, 1.0, .3, 'calme', bouche='sourire')
    [bille(s * .84, -.3, .87, .06, j, (1, .5, 1)) for s in (-1, 1)]
def piston():
    cyl(0, 0, 1.0, .15, 1.3, mat('#cfd6e4', .22, metal=.7, coat=.6)); cyl(0, 0, .47, .24, .1, laque('#ffd21f'), bev=.03); bloc(0, 0, .35, 1.36, .64, .15, laque('#ff5a7a'), .05, seg=6); [bloc(x, -.325, .35, .07, .02, .11, laque('#ffffff'), .005, (0, .5, 0)) for x in np.linspace(-.56, .56, 6)]
def bati(d, _): vider(); cadre_presse(); face(9); rendre(f'{d}/presse/bati.webp', 1000, spp=50); vider(); piston(); face(9); rendre(f'{d}/presse/piston.webp', 1000, spp=44)
def e_canette():
    r = laque('#ff3f5f'); a = mat('#dfe5ee', .2, metal=.8, coat=.5); tour(0, 0, 0, [(.27, .06)] + [(.29, z) for z in np.linspace(.09, .74, 16)] + [(.27, .77)], r, 96); tour(0, 0, 0, [(0, .02), (.2, .02), (.24, 0), (.29, .07), (.29, .09)], a); tour(0, 0, 0, [(.29, .76), (.25, .83), (.24, .85), (.22, .83), (0, .82)], a); tore(.0, -.08, .84, .05, .014, a)
    [bloc(.291 * math.sin(t), -.291 * math.cos(t), .42 + .07 * math.sin(t * 3), .085, .012, .13, laque('#ffffff'), .003, (0, 0, t)) for t in np.linspace(-1.5, 1.5, 40)]
def e_burger():
    p = mat('#f0a043', .4, coat=.4, sss=.1); tour(0, 0, 0, [(0, 0), (.42, 0), (.48, .06), (.46, .15), (0, .16)], p); cyl(0, 0, .22, .49, .14, mat('#6b3420', .8, coat=0), bev=.06)
    o = bloc(0, 0, .305, .74, .74, .03, laque('#ffc21f'), .01, (0, 0, .5)); cyl(0, 0, .345, .44, .06, laque('#ff3f45'), bev=.025); a = 120; b = [((.50 + .035 * math.sin(k * 9 * TAU / a)) * math.cos(k * TAU / a), (.50 + .035 * math.sin(k * 9 * TAU / a)) * math.sin(k * TAU / a), .40 + .03 * math.sin(k * 14 * TAU / a)) for k in range(a)]
    me = bpy.data.meshes.new('s'); me.from_pydata([(0, 0, .40)] + b, [], [(0, 1 + k, 1 + (k + 1) % a) for k in range(a)]); q = relier(bpy.data.objects.new('s', me)); pose(q, mat('#6fd644', .5)); s = q.modifiers.new('e', 'SOLIDIFY'); s.thickness = .03
    tour(0, 0, .42, [(0, 0), (.44, 0), (.49, .06), (.46, .2), (.3, .36), (0, .42)], p); rng = np.random.default_rng(4)
    for k in range(34): t, r = rng.uniform(0, TAU), .4 * math.sqrt(rng.uniform(.02, 1)); bille(r * math.cos(t), r * math.sin(t), .42 + np.interp(r, [0, .3, .4, .46], [.40, .335, .265, .2]), .022, mat('#fff3d0', .5), (1.5, .8, .6), (0, 0, t))
def e_cadeau():
    r = laque('#2fb6ff'); j = laque('#ffd21f'); bloc(0, 0, .3, .78, .62, .6, r, .03); bloc(0, 0, .60, .86, .70, .14, r, .03); bloc(0, 0, .34, .14, .725, .69, j, .01); bloc(0, 0, .34, .885, .13, .69, j, .01)
    for s in (-1, 1): fil([(0, 0, .69), (s * .16, 0, .86), (s * .3, 0, .82), (s * .24, 0, .70), (0, 0, .69)], .05, j)
def e_gateau():
    c = mat('#ffe2a8', .8, coat=0); g = laque('#ff7fae'); w = mat('#fff8ec', .4, coat=.3, sss=.1); cyl(0, 0, .12, .44, .22, c, bev=.03); cyl(0, 0, .245, .45, .05, w, bev=.02); cyl(0, 0, .37, .44, .2, c, bev=.03); cyl(0, 0, .5, .465, .12, g, bev=.05)
    for k in range(12): t = k * TAU / 12; bille(.44 * math.cos(t), .44 * math.sin(t), .45 - .05 * (k % 3), .065, g, (1, 1, 1.4 + .4 * (k % 2)))
    for k in range(8): t = k * TAU / 8; bille(.32 * math.cos(t), .32 * math.sin(t), .59, .075, w); bille(.32 * math.cos(t), .32 * math.sin(t), .665, .05, laque('#ff2f4f'))
    bille(0, 0, .60, .11, w); bille(0, 0, .72, .085, laque('#ff2f4f'))
ECRASE = {'canette': (.9, .30), 'burger': (.55, .06), 'cadeau': (.35, .16), 'gateau': (.7, .08)}
def ecraser(k, nom, sauf=()):                                               # aplatit tous les maillages vers le sol, avec ventre et plis
    gonfle, froisse = ECRASE[nom]; dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o not in sauf]
    for o in P:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); mt = o.data.materials[0]; b = bmesh.new(); b.from_mesh(me)
        if len(b.edges) < 700: bmesh.ops.subdivide_edges(b, edges=b.edges, cuts=4 if len(b.edges) < 100 else 1, use_grid_fill=True)
        b.to_mesh(me); b.free(); n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(n, 3); x, y, z = v.T.copy(); a = np.arctan2(y, x); u = np.clip(z / .85, 0, 1); r = np.hypot(x, y)
        ventre = 1 + gonfle * k * (.35 + .65 * np.sin(np.clip(u, 0, 1) * PI)) ; pli = froisse * k * (np.sin(z * 26 + 2.5 * np.sin(a * 2 + 1)) * .5 + .5 * np.sin(a * 5 + z * 9)); s = ventre + pli * np.clip(r / .3, 0, 1); f = 1 - .86 * k; bosse = .05 * k * froisse * np.sin(x * 17 + 2) * np.cos(y * 15 + 1)
        v[:, 0] = x * s; v[:, 1] = y * s * (1 - .25 * k); v[:, 2] = np.maximum(z * f + bosse * (z > .02), 0); me.vertices.foreach_set('co', v.ravel()); me.update(); q = relier(bpy.data.objects.new('e', me)); pose(q, mt)
    for o in P: bpy.data.objects.remove(o)
    bpy.context.view_layer.update()
def presse(d, nom):
    for i in range(8):
        vider(); globals()['e_' + nom]()
        ecraser(i / 7, nom)
        for o in bpy.data.objects: o.location.z += SOL
        face(9, VUE, (0, 0, SOL + .42)); rendre(f'{d}/presse/{nom}-{i}.webp', 560, spp=40)

# ---- sceaux de cire : enveloppe, flaque chaude, quatre motifs, tampon
CIRE = {'rouge': ('#d3142e', '#fff1d0'), 'or': ('#e8a51f', '#3f56c9'), 'menthe': ('#17b897', '#ffd0de'), 'violet': ('#8a3ff0', '#ffe27a')}
MOTIFS = ['coeur', 'etoile', 'patte', 'fleur']
def m_cire(nom): return mat(CIRE[nom][0], .28 if nom != 'or' else .3, metal=.55 if nom == 'or' else 0, coat=.7, sss=.08)
def vue_cire(o): camera((0, 0, 6), (0, 0, 0), ortho=o); lampe((-2.2, 2.4, 2.4), .8, 105, '#fff6e8'); lampe((2.6, -2, 2.4), 2, 22, '#ffe0f0'); lampe((0, 0, 5), 3, 26, '#ffffff'); monde('#ffffff', .42)
def enveloppe(nom):
    c = CIRE[nom][1]; m = mat(c, .8, coat=0); W, H = 2.02, 1.74; plat(arrondi(W, H, .05), .03, m, 0, 0, 0, 0, .01); e = .006
    [plat([(-W / 2 + .03, -H / 2 + .02), (W / 2 - .03, -H / 2 + .02), (.06, .06), (-.06, .06)], .02, m, 0, 0, .02, 0, .008), plat([(-W / 2 + .02, H / 2 - .02), (-.07, -.16), (.07, -.16), (W / 2 - .02, H / 2 - .02)], .022, m, 0, 0, .05, 0, .01)]
def sceau(nom, i):
    n = 460; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); A = np.arctan2(Y, X); q = np.hypot(X, Y); C = np.ones((n, n, 3)) * np.array(lin(CIRE[nom][0])[:3]); k = i + 1; ma = mat('#ffffff', .24, metal=.5 if nom == 'or' else 0, coat=.8, sss=.06, attr='Col'); D = .84 + .045 * np.sin(3 * A + k) + .035 * np.sin(5 * A + 2 * k) + .02 * np.sin(8 * A + k * k) - q
    t = np.clip(D / .17, 0, 1); z = .15 * np.sqrt(1 - (1 - t) ** 2)
    if i < 4:
        rond = np.clip((q - .60) / .05, 0, 1); rond = rond * rond * (3 - 2 * rond); z = z * rond + .055 * (1 - rond) + .012 * np.exp(-((q - .545) / .012) ** 2)
        if i == 2: M = np.maximum.reduce([.235 - np.hypot(X, (Y + .13) * 1.15)] + [.095 - np.hypot(X - x, (Y - y) * .85) for x, y in ((-.27, .10), (-.10, .27), (.10, .27), (.27, .10))])
        elif i == 3: M = np.minimum(dist_poly(X, Y, fleur(.44)), np.abs(q - .13) - .022)
        else: M = dist_poly(X, Y, coeur(.40) if i == 0 else etoile(.46, .5))
        s = np.clip(M / .035, 0, 1); z += .06 * s * s * (3 - 2 * s)
    champ(z, C, D, 1, ma)
def cire(d, nom):
    vider(); enveloppe(nom); vue_cire(2.2); rendre(f'{d}/cire/{nom}.webp', 1000, spp=36, q=84)
    for i in range(5): vider(); sceau(nom, i); vue_cire(2.0); rendre(f'{d}/cire/{nom}-{"f" if i == 4 else i}.webp', 300, spp=44)
def tampon_():
    o = mat('#ffc83a', .2, metal=.75, coat=.8); b = mat('#a8562a', .35, coat=.8); cyl(0, 0, .13, .42, .26, o, bev=.04); tour(0, 0, .26, [(.2, 0), (.14, .06), (.13, .14), (.2, .18), (.2, .2)], o); tour(0, 0, .44, [(.12, 0), (.17, .08), (.22, .3), (.27, .52), (.2, .7), (0, .76)], b)
def tampon(d, _):                                                    # le bas du tampon est au centre de l'image
    vider(); tampon_(); a = math.radians(40); camera((0, -9 * math.cos(a), 9 * math.sin(a)), (0, 0, 0), ortho=2.4)
    lampe((-2.6, -2.4, 3.8), 1.4, 170, '#fff6e8'); lampe((3, -3, 1), 2.4, 50, '#ffe0f0'); monde('#ffffff', .5); rendre(f'{d}/cire/tampon.webp', 460, spp=50)

TOUT = {**{'papier-' + n: (papier, n) for n in PAPIER}, **{'jet-' + n: (jet, n) for n in JET}, 'lance': (lance, 0), **{'film-' + n: (film, n) for n in FILM}, **{f'film{k}': (pellicule, k) for k in range(3)}, 'bati': (bati, 0), **{'presse-' + n: (presse, n) for n in ECRASE}, **{'cire-' + n: (cire, n) for n in CIRE}, 'tampon': (tampon, 0)}
if __name__ == '__main__':
    for n in arguments()[1:] or TOUT: TOUT[n][0](arguments()[0], TOUT[n][1])
