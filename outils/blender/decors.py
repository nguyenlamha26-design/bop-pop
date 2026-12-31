# BÓP POP — logo, étagère (43 niches), fonds de jeu, icônes. blender -b --factory-startup -P decors.py -- <dossier> [noms…]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
import squishies as sq, planches as pl, ateliers as at, machines as mc, douceurs as dc, fantaisies as fa, trouvailles as tv, merveilles as me
D = arguments()[0] if arguments() else '.'
def groupe(f, loc=(0, 0, 0), rot=(0, 0, 0), e=1):
    av = set(bpy.data.objects); f(); bpy.context.view_layer.update(); k = relier(bpy.data.objects.new('g', None))
    for o in [o for o in bpy.data.objects if o not in av and o != k and o.parent is None]: o.parent = k
    k.location = loc; k.rotation_euler = rot; k.scale = (e,) * 3; return k

# ---- petits objets pour les niches
def p_bulles():
    m = '#ff5f9e'; bloc(0, 0, 0, 2.0, .1, 2.0, mat('#ff86b6', .15, coat=1), .05); r = .19
    for j in range(5):
        for i in range(5 - j % 2): bille((i - 2 + (j % 2) * .5) * .39, -.06, (2 - j) * .37, r, mat(['#ff3f6d', '#ff9a2e', '#ffe03a', '#4fd35a', '#35b0ff'][j], .1, coat=1), (1, .6, 1))
def p_popit():
    for i, c in enumerate(['#ff4d5e', '#ffa53a', '#ffe14d', '#4fd35a', '#35b0ff']):
        z = (2 - i) * .38; w = math.sqrt(max(0, 1.03 ** 2 - (abs(z) * .92) ** 2)); bloc(0, 0, z, w * 2, .2, .382, mat(c, .4, coat=.3, sss=.1), .055)
        k = [3, 4, 5, 4, 3][i]
        for q in range(k): bille((q - (k - 1) / 2) * .385, -.07, z, .155, mat(c, .4, coat=.3, sss=.1), (1, .75, 1))
def p_slime():
    v = mat('#c9f3ff', .03, coat=1, trans=.85, ior=1.15); tour(0, 0, -1, [(0, 0), (.72, 0), (.78, .06), (.78, .95), (.74, 1.0)], mat('#8d4bff', .1, coat=1, sss=.1)); tore(0, 0, 0, .76, .07, mat('#ffffff', .2, coat=1))
    s = mat('#a65bff', .08, coat=1, sss=.15); bille(0, 0, .02, .7, s, (1, 1, .5)); fil([(.5, -.5, .08), (.62, -.62, -.2), (.6, -.66, -.62)], .15, s, rayons=[1.1, .8, 1.1]); fil([(-.35, -.62, .05), (-.4, -.75, -.2), (-.4, -.74, -.38)], .13, s, rayons=[1.1, .8, 1.05]); bille(0, 0, .32, .52, s, (1, 1, .55)); bille(.03, 0, .58, .34, s, (1, 1, .6)); fil([(.03, 0, .66), (.06, 0, .84), (.16, 0, .93)], .16, s, rayons=[1.2, .7, .3])
    random.seed(3); [plaque(etoile(random.uniform(.05, .09), .5), .03, mat(random.choice(['#ffe27a', '#ffffff', '#6ff0ff']), .2, emi=.5), (.775 * math.sin(a), -.775 * math.cos(a), random.uniform(-.85, -.15)), (0, 0, a), .01) for a in np.linspace(-1.2, 1.2, 14)]
def p_clavier():
    bloc(0, 0, 0, 2.1, .3, 1.5, laque('#ff7a59'), .12, seg=8); cs = ['#ffd23a', '#fff3d6', '#7fd957', '#ff5f7e', '#5fd0f0', '#ffffff']
    for j in range(2):
        for i in range(3): c = laque(cs[j * 3 + i]); maille(lambda b: (bmesh.ops.create_cube(b, size=1), [setattr(v, 'co', Vector((v.co.x * .56 * (1 if v.co.y > 0 else .78), v.co.y * .34, v.co.z * .56 * (1 if v.co.y > 0 else .78)))) for v in b.verts]), ((i - 1) * .63, -.25, .32 - j * .63), (0, 0, 0), c, .07, 6); plaque([coeur(.14), etoile(.15, .55), fleur(.14)][(i + j) % 3], .06, laque(['#ff4f6d', '#5a3df0', '#ff7a1f'][(i + 2 * j) % 3]), ((i - 1) * .63, -.43, .32 - j * .63), (0, 0, 0), .02)
def p_savon():
    for k, c in enumerate(['#38b35a', '#fff4e0', '#ff4560']):
        for i in range(4):
            for j in range(3):
                if k == 2 and (i, j) in ((3, 0), (2, 0), (3, 1)): continue
                bloc((i - 1.5) * .44, (j - 1) * .44, -.55 + k * .44, .43, .43, .43, mat(c, .4, coat=.4, sss=.15), .035)
    bloc(.98, -.75, -.6, .4, .4, .4, mat('#ff4560', .4, coat=.4, sss=.15), .035, (0, 0, .5)); bloc(.62, -.98, -.66, .3, .3, .3, mat('#ff4560', .4, coat=.4, sss=.15), .035, (.4, 0, .2))
def p_billes():
    tour(0, 0, -.9, [(0, 0), (.5, 0), (.6, .05), (.95, .55), (1.08, .8), (1.12, .84), (1.08, .74), (.9, .5), (0, .3)], laque('#ffcf2e')); random.seed(6); ms = [mat(c, .05, coat=1, sss=.4) for c in ('#ff4d6d', '#ff9a2e', '#5ade5a', '#2fd3e8', '#3f7bff', '#a35cff', '#ff7fd0')]
    for r, n, z in ((.86, 17, -.1), (.62, 13, .08), (.36, 8, .24), (.1, 2, .36)): [bille(r * math.cos(a), r * math.sin(a), z + random.uniform(-.03, .03), .175, ms[random.randrange(7)]) for a in np.linspace(0, TAU, n, endpoint=False)]
def p_coquille():
    o = sq.oeuf(laque('#35b6ff')); sq.coule(o, '#fff7e0', .3, 7); sq.semer(o, 12, lambda p, q, k: p.z < .1 and bille(*(p - q * .04), .12, laque('#ffe14d' if k % 2 else '#ff6fa8')), 3)
    n = mat('#18406e', .5); fil([(-.12, -1.14, .55), (.1, -1.17, .3), (-.1, -1.18, .1), (.14, -1.17, -.14), (0, -1.14, -.35)], .024, n, rayons=[.3, 1, 1.1, 1, .3]); fil([(.1, -1.17, .3), (.36, -1.13, .36), (.5, -1.08, .24)], .02, n, rayons=[1, .9, .3]); fil([(-.1, -1.18, .1), (-.38, -1.13, .02)], .02, n, rayons=[1, .3])
