# BÓP POP — 12 squishies et 4 coquilles. blender -b --factory-startup -P squishies.py -- <dossier> [noms…]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
S = {}
def jouet(f): S[f.__name__] = f; return f
def corps(e=(1, .85, .9), z=0, r=1, m=None, plat=.0, poire=0):       # boule molle posée, un peu lourde du bas
    o = bille(0, 0, 0, r, m)
    for v in o.data.vertices:
        x, y, h = v.co; k = 1 + poire * -h; v.co = (x * k, y * k, h)
        if h < -.55 * r: v.co.z = -.55 * r + (h + .55 * r) * .45
    for v in o.data.vertices: v.co = (v.co.x * e[0], v.co.y * e[1], v.co.z * e[2] + z)
    return o

@jouet
def chat(t):
    m = mou('#ffb35c'); cr = mou('#fff3dc'); parts = [corps(poire=.08)]
    for s in (-1, 1): parts.append(maille(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=32, radius1=.36, radius2=.06, depth=.6), (s * .56, 0, .82), (0, s * .38, 0), None))
    o = fondre(parts, .035, 14, m)
    for s in (-1, 1): p, n = sur_face(o, s * .57, .8); bille(*(p - n * .03), .17, mou('#ff7f9c'), (.75, .3, 1.1), (0, s * .38, 0))
    bille(0, -.5, -.3, .52, cr, (1.1, .72, .72)); q = bille(0, 0, 0, .01, cr)
    for x in (-.17, 0, .17): p, n = sur_face(o, x, .62); bille(*(p - n * .02), .06, mou('#f0803a'), (.8, .4, 2.1), n.to_track_quat('-Y', 'Z').to_euler())
    for s in (-1, 1): bille(s * .3, -.8, -.6, .17, cr, (1.1, 1, .8))
    fil([(.85, .3, -.4), (1.2, .1, -.2), (1.18, 0, .2), (1.02, -.02, .38)], .14, m, rayons=[1, 1, 1, .85]); visage(o, .16, 1.2, .3, t, bouche='chat')
@jouet
def panda(t):                                                       # bánh bao panda
    b = mou('#fffaf0'); n = mou('#3b3350'); o = corps((1.08, .9, .86), m=b)
    for i in range(10): a = i * TAU / 10; fil([(.1 * math.cos(a), .1 * math.sin(a) - .05, .86), (.3 * math.cos(a + .4), .3 * math.sin(a + .4) - .05, .83), (.52 * math.cos(a + .7), .5 * math.sin(a + .7) - .05, .7)], .055, b, rayons=[.9, 1.1, .3])
    bille(0, -.05, .89, .12, b)
    for s in (-1, 1): bille(s * .72, 0, .62, .27, n, (1, .7, 1)); p, q = sur_face(o, s * .37, .14); bille(*(p - q * .05), .25, n, (.95, .35, 1.15), (0, s * -.5, 0)); bille(s * .95, -.35, -.25, .2, n, (.8, .9, 1.2)); bille(s * .42, -.72, -.5, .22, n, (1, .9, .75)); bille(s * .42, -.9, -.48, .1, mou('#ff8fab'), (1, .4, .8))
    bille(0, -.93, .02, .055, n, (1.3, .6, .9))
    if t == 'calme': [bille(s * .37, -.93, .15, .09, mat('#ffffff', .1, coat=1), (1, .6, 1.1)) and bille(s * .36, -.99, .14, .055, mat('#1d1428', .1, coat=1)) and bille(s * .36 - .02, -1.03, .17, .02, mat('#ffffff', .2, emi=1)) for s in (-1, 1)]
    else: [fil([(s * .47, -.92, .23), (s * .33, -.98, .15), (s * .47, -.94, .07)], .024, mat('#ffffff', .3, emi=.4)) for s in (-1, 1)]
    visage(o, .02, 1.1, 3, 'calme', joue=None, bouche='sourire' if t == 'calme' else 'o'); [bille(*(sur_face(o, s * .66, -.12)[0]), .1, mat('#ff8fab', .6), (1.2, .3, .8)) for s in (-1, 1)]
