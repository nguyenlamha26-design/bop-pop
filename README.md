# BÓP POP

Des jouets ASMR à écraser, éclater et craquer dans le navigateur, en français, anglais et vietnamien.
Aucune installation, aucun compte, aucune bibliothèque : des fichiers à ouvrir derrière un serveur web.

| Jouet | Modèles | Technique |
|---|---|---|
| Squishies | 12 | image Blender déformée en direct (`pate.js`, WebGL 2), deux expressions par personnage |
| Slime | 6 | la matière suit le doigt et revient lentement (`pate.js`) |
| Papier bulle, pop-it, clavier | 4, 4, 3 | deux rendus (intact et écrasé) découpés case par case (`jouets.js`) |
| Savon en cubes | 3 | trois couches de cubes |
| Billes d’eau | 4 | 128 billes qui se poussent |
| Œuf surprise | 4 | coquille découpée en éclats, un squishy caché dedans |
| Sable magique | 4 | relief 320×320 ratissé au doigt, éclairé en direct (`ateliers.js`, WebGL 2) |
| Crème fouettée | 4 | rosettes et garnitures posées une à une |
| Gelées à trancher | 4 | polygones coupés en deux à chaque trait |
| Dominos | 3 | 16 directions × 6 inclinaisons par couleur, chacun pousse le suivant |
| Déchiqueteuse | 4 | la feuille ressort en 18 rubans qui s'entassent dans le bac (`machines.js`) |
| Nettoyage au jet | 4 | deux images (sale, propre) et un masque effacé au jet |
| Film à peler | 3 | pli calculé entre le coin et le doigt, quatre films par objet |
| Presse | 4 | huit étapes d'écrasement rendues par objet |
| Sceaux de cire | 4 | flaque qui grandit, puis un des quatre motifs tamponné |

## Accessibilité

- Tout se joue au doigt, à la souris ou au clavier (flèches, espace, N, Échap).
- **Mains libres** : le jouet joue tout seul. **Bruits écrits** : « pop ! » à l’écran, utile sans le son.
- **Mouvements doux** (activé tout seul si l’appareil demande moins d’animations) et **contraste élevé**.
- Boutons d’au moins 44 px, textes lus par les lecteurs d’écran, langue de la page à jour.

## Voir en local

```
node univers-creatif/serveur.js     puis  http://localhost:8770/bop-pop/
```

## Images (Blender 4.5)

Toutes les images viennent de `outils/blender` :

```
blender -b --factory-startup -P squishies.py  -- ../../rendus [chat panda… coquilles]
blender -b --factory-startup -P planches.py   -- ../../rendus [popit-arc bulles-rond clavier-mer savon-ocean…]
blender -b --factory-startup -P slimes.py     -- ../../rendus [galaxie…]
blender -b --factory-startup -P ateliers.py   -- ../../rendus [sable-lagon creme-choco gelee-kiwi domino-rouge tapis…]
blender -b --factory-startup -P machines.py   -- ../../rendus [papier-lettre jet-cochon film-miroir film0 presse-burger bati cire-rouge…]
blender -b --factory-startup -P decors.py     -- ../../rendus [logo niche-slime fond-slime icone-son partage…]
blender -b --factory-startup -P vignettes.py  -- ../../rendus     (en dernier : vignettes et partage.jpg)
```

`BOP_ESSAI=1` : brouillon rapide ; `BOP_FILS=4` : limite le processeur ; `BOP_MANQUANTS=1` : seulement les images absentes ;
`BOP_QUALITE=1` : deux fois plus d’échantillons. `vignettes.py` ajoute les cases des planches refaites à `cases.js`.

## Sons

Vrais enregistrements de [BigSoundBank](https://bigsoundbank.com) (Joseph Sardin, licence CC0), découpés par `outils/sons.py` :
0118, 0150, 0208, 0229, 0266, 0297, 0462, 0495, 0541, 0671, 0699, 0708, 0775, 0778, 0879, 0928, 1010, 1074, 1220, 1247, 1261, 1262, 1274, 1289, 1302, 1598, 1753, 2068, 2205 à 2208, 2857, 2895, 3069, 3070, 3071, 3073, 3202, 3331 à 3338.

## Publier

```
git subtree split --prefix bop-pop -b bop-pop-pages
git push bop-pop bop-pop-pages:main
```
