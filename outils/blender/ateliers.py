# BÓP POP — sable magique, crème fouettée, gelées à trancher, dominos.
# blender -b --factory-startup -P ateliers.py -- <dossier rendus> [sable-lagon gelee-kiwi creme-choco domino-rouge tapis…]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
import planches as pl
N = 520 if ESSAI else 1100; L = 1.0
def grille(): g = np.linspace(-L, L, N); return np.meshgrid(g, g)

# ---- sable magique : couche du dessus (a) et couche cachée (b), dans le même bac
SABLE = {'lagon': ('#ffe2ad', ['#0fa3c7', '#19d3c5', '#7df0d0'], '#ff7a59'), 'bonbon': ('#ffb7dc', ['#8a4dff', '#ff4fa0', '#ffb23a'], '#ffffff'),
         'galaxie': ('#3b2a8c', ['#ff4fc3', '#ffb84a', '#35d6ff'], '#ffcf3a'), 'soleil': ('#ffc23a', ['#ff3f5f', '#ff7a2e', '#ff4fa0'], '#35b6ff')}
def sable(d, nom):
    dessus_, dessous, bac = SABLE[nom]; X, Y = grille(); D = dist_poly(X, Y, arrondi(1.8, 1.8, .2, 12)); g = sum(map(ord, nom)); rng = np.random.default_rng(g)
    for etat in 'ab':
        vider(); m = mat(bac, .3, coat=.6); k = fil([(x, y, .02) for x, y in arrondi(1.9, 1.9, .25, 14)], .068, m, True)
        for p in k.data.splines[0].bezier_points: p.handle_left_type = p.handle_right_type = 'VECTOR'
        bloc(0, 0, -.12, 1.74, 1.74, .1, m, .04)
        if etat == 'a': C = np.array(lin(dessus_)[:3]) * np.ones((N, N, 1))
        else: C = degrade(np.clip((1 - Y + .5 * bruit(N, L, 1.1, g)) / 2, 0, 1), dessous)
        grain = rng.normal(0, 1, (N, N)); C = np.clip(C * (1 + .085 * grain[..., None]) + (.12 * (grain > 2.5))[..., None], 0, 1)
        champ(.004 * bruit(N, L, 5, g + 1, 2) + .0011 * grain, C, D, L, mat('#ffffff', .75, coat=0, attr='Col')); pl.dessus(); rendre(f'{d}/sable/{nom}-{etat}.webp', 1000, spp=36, q=84)

