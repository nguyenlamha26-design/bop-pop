# BÓP POP — formes, matières, lumière et rendu communs (Blender 4.5, Cycles).
import bpy, bmesh, sys, math, os, random
import numpy as np
from mathutils import Vector, Matrix
PI = math.pi; TAU = math.tau; MATS = {}
FILS = int(os.environ.get('BOP_FILS', 6)); ESSAI = os.environ.get('BOP_ESSAI') == '1'
def arguments(): return sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []

def lin(h, k=1):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) * k for x in c) + (1,)
def mat(c, r=.42, metal=0, emi=0, coat=.2, sss=0, trans=0, ior=1.4, alpha=1, attr=None):
    k = (c, r, metal, emi, coat, sss, trans, ior, alpha, attr)
    if k not in MATS:
        m = bpy.data.materials.new('m'); m.use_nodes = True; n = m.node_tree; b = n.nodes['Principled BSDF'].inputs
        b['Base Color'].default_value = lin(c); b['Roughness'].default_value = r; b['Metallic'].default_value = metal; b['IOR'].default_value = ior
        b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = .1; b['Alpha'].default_value = alpha; b['Transmission Weight'].default_value = trans
        if sss: b['Subsurface Weight'].default_value = sss; b['Subsurface Radius'].default_value = (.5, .25, .18); b['Subsurface Scale'].default_value = .18
        if emi: b['Emission Color'].default_value = lin(c); b['Emission Strength'].default_value = emi
        if attr:
            a = n.nodes.new('ShaderNodeVertexColor'); a.layer_name = attr; n.links.new(a.outputs[0], b['Base Color'])
            if emi: n.links.new(a.outputs[0], b['Emission Color'])
        MATS[k] = m
    return MATS[k]
def mou(c): return mat(c, .5, coat=.12, sss=.22)                    # mousse de squishy
def laque(c): return mat(c, .18, coat=.9)
def relier(o): bpy.context.scene.collection.objects.link(o); return o
def pose(o, m, lisse=True):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = lisse
    return o
def maille(f, loc, rot, m, bev=0, seg=4, lisse=True):
    b = bmesh.new(); f(b); bmesh.ops.recalc_face_normals(b, faces=b.faces); me = bpy.data.meshes.new('o'); b.to_mesh(me); b.free()
    o = relier(bpy.data.objects.new('o', me)); o.location = loc; o.rotation_euler = rot
    if bev: d = o.modifiers.new('b', 'BEVEL'); d.width = bev; d.segments = seg; d.limit_method = 'ANGLE'; d.angle_limit = .6; d.harden_normals = True
    return pose(o, m, lisse)
def bloc(x, y, z, sx, sy, sz, m, bev=.03, rot=(0, 0, 0), seg=4):
    def f(b): bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, vec=(sx, sy, sz), verts=b.verts)
    return maille(f, (x, y, z), rot, m, min(bev, .48 * min(sx, sy, sz)), seg)
def cyl(x, y, z, r, h, m, r2=None, bev=.02, rot=(0, 0, 0), v=64):
    return maille(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=h), (x, y, z), rot, m, min(bev, h * .45, r * .45))
def bille(x, y, z, r, m, e=(1, 1, 1), rot=(0, 0, 0)):
    o = maille(lambda b: bmesh.ops.create_uvsphere(b, u_segments=48, v_segments=28, radius=r), (x, y, z), rot, m); o.scale = e; return o
def tore(x, y, z, R, r, m, rot=(0, 0, 0), e=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=96, minor_segments=20, location=(x, y, z), rotation=rot)
    o = bpy.context.object; o.scale = e; return pose(o, m)
def tour(x, y, z, prof, m, v=64, rot=(0, 0, 0)):
    vs, fs = [], []
    for r, h in prof: vs += [(r * math.cos(i * TAU / v), r * math.sin(i * TAU / v), h) for i in range(v)]
    for j in range(len(prof) - 1): fs += [(j * v + i, j * v + (i + 1) % v, (j + 1) * v + (i + 1) % v, (j + 1) * v + i) for i in range(v)]
    me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], fs); o = relier(bpy.data.objects.new('t', me)); o.location = (x, y, z); o.rotation_euler = rot
    s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; return pose(o, m)
