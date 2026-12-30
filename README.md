# SKILL-DE-CODES

Skill de code multimodes avec détection de l'environnement, Three.js hors ligne, Blender et sorties de secours.

- `SKILL.md` : modes de génération, détection des capacités et workflow.
- `references/export-matrix.md` : commandes MP4, WebM, GIF et solutions sans FFmpeg.
- `references/ai-toolbox.md` : index des blocs réutilisables par une IA.
- `references/blender.md` : guide Blender et solutions de repli.
- `examples/canvas_fallback.html` : animation HTML autonome avec lecture, PNG et WebM selon le navigateur.
- `examples/threejs_offline.html` : Three.js local avec repli Canvas 2D.
- `examples/render_frames.py` : génération de frames PNG avec Python standard et encodage MP4 si FFmpeg existe.
- `examples/fallback.svg` : animation SVG sans JavaScript ni dépendance.
- `examples/blender_scene.py` : scène Blender en image fixe ou frames animées.
- `vendor/three.min.js` : Three.js 0.152.2 avec sa licence.
- `scripts/validate.py` : validations Python, JavaScript, SVG, assets hors ligne et PNG.
- `.github/workflows/validate.yml` : validation GitHub Actions sur push et pull request.

Exemples :

```bash
python3 examples/render_frames.py --output-dir output --width 540 --height 960 --fps 24 --duration 4
blender --background --python examples/blender_scene.py -- --output blender_output --cpu
```

Ouvrir `examples/canvas_fallback.html`, `examples/threejs_offline.html` ou `examples/fallback.svg` dans un navigateur.

Validation locale et CI :

```bash
python3 scripts/validate.py
```
