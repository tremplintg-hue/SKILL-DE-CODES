# Boîte à outils pour l’IA

Cette boîte permet à une IA de piocher uniquement le bloc utile au besoin, sans repartir de zéro.

| Besoin | Ressource | Usage |
| --- | --- | --- |
| Choisir un mode et un repli | `SKILL.md` | Détection, workflow et chaîne de sorties |
| Convertir ou vérifier une vidéo | `references/export-matrix.md` | Commandes MP4, WebM, GIF et solutions sans FFmpeg |
| Animation HTML légère | `examples/canvas_fallback.html` | Canvas 2D, PNG et WebM selon le navigateur |
| Animation sans JavaScript | `examples/fallback.svg` | SVG animé autonome |
| Frames PNG sans dépendance Python | `examples/render_frames.py` | Fonctions `write_png`, `fill_rect`, `fill_circle`, `make_frame` et `encode_mp4` |
| Three.js hors ligne | `examples/threejs_offline.html` | Scène 3D locale avec repli Canvas 2D |
| Bibliothèque Three.js locale | `vendor/three.min.js` | Chargée par la page hors ligne, licence dans `vendor/three.LICENSE` |
| Scène Blender | `examples/blender_scene.py` | Image fixe, animation PNG et rendu CPU optionnel |
| Guide Blender | `references/blender.md` | Commandes, limites et repli si Blender est absent |

## Règles de réutilisation

- Copier le fichier complet plutôt que de recréer une dépendance.
- Conserver le repli Canvas, SVG ou PNG même si le mode principal fonctionne.
- Conserver la licence Three.js avec la bibliothèque.
- Ne pas remplacer une sortie réelle par un nom de fichier fictif.
- Tester la syntaxe avec les outils disponibles avant de choisir un mode.
- Si un bloc nécessite une ressource absente, passer au bloc suivant de la boîte à outils.
