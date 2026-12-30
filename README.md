# SKILL-DE-CODES

Skill de code multimodes avec détection de l'environnement et sorties de secours.

- `SKILL.md` : modes de génération, détection des capacités et workflow.
- `references/export-matrix.md` : commandes MP4, WebM, GIF et solutions sans FFmpeg.
- `examples/canvas_fallback.html` : animation HTML autonome avec lecture, PNG et WebM selon le navigateur.
- `examples/render_frames.py` : génération de frames PNG avec Python standard et encodage MP4 si FFmpeg existe.
- `examples/fallback.svg` : animation SVG sans JavaScript ni dépendance.

Exemples :

```bash
python3 examples/render_frames.py --output-dir output --width 540 --height 960 --fps 24 --duration 4
```

Ouvrir `examples/canvas_fallback.html` ou `examples/fallback.svg` dans un navigateur pour les versions HTML et SVG.
