# BÓP POP — 6 slimes vus du dessus (contour transparent). blender -b --factory-startup -P slimes.py -- <dossier> [noms…]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from base import arguments
import planches as pl
N = 520 if ESSAI else 1100; L = 1.0
SL = {  # couleurs, nombre de plis, matière
    'galaxie': (['#1d1466', '#6a2be0', '#ff4fc3', '#2fc8ff', '#2a1a8a'], dict(r=.1)),
    'licorne': (['#ff8fd0', '#ffd84a', '#7ff0c0', '#5fc4ff', '#c79bff', '#ff8fd0'], dict(r=.22)),
    'fraise': (['#ff5f8f', '#ffd3e0', '#ff7fa8', '#ffeef3'], dict(r=.2)),
    'matcha': (['#8fd14a', '#e6f7b0', '#5fb53a', '#f7ffdc'], dict(r=.42)),
    'miel': (['#ff9d0a', '#ffc93a', '#ffae1a', '#ffe07a'], dict(r=.05)),
    'perles': (['#19c9c0', '#4fe0e8', '#1fb0dd'], dict(r=.25)),
}
def slime(d, nom):
    vider(); cs, o = SL[nom]; X, Y = pl.grille() if pl.N == N else np.meshgrid(*(np.linspace(-L, L, N),) * 2); g = sum(map(ord, nom))
    a = np.arctan2(Y, X); R = .88 + .045 * np.sin(3 * a + g) + .03 * np.sin(5 * a + 2 * g) + .015 * np.sin(9 * a); D = R - np.hypot(X, Y)
    # tourbillon : on tord l'espace, puis on lit un dégradé plissé
    q = np.hypot(X, Y); t = a + 2.6 * (1 - q) + .5 * bruit(N, L, 1.2, g); u = q * np.cos(t); v = q * np.sin(t); w1 = bruit(N, L, 1.0, g + 1); w2 = bruit(N, L, 1.6, g + 2)
    s = u * 2.1 + .9 * w1 + .35 * w2; pli = (s * .55) % 1; tri = np.abs(2 * pli - 1)
    col = degrade(tri if nom != 'licorne' else (s * .42) % 1, cs)
    T = np.clip(D / .17, 0, 1); z = .15 * np.sqrt(1 - (1 - T) ** 2); r = np.clip(D / .25, 0, 1)
    z += r * (.026 * np.sin(TAU * s * .55) + .03 * w1)
    if nom == 'matcha': z += r * .004 * bruit(N, L, 26, 4, 2)
    champ(z, col, D, L, mat('#ffffff', o['r'], coat=1 if nom != 'matcha' else .25, sss=.12, attr='Col'))
    rng = np.random.default_rng(g); G = (N - 1) / 2
    def semer(n, rayon, f, marge=.1):
        P = []; k = 0
        while len(P) < n and k < n * 60:
            k += 1; x, y = rng.uniform(-.9, .9, 2); i, j = int((y + 1) * G), int((x + 1) * G)
            if D[i, j] > marge and all(math.hypot(x - p, y - q) > rayon * 2 for p, q in P): P.append((x, y)); f(x, y, z[i, j], len(P))
    if nom in ('galaxie', 'licorne', 'miel'):
        pal = {'galaxie': ['#ffffff', '#ffe27a', '#9fe8ff', '#ffb3ec'], 'licorne': ['#ffffff', '#ff5fb5', '#5f8fff', '#ffcf2f'], 'miel': ['#fff3b8', '#ffd23a', '#ffffff']}[nom]
        ms = [mat(c, .15, .3, .35, coat=1) for c in pal]
        semer(420 if nom != 'miel' else 160, .008, lambda x, y, h, k: cyl(x, y, h + .003, rng.uniform(.005, .013), .003, ms[k % len(ms)], rot=(rng.uniform(-.5, .5), rng.uniform(-.5, .5), 0), v=6, bev=0), .05)
        f = lambda x, y, h, k: plaque(etoile(rng.uniform(.03, .05), .5), .014, ms[k % len(ms)], (x, y, h + .008), (-PI / 2 + rng.uniform(-.3, .3), rng.uniform(0, 3), 0), .005)
        if nom != 'miel': semer(26, .06, f)
        else:                                                       # petites abeilles
            def abeille(x, y, h, k):
                e = bpy.data.objects.new('e', None); relier(e); e.location = (x, y, h + .035); e.rotation_euler = (0, 0, rng.uniform(0, 6)); av = set(bpy.data.objects)
                bille(0, 0, 0, .05, laque('#ffd21f'), (1.35, 1, .9)); [tore(q, 0, 0, .044, .009, laque('#3a2418'), (0, PI / 2, 0)) for q in (-.025, .022)]; [bille(-.0, s * .055, .03, .042, mat('#ffffff', .1, coat=1), (.75, 1.1, .3)) for s in (-1, 1)]; [bille(.058, s * .02, .022, .009, laque('#3a2418')) for s in (-1, 1)]
                for b in set(bpy.data.objects) - av: b.parent = e
            semer(8, .14, abeille, .16)
    if nom == 'fraise':
        def tranche(x, y, h, k):
            e = relier(bpy.data.objects.new('e', None)); e.location = (x, y, h + .012); e.rotation_euler = (rng.uniform(-.2, .2), rng.uniform(-.2, .2), rng.uniform(0, 6)); av = set(bpy.data.objects); c = [(p * .9, q * 1.05) for p, q in coeur(.09)]
            plaque(c, .03, laque('#ff2845'), (0, 0, 0), A_PLAT, .008); plaque([(p * .72, q * .72) for p, q in c], .034, laque('#ff93a4'), (0, 0, .009), A_PLAT, .006); plaque([(p * .36, q * .42) for p, q in c], .038, laque('#ffe3e6'), (0, 0, .017), A_PLAT, .005)
            for b in set(bpy.data.objects) - av: b.parent = e
        semer(20, .1, tranche, .12); semer(60, .012, lambda x, y, h, k: bille(x, y, h, .009, mat('#ffe07a', .4), (.7, 1.3, .6), (0, 0, rng.uniform(0, 3))), .06)
    if nom == 'matcha': semer(26, .07, lambda x, y, h, k: bille(x, y, h + .012, .045, mou('#ffffff' if k % 3 else '#ffd6e4'), (1, 1, .75)), .11); semer(12, .1, lambda x, y, h, k: plaque(fleur(.055), .02, laque('#ffffff' if k % 2 else '#ffb8d2'), (x, y, h + .012), (PI / 2, rng.uniform(0, 3), 0), .008) and bille(x, y, h + .026, .018, laque('#ffc93d')), .12)
    if nom == 'perles':
        ms = [mat(c, .5, coat=.1) for c in ('#ff4f7d', '#ffd93a', '#ffffff', '#ff8f2f', '#8f5bff', '#6fe05a')]; semer(900 if not ESSAI else 300, .021, lambda x, y, h, k: bille(x, y, h + .008, rng.uniform(.02, .028), ms[k % 6]), .035)
    pl.dessus(); lampe((-1.5, 2, 2), .4, 22, '#ffffff'); rendre(f'{d}/slime/{nom}.webp', 1000, spp=44)
if __name__ == '__main__':
    a = arguments()
    for n in a[1:] or SL: slime(a[0], n)