@jouet
def avocat(t):
    vert = mou('#3f9b46'); clair = mou('#d9ef7d')
    def forme(k, y, ep, m):
        o = bille(0, y, 0, 1, m)
        for v in o.data.vertices: x, yy, z = v.co; w = 1 - .34 * max(0, z) ** 1.2 + .06 * max(0, -z); v.co = (x * w * k * .86, yy * ep, (z * 1.08) * k)
        return o
    forme(1, 0, .62, vert); o = forme(.87, -.2, .5, clair); bille(0, -.62, -.36, .4, mat('#a3602f', .25, coat=.8), (1, .55, 1)); visage(o, .28, 1.05, .22, t)
    for s in (-1, 1): bille(s * .82, -.3, -.2, .15, vert, (.8, .8, 1.3), (0, s * -.6, 0)); bille(s * .34, -.35, -1.0, .17, vert, (1, 1.1, .8))
    bille(0, 0, 1.08, .07, mat('#8a5a34'), (.8, .8, 1.5)); bille(.17, 0, 1.13, .16, mou('#6fce4f'), (1.2, .5, .5), (0, -.4, 0))
@jouet
def pieuvre(t):
    m = mou('#ff5fa2'); p = [bille(0, 0, .25, .9, None, (1, .92, .88))]
    for i in range(8):
        a = i * TAU / 8 + .39; c, s = math.cos(a), math.sin(a); p += [bille(c * k, s * k * .8, z, r, None) for k, z, r in ((.55, -.35, .32), (.74, -.55, .28), (.93, -.68, .23), (1.09, -.62, .17))]
    o = fondre(p, .035, 8, m); visage(o, .2, 1.25, .28, t, bouche='o', joue='#ffd0e0')
    for x, z, r in ((-.42, .86, .11), (.1, 1.0, .08), (.48, .78, .13)): q, n = sur_face(o, x, z); bille(*(q - n * .02), r, mou('#ffa3cb'), (1, .3, 1), n.to_track_quat('-Y', 'Z').to_euler())
@jouet
def fraise(t):
    o = bille(0, 0, 0, 1, mou('#ff3b4e'))
    for v in o.data.vertices: x, y, z = v.co; w = 1.02 - .32 * max(0, -z) ** 1.3 + .02 * z; v.co = (x * w, y * w * .9, z * 1.0 - .05)
    for j, z in enumerate((.55, .28, 0, -.3, -.58)):
        for i in range(-3, 4):
            x = (i + (j % 2) * .5) * .34
            if abs(x) < .98 - .25 * abs(z) and not (abs(x) < .62 and -.14 < z < .35): p, n = sur_face(o, x, z); bille(*(p - n * .008), .05, mat('#ffd75e', .4), (.7, .4, 1.15), n.to_track_quat('-Y', 'Z').to_euler())
    v = mou('#3fae4b')
    for i in range(7): a = i * TAU / 7; bille(.36 * math.cos(a), .36 * math.sin(a), .9 - .02 * (i % 2), .33, v, (1.15, .52, .26), (0, .42, a))
    fil([(0, 0, .88), (.02, 0, 1.1), (.12, 0, 1.24)], .075, v); visage(o, .12, 1.15, .28, t, joue='#ffa0a8')
@jouet
def canard(t):
    j = mou('#ffd12e'); orx = mat('#ff8a1f', .35, coat=.4); o = fondre([corps((1, .9, .72), z=-.3), bille(0, -.06, .45, .72, None)], .035, 10, j)
    for s in (-1, 1): bille(s * .95, -.05, -.25, .34, j, (.45, .9, .75), (0, s * -.3, 0)); bille(s * .34, -.72, -.78, .2, orx, (1.1, 1.3, .45))
    p, n = sur_face(o, 0, .38); bille(p.x, p.y - .05, p.z, .2, orx, (1.35, .85, .42)); bille(p.x, p.y - .03, p.z - .08, .16, mat('#ef6f12', .35), (1.2, .85, .4 if t == 'calme' else .75))
    fil([(0, 0, 1.1), (.04, 0, 1.28), (.17, 0, 1.33)], .055, j); fil([(0, 0, 1.1), (-.05, 0, 1.24), (-.15, 0, 1.24)], .045, j); visage(o, .55, 1.05, .32, t, bouche='rien') if t == 'calme' else visage_yeux(o, .55)
def visage_yeux(o, z):
    a = {ob.name for ob in bpy.data.objects}; visage(o, z, 1.05, .32, 'presse')
    neufs = [ob for ob in bpy.data.objects if ob.name not in a]
    for ob in neufs[-2:]: bpy.data.objects.remove(ob)