# ---- gelées : quatre fruits coupés, vus du dessus
def gelee(d, nom):
    vider(); X, Y = grille(); q = np.hypot(X, Y); a = np.arctan2(Y, X); c = lambda h: np.array(lin(h)[:3]); g = sum(map(ord, nom)); rng = np.random.default_rng(g); w = bruit(N, L, 2.2, g, 2)
    mix = lambda A, B, t: A * (1 - np.clip(t, 0, 1)[..., None]) + B * np.clip(t, 0, 1)[..., None]; pepins = []
    D = .93 - q + (.005 * np.sin(6 * a) if nom != 'thanhlong' else 0)
    if nom == 'thanhlong':
        for k in range(9): D = fondu_max(D - (.13 if k == 0 else 0), dist_poly(X, Y, [(.70 * math.cos(t - .2), .70 * math.sin(t - .2)), (.99 * math.cos(t + .16), .99 * math.sin(t + .16)), (.70 * math.cos(t + .22), .70 * math.sin(t + .22))]) if (t := k * TAU / 9 + .2) else D, .03)
    one = np.ones((N, N, 1))
    if nom == 'pasteque':
        C = one * c('#ff3b57'); C = mix(C, c('#ff6a7c') * one, .5 + .5 * w); C = mix(C, c('#ffe9e0') * one, (q - .74) / .05); C = mix(C, c('#b9ee8a') * one, (q - .80) / .03); C = mix(C, c('#1f9a4c') * one, (q - .855) / .015); C = mix(C, c('#0c6a38') * one, np.where(q > .865, (np.sin(a * 16) > .1) * 1., 0))
        for r, n in ((.34, 7), (.57, 12)): pepins += [(r * math.cos(t), r * math.sin(t), t, '#2b1622', .036) for t in np.linspace(0, TAU, n, endpoint=False) + r]
    elif nom == 'orange':
        n = 10; s = np.abs(((a / TAU * n) % 1) - .5) * 2; bord = (1 - s) * q * TAU / n / 2; C = mix(one * c('#ff9416'), one * c('#ffb52e'), .5 + .5 * np.sin(a * 46 + 3 * w) * np.clip(q * 1.3, 0, 1)); blanc = np.minimum(bord, np.minimum(.76 - q, q - .09)); C = mix(one * c('#fff0c8'), C, (blanc - .016) / .016); C = mix(C, one * c('#ff7a0a'), (q - .845) / .015)
    elif nom == 'kiwi':
        C = mix(one * c('#7fd63a'), one * c('#4fb524'), .5 + .5 * np.sin(a * 34 + 2 * w)); C = mix(C, one * c('#c9f07a'), (.40 - q) / .16); C = mix(C, one * c('#fbffe0'), (.235 + .03 * np.sin(a * 9) - q) / .04); C = mix(C, one * c('#3f9a1f'), (q - .72) / .12); C = mix(C, one * c('#9a6a3a'), (q - .868) / .014)
        for r, n in ((.36, 17), (.45, 19)): pepins += [(r * math.cos(t), r * math.sin(t), t, '#20141c', .024) for t in np.linspace(0, TAU, n, endpoint=False) + r * 2]
    else:
        C = mix(one * c('#ffffff'), one * c('#f3e4f2'), .5 + .5 * w); C = mix(C, one * c('#ff8fc4'), (q - .68) / .04); C = mix(C, one * c('#ff2f8f'), (q - .72) / .02); C = mix(C, one * c('#7fdc4a'), (q - .86) / .08)
        P = []
        while len(P) < 95:
            x, y = rng.uniform(-.64, .64, 2)
            if math.hypot(x, y) < .63 and all(math.hypot(x - u, y - v) > .085 for u, v in P): P.append((x, y)); pepins.append((x, y, rng.uniform(0, 6), '#2b1c2e', .017))
    T = np.clip(D / .10, 0, 1); z = .13 * np.sqrt(1 - (1 - T) ** 2) + .012 * w * T
    if nom == 'orange': z -= .022 * np.clip(1 - blanc / .03, 0, 1) * T
    champ(z, C, D, L, mat('#ffffff', .1, coat=1, sss=.15, attr='Col')); G = (N - 1) / 2
    for x, y, t, h, r in pepins: bille(x, y, z[int((y + 1) * G), int((x + 1) * G)] - .002, r, laque(h), (1.45, .85, .5), (0, 0, t))
    pl.dessus(); lampe((-1.4, 1.8, 2.2), .5, 26, '#ffffff'); rendre(f'{d}/gelee/{nom}.webp', 1000, spp=44)

# ---- crème fouettée : un gâteau nu, des rosettes et une garniture par parfum
INC = math.radians(24)
CREME = {'choco': ('#7a4022', '#5b2c15', ['#fff9ea'], '#ffd23a'), 'fraise': ('#ffb3c9', '#ff7fa8', ['#ff9cc0'], '#7fe0d0'), 'matcha': ('#d6eba0', '#a9d765', ['#f2f8d8'], '#ff9cc0'), 'licorne': ('#fff3d6', '#c9b0ff', ['#ff8fcf', '#7fdcff', '#ffe27a', '#ff8fcf'], '#ff8f5a')}
def rosette(cs, R=1, H=1.0, tw=.95, dents=8, graine=0, loc=(0, 0, 0)):   # ruban cannelé qui monte en spirale
    na, nh = 160, 90; h, p = np.meshgrid(np.linspace(0, 1, nh), np.linspace(0, TAU, na, endpoint=False), indexing='ij'); s = (p / TAU + graine * .27) % 1; e = (h * 3.1 - s) % 1
    prof = np.clip(1 - h, 0, 1) ** .72; etage = np.sqrt(np.clip(1 - (2 * e - 1) ** 2, 0, 1)); r = R * prof * (.80 + .20 * etage) * (1 + .085 * np.cos(dents * (p + tw * h * 3)))
    x, y, z = r * np.cos(p) + .05 * h * R, r * np.sin(p), H * h ** .92; vs = np.stack([x, y, z], -1).reshape(-1, 3).tolist(); fs = [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(nh - 1) for i in range(na)]
    me = bpy.data.meshes.new('r'); me.from_pydata(vs, [], fs); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((nh * na, 4), np.float32); c[:, :3] = (degrade((p / TAU + tw * h * .5 + graine * .2) % 1, cs) if len(cs) > 1 else np.ones((nh, na, 1)) * np.array(lin(cs[0])[:3])).reshape(-1, 3); a.data.foreach_set('color', c.ravel())
    o = relier(bpy.data.objects.new('r', me)); o.location = loc; return pose(o, mat('#ffffff', .42, coat=.25, sss=.14, attr='Col'))
