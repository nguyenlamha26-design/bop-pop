# BÓP POP — découpe les vrais enregistrements (BigSoundBank, CC0) en petites banques de sons.
# blender -b --factory-startup -P sons.py -- <dossier des mp3 bruts> <dossier de sortie>
# Sort un .wav mono 32 kHz par banque, les ambiances en .mp3 et banques.js (position de chaque son).
import aud, sys, os, wave, json, numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; SRC, OUT = A[0], os.path.abspath(A[1]); R = 32000
#         banque : [(enregistrement, durée max, nombre max, recul avant l'attaque)]
BANQUES = {
    'bulle':    [('0462', .30, 7)],
    'popit':    [('0928', .30, 9), ('1261', .28, 3), ('1262', .28, 4)],
    'mou':      [('0778', .85, 11)],
    'couine':   [('3331', .9, 1), ('3332', .45, 1), ('3333', 1.2, 1), ('3337', .5, 1), ('3338', .8, 1), ('0879', .32, 6)],
    'slime':    [('0495', .55, 18)],
    'mousse':   [('3069', 2.2, 1), ('3070', 2.8, 1), ('3071', 1.8, 1), ('3073', 3.5, 1)],
    'clavier':  [('0229', .17, 26)],
    'savon':    [('2205', .16, 6), ('2206', .15, 6), ('2207', .16, 4), ('2208', .16, 4), ('1598', .3, 2), ('0208', .22, 8)],
    'billes':   [('1074', .28, 14), ('0150', .30, 12)],
    'coquille': [('2205', .4, 3), ('2206', .4, 3), ('2207', .4, 2), ('2208', .4, 2), ('0775', .3, 6), ('1598', .5, 1)],
    'sable':    [('3202', .42, 16), ('0208', .36, 10)],
    'tranche':  [('2068', .5, 6), ('1598', .45, 1), ('1247', .5, 3)],
    'domino':   [('0541', .11, 16), ('2895', .2, 1)],
    'papier':   [('0671', .42, 12), ('1220', .5, 2)],
    'ecrase':   [('0118', .55, 4), ('1274', .45, 10)],
    'paille':   [('1244', .34, 5), ('1245', .34, 5), ('1246', .34, 5)],
    'popcorn':  [('0413', .2, 26)],
    'eclate':   [('0551', .5, 3)],
    'bouton':   [('0052', .22, 4), ('0026', .22, 4), ('0321', .22, 5), ('0540', .3, 6)],
    'sonnette': [('0479', 1.8, 1)],
    'note':     [(str(n), 2.0, 1) for n in range(1865, 1873)],           # sol dièse à sol dièse, dans l'ordre
    'taille':   [('0051', .5, 14)],
}
#          boucle continue : (enregistrement, début, durée), la fin fondue dans le début
BOUCLES = {'moteur': ('1753', 2, 4), 'jet': ('1302', 24, 5), 'adhesif': ('0297', 2.6, 4), 'treuil': ('0708', 12, 4),
           'aspire': ('1244', .35, 2.5), 'souffle': ('1131', 7, 3), 'zip': ('1861', .62, .95), 'roue': ('0140', 10, 5)}
AMBIANCES = {'pluie': ('1289', 5, 30), 'mer': ('0266', 6, 40), 'feu': ('2857', 6, 32), 'chat': ('1010', 30, 30), 'foret': ('0699', 4, 30)}

def lire(n):
    s = aud.Sound.file(os.path.join(SRC, n + '.mp3')); r = int(s.specs[0]); x = s.data().astype(np.float64); x = x.reshape(len(x), -1).mean(1)
    n2 = int(len(x) * R / r); X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / r); X[(f < 45) | (f > 15500)] = 0
    k = n2 // 2 + 1; Y = np.zeros(k, complex); m = min(k, len(X)); Y[:m] = X[:m]; return np.fft.irfft(Y, n2) * n2 / len(x)
def attaques(x):
    h = R // 200; n = len(x) // h; e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)); db = 20 * np.log10(e + 1e-6); fl = np.median(db); p = []
    for i in range(4, n - 2):
        if db[i] > max(fl, -65) + 7 and db[i] - db[i - 4:i].min() > 8 and e[i:i + 4].max() > .1 * e.max() and (not p or i - p[-1] > 22): p.append(i)
    return [max(0, i * h - h) for i in p] or [0]
def morceaux(n, dmax, nb):
    x = lire(n); at = attaques(x) if nb > 1 else [0]; bouts = []
    for i, a in enumerate(at):
        fin = min(len(x), a + int(dmax * R), (at[i + 1] - 60) if i + 1 < len(at) else len(x)); c = x[a:fin].copy()
        if len(c) < .05 * R: continue
        g = min(int(.045 * R), len(c) // 3); c[-g:] *= np.cos(np.linspace(0, np.pi / 2, g)) ** 2; d = 48; c[:d] *= np.linspace(0, 1, d)
        bouts.append((np.sqrt((c ** 2).mean()), c * .82 / max(.02, np.abs(c).max())))
    bouts.sort(key=lambda b: -b[0]); return [b for _, b in bouts[:nb]]
infos = {}
for nom, src in BANQUES.items():
    clips = [c for s in src for c in morceaux(*s)]; pos, tout, t = [], [], 0
    for c in clips: pos.append([round(t / R, 4), round(len(c) / R, 4)]); z = np.zeros(int(.03 * R)); tout += [c, z]; t += len(c) + len(z)
    with wave.open(os.path.join(OUT, nom + '.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.concatenate(tout) * 32767).astype('<i2').tobytes())
    infos[nom] = pos; print(nom, len(clips), 'sons', round(t / R, 1), 's', flush=True)
for nom, (n, deb, dur) in BOUCLES.items():
    x = lire(n)[int(deb * R):int((deb + dur + .5) * R)]; k = int(.5 * R); u = np.linspace(0, np.pi / 2, k); x[:k] = x[:k] * np.sin(u) + x[-k:] * np.cos(u); x = x[:-k]; x = np.tanh(x * .14 / np.sqrt((x ** 2).mean())) * .9
    with wave.open(os.path.join(OUT, nom + '.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x * 32767).astype('<i2').tobytes())
    infos[nom] = [[0, round(len(x) / R, 4)]]; print(nom, 'boucle', flush=True)
for nom, (n, deb, dur) in AMBIANCES.items():
    x = lire(n)[deb * R:(deb + dur) * R]; r = np.sqrt((x ** 2).mean()); x = np.tanh(x * .11 / r)
    s = aud.Sound.buffer(x.astype(np.float32).reshape(-1, 1), R)
    s.write(os.path.join(OUT, nom + '.mp3'), R, 1, aud.FORMAT_S16, aud.CONTAINER_MP3, aud.CODEC_MP3, 96000); print(nom, dur, 's', flush=True)
open(os.path.join(OUT, 'banques.js'), 'w', encoding='utf8').write('// Créé par outils/sons.py : [début, durée] de chaque son, en secondes.\nconst BANQUES = ' + json.dumps(infos, separators=(',', ':')) + ';\n')