def p_sable():
    m = mat('#ffcf7a', .85, coat=0, sss=.05); n = m.node_tree; t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 60; b = n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .03; n.links.new(t.outputs[0], b.inputs['Height']); n.links.new(b.outputs[0], n.nodes['Principled BSDF'].inputs['Normal'])
    def tour_(x, y, r, h, z=-.95):
        cyl(x, y, z + h / 2, r, h, m, r * .84, .03)
        for k in range(8): a = k * TAU / 8; bloc(x + r * .74 * math.cos(a), y + r * .74 * math.sin(a), z + h + .07, .17, .17, .17, m, .03, (0, 0, a))
    cyl(0, 0, -1.0, 1.2, .16, m, 1.12, .05); tour_(-.62, 0, .42, 1.0); tour_(.62, 0, .42, 1.0); tour_(0, .25, .5, 1.45); bloc(0, -.1, -.6, 1.0, .5, .62, m, .05); plaque([(-.17, -.3), (-.17, 0)] + [(.17 * math.cos(t), .17 * math.sin(t)) for t in np.linspace(PI, 0, 14)] + [(.17, -.3)], .06, mat('#a8662f', .8), (0, -.36, -.6), bev=.01)
    fil([(0, .25, .5), (0, .25, 1.12)], .03, laque('#ffffff')); plaque([(0, .16), (.42, 0), (0, -.16)], .04, laque('#ff4f7d'), (.02, .25, .94), bev=.012); plaque(etoile(.2, .55), .1, laque('#ff7a59'), (.66, -.5, -.5), (0, .2, 0), .035); plaque(coeur(.15), .09, laque('#ff5fae'), (-.62, -.46, -.42), (0, 0, 0), .03); bille(-.95, -.75, -.84, .12, laque('#7fe0ff'), (1, 1, .8))
def p_creme():
    c = laque('#ff6fae'); na = 28; maille(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=64, radius1=.62, radius2=.86, depth=.8), (0, 0, -.62), (0, 0, 0), c, .04)
    for k in range(na): a = k * TAU / na; fil([(.625 * math.cos(a), .625 * math.sin(a), -1.0), (.865 * math.cos(a), .865 * math.sin(a), -.22)], .035, c)
    cyl(0, 0, -.2, .88, .16, mat('#8a4a26', .7, coat=0), bev=.07); at.groupe(lambda: at.rosette(['#fff9ea'], tw=.8), (0, 0, -.16), 1.0); at.groupe(lambda: at.garniture('choco'), (.03, 0, .74), .36)
    random.seed(8); cs = ['#ff4f7d', '#ffd23a', '#35b6ff', '#5fd86a', '#a35cff']
    for k in range(26): a = random.uniform(-PI, 0); h = random.uniform(.08, .75); r = .97 * (1 - h) ** .72; bille(r * math.cos(a), r * math.sin(a), -.16 + h ** .92, .034, laque(cs[k % 5]), (1, 1, 2.2), (random.uniform(0, 3), random.uniform(0, 3), 0))
def p_gelee():
    rond = lambda r, n=72, a=0, b=TAU: [(r * math.cos(t), r * math.sin(t)) for t in np.linspace(a, b, n, endpoint=b - a < TAU - .01)]; g = lambda c: mat(c, .1, coat=1, sss=.2)
    def quartier(x, z, rot, y):
        def f(): [plaque([(0, 0)] + rond(r, 30, PI * 1.2, PI * 1.8), .42 + k * .012, g(c), (0, 0, 0), bev=.03) for k, (r, c) in enumerate(((1.15, '#1f9a4c'), (1.05, '#d9f7b0'), (.98, '#ff3b57')))]; [bille(px, -.235, pz, .045, laque('#2b1622'), (.7, .4, 1.3)) for px, pz in ((-.18, -.5), (.18, -.5), (0, -.72), (-.32, -.74), (.32, -.74), (0, -.35))]
        at.groupe(f, (x, y, z), 1, (0, rot, 0))
    quartier(-.38, .95, -.12, .35); quartier(.5, .72, .28, .1)
    def orange(): [plaque(rond(r), .3 + k * .014, g(c), bev=.03) for k, (r, c) in enumerate(((.56, '#ff8a14'), (.5, '#fff0c8')))]; [plaque([(.05 * math.cos(t + .31), .05 * math.sin(t + .31))] + [(.45 * math.cos(t + d), .45 * math.sin(t + d)) for d in np.linspace(.05, .58, 8)], .345, g('#ffa62b'), bev=.012) for t in np.linspace(0, TAU, 10, endpoint=False)]
    def kiwi(): [plaque(rond(r), .28 + k * .014, g(c), bev=.02) for k, (r, c) in enumerate(((.44, '#9a6a3a'), (.41, '#63c22e'), (.2, '#e9ffb8')))]; [bille(.26 * math.cos(t), -.165, .26 * math.sin(t), .024, laque('#20141c'), (1, .4, 1)) for t in np.linspace(0, TAU, 14, endpoint=False)]
    at.groupe(orange, (-.68, -.55, -.52), 1, (-.12, 0, .1)); at.groupe(kiwi, (.42, -.78, -.63), 1, (-.12, 0, -.1))
def p_dominos():
    for k, (n, t) in enumerate(zip(['rouge', 'orange', 'jaune', 'vert', 'bleu'], [58, 46, 32, 12, 0])): o = at.pose_domino(at.domino(*at.DOMINOS[n]), 0, 0, 0, t); o.matrix_world = Matrix.Translation(((k - 2.1) * .52, (k - 2) * -.16, -.9)) @ Matrix.Rotation(-.5, 4, 'Z') @ Matrix.Scale(1.45, 4) @ o.matrix_world
def p_papier():
    mc.bac('#2fb6ff'); mc.tete('#2fb6ff'); plaque(arrondi(1.0, .9, .03), .02, mat('#fff6f9', .7), (0, 0, .72), bev=.004); plaque(coeur(.24), .04, laque('#ff3f6d'), (0, -.02, .78), bev=.012); random.seed(3); cs = ['#ffffff', '#ff9cc0', '#ffffff', '#ffd23a']
    for k in range(13): x = -.54 + k * .09; a, f = random.uniform(.02, .05), random.uniform(0, 6); L = random.uniform(.5, .82); c = mat(cs[k % 4], .7, coat=0); [bloc(x + a * math.sin(h * 1.1 + f), -.02 - .02 * (k % 2), -.12 - L * h / 9, .06, .012, L / 9 + .012, c, .003, (0, -a * 1.1 * math.cos(h * 1.1 + f) * 9 / L * .8, 0)) for h in range(9)]