def gateau(nom):
    g, gl, _, ass = CREME[nom]; tour(0, 0, -.12, [(0, 0), (.6, 0), (.88, .03), (1.0, .075), (1.02, .06), (.9, -.01), (0, -.02)], laque(ass), 96); cyl(0, 0, .08, .83, .30, mat(g, .7, coat=0), bev=.05, v=96); na = 144; vs, fs = [(0, 0, .262)], []
    prof = lambda t: .83 + .035 * math.sin(t * 7) + .02 * math.sin(t * 11 + 1); C = lambda t: .10 + .06 * math.sin(t * 9 + .6) + .035 * math.sin(t * 5)
    for f, z in ((.5, .264), (.9, .262), (.985, .25), (1.022, .215), (1.028, .15)): vs += [(.845 * f * math.cos(t), .845 * f * math.sin(t), z) for t in np.linspace(0, TAU, na, endpoint=False)]
    vs += [(.858 * math.cos(t), .858 * math.sin(t), .15 - C(t)) for t in np.linspace(0, TAU, na, endpoint=False)] + [(.80 * math.cos(t), .80 * math.sin(t), .15 - C(t)) for t in np.linspace(0, TAU, na, endpoint=False)]
    fs = [(0, 1 + i, 1 + (i + 1) % na) for i in range(na)] + [(1 + k * na + i, 1 + k * na + (i + 1) % na, 1 + (k + 1) * na + (i + 1) % na, 1 + (k + 1) * na + i) for k in range(6) for i in range(na)]
    me = bpy.data.meshes.new('g'); me.from_pydata(vs, [], fs); b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); pose(relier(bpy.data.objects.new('g', me)), mat(gl, .2, coat=.8))
def garniture(nom):
    if nom == 'choco': bille(0, 0, .5, .5, mat('#e3142f', .08, coat=1, sss=.1)); fil([(0, 0, .95), (.12, .1, 1.25), (.36, .1, 1.45)], .045, laque('#4c8f2f'))
    elif nom == 'fraise':
        def fraise():
            tour(0, 0, 0, [(0, 0), (.42, .04), (.52, .3), (.38, .75), (.12, 1.05), (0, 1.08)], mat('#ff2442', .15, coat=1, sss=.1)); plaque(etoile(.5, .45, 6), .07, laque('#4fae3a'), (0, 0, -.02), A_PLAT, .02); cyl(0, 0, -.12, .05, .2, laque('#4fae3a'))
            for k in range(60): h = .12 + .84 * (k + .5) / 60; r = np.interp(h, [.04, .3, .75, 1.05], [.385, .475, .345, .09]); t = k * 2.4; bille(r * math.cos(t), r * math.sin(t), h, .03, mat('#ffe07a', .4), (.8, .8, 1.4))
        groupe(fraise, (-.16, .42, .46), 1, (1.2, 0, .35))
    elif nom == 'matcha': [bille(x, y, .3, .3, mat('#4a5fd6', .4, coat=.2)) or tore(x, y, .58, .09, .035, mat('#33429e', .5)) for x, y in ((-.3, -.1), (.3, -.12), (0, .32))]
    else: plaque(etoile(.62, .55), .26, laque('#ffd21f'), (0, 0, .5), (-.75, 0, .15), .09, 6)
def vue(ortho, vise=(0, 0, 0)): camera((vise[0], vise[1] - 8 * math.sin(INC), vise[2] + 8 * math.cos(INC)), vise, ortho=ortho)
def lumieres(): lampe((-2.6, 2.2, 3.2), 1.2, 92, '#fff6e8'); lampe((3, -2.5, 2.6), 2.4, 26, '#ffe0f0'); lampe((0, 0, 5), 3, 34, '#ffffff'); monde('#ffffff', .4)
def groupe(f, loc, e, rot=(0, 0, 0)):
    av = set(bpy.data.objects); f(); k = relier(bpy.data.objects.new('g', None)); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in av and o != k and o.parent is None]: o.parent = k
    k.location = loc; k.scale = (e,) * 3; k.rotation_euler = rot; return k
def decore(nom, h=.26):                                              # gâteau garni, pour la vignette et l'étagère
    gateau(nom); cs = CREME[nom][2]
    for k in range(9): t = k * TAU / 9; groupe(lambda: rosette(cs, graine=k), (.6 * math.cos(t), .6 * math.sin(t), h), .235)
    groupe(lambda: rosette(cs, graine=3), (0, 0, h), .4); groupe(lambda: garniture(nom), (0, 0, h + .29), .27)
