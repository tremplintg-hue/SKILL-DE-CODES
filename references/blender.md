# Mode Blender

## Détection

```bash
blender --version
```

Si Blender est absent, ne pas l’installer automatiquement. Utiliser `examples/threejs_offline.html`, `examples/canvas_fallback.html`, `examples/fallback.svg` ou `examples/render_frames.py`.

## Image fixe

```bash
blender --background --python examples/blender_scene.py -- --output blender_output
```

Sur une machine sans contexte graphique, préférer le rendu CPU :

```bash
blender --background --python examples/blender_scene.py -- --output blender_output --cpu
```

La sortie comprend `scene.blend` et `scene.png`.

## Animation en images PNG

```bash
blender --background --python examples/blender_scene.py -- --output blender_output --animation --cpu
```

Le script produit `scene.blend` et 48 frames PNG à 24 i/s. Encoder ensuite avec FFmpeg si disponible :

```bash
ffmpeg -framerate 24 -i blender_output/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart blender_output/animation.mp4
```

Sans FFmpeg, conserver les frames PNG ou utiliser un autre mode de la matrice d’exports. Ne pas annoncer de MP4 si l’encodage n’a pas été exécuté.

## Bonnes pratiques pour l’IA

- Commencer avec une scène simple : plan, deux objets, une caméra et une lumière.
- Garder la résolution à `540x960` et la cadence à 24 i/s dans les environnements limités.
- Privilégier EEVEE quand il fonctionne ; utiliser `--cpu` avec Cycles pour un environnement headless.
- Éviter les textures lourdes, les simulations et le ray tracing dans une version de secours.
- Toujours garder une sortie image ou frames avant de viser une vidéo.
- Si le rendu Blender échoue, basculer vers Three.js hors ligne ou Canvas 2D au lieu de bloquer.