def p_jet():
    mc.o_cochon(); b = mat('#ffffff', .25, coat=.6, sss=.1); random.seed(5); [bille(random.uniform(-.42, .42), -.3 + random.uniform(-.2, .2), .62 + random.uniform(-.08, .14), random.uniform(.1, .21), b) for _ in range(16)]
    v = mat('#ffffff', .05, coat=1, trans=.9, ior=1.1); [bille(x, y, z, r, v) for x, y, z, r in ((-1.0, -.5, .35, .16), (1.02, -.4, .1, .2), (.95, -.5, .62, .1), (-1.08, -.5, -.2, .1), (-.85, -.6, .78, .09))]; [bille(x, -.75, -.98, r, b, (1.3, 1, .7)) for x, r in ((-.85, .2), (.8, .24), (-.4, .15), (.3, .16))]
def p_film():
    mc.ecran('tele'); w, h = 1.62, 1.14; n = 90; g = np.linspace(-1, 1, n); vs = []; R = .17
    for v in g:                                                      # film dont le coin s'enroule
        for u in g:
            x, z = u * w / 2, v * h / 2; s = (x - z) * .7071 - .16; t = max(0, s); a = t / R; dx = (R * math.sin(min(a, PI)) - max(0, t - PI * R)) - t if t else 0; y = -.09 - (R * (1 - math.cos(min(a, PI))) if t else 0); vs.append((x + dx * .7071, y, z - dx * .7071))
    fs = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]; me = bpy.data.meshes.new('f'); me.from_pydata(vs, [], fs); U, V = np.meshgrid(g, g); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((n * n, 4), np.float32); c[:, :3] = degrade((np.sin((U + V * .7) * 5) + 1) / 2, ['#ff9fdc', '#fff08a', '#8ff0cc', '#8fc0ff', '#c79cff']).reshape(-1, 3); a.data.foreach_set('color', c.ravel()); pose(relier(bpy.data.objects.new('f', me)), mat('#ffffff', .16, coat=1, alpha=.86, attr='Col'))
def p_presse():
    av = set(bpy.data.objects); mc.e_burger(); mc.ecraser(.42, 'burger', av)
    for o in bpy.data.objects:
        if o not in av: o.location.z += mc.SOL
    mc.cadre_presse(); at.groupe(mc.piston, (0, 0, mc.SOL + .85 * (1 - .86 * .42) - .275), 1)
def p_cire():
    at.groupe(lambda: mc.enveloppe('rouge'), (0, .25, 0), 1.12, (PI / 2 - .12, 0, 0)); at.groupe(lambda: mc.sceau('rouge', 0), (0, .08, -.08), .52, (PI / 2 - .12, 0, 0)); at.groupe(mc.tampon_, (.72, -.75, -.96), .95, (0, .0, 0)); at.groupe(lambda: mc.sceau('or', 1), (-.72, -.62, -.9), .42, (.5, 0, .2))