def plaque(pts, ep, m, loc=(0, 0, 0), rot=(0, 0, 0), bev=.02, seg=5):  # contour (x, z) épaissi selon y
    def f(b):
        g = b.faces.new([b.verts.new((x, -ep / 2, z)) for x, z in pts]); r = bmesh.ops.extrude_face_region(b, geom=[g])
        bmesh.ops.translate(b, vec=(0, ep, 0), verts=[q for q in r['geom'] if isinstance(q, bmesh.types.BMVert)])
    return maille(f, loc, rot, m, bev, seg)
def fil(pts, r, m, cyc=False, rayons=None):
    c = bpy.data.curves.new('f', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.resolution_u = 16; c.use_fill_caps = True
    s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1); s.use_cyclic_u = cyc
    for i, (p, q) in enumerate(zip(s.bezier_points, pts)): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'; p.radius = rayons[i] if rayons else 1
    return pose(relier(bpy.data.objects.new('f', c)), m)
def texte(t, x, y, z, h, m, ep=.12, bev=.035, rot=(0, 0, 0), police='seguibl.ttf'):
    c = bpy.data.curves.new('tx', 'FONT'); c.body = t; c.size = h; c.extrude = ep; c.bevel_depth = bev; c.bevel_resolution = 6; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    c.font = bpy.data.fonts.load('C:/Windows/Fonts/' + police, check_existing=True)
    o = relier(bpy.data.objects.new('tx', c)); o.location = (x, y, z); o.rotation_euler = (PI / 2 + rot[0], rot[1], rot[2]); return pose(o, m)
A_PLAT = (-PI / 2, 0, 0)                                              # couche une plaque, haut du dessin vers +y, face vers la caméra
# ---- contours (x, y) centrés
def etoile(R, r=.55, n=5, a0=0): return [((R if i % 2 == 0 else R * r) * math.sin(i * PI / n + a0), (R if i % 2 == 0 else R * r) * math.cos(i * PI / n + a0)) for i in range(2 * n)]
def coeur(R, n=48): return [(R * .062 * 16 * math.sin(t) ** 3, R * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t) + 2)) for t in (i * TAU / n for i in range(n))]
def fleur(R, n=5, k=96): return [(R * (.78 + .22 * math.cos(n * t)) * math.sin(t), R * (.78 + .22 * math.cos(n * t)) * math.cos(t)) for t in (i * TAU / k for i in range(k))]
def arrondi(w, h, r, n=8):
    p = []
    for cx, cz, a in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        p += [(cx + r * math.cos(math.radians(a + 90 * i / n)), cz + r * math.sin(math.radians(a + 90 * i / n))) for i in range(n + 1)]
    return p
def fondre(objs, voxel=.035, lissage=10, m=None):                  # soude plusieurs formes en une seule, comme de la pâte
    dg = bpy.context.evaluated_depsgraph_get(); b = bmesh.new()
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_basis); b.from_mesh(me); bpy.data.objects.remove(o)
    me = bpy.data.meshes.new('u'); b.to_mesh(me); b.free(); me.materials.clear(); o = relier(bpy.data.objects.new('u', me))
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = lissage; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; return pose(o, m)
def sur_face(o, x, z, y0=-6):                                       # point visible de face sur l'objet, et sa normale
    bpy.context.view_layer.update(); inv = o.matrix_world.inverted()
    ok, p, n, _ = o.ray_cast(inv @ Vector((x, y0, z)), (inv.to_3x3() @ Vector((0, 1, 0))).normalized())
    return (o.matrix_world @ p, (o.matrix_world.to_3x3() @ n).normalized()) if ok else (Vector((x, -.5, z)), Vector((0, -1, 0)))