@jouet
def nuage(t):
    m = mou('#eaf7ff'); 
    for r, c in ((1.12, '#ff5d6c'), (.99, '#ffa63d'), (.86, '#ffe14d'), (.73, '#53d46b'), (.60, '#3fb2ff'), (.47, '#a77bff')): fil([(r * math.cos(a), .28, -.12 + r * math.sin(a)) for a in np.linspace(0, PI, 9)], .068, mou(c))
    o = fondre([bille(x, y, z, r, None) for x, y, z, r in ((0, -.05, .05, .62), (-.55, 0, -.12, .5), (.55, 0, -.12, .5), (-.95, 0, -.32, .34), (.95, 0, -.32, .34), (.28, -.08, .3, .45), (-.3, -.06, .22, .42), (0, -.1, -.35, .5), (.5, 0, -.42, .38), (-.5, 0, -.42, .38))], .035, 6, m)
    visage(o, -.02, 1.2, .28, t)
    for s, c in ((-1, '#ffe14d'), (1, '#ff7fb0')): plaque(etoile(.17, .58), .1, mou(c), (s * .82, -.42, -.62), (0, s * .2, 0), .035)
@jouet
def grenouille(t):
    m = mou('#5fd13f'); o = fondre([corps((1.1, .9, .8), poire=.08), bille(-.52, -.05, .7, .34, None), bille(.52, -.05, .7, .34, None)], .035, 8, m)
    bille(0, -.42, -.36, .62, mou('#e6f7a6'), (1.15, .72, .72)); noir = mat('#2b2140', .12, coat=1)
    for s in (-1, 1):
        p, n = sur_face(o, s * .52, .74)
        if t == 'calme': bille(*p, .17, mat('#ffffff', .2, coat=.8), (1, .4, 1)); bille(p.x, p.y - .05, p.z, .115, noir, (1, .4, 1.1)); bille(p.x - .04, p.y - .1, p.z + .05, .035, mat('#ffffff', .2, emi=1))
        else: fil([(p.x + s * .12, p.y, p.z + .1), (p.x - s * .08, p.y - .04, p.z), (p.x + s * .12, p.y, p.z - .1)], .03, noir)
        p, n = sur_face(o, s * .66, .18); bille(*(p - n * .02), .12, mat('#ff8fa3', .6), (1.2, .3, .8)); bille(s * .5, -.78, -.55, .19, m, (1.3, 1, .7))
    if t == 'calme': fil([sur_face(o, x, .2 - .13 * (1 - (x / .4) ** 2))[0] for x in (-.4, -.2, 0, .2, .4)], .022, noir)
    else: p, n = sur_face(o, 0, .1); bille(*p, .16, noir, (1.3, .3, 1)); bille(p.x, p.y - .04, p.z - .07, .1, mat('#ff6f86', .4), (1.2, .4, .7))
    bille(.0, -.15, .84, .12, mou('#ff7fb8')); [bille(.13 * math.cos(a), -.15, .84 + .13 * math.sin(a), .09, mou('#fff2a8' if i % 1 else '#ffffff')) for i, a in enumerate(k * TAU / 5 for k in range(5))]; bille(0, -.27, .84, .07, mou('#ffc93d'))
@jouet
def axolotl(t):
    m = mou('#ff9ec4'); b = mou('#ff4f8b'); o = corps((1.18, .88, .82), m=m)
    for s in (-1, 1):
        for a, l in ((.75, .62), (.3, .7), (-.12, .58)):
            d = Vector((s * math.cos(a), .1, math.sin(a))); p = Vector((s * .95, 0, .18 + a * .45)); fil([p, p + d * l * .5 + Vector((0, 0, .04)), p + d * l + Vector((0, 0, .1))], .1, b, rayons=[1, .9, .45])
            for k in (.35, .6, .85): bille(*(p + d * l * k + Vector((0, -.03, .13))), .075, b, (.8, .8, 1.2)); bille(*(p + d * l * k + Vector((0, -.03, -.07))), .07, b, (.8, .8, 1.1))
        bille(s * .5, -.68, -.5, .18, m, (1.2, 1, .75))
    visage(o, .06, 1.2, .46, t, joue='#ff5f8f'); [bille(*(sur_face(o, x, z)[0]), r, b, (1, .25, 1)) for x, z, r in ((-.2, .52, .05), (.05, .6, .04), (.25, .5, .055))]