def p_the():
    dc.boisson('taro'); dc.verre(); m = mat('#ffffff', .25, coat=.5, sss=.1); cyl(0, 0, .5, .66, .1, m, bev=.03); p = mat('#3a1c12', .12, coat=1); random.seed(3)
    for k in range(17): a = -1.25 + 2.5 * (k % 9) / 8 + (k // 9) * .14; z = -.84 + (k // 9) * .15; r = dc.rayon(z) - .035; bille(r * math.sin(a), -r * math.cos(a), z, .085, p)
    cyl(.22, .1, .62, .1, 1.5, laque('#ff6fae'), rot=(0, .16, 0), bev=.02); [cyl(.22 + s * .16, .1, .62 + s, .104, .1, laque('#ffffff'), rot=(0, .16, 0), bev=.004) for s in (.05, .28, .51)]
def p_brulee():
    at.groupe(lambda: dc.ramequin('fraise'), (0, 0, 0), 1.15, (PI / 2 - .35, 0, 0)); at.groupe(lambda: dc.croute_(False, [(.1, -.12), (.3, .1), (.75, .02), (1.0, -.4), (.7, -.9), (.2, -.7), (.25, -.35)]), (0, -.03, .0), 1.15, (PI / 2 - .35, 0, 0)); at.groupe(dc.cuillere_, (.72, -.75, .12), .95, (.15, .55, 0))
def p_popcorn():
    w, r = laque('#fff8ea'), laque('#ff3f4f'); n = 16; R = lambda z: .62 + .16 * (z + 1) / 1.2
    for k in range(n): a, b = k * TAU / n, (k + 1) * TAU / n; me = bpy.data.meshes.new('b'); ts = np.linspace(a, b, 7); me.from_pydata([(R(z) * math.cos(t), R(z) * math.sin(t), z) for z in (-1, .2) for t in ts], [], [(i, i + 1, i + 8, i + 7) for i in range(6)]); pose(relier(bpy.data.objects.new('b', me)), r if k % 2 else w)
    tore(0, 0, .2, .78, .045, r); plaque(coeur(.24), .08, laque('#ffd21f'), (0, -.74, -.38), (-.12, 0, 0), .025); random.seed(5); L = [(0, 0, .62)] + [(.42 * math.cos(t), .42 * math.sin(t), .46) for t in np.linspace(0, TAU, 6, endpoint=False)] + [(.66 * math.cos(t), .66 * math.sin(t), .26) for t in np.linspace(.2, TAU + .2, 10, endpoint=False)] + [(-.95, -.4, -.68), (.92, -.5, -.68), (.1, -.1, .9)]
    for k, p in enumerate(L): c = [('#fff6d8', '#ffe08a'), ('#ffc2d8', '#ff7fae'), ('#fff6d8', '#ffe08a')][k % 3]; at.groupe(lambda: dc.flocon(*c, k + 3), p, .38, (random.uniform(0, 6), random.uniform(0, 6), 0))
def p_ballon():
    for n, c, x, y, z, e, r in (('chat', '#ffb81f', -.55, 0, .28, .66, -.12), ('coeur', '#ff3f6d', .56, -.1, .42, .6, .14), ('etoile', '#a35cff', .08, -.55, -.32, .52, .02)): at.groupe(lambda: dc.ballon_(n, c), (x, y, z), e, (0, r, 0)); fil([(x - r * .4, y, z - .82 * e), (x * .6, y * .5, z - 1.0 * e - .1), (.02, 0, -1.12)], .012, laque('#ffffff'))
    bille(0, 0, -1.12, .09, laque('#ffffff'))
def p_zip():
    m = mat('#ff7fb4', .7, coat=.1); s = laque('#ffe14d'); bloc(0, .1, -.15, 2.05, .6, 1.95, m, .28, seg=10); V = [(-.52, .72), (.52, .72), (.38, .35), (.2, 0), (0, -.34), (-.2, 0), (-.38, .35)]; plaque(V[::-1], .04, mat('#7a2f6a', .7, coat=0), (0, -.21, 0), bev=.004)
    at.groupe(lambda: sq.chat('calme'), (0, -.16, .52), .42, (0, 0, 0))
    for q in (-1, 1):
        for t in np.linspace(0, 1, 13): z = -.34 + 1.06 * t; bloc(q * (np.interp(z, [-.34, 0, .35, .72], [0, .2, .38, .52]) + .02), -.24, z, .11, .07, .045, s, .012, (0, q * .5, 0))
    [bloc((-1) ** k * .025, -.23, -.44 - k * .062, .12, .06, .04, s, .01) for k in range(9)]; plaque([(-.13, .12), (.13, .12), (.08, -.14), (-.08, -.14)], .12, s, (0, -.27, -.40), bev=.03); plaque(arrondi(.16, .44, .07), .07, laque('#8a5cff'), (0, -.33, -.72), bev=.025); [plaque(f, .05, laque(c), (x, -.22, z), bev=.015) for f, c, x, z in ((etoile(.14), '#fff3a8', -.72, -.1), (coeur(.12), '#ffffff', .72, .1), (coeur(.13), '#a8e8ff', -.62, -.75), (etoile(.13), '#ffffff', .66, -.68))]
def p_toupie(): at.groupe(lambda: (dc.toupie_('arc'), at.groupe(lambda: dc.axe_('arc'), (0, 0, 0), 1, (0, 0, -.3))), (0, 0, 0), 1.12, (PI / 2 - .2, .3, 0))
def p_boutons(): dc.boutons_('bonbon', 'b')
def p_poterie():
    dc.tour_(); m = mat('#1f9fc8', .14, coat=1, sss=.04); v = mat('#fff3d8', .2, coat=.8); P = [(0, 0), (.36, 0), (.42, .05), (.6, .35), (.62, .55), (.46, .85), (.27, 1.05), (.25, 1.2), (.36, 1.36), (.33, 1.37), (.2, 1.2), (.2, 1.0)]; o = tour(0, 0, -.46, P, m, 96); [tore(0, 0, -.46 + z, r, .035, v) for z, r in ((.28, .555), (.74, .555))]; tore(0, 0, .9, .345, .035, v); [plaque(fleur(.1), .05, laque('#ff8fc0'), (.62 * math.sin(a), -.62 * math.cos(a), .06), (0, 0, a), .015) for a in (-1, -.5, 0, .5, 1)]; [bille(.655 * math.sin(a), -.655 * math.cos(a), .06, .03, laque('#ffe14d')) for a in (-1, -.5, 0, .5, 1)]
def p_carillon():
    b = laque('#a8662f'); cyl(0, 0, .98, .07, 2.1, b, rot=(0, PI / 2, 0), bev=.02); [bille(s * 1.07, 0, .98, .12, laque('#ffd21f')) for s in (-1, 1)]
    for n, k, x, z, e in (('chats', 0, -.72, .28, .42), ('etoiles', 2, -.05, -.12, .46), ('cloches', 5, .68, .2, .42), ('etoiles', 7, -.62, -.72, .34), ('chats', 6, .62, -.72, .34)): at.groupe(lambda: dc.note_(n, k), (x, -.05 * k, z), e); fil([(x, -.05 * k, z + .9 * e), (x, 0, .98)], .012, laque('#ffffff'))
def p_crayon():
    at.groupe(dc.taille_, (-.32, 0, -.1), 1.0)
    c = mat('#ffd21f', .18, coat=.9); cyl(.72, 0, -.15, .17, .6, c, rot=(0, PI / 2, 0), bev=.01, v=6); cyl(1.05, 0, -.15, .175, .12, mat('#d8dfec', .2, metal=.75, coat=1), rot=(0, PI / 2, 0), bev=.01); cyl(1.18, 0, -.15, .165, .16, laque('#ff8fae'), rot=(0, PI / 2, 0), bev=.05)
    for n, k, x, y, z, r in (('rose', 1, -.55, -.75, -.72, (1.2, 0, .3)), ('arc', 2, .35, -.8, -.7, (1.1, .4, -.3)), ('menthe', 0, .95, -.7, -.66, (1.0, 0, .8)), ('arc', 1, -.4, -.1, .78, (1.3, .3, 0))): at.groupe(lambda: dc.copeau_(n, k), (x, y, z), .42, r)
def p_mouton():
    fa.mouton_('creme'); random.seed(2); L = []
    for k in range(400):
        t, q = random.uniform(0, TAU), math.sqrt(random.random()); x, z = .78 * q * math.cos(t), -.1 + .64 * q * math.sin(t)
        if math.hypot(x, z - .12) < .5 or any(math.hypot(x - a, z - b) < .15 for a, b in L): continue
        L.append((x, z)); at.groupe(lambda: fa.touffe_(fa.LAINE['rose'][len(L) % 3], 2 + len(L) % 5), (x, -.5 + .42 * q * q, z), .21, (PI / 2, random.uniform(0, 6), 0))
    for k, x in enumerate((-.17, 0, .17)): at.groupe(lambda: fa.touffe_(fa.LAINE['rose'][k], 3 + k), (x, -.45, .56 - abs(x) * .3), .2, (PI / 2, k, 0))
    for x, z, r in ((-.95, -.88, .24), (.9, -.9, .2)): at.groupe(lambda: fa.touffe_('#ff9cc4', 4), (x, -.5, z), r, (PI / 2, 0, 0))
def p_cascade(): fa.cascade_('bonbon'); [bille(x, -.12, z, .075, laque(c)) for x, z, c in ((-.4, .8, '#ff4f7d'), (.12, .35, '#ffb81f'), (.52, -.1, '#5fd04a'), (-.62, -.3, '#8a5cff'))]
def p_newton():
    fa.cadre_newton('chats'); z0 = fa.uv(0, .145)[1]; L = .55 * O_
    for k in range(5): a = -.42 if k == 0 else 0; x = (k - 2) * .156 * O_; p = (x + L * math.sin(a), -.02, z0 - L * math.cos(a)); at.groupe(lambda: fa.bille_newton('chats', k), p, .078 * O_ / .8, (0, -a, 0)); fil([(x, 0, z0), p], .008, laque('#ffffff'))
def p_neige():
    fa.scene_neige('sapin'); fa.verre_neige(); random.seed(1)
    for k in range(46): t, q = random.uniform(0, TAU), .72 * math.sqrt(random.random()); bille(q * math.cos(t), -.45, .2 + q * math.sin(t), random.uniform(.014, .03), mat('#ffffff', .5, emi=.5))
def p_zen():
    fa.plateau('sakura'); m = mat('#ff9fba', .8, coat=0)
    for x, y, r in ((-.4, .34, .3), (.45, -.35, .26)): [tore(x, y, .02, r + .1 * k, .014, m) for k in range(3)]
    [fil([(-.85, -.75 + .07 * k, .02), (-.3, -.62 + .07 * k, .02), (.0, -.78 + .07 * k, .02)], .012, m) for k in range(5)]
    for k, x, y, e in ((0, -.4, .34, .33), (3, .45, -.35, .28)): at.groupe(lambda: fa.pierre_(k), (x, y, .2), e, (-.5, 0, 0))
    at.groupe(fa.rateau_, (.5, .6, .12), .95, (0, 0, .5))
def p_pinata():
    at.groupe(lambda: fa.pinata_('lama'), (0, .1, .12), .98); random.seed(8)
    for k in range(13): at.groupe(lambda: fa.bonbon_([0, 1, 3, 4, 5][k % 5]), (-1.05 + .175 * k, -.55 + random.uniform(-.12, .12), -.88 + random.uniform(0, .05)), .15, (1.2, random.uniform(-1, 1), random.uniform(-.6, .6)))
def p_pince():
    tv.pince_fond_('rose'); tv.pince_avant_('rose'); at.groupe(lambda: tv.griffe_(1), (.12, -.1, .42), .26); fil([(.12, -.1, .68), (.12, -.1, .9)], .014, mat('#e8ecf6', .2, metal=.8, coat=1)); at.groupe(lambda: sq.chat('calme'), (.12, -.1, .40), .17)
    for f, x, z in ((sq.fraise, -.25, -.22), (sq.axolotl, .1, -.22), (sq.nuage, .45, -.22), (sq.chat, .74, -.2), (sq.axolotl, -.08, .03), (sq.fraise, .62, .06)): at.groupe(lambda: f('calme'), (x, -.02, z), .17)
def p_taupes():
    a = math.radians(42); at.groupe(lambda: tv.plateau_taupes('taupe'), (0, 0, 0), 1, (a, 0, 0))
    for i, j, n in ((0, 0, 'taupe'), (2, 0, 'taupe'), (1, 1, 'taupe'), (0, 2, 'taupe'), (2, 2, 'taupe')): y = (1 - j) * .25 * O_ / math.sin(a); at.groupe(lambda: tv.bestiole_(n), ((i - 1) * .64, y * math.cos(a) - .02, y * math.sin(a) + .12), .43)
    at.groupe(tv.maillet_, (.62, -1.0, .55), .5, (0, -.6, 0))
def p_peinture(): tv.machine_peinture('arc'); tv.disque_peint('arc'); at.groupe(lambda: tv.flacon_(5), (.62, -.1, .75), .62, (-.55, .6, 0))
def p_diamants():
    tv.cadre_d('coeur'); w = 1.716 / 14; tv.cases_d('coeur', lambda x, y, l: x - y * .9 > 1.02 or tv.gemme_(l, x, y, -.035, w * .97)); at.groupe(tv.stylo_, (.78, -.35, .75), .62, (-.75, .55, 0))
def p_mais():
    tv.epi_('jaune'); tv.feuilles_(); random.seed(3); C = tv.MAIS['jaune']; g = lambda k: bloc(0, 0, 0, 1.86, 1.3, 1.86, mat(C[k % 6], .14, coat=1, sss=.22), .62, seg=8)
    for j in range(14):
        for i in range(7):
            if 3 <= j <= 8: continue
            a = (i - 3) * .42; v = .125 + j * .0455; r = tv.rayon_m(v) * O_ * .95; at.groupe(lambda: g(i * 5 + j * 3), (r * math.sin(a), -r * math.cos(a), fa.uv(0, v)[1]), .054, (0, 0, a))
    for k in range(16): at.groupe(lambda: g(k), (-1.02 + .136 * k, -.75 + random.uniform(-.1, .1), -.98 + random.uniform(0, .05)), .068, (random.uniform(-.5, .5), random.uniform(0, 3), 0))
def p_gratter(): me.carte_('coeur', 'a'); me.pellicule('coeur', lambda X, Y: X * .8 + Y - .52 + .05 * np.sin(X * 26) + .03 * np.sin(Y * 41), pel='#7d8aa8'); at.groupe(me.piece_, (.60, -.42, .02), .27, (0, .3, 0))
def p_gazon(): me.gazon_('prairie', 'a', lambda x, y: x + .10 * np.sin(y * 4) > .12); at.groupe(me.tondeuse_, (.10, .22, .34), .42, (-PI / 2, 0, 0))
def p_vis():
    a = math.radians(42); at.groupe(lambda: me.planche_('bois'), (0, 0, 0), .92, (a, 0, 0)); pos = lambda u, v, z: ((lambda x, y: (x * .92, (y * math.cos(a) - z * math.sin(a)) * .92, (y * math.sin(a) + z * math.cos(a)) * .92))(*me.sol_v(u, v)))
    for i, (u, v) in enumerate(me.TROUS_V): z = .5 if i in (2, 5) else .02; at.groupe(lambda: (me.tete_v('#ff5f6e', i), z > .1 and me.tige_v(i)), pos(u, v, z), .92, (a, 0, 0))
    p = pos(.613, .25, .62); at.groupe(me.perceuse_, (p[0], p[1], p[2] + .56), .56)
def p_gigogne():
    for k, x, y, e, ouvert in ((0, -.42, .12, .78, 0), (1, .45, .1, .62, 0), (3, .06, -.42, .36, 0)): at.groupe(lambda: (me.moitie('poupee', k, 0), me.moitie('poupee', k, 1)), (x, y, -.98 + e), e)
def p_artifice():
    me.nuit_('ville')
    for x, z, R, n, q in ((.30, .48, .36, 20, 0), (-.22, .10, .30, 18, 1), (.62, -.08, .20, 14, 3)):
        c = me.FUSEES[q]; [(bille(x + r * R * math.cos(t), -.2, z + r * R * math.sin(t), .02 * (.5 + r * .6), mat(c[w == 1], .4, emi=1.0))) for k in range(n) for t in [k * TAU / n] for w, r in enumerate((.35, .55, .75, 1.0))]
    at.groupe(lambda: me.fusee_(1), (-.55, -.5, -.62), .30, (0, .25, 0))
O_ = 2.2
NICHES = {'squishy': ('#ff5a4f', lambda: groupe(lambda: sq.chat('calme'), (0, .3, 0), (0, 0, -.12), .95)), 'slime': ('#ff9fd0', lambda: groupe(p_slime, (0, 0, 0), (0, 0, 0), .98)),
    'bulles': ('#1fb8f0', lambda: groupe(p_bulles, (0, .1, -.02), (-.16, 0, .16), 1.04)), 'popit': ('#7a4dff', lambda: groupe(p_popit, (0, .1, -.02), (-.14, 0, -.16), 1.04)),
    'clavier': ('#17b897', lambda: groupe(p_clavier, (0, 0, -.12), (-.35, 0, .16), 1.06)), 'savon': ('#8ee35c', lambda: groupe(p_savon, (0, .1, -.18), (0, 0, .48), .94)),
    'billes': ('#ff6fae', lambda: groupe(p_billes, (0, .1, 0), (0, 0, 0), 1.04)), 'coquille': ('#ff8a1f', lambda: groupe(p_coquille, (0, .1, 0), (0, 0, .1), .84)),
    'sable': ('#2f86f5', lambda: groupe(p_sable, (0, .1, 0), (0, 0, 0), .98)), 'creme': ('#ff6a86', lambda: groupe(p_creme, (0, .1, 0), (0, 0, 0), 1.02)),
    'gelee': ('#12a874', lambda: groupe(p_gelee, (0, .2, 0), (0, 0, 0), .98)), 'dominos': ('#8a4df5', lambda: groupe(p_dominos, (0, .1, 0), (0, 0, 0), .95)),
    'papier': ('#ff8a3c', lambda: groupe(p_papier, (0, .1, 0), (0, 0, 0), 1.0)), 'jet': ('#19b5e8', lambda: groupe(p_jet, (0, .1, 0), (0, 0, 0), .98)), 'film': ('#ff7ab8', lambda: groupe(p_film, (0, .1, 0), (0, 0, 0), 1.06)),
    'presse': ('#2fc08a', lambda: groupe(p_presse, (0, .2, 0), (0, 0, 0), 1.06)), 'cire': ('#5a5cf0', lambda: groupe(p_cire, (0, .2, 0), (0, 0, 0), 1.0)),
    'the': ('#ffb04f', lambda: groupe(p_the, (0, .1, 0), (0, 0, 0), 1.02)), 'brulee': ('#ff6b5a', lambda: groupe(p_brulee, (0, .3, 0), (0, 0, 0), .98)), 'popcorn': ('#2fbfe0', lambda: groupe(p_popcorn, (0, .1, 0), (0, 0, 0), 1.04)),
    'ballon': ('#5fc8ff', lambda: groupe(p_ballon, (0, .1, 0), (0, 0, 0), 1.08)), 'zip': ('#ffc22e', lambda: groupe(p_zip, (0, .2, 0), (0, 0, 0), 1.02)), 'toupie': ('#18bfa0', lambda: groupe(p_toupie, (0, .2, 0), (0, 0, 0), 1.0)),
    'boutons': ('#ff8f2e', lambda: groupe(p_boutons, (0, .2, 0), (-.12, 0, .1), 1.04)), 'poterie': ('#a6c94a', lambda: groupe(p_poterie, (0, .2, 0), (0, 0, 0), 1.08)), 'carillon': ('#38348c', lambda: groupe(p_carillon, (0, .1, 0), (0, 0, 0), 1.08)), 'crayon': ('#ff86b0', lambda: groupe(p_crayon, (0, .2, 0), (0, 0, 0), 1.0)),
    'mouton': ('#7fd06a', lambda: groupe(p_mouton, (0, .2, 0), (0, 0, 0), 1.06)), 'cascade': ('#4a6cf0', lambda: groupe(p_cascade, (0, .3, 0), (-.08, 0, 0), 1.04)), 'newton': ('#ffb93a', lambda: groupe(p_newton, (0, .2, 0), (0, 0, 0), 1.08)),
    'neige': ('#5f8df2', lambda: groupe(p_neige, (0, .1, 0), (0, 0, 0), 1.06)), 'zen': ('#e58f6a', lambda: groupe(p_zen, (0, .2, 0), (PI / 2 - .3, 0, 0), 1.0)), 'pinata': ('#ff62a8', lambda: groupe(p_pinata, (0, .2, 0), (0, 0, 0), 1.08)),
    'pince': ('#3fa9f5', lambda: groupe(p_pince, (0, .3, 0), (0, 0, 0), 1.06)), 'taupes': ('#8fd05a', lambda: groupe(p_taupes, (0, .3, 0), (0, 0, 0), 1.02)), 'peinture': ('#ff8a5c', lambda: groupe(p_peinture, (0, .2, 0), (PI / 2 - .3, 0, 0), 1.0)),
    'diamants': ('#8a6bff', lambda: groupe(p_diamants, (0, .2, 0), (PI / 2 - .25, 0, 0), 1.0)),
    'gratter': ('#ff7a9e', lambda: groupe(p_gratter, (0, .3, 0), (0, 0, 0), 1.02)), 'gazon': ('#3fae6a', lambda: groupe(p_gazon, (0, .2, 0), (PI / 2 - .5, 0, 0), 1.0)), 'vis': ('#2fa8d8', lambda: groupe(p_vis, (-.04, .3, -.24), (0, 0, 0), .84)), 'gigogne': ('#f2b02e', lambda: groupe(p_gigogne, (0, .3, 0), (0, 0, 0), 1.06)), 'artifice': ('#4a3aa8', lambda: groupe(p_artifice, (0, .3, 0), (0, 0, 0), 1.02)),
    'mais': ('#2fbfa0', lambda: groupe(p_mais, (0, .3, 0), (0, 0, 0), 1.1))}
JAUNE = '#ffcb1f'
def niche(nom):
    vider(); c, f = NICHES[nom]; W, P = 2.75, 1.7; ext = arrondi(3.0, 3.0, .5, 14); inn = arrondi(W, W, .42, 14); n = len(inn); m = mat(c, .55, coat=.1)
    vs = [(x, -.55, z) for x, z in inn] + [(x, P, z) for x, z in inn]; fs = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))]
    me = bpy.data.meshes.new('n'); me.from_pydata(vs, [], fs); o = relier(bpy.data.objects.new('n', me)); pose(o, m); o.data.polygons[-1].use_smooth = False
    fil([(x, -.55, z) for x, z in arrondi(W + .1, W + .1, .46, 5)], .115, mat('#ffe9ae', .3, coat=.6), True)
    f(); bpy.context.view_layer.update(); bas = min((o.matrix_world @ Vector(v)).z for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.name != 'n' and (o.parent) for v in o.bound_box)
    for o in bpy.data.objects:
        if o.type == 'EMPTY' and o.parent is None: o.location.z += -W / 2 - bas + .02
    lampe((-2.4, -5, 3.6), 2, 330, '#fff4e0', (0, .3, -.2)); lampe((3, -5, 0), 3, 120, '#ffe6f2'); lampe((0, -1.2, 1.2), .8, 16, '#ffffff', (0, .4, -.6)); monde('#ffffff', .62)
    camera((0, -11, .9), (0, 0, .0), 124); rendre(f'{D}/niches/{nom}.webp', 640, spp=56)