def visage(o, z=0, e=1, ecart=.3, etat='calme', c='#3a2340', joue='#ff6f91', bouche='sourire', x0=0):
    noir = mat(c, .12, coat=1); blanc = mat('#ffffff', .3, emi=.6)
    for s in (-1, 1):
        p, n = sur_face(o, x0 + s * ecart * e, z)
        if etat == 'calme':
            q = n.to_track_quat('-Y', 'Z').to_euler(); bille(*p, .098 * e, noir, (1, .45, 1.18), q)
            for dx, dz, r in ((-.032, .042, .034), (.03, -.035, .017)): bille(p.x + dx * e, p.y - .045 * e, p.z + dz * e, r * e, blanc, (1, .5, 1))
        else:                                                       # > <
            pts = [sur_face(o, x0 + s * (ecart + dx) * e, z + dz * e) for dx, dz in ((.085, .085), (-.06, 0), (.085, -.085))]
            v = [a + b * .012 for a, b in pts]; fil([v[0], v[0].lerp(v[1], .5), v[1]], .024 * e, noir); fil([v[1], v[1].lerp(v[2], .5), v[2]], .024 * e, noir)
        if joue:
            p, n = sur_face(o, x0 + s * (ecart + .2) * e, z - .15 * e); bille(*(p - n * .012), .085 * e, mat(joue, .6), (1.25, .22, .8), n.to_track_quat('-Y', 'Z').to_euler())
    def trait(L): v = [a + b * .01 for a, b in (sur_face(o, x0 + x * e, z + y * e) for x, y in L)]; fil(v, .019 * e, noir)
    if etat != 'calme' or bouche == 'o':
        k = 1 if etat != 'calme' else .55; p, n = sur_face(o, x0, z - .14 * e); bille(*p, .075 * e * k, noir, (1, .35, 1.15), n.to_track_quat('-Y', 'Z').to_euler())
        if etat != 'calme': bille(p.x, p.y - .012 * e, p.z - .04 * e, .046 * e, mat('#ff7d96', .4), (1, .5, .8))
    elif bouche == 'chat': trait([(-.085, -.075), (-.045, -.12), (0, -.08)]); trait([(0, -.08), (.045, -.12), (.085, -.075)])
    elif bouche == 'sourire': trait([(-.07, -.08), (0, -.135), (.07, -.08)])

