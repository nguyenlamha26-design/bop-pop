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
| Thé aux perles | 4 | 32 perles simulées, aspirées par la paille ; le niveau baisse (`douceurs.js`) |
| Crème brûlée | 4 | sucre effacé au chalumeau, puis croûte découpée en 44 éclats |
| Pop-corn | 4 | 42 grains qui sautent plus ou moins vite selon la chaleur |
| Ballons | 4 | gonflés sous le doigt, trop gonflés ils éclatent |
| Fermeture éclair | 4 | deux pans de tissu écartés rangée par rangée, un squishy derrière |
| Toupie à main | 4 | vitesse et frottement ; flou continu, sans clignotement |
| Planche de boutons | 3 | deux rendus (éteint, allumé) découpés case par case |
| Poterie | 4 | profil de 72 rangées creusé au doigt, puis émaillé |
| Carillon | 4 | huit vraies notes de boîte à musique, quatre airs du domaine public |
| Taille-crayon | 4 | crayon en six angles, copeaux qui s'entassent |
| Tonte du mouton | 4 | une cinquantaine de touffes de laine, qui repoussent (`fantaisies.js`) |
| Cascade de billes | 3 | 52 picots, huit cases qui jouent chacune leur note |
| Pendule de Newton | 4 | chocs élastiques entre cinq billes |
| Boule à neige | 4 | 190 flocons secoués, la boîte à musique joue tant qu'il neige |
| Jardin zen | 4 | sillons éclairés selon leur direction, râteau qui contourne les pierres |
| Piñata | 4 | douze coups, puis éclats et pluie de bonbons |
| Machine à pince | 3 | dix peluches empilées, la pince descend quand on lâche (`trouvailles.js`) |
| Tape-taupes | 4 | neuf trous, bestioles découpées par le bord du trou |
| Peinture tourbillon | 4 | gouttes emportées par la rotation, cinq pots par modèle |
| Broderie diamant | 4 | 196 gemmes, motifs partagés entre `trouvailles.js` et Blender |
| Maïs à égrener | 4 | 98 grains, l'épi sourit une fois nu |
| Carte à gratter | 4 | pellicule effacée au doigt, un personnage caché (`merveilles.js`) |
| Tondeuse à gazon | 4 | la tondeuse suit le doigt, un dessin apparaît dans l'herbe |
| Perceuse | 4 | dix vis à enfoncer en restant appuyé |
| Poupées gigognes | 4 | cinq poupées emboîtées, puis une petite mélodie |
| Feux d'artifice | 4 | cinq formes de fusées, bouquet final après vingt tirs, sans éclair plein écran |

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
blender -b --factory-startup -P douceurs.py   -- ../../rendus [the-taro gobelet brulee-vanille popcorn-arc ballon-chat zip-jean toupie-arc boutons-fusee poterie-jade carillon-chats crayon-rose…]
blender -b --factory-startup -P fantaisies.py -- ../../rendus [mouton-arc cascade-espace newton-chats neige-sapin zen-nuit pinata-lama…]
blender -b --factory-startup -P trouvailles.py -- ../../rendus [pince-rose taupes-lapin peinture-arc diamants-chat mais-nuit…]
blender -b --factory-startup -P merveilles.py -- ../../rendus [gratter-coeur gazon-lune vis-robot gigogne-chat artifice-lac…]
blender -b --factory-startup -P decors.py     -- ../../rendus [logo niche-slime fond-slime icone-son partage…]
blender -b --factory-startup -P vignettes.py  -- ../../rendus     (en dernier : vignettes et partage.jpg)
```

`BOP_ESSAI=1` : brouillon rapide ; `BOP_FILS=4` : limite le processeur ; `BOP_MANQUANTS=1` : seulement les images absentes ;
`BOP_QUALITE=1` : deux fois plus d’échantillons. `vignettes.py` ajoute les cases des planches refaites à `cases.js`.

## Sons

Vrais enregistrements de [BigSoundBank](https://bigsoundbank.com) (Joseph Sardin, licence CC0), découpés par `outils/sons.py` :
0026, 0051, 0052, 0118, 0140, 0150, 0208, 0229, 0266, 0297, 0321, 0413, 0462, 0479, 0495, 0540, 0541, 0551, 0671, 0699, 0708, 0775, 0778, 0879, 0928, 1010, 1074, 1131, 1220, 1244 à 1247, 1261, 1262, 1274, 1289, 1302, 1598, 1753, 1861, 1865 à 1872, 2068, 2205 à 2208, 2857, 2895, 3069, 3070, 3071, 3073, 3202, 3331 à 3338.

## Publier

```
git subtree split --prefix bop-pop -b bop-pop-pages
git push bop-pop bop-pop-pages:main
```