@jouet
def toast(t):
    c = mou('#c9772f'); mie = mou('#ffe3a6'); f = lambda k: [(x * k, z * k) for x, z in [(-.78, -.85), (.78, -.85), (.84, -.78), (.84, .2)] + [(.62 + .36 * math.cos(a), .48 + .34 * math.sin(a)) for a in np.linspace(-.7, 2.0, 12)] + [(0, .74)] + [(-.62 + .36 * math.cos(a), .48 + .34 * math.sin(a)) for a in np.linspace(PI - 2.0, PI + .7, 12)] + [(-.84, .2), (-.84, -.78)]]
    plaque(f(1.08), .72, c, bev=.17, seg=8); plaque(f(.93), .5, mie, (0, -.2, .0), bev=.1, seg=6); o = plaque(f(.93), .02, None, (0, -.44, 0))
    beurre = mat('#ffd83a', .25, coat=.7, sss=.2); bloc(.3, -.5, .56, .42, .16, .34, beurre, .07, (0, -.25, 0)); fil([(.2, -.47, .42), (.14, -.48, .24), (.13, -.48, .1)], .06, beurre, rayons=[1, .9, 1.25]); visage(o, -.12, 1.3, .27, t); bpy.data.objects.remove(o)
    for s in (-1, 1): bille(s * .98, -.1, -.2, .15, c, (.9, .9, 1.3), (0, s * -.6, 0)); bille(s * .36, -.15, -.98, .17, c, (1, 1.2, .8))
@jouet
def boba(t):                                                        # trà sữa trân châu
    the = mou('#f0b27a'); o = tour(0, 0, -.95, [(0, 0), (.58, 0), (.66, .06), (.72, .5), (.8, 1.1), (.86, 1.5), (0, 1.52)], the); cap = mat('#ff6fa5', .3, coat=.6)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    random.seed(4)
    for i in range(30): a = random.uniform(PI * 1.0, TAU); z = random.uniform(-.86, -.42); r = .64 + (z + .95) * .13; bille((r - .055) * math.cos(a), (r - .055) * math.sin(a), z, .105, mat('#4a2517', .15, coat=1))
    tore(0, 0, .56, .86, .09, cap); bille(0, 0, .56, .84, cap, (1, 1, .55)); fil([(.12, 0, .8), (.2, 0, 1.25), (.27, 0, 1.55)], .115, mat('#7fe0d0', .3, coat=.6)); visage(o, .1, 1.2, .27, t)
    for s in (-1, 1): bille(s * .86, -.2, -.12, .13, the, (.9, .9, 1.4), (0, s * -.7, 0))
    plaque(coeur(.2), .1, mat('#ffffff', .4), (-.36, -.66, .77), (-.5, 0, -.3), .035)
@jouet
def thanhlong(t):                                                   # fruit du dragon
    m = mou('#ff2f87'); v = mou('#9be04a'); o = bille(0, 0, 0, 1, m, (.94, .86, 1)); bpy.context.view_layer.update()
    ch = bille(0, -.32, -.02, .74, mou('#fff8f2'), (1, .84, 1.02)); random.seed(8)
    for s in (-1, 1):
        for z, a, l in ((.62, .75, .46), (.2, .4, .5), (-.25, .1, .46), (-.62, -.35, .36)): r = .92 * math.sqrt(max(0, 1 - z * z)); p = Vector((s * r, 0, z)); d = Vector((s * math.cos(a), 0, math.sin(a))); fil([p - d * .1, p + d * l * .5, p + d * l + Vector((0, 0, .1))], .14, m, rayons=[1.1, .9, .12]); bille(*(p + d * l + Vector((0, 0, .08))), .07, v, (.8, .8, 1.5), (0, s * (PI / 2 - a) * .7, 0))
    for x, h in ((-.24, .42), (0, .56), (.24, .42)): fil([(x * .6, 0, .9), (x, 0, 1.1), (x * 1.7, 0, .9 + h)], .13, v, rayons=[1.1, .9, .1])
    for _ in range(70):
        x, z = random.uniform(-.62, .62), random.uniform(-.62, .62)
        if math.hypot(x, z) < .64 and not (abs(x) < .56 and -.12 < z < .34): p, n = sur_face(ch, x, z); bille(*p, .026, mat('#33203a', .3), (.8, .5, 1.3), (0, random.uniform(-1, 1), 0))
    visage(ch, .1, 1.05, .26, t)

# ---- coquilles à craquer (même cadrage que les squishies)
def oeuf(m, k=1): 
    o = bille(0, 0, 0, 1.24, m)
    for v in o.data.vertices: x, y, z = v.co; w = 1 - .13 * z / 1.24; v.co = (x * w * .98 * k, y * w * .9 * k, (z * 1.03 + .08) * k)
    return o
