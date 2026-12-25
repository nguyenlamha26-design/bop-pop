# Planche de contrôle : blender -b --factory-startup -P planche.py -- sortie.png colonnes taille images…
import bpy, sys, os, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; out, nc, T, fs = a[0], int(a[1]), int(a[2]), a[3:]; nl = -(-len(fs) // nc); P = np.ones((nl * T, nc * T, 4), np.float32); P[..., :3] = (.55, .8, .85)
for i, f in enumerate(fs):
    im = bpy.data.images.load(os.path.abspath(f)); w, h = im.size; k = T / max(w, h); im.scale(int(w * k), int(h * k)); w, h = im.size; x = np.array(im.pixels[:], np.float32).reshape(h, w, 4); l, c = nl - 1 - i // nc, i % nc
    s = P[l * T:l * T + h, c * T:c * T + w]; al = x[..., 3:]; s[..., :3] = x[..., :3] * al + s[..., :3] * (1 - al)
im = bpy.data.images.new('p', nc * T, nl * T); im.pixels = P.ravel(); im.filepath_raw = os.path.abspath(out); im.file_format = 'PNG'; im.save()