def creme(d, nom):
    vider(); gateau(nom); lumieres(); vue(2.1); rendre(f'{d}/creme/{nom}.webp', 1000, spp=44)
    for k in range(4): vider(); rosette(CREME[nom][2], graine=k); lumieres(); vue(2.6, (0, 0, .38)); rendre(f'{d}/creme/{nom}-r{k}.webp', 260, spp=48)
    vider(); garniture(nom); lumieres(); vue(1.9, (0, 0, .55)); rendre(f'{d}/creme/{nom}-g.webp', 220, spp=48)
    vider(); decore(nom); lumieres(); camera((0, -6.4, 5), (0, 0, .12), ortho=2.15); rendre(f'{d}/vignettes/creme-{nom}.webp', 144, spp=90, q=86)

# ---- dominos : 16 directions × 6 inclinaisons sur une seule image par couleur
CHUTE = [0, 15, 35, 55, 73, 90]; CASE = 2.2; EL = math.radians(55); EP = .19
DOMINOS = {**{n: (c, 'points') for n, c in (('rouge', '#ff3f5a'), ('orange', '#ff8f1f'), ('jaune', '#ffd21f'), ('vert', '#3fce5a'), ('bleu', '#22a7ff'), ('violet', '#9455ff'))},
           'roux': ('#ff9f3f', 'chat'), 'creme': ('#fff0d6', 'chat'), 'gris': ('#8fa0c4', 'chat'), 'rose': ('#ff9ccb', 'coeur'), 'menthe': ('#7fe6c4', 'coeur'), 'lilas': ('#bda0ff', 'coeur')}
def domino(c, deco, n=5):                                            # debout, face vers ±y, posé sur z = 0, fusionné en un seul maillage
    av = set(bpy.data.objects); m = mat(c, .4, coat=.25, sss=.08); bloc(0, 0, .5, .54, EP, 1.0, m, .06, seg=6); b = laque('#ffffff'); f = laque('#3a2340')
    for s in (-1, 1):
        y = s * EP / 2; R = (0, 0, 0)
        if deco == 'points': bloc(0, y, .5, .4, .02, .025, b, .008); [bille(x * .13, y, .5 + k * .24 + z * .12, .042, b, (1, .35, 1)) for k in (-1, 1) for x, z in ((-1, -1), (1, 1), (0, 0), (-1, 1), (1, -1))[:3 if k > 0 else 5]]
        elif deco == 'chat':
            [bille(x, y, .66, .042, f, (1, .4, 1.2)) for x in (-.12, .12)]; bille(0, y, .575, .026, laque('#ff6f91'), (1.3, .5, .9)); fil([(-.07, y + s * .008, .545), (-.035, y + s * .008, .52), (0, y + s * .008, .55), (.035, y + s * .008, .52), (.07, y + s * .008, .545)], .011, f)
            [bille(x, y, .57, .04, mat('#ff8fa6', .5), (1.2, .2, .8)) for x in (-.19, .19)]; bille(0, y, .22, .16, mat('#ffffff', .4, coat=.3), (1, .12, 1.05))
        else: plaque(coeur(.15), .04, laque('#ff3f7d'), (0, y, .68), bev=.015); [bille(x, y, .36, .034, f, (1, .4, 1.2)) for x in (-.1, .1)]; fil([(-.05, y + s * .008, .30), (0, y + s * .008, .265), (.05, y + s * .008, .30)], .012, f)
    if deco == 'chat': [plaque([(-.11, 0), (0, .17), (.11, 0)], EP * .8, m, (x, 0, .955), (0, x * .5, 0), .035) for x in (-.155, .155)]
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P = [o for o in bpy.data.objects if o not in av]; me = bpy.data.meshes.new('d'); B = bmesh.new(); ms = []
    for o in P:
        t = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); t.transform(o.matrix_world if o.matrix_world != Matrix() else o.matrix_basis); q = o.data.materials[0]
        if q not in ms: ms.append(q)
        t.polygons.foreach_set('material_index', [ms.index(q)] * len(t.polygons)); B.from_mesh(t)
    for o in P: bpy.data.objects.remove(o)
    B.to_mesh(me); B.free(); [me.materials.append(q) for q in ms]; return me
def soleil(rot, e, ang, c): d = bpy.data.lights.new('s', 'SUN'); d.energy = e; d.angle = ang; d.color = lin(c)[:3]; o = relier(bpy.data.objects.new('s', d)); o.rotation_euler = rot
def pose_domino(me, x, y, cap, incl):
    o = relier(bpy.data.objects.new('d', me)); o.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(cap - PI / 2, 4, 'Z') @ Matrix.Translation((0, EP / 2, 0)) @ Matrix.Rotation(-math.radians(incl), 4, 'X') @ Matrix.Translation((0, -EP / 2, 0)); return o