# ---- scène et rendu
def vider(): bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear()
def lampe(loc, taille, e, c, vise=(0, 0, 0)):
    d = bpy.data.lights.new('l', 'AREA'); d.size = taille; d.energy = e; d.color = lin(c)[:3]; o = relier(bpy.data.objects.new('l', d)); o.location = loc
    o.rotation_euler = (Vector(vise) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def monde(c='#ffffff', k=.5):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background'].inputs; b[0].default_value = lin(c); b[1].default_value = k
def studio(k=1): lampe((-3.6, -5, 5.5), 3, 480 * k, '#fff4e4'); lampe((5, -4, 1), 4, 150 * k, '#ffd9ea'); lampe((3, 4.5, 4), 2.5, 430 * k, '#d8e6ff'); lampe((-4.5, 3, 0), 3, 150 * k, '#ffe0c0'); monde('#fff2f6', .5)
def camera(loc, vise=(0, 0, 0), lens=85, ortho=None):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = relier(bpy.data.objects.new('c', c)); o.location = loc
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    o.rotation_euler = (Vector(vise) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o
def rendre(chemin, w, h=None, spp=48, transparent=True, q=90):
    if os.environ.get('BOP_MANQUANTS') == '1' and os.path.exists(chemin): return
    spp = int(spp * float(os.environ.get('BOP_QUALITE', .5)))
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; h = h or w
    if ESSAI: r.resolution_percentage = 40; spp = 12
    else: r.resolution_percentage = 100
    r.resolution_x, r.resolution_y = w, h; r.film_transparent = transparent; r.threads_mode = 'FIXED'; r.threads = FILS
    r.image_settings.file_format = 'PNG' if chemin.endswith('.png') else 'WEBP'; r.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    if chemin.endswith('.webp'): r.image_settings.quality = q
    c = s.cycles; c.samples = spp; c.use_denoising = True; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.max_bounces = 6; c.transparent_max_bounces = 10; c.caustics_reflective = c.caustics_refractive = False
    s.view_settings.view_transform = 'Standard'; r.use_persistent_data = True; r.filepath = os.path.abspath(chemin); os.makedirs(os.path.dirname(r.filepath), exist_ok=True)
    bpy.ops.render.render(write_still=True); print('FAIT', os.path.basename(chemin), flush=True)

# ---- champ de hauteur : une surface z = f(x, y) dont le contour suit une distance signée
def dist_poly(X, Y, pts):                                           # > 0 à l'intérieur
    P = np.array(pts, float); Q = np.roll(P, -1, 0); d = np.full(X.shape, 1e9); ins = np.zeros(X.shape, bool)
    for (ax, ay), (bx, by) in zip(P, Q):
        ex, ey = bx - ax, by - ay; l = ex * ex + ey * ey + 1e-12; t = np.clip(((X - ax) * ex + (Y - ay) * ey) / l, 0, 1)
        d = np.minimum(d, np.hypot(X - ax - t * ex, Y - ay - t * ey)); c = (ay > Y) != (by > Y); ins ^= c & (X < ex * (Y - ay) / (ey if abs(ey) > 1e-12 else 1e-12) + ax)
    return np.where(ins, d, -d)
def fondu_max(a, b, k): h = np.clip(.5 + .5 * (a - b) / k, 0, 1); return b * (1 - h) + a * h + k * h * (1 - h)
def champ(z, col, d, L, m, nom='c'):                                # z, col (n, n, 3 linéaire), d : tableaux n×n sur [-L, L]²
    n = z.shape[0]; g = np.linspace(-L, L, n); X, Y = np.meshgrid(g, g); pas = 2 * L / (n - 1)
    gy, gx = np.gradient(d, pas); l = np.maximum(np.hypot(gx, gy), 1e-6); bord = (d < 0) & (d > -1.6 * pas)
    X = np.where(bord, X - d * gx / l, X); Y = np.where(bord, Y - d * gy / l, Y)
    garde = d > -1.6 * pas; F = garde[:-1, :-1] & garde[1:, :-1] & garde[:-1, 1:] & garde[1:, 1:]; idx = np.arange(n * n).reshape(n, n)
    f = np.stack([idx[:-1, :-1][F], idx[:-1, 1:][F], idx[1:, 1:][F], idx[1:, :-1][F]], 1); us, inv = np.unique(f, return_inverse=True); f = inv.reshape(-1, 4)
    co = np.stack([X.ravel()[us], Y.ravel()[us], z.ravel()[us]], 1).astype(np.float32); me = bpy.data.meshes.new(nom)
    me.vertices.add(len(co)); me.vertices.foreach_set('co', co.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel().astype(np.int32))
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 4, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); me.update()
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(us), 4), np.float32); c[:, :3] = col.reshape(-1, 3)[us]; a.data.foreach_set('color', c.ravel())
    o = relier(bpy.data.objects.new(nom, me)); me.materials.append(m); return o
def bruit(n, L, ech, graine=0, oct=1):                              # bruit lisse n×n, environ [-1, 1]
    rng = np.random.default_rng(graine); t = np.zeros((n, n)); amp = 1
    for _ in range(oct):
        k = max(4, int(2 * L * ech) + 4); G = rng.uniform(-1, 1, (k + 3, k + 3)); u = np.linspace(0, k - 1e-6, n); i = u.astype(int); f = u - i
        w = np.stack([(1 - f) ** 3 / 6, (3 * f ** 3 - 6 * f ** 2 + 4) / 6, (-3 * f ** 3 + 3 * f ** 2 + 3 * f + 1) / 6, f ** 3 / 6]); W = np.zeros((n, k + 3))
        for j in range(4): W[np.arange(n), i + j] = w[j]
        t += amp * (W @ G @ W.T) * 2; amp *= .5; ech *= 2
    return t
def degrade(t, cs):                                                 # t dans [0, 1] → couleur linéaire
    C = np.array([lin(c)[:3] for c in cs]); u = np.clip(t, 0, 1) * (len(cs) - 1); i = np.minimum(u.astype(int), len(cs) - 2); f = (u - i)[..., None]; f = f * f * (3 - 2 * f); return C[i] * (1 - f) + C[i + 1] * f