def logo():
    vider(); studio(1.0); cs = ['#ff3f6d', '#ff7a1f', '#fffaf0', '#35c95a', '#22aef0', '#8f55ff']; x = 0; pos = []
    lettres = [('B', 1.02), ('Ó', 1.14), ('P', 1.0), (' ', .42), ('P', 1.0), ('O', 1.14), ('P', .9)]; tot = sum(w for _, w in lettres); x = -tot / 2; k = 0
    for l, w in lettres:
        if l != ' ':
            z = [.06, -.05, .05, -.06, .07, -.04][k]; texte(l, x + w / 2, 0, z + (.09 if l == 'Ó' else 0), 1.5, mat(cs[k], .22, coat=.8, sss=.12), .12, .115, (0, [-.07, .05, -.04, .06, -.05, .07][k], 0)); k += 1
        x += w
    camera((0, -14, 1.6), (0, 0, .06), 72); rendre(f'{D}/logo.webp', 1200, 460, spp=64)
def fond(nom):                                                      # grand décor coloré : centre libre, objets au bord
    vider(); c = NICHES[nom][0]; m = mat(c, .7, coat=0); cs = {'squishy': ['#ff8a7f', '#ffd23a', '#ffb3c7'], 'slime': ['#a65bff', '#ff7fc4', '#fff0a0'], 'bulles': ['#7fdcff', '#ffe14d', '#ff8fc0'], 'popit': ['#a98bff', '#ff6fb0', '#ffd23a'], 'clavier': ['#6fe3c4', '#ffb03a', '#fff3d6'], 'savon': ['#4fb83f', '#ff5f7e', '#fff4e0'], 'billes': ['#ffb0d2', '#ffcf2e', '#5fd0f0'], 'coquille': ['#ffb35c', '#ffe14d', '#ff5f9e'], 'sable': ['#7fc4ff', '#ffd98a', '#ff7a59'], 'creme': ['#ffb0c0', '#fff3d6', '#ffd23a'], 'gelee': ['#5fe0a8', '#ffb03a', '#ff5f7e'], 'dominos': ['#bfa0ff', '#ffd23a', '#ff6fb0'], 'papier': ['#ffc07a', '#fff3d6', '#5fc8ff'], 'jet': ['#9fe6ff', '#ffffff', '#ffd23a'], 'film': ['#ffc0dc', '#c9a0ff', '#ffe27a'], 'presse': ['#8fe6c0', '#ffd23a', '#ff8fa6'], 'cire': ['#9aa0ff', '#ffd23a', '#ff7a8f'], 'the': ['#ffd9a0', '#b98cff', '#ff8fb0'], 'brulee': ['#ffa590', '#ffe27a', '#ffc0d0'], 'popcorn': ['#8fe6f8', '#fff3c0', '#ff6f7f'], 'ballon': ['#a8e4ff', '#ffd23a', '#ff8fc0'], 'zip': ['#ffe08a', '#ff8fc0', '#6fc8ff'], 'toupie': ['#7fe6d0', '#ffd23a', '#a98bff'], 'boutons': ['#ffc07a', '#ff6fa8', '#5fd0f0'], 'poterie': ['#d0ea8a', '#ff9a7a', '#5fc8d8'], 'carillon': ['#6a62d8', '#ffd23a', '#ff8fc8'], 'crayon': ['#ffb8d0', '#ffd84a', '#8fd8ff'], 'mouton': ['#b4ea9a', '#fff6e4', '#ff9cc4'], 'cascade': ['#8aa2ff', '#ffd23a', '#ff8fc0'], 'newton': ['#ffdc8a', '#ff8fa6', '#8fd0ff'], 'neige': ['#a8c4ff', '#ffffff', '#ffb0c8'], 'zen': ['#ffc4a6', '#fff0dc', '#8fd8b8'], 'pinata': ['#ff9cc8', '#ffd23a', '#6fd8f0'], 'pince': ['#8fd0ff', '#ff8fc0', '#ffd23a'], 'taupes': ['#c4ee9a', '#ffd23a', '#ff9c7a'], 'peinture': ['#ffb894', '#7fdcf0', '#ffe14d'], 'diamants': ['#b9a4ff', '#ff8fc0', '#7fe6f0'], 'mais': ['#86e6cc', '#ffd84a', '#ff9c7a'], 'gratter': ['#ffb0c8', '#ffd84a', '#8fe0f0'], 'gazon': ['#8fdc9c', '#ffd84a', '#ff9cc4'], 'vis': ['#8fd8f0', '#ffc93a', '#ff8f9c'], 'gigogne': ['#ffd98a', '#ff8fa8', '#7fdcc0'], 'artifice': ['#8f7ff0', '#ff8fc0', '#ffd84a']}[nom]
    bloc(0, 1.2, 0, 40, .2, 30, m); random.seed(nom); ms = [mat(q, .45, coat=.35, sss=.1) for q in cs] + [mat(c, .5, coat=.2)]; mis = []
    for k in range(400):
        x, z = random.uniform(-8.4, 8.4), random.uniform(-5.4, 5.4); r = random.choice([.22, .35, .5, .75, 1.15])
        if (x / 5.6) ** 2 + (z / 4.1) ** 2 < 1.12 or any(math.hypot(x - a, z - b) < r + q + .12 for a, b, q in mis) or len(mis) > 46: continue
        mis.append((x, z, r)); mm = random.choice(ms); y = 1.1; t = random.randrange(5); ry = random.uniform(-.5, .5)
        if t == 0: bille(x, y, z, r, mm, (1, .75, 1))
        elif t == 1: plaque(etoile(r * 1.05, .6), r * .5, mm, (x, y - r * .2, z), (0, ry, 0), r * .16, 6)
        elif t == 2: plaque(coeur(r), r * .5, mm, (x, y - r * .2, z), (0, ry, 0), r * .16, 6)
        elif t == 3: tore(x, y - r * .2, z, r * .68, r * .3, mm, (PI / 2 + ry * .5, ry * .5, 0))
        else: plaque(fleur(r), r * .45, mm, (x, y - r * .2, z), (0, ry, 0), r * .14, 6); bille(x, y - r * .45, z, r * .3, ms[(k + 1) % 3], (1, .5, 1))
    lampe((-6, -9, 8), 4, 2300, '#fff4e4', (0, 1, 0)); lampe((8, -8, -2), 6, 500, '#ffe6f2', (0, 1, 0)); monde('#ffffff', .55); camera((0, -30, 0), (0, 0, 0), 66); rendre(f'{D}/fonds/{nom}.webp', 1600, 1000, spp=32, transparent=False, q=80)