def coule(o, c, z0, graine):                                        # glaçage qui coule, bord arrondi
    random.seed(graine); f = [random.uniform(0, TAU) for _ in range(3)]; na, nh = 220, 60; vs, fs = [], []
    lim = lambda a: z0 + .17 * math.sin(6 * a + f[0]) + .10 * math.sin(11 * a + f[1]) + .04 * math.sin(17 * a + f[2])
    for j in range(nh + 1):
        for i in range(na):
            a = i * TAU / na; b = math.asin(max(-.95, (lim(a) - .08) / 1.277)); t = j / nh; e = b + (PI / 2 - b) * t; ep = 1 + .055 * math.sqrt(1 - (1 - min(1, t * 7)) ** 2) - (.02 if j == 0 else 0)
            h = math.sin(e); w = (1 - .13 * h) * .98; vs.append((1.24 * math.cos(e) * w * math.cos(a) * ep, 1.24 * math.cos(e) * (1 - .13 * h) * .9 * math.sin(a) * ep, 1.277 * h * ep + .08))
    for j in range(nh): fs += [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for i in range(na)]
    me = bpy.data.meshes.new('g'); me.from_pydata(vs, [], fs); return pose(relier(bpy.data.objects.new('g', me)), laque(c))
def semer(o, n, f, graine):
    random.seed(graine); k = 0
    while k < n:
        x, z = random.uniform(-1.15, 1.15), random.uniform(-1.1, 1.3)
        if math.hypot(x, (z - .08) * .97) > 1.1: continue
        p, q = sur_face(o, x, z); f(p, q, k); k += 1
def coquille_choco(t): o = oeuf(laque('#6b3418')); g = coule(o, '#ff7fb4', .12, 2); cs = ['#ffe14d', '#4fd1ff', '#ffffff', '#6fe06a', '#ff5a5a']; semer(g, 60, lambda p, q, k: p.z > .42 and bille(*p, .05, laque(cs[k % 5]), (.45, .45, 1.5), (random.uniform(0, 3), random.uniform(0, 3), 0)), 5)
def coquille_ciel(t): o = oeuf(laque('#35b6ff')); coule(o, '#fff7e0', .3, 7); semer(o, 13, lambda p, q, k: p.z < .1 and bille(*(p - q * .04), .12, laque('#ffe14d' if k % 2 else '#ff6fa8'), (1, 1, 1)), 3)
def coquille_rose(t):
    o = oeuf(laque('#ff5d9e'))
    for z, c in ((.72, '#ffd84a'), (.1, '#ffffff'), (-.5, '#5fe0c0')): r = 1.24 * math.sqrt(1 - ((z - .08) / 1.277) ** 2) * (1 - .13 * (z - .08) / 1.277); tore(0, 0, z, r * .97, .075, laque(c), e=(1, .92, 1))
    for x, z, c in ((-.45, .42, '#ffd84a'), (.45, .42, '#ffd84a'), (0, .42, '#ffffff'), (-.62, -.2, '#ffffff'), (.62, -.2, '#ffffff'), (0, -.2, '#ffd84a'), (-.3, -.82, '#ffd84a'), (.3, -.82, '#ffffff')): p, n = sur_face(o, x, z); plaque(coeur(.16), .1, laque(c), p, n.to_track_quat('-Y', 'Z').to_euler(), .035)
def coquille_or(t):
    o = oeuf(mat('#ffb51f', .2, .75, coat=.8)); semer(o, 12, lambda p, q, k: plaque(etoile(.17, .5), .08, laque(['#ff4f6d', '#ffffff', '#2fc4b2'][k % 3]), p, q.to_track_quat('-Y', 'Z').to_euler(), .025), 21)
C = {k[9:]: v for k, v in list(globals().items()) if k.startswith('coquille_')}

CADRES = {'axolotl': (106, .05), 'thanhlong': (112, .12), 'boba': (112, .28), 'avocat': (120, .05), 'canard': (124, .15), 'nuage': (122, .1), 'pieuvre': (124, .1), 'chat': (122, .05), 'panda': (132, .1), 'grenouille': (130, .08), 'fraise': (124, .12), 'toast': (126, 0)}
def scene(f, t='calme'): vider(); studio(); l, z = CADRES.get(f.__name__, (118, .1)); camera((0, -9.6, 1.4 + z), (0, 0, z), l); f(t)
if __name__ == '__main__':
    a = arguments(); d = a[0]; noms = a[1:] or list(S) + ['coquilles']
    if noms == ['coquilles'] or 'coquilles' in noms:
        for n, f in C.items(): scene(f); rendre(f'{d}/coquilles/{n}.webp', 800, spp=52)
    for n in noms:
        if n in S:
            for t in ('calme', 'presse'): scene(S[n], t); rendre(f'{d}/squishies/{n}-{t}.webp', 800, spp=52)