def table(): soleil((.45, -.55, 0), 2.3, .5, '#fff4e2'); soleil((.9, .7, 0), .5, 1, '#ffe2f0'); monde('#ffffff', .6)
def nettoyer(f, sortie, voile=.09):                                  # ôte le voile de l'ombre et ce qui déborde d'une case sur sa voisine
    im = bpy.data.images.load(os.path.abspath(f)); im.alpha_mode = 'STRAIGHT'; w, h = im.size; x = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(x); x = x.reshape(h, w, 4); a = np.clip((x[..., 3] - voile) / (1 - voile), 0, 1)
    c = w // 16; m = c * .17; u = (np.arange(w) % c) + .5; v = (np.arange(h) % c) + .5; b = np.minimum(np.minimum(u, c - u)[None, :], np.minimum(v, c - v)[:, None]); t = np.clip((b - 2) / m, 0, 1); x[..., 3] = np.where(a > .93, a, a * t * t * (3 - 2 * t))
    o = bpy.data.images.new('v', w, h, alpha=True); o.pixels.foreach_set(x.ravel()); o.update(); s = bpy.context.scene; s.view_settings.view_transform = 'Standard'; q = s.render.image_settings; q.file_format = 'WEBP'; q.color_mode = 'RGBA'; q.quality = 90; o.save_render(os.path.abspath(sortie), scene=s)
def dominos(d, nom):
    vider(); me = domino(*DOMINOS[nom]); s = math.sin(EL)
    for i in range(16):
        for j, t in enumerate(CHUTE): pose_domino(me, (i - 7.5) * CASE, (2.5 - j) * CASE / s, i * TAU / 16, t)
    bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.is_shadow_catcher = True; table(); c = camera((0, -60 * math.cos(EL), 60 * math.sin(EL)), (0, 0, 0), ortho=16 * CASE); c.data.clip_end = 300
    f = f'{d}/dominos/{nom}'; rendre(f + '.png', 2688, 1008, spp=44); nettoyer(f + '.png', f + '.webp'); os.remove(f + '.png')
def rang_dominos(noms, pts):                                         # petite file, pour les vignettes et l'étagère
    ms = [domino(*DOMINOS[n]) for n in noms]; return [pose_domino(ms[k % len(ms)], x, y, a, t) for k, (x, y, a, t) in enumerate(pts)]
FILES = {'arc': ['rouge', 'orange', 'jaune', 'vert', 'bleu', 'violet'], 'chat': ['roux', 'creme', 'gris'], 'coeur': ['rose', 'menthe', 'lilas']}
def vignette_dominos(d, nom): vider(); rang_dominos(FILES[nom], [((k - 1) * .62, -(k - 1) * .3, -1.0, 0) for k in range(3)]); table(); camera((1.2, -8, 4.2), (0, 0, .5), ortho=2.1); rendre(f'{d}/vignettes/dominos-{nom}.webp', 144, spp=90, q=86)
def tapis(d, _):                                                     # le plateau remplit l'image une fois vu de biais
    vider(); s = math.sin(EL); h = 2 / s; bloc(0, 0, -.06, 2.0, h, .12, laque('#ffcf3a'), .055, seg=8); bloc(0, 0, .004, 1.86, h - .16, .02, mat('#fff3dc', .6, coat=.1), .01)
    for x in range(8):
        for y in range(8):
            if (x + y) % 2: bloc((x - 3.5) * .2325, (y - 3.5) * (h - .16) / 8, .0145, .2325, (h - .16) / 8, .004, mat('#ffe3bd', .6, coat=.1), .001)
    table(); camera((0, -8 * math.cos(EL), 8 * math.sin(EL)), (0, 0, 0), ortho=2.16); rendre(f'{d}/dominos/tapis.webp', 1000, spp=44)

TOUT = {**{'sable-' + n: (sable, n) for n in SABLE}, **{'gelee-' + n: (gelee, n) for n in ('pasteque', 'orange', 'kiwi', 'thanhlong')}, **{'creme-' + n: (creme, n) for n in CREME}, **{'domino-' + n: (dominos, n) for n in DOMINOS}, **{'file-' + n: (vignette_dominos, n) for n in FILES}, 'tapis': (tapis, 0)}
if __name__ == '__main__':
    a = arguments()
    if a[1:2] == ['nettoyer']: [nettoyer(f'{a[0]}/dominos/{n}.webp', f'{a[0]}/dominos/{n}.webp', 0) for n in a[2:]]; a = a[:1] + ['']   # reprise d'images déjà rendues
    for n in ([] if a[1:] == [''] else a[1:] or TOUT): TOUT[n][0](a[0], TOUT[n][1])