# ---- icônes d'interface
I = {}
def ic(c):
    def d(f): I[f.__name__[2:]] = (c, f); return f
    return d
B = lambda: mat('#ffffff', .25, coat=.7)
def pastille(c): return laque(c)
R90 = (PI / 2, 0, 0)
@ic('#ff5f7e')
def i_retour(m): plaque([(-.95, 0), (-.1, .8), (-.1, .36), (.9, .36), (.9, -.36), (-.1, -.36), (-.1, -.8)], .4, m, bev=.13, seg=8)
def hp(m): bloc(-.62, 0, 0, .5, .5, .62, m, .12, seg=6); maille(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=48, radius1=.28, radius2=.78, depth=.62), (-.2, 0, 0), (0, PI / 2, 0), m, .09, 6)
@ic('#1fa8f0')
def i_son(m): hp(m); [fil([(.28 + r * math.cos(a), 0, r * math.sin(a)) for a in (-.85, -.4, 0, .4, .85)], .085, laque('#ffc91f')) for r in (.22, .52)]
@ic('#8e97ad')
def i_muet(m): hp(m); [fil([(.38, 0, s * .3), (.95, 0, -s * .3)], .1, laque('#ff4a5e')) for s in (-1, 1)]
@ic('#8f55ff')
def i_bruits(m): plaque(arrondi(1.9, 1.25, .42), .42, m, (0, 0, .15), bev=.13, seg=8); plaque([(-.5, 0), (.02, 0), (-.55, -.5)], .34, m, (0, 0, -.4), bev=.09); texte('POP', 0, -.24, .15, .72, B(), .05, .02)
@ic('#ff9a1f')
def i_vibre(m): bloc(0, 0, 0, .8, .26, 1.5, m, .13, (0, .2, 0), 8); bloc(0, -.12, .02, .6, .1, 1.12, laque('#fff2cf'), .05, (0, .2, 0)); [fil([(s * (.68 + .1 * k), 0, -.32 - .1 * k), (s * (.8 + .12 * k), 0, 0), (s * (.68 + .1 * k), 0, .32 + .1 * k)], .06, laque('#ff5f9e')) for s in (-1, 1) for k in (0, 1.8)]
@ic('#22b573')
def i_auto(m): cyl(0, 0, 0, .92, .36, m, rot=R90, bev=.13); plaque([(-.28, .46), (.5, 0), (-.28, -.46)], .2, B(), (0, -.2, 0), bev=.07)
@ic('#ff4f97')
def i_neuf(m):
    a = np.linspace(.6, TAU - .35, 9); fil([(.62 * math.cos(q), 0, .62 * math.sin(q)) for q in a], .17, m); plaque([(-.36, .0), (.36, .0), (0, .5)], .3, m, (.62 * math.cos(.45), 0, .62 * math.sin(.45) - .2), (0, PI - .3, 0), .07)
@ic('#4a5bd8')
def i_ambiance(m): [bille(x, 0, z, r, m) for x, z, r in ((-.45, .0, .4), (.1, .2, .52), (.58, -.02, .36), (0, -.1, .4))]; [bille(x, -.1, -.68, .12, laque('#5fd8ff'), (.8, .8, 1.4)) for x in (-.45, .05, .52)]
@ic('#3f8cff')
def i_pluie(m): plaque([(.62 * math.sin(a) * math.sin(a / 2) ** 1.1 * 1.05, .95 * math.cos(a)) for a in np.linspace(0, TAU, 60, endpoint=False)], .5, m, bev=.16, seg=8); bille(-.2, -.27, -.38, .13, B(), (.8, .4, 1.4), (0, .4, 0))
@ic('#16b8c9')
def i_mer(m): [fil([(x, 0, z + .16 * math.sin(x * 4.4 + p)) for x in np.linspace(-.85, .85, 9)], .15, q) for z, p, q in ((.5, 0, laque('#7fe8ee')), (0, .8, m), (-.5, 1.6, laque('#1f7fd8')))]
@ic('#ff6a1f')
def i_feu(m): p = lambda k: [(k * (.72 * math.sin(a) * math.sin(a / 2) ** 1.2 + .22 * math.cos(a / 2) ** 4), k * math.cos(a)) for a in np.linspace(0, TAU, 60, endpoint=False)]; plaque(p(1), .45, m, bev=.14, seg=8); plaque(p(.55), .3, laque('#ffd21f'), (0, -.2, -.35), bev=.09, seg=6)
@ic('#ffb04a')
def i_chat(m): o = sq.chat('calme')
@ic('#2faa4f')
def i_foret(m): cyl(0, 0, -.75, .16, .45, laque('#9a5f35')); [cyl(0, 0, z, r, .72, m, .05, .06) for r, z in ((.8, -.3), (.64, .14), (.46, .56))]
@ic('#3a2340')
def i_contraste(m): cyl(0, 0, 0, .9, .34, B(), rot=R90, bev=.1); plaque([(.0, -.9)] + [(.9 * math.cos(a), .9 * math.sin(a)) for a in np.linspace(-PI / 2, PI / 2, 30)], .40, m, bev=.03)
@ic('#7a4dff')
def i_calme(m): plaque([(.86 * math.cos(a), .86 * math.sin(a)) for a in np.linspace(.75, TAU - .75, 40)] + [(.50 + .60 * math.cos(a), .60 * math.sin(a)) for a in np.linspace(TAU - 1.5, 1.5, 28)], .42, m, bev=.03, seg=5); plaque(etoile(.3, .55), .26, laque('#ffd21f'), (.5, -.1, .0), bev=.07)
def icone(nom): vider(); studio(1.0); c, f = I[nom]; f(laque(c)); camera((0, -9.6, 1.5), (0, 0, 0), 128 if nom != 'chat' else 118); rendre(f'{D}/icones/{nom}.webp', 160, spp=48)
def favicon(): vider(); studio(); sq.pieuvre('calme'); camera((0, -9.6, 1.5), (0, 0, .1), 118); rendre(f'{D}/favicon.png', 192, spp=48)
def partage():                                                      # image de partage 1200×630
    vider(); bloc(0, 2.2, 0, 40, .2, 30, mat(JAUNE, .6)); bloc(0, 0, -2.1, 40, 8, .2, mat(JAUNE, .6))
    for n, x, y, e in (('chat', -2.9, 0, .8), ('pieuvre', -1.05, -.6, .82), ('grenouille', .85, 0, .8), ('fraise', 2.75, -.5, .78)): groupe(lambda: sq.S[n]('calme'), (x, y, -1.3), (0, 0, x * -.05), e)
    cs = ['#ff3f6d', '#ff7a1f', '#ffffff', '#35c95a', '#22aef0', '#8f55ff']; x = -3.0
    for k, (l, w) in enumerate((('B', 1.0), ('Ó', 1.12), ('P', 1.3), ('P', 1.0), ('O', 1.12), ('P', .9))): texte(l, x + .5, .6, 1.05, 1.45, mat(cs[k], .22, coat=.8, sss=.12), .12, .11); x += w
    lampe((-4, -8, 7), 4, 1250, '#fff4e4'); lampe((6, -7, 1), 5, 350, '#ffe6f2'); monde('#ffffff', .6); camera((0, -17, 1.4), (0, 0, -.1), 74); rendre(f'{D}/partage.png', 1200, 630, spp=48, transparent=False)
TOUT = {'logo': logo, 'favicon': favicon, 'partage': partage, **{'niche-' + n: (lambda n=n: niche(n)) for n in NICHES}, **{'fond-' + n: (lambda n=n: fond(n)) for n in NICHES}, **{'icone-' + n: (lambda n=n: icone(n)) for n in I}}
if __name__ == '__main__':
    for n in arguments()[1:] or TOUT: TOUT[n]()
