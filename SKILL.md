---
name: codes-multimodes
description: Génère du code, des animations et des vidéos en détectant l'environnement. Propose Canvas 2D, Three.js hors ligne, WebGL, SVG, Python, Blender et capture navigateur, avec des sorties de secours MP4, WebM, GIF, images ou HTML sans dépendre d'un service payant.
---

# Codes multimodes

## Principe

Produire d'abord une source de code qui fonctionne, puis choisir le meilleur export possible dans l'environnement réel. Ne jamais prétendre avoir créé un MP4, un rendu WebGL, un rendu Blender ou une vidéo avec son si le test n'a pas été effectué.

Toujours prévoir au moins deux issues possibles : une sortie primaire et une sortie de secours. Ne jamais contourner un paywall, un DRM, une authentification ou une restriction d'accès. Utiliser uniquement les assets fournis par l'utilisateur ou des ressources dont l'utilisateur a le droit de disposer.

## 1. Entrées à vérifier

Avant de générer, identifier si possible :

- l'objectif : animation, démonstration, vidéo verticale, jeu ou page interactive ;
- la durée, le format et le nombre d'images par seconde ;
- la présence d'audio, d'images, de polices ou de GeoJSON ;
- le format préféré : MP4, WebM, GIF, APNG, suite PNG, HTML ou SVG ;
- les contraintes : hors ligne, mémoire limitée, iframe, mobile ou absence de navigateur.

Si une information change le résultat et reste inconnue, choisir un mode conservateur plutôt que bloquer.

## 2. Détection de l'environnement

Utiliser uniquement les outils déjà disponibles. Ne pas installer de dépendance sans demande explicite.

| Capacité | Vérification |
| --- | --- |
| Python | `python3 --version` |
| Node.js | `node --version` |
| FFmpeg | `ffmpeg -version` et `ffprobe -version` |
| Blender | `blender --version` |
| Navigateur | `chromium --version`, `chromium-browser --version`, `google-chrome --version` ou `which chromium` |
| Modules Python | `importlib.util.find_spec` pour Pillow, numpy, cv2, imageio, moviepy, playwright et selenium |
| Canvas 2D | `canvas.getContext("2d") !== null` |
| WebGL | `canvas.getContext("webgl") !== null` |
| WebGPU | `navigator.gpu !== undefined` et adaptateur disponible |
| Enregistrement | `MediaRecorder` et `canvas.captureStream` |
| WebCodecs | `"VideoEncoder" in window` ou `"VideoFrame" in window` |
| Audio | `AudioContext` ou `webkitAudioContext` |

Dans une iframe ou un aperçu intégré, tester les capacités à l'exécution avec des fonctions de détection. Ne pas supposer qu'une API disponible sur PC l'est aussi sur Safari mobile.

## 3. Modes de génération

### Mode `auto`

Choisir le mode le plus simple qui remplit le besoin :

1. HTML/Canvas 2D si un navigateur est disponible.
2. Python et images PNG si Python est disponible.
3. SVG/CSS si JavaScript est bloqué.
4. Three.js hors ligne si un rendu 3D léger est nécessaire.
5. Blender si un rendu 3D avancé est indispensable et si Blender est installé.
6. Explication du code et commandes de rendu si aucun exécutant n'est disponible.

### Mode `html-canvas`

Générer un fichier HTML autonome avec Canvas 2D, sans CDN et sans dépendance. Prévoir :

- un canevas au format demandé, par exemple `9/16` ;
- une animation pilotée par `performance.now()` ;
- un démarrage après interaction utilisateur ;
- une gestion des erreurs qui évite un écran noir permanent ;
- un export PNG de la frame courante ;
- un enregistrement WebM si `MediaRecorder` et `captureStream` sont disponibles.

Exemple : `examples/canvas_fallback.html`.

### Mode `html-webgl`

Utiliser Three.js ou WebGL uniquement si le rendu 3D est indispensable et si WebGL est détecté. Fournir dans le même fichier un repli Canvas 2D si le contexte WebGL ne peut pas être créé. Ne pas valider un rendu 3D sans test visuel ou test navigateur.

Pour un fonctionnement hors ligne, charger la bibliothèque locale `vendor/three.min.js`, jamais un CDN. Exemple : `examples/threejs_offline.html`, avec repli Canvas 2D si Three.js ou WebGL est indisponible.

### Mode `svg-css`

Générer une animation SVG avec CSS ou JavaScript léger lorsque Canvas, WebGL ou l'exécution de scripts sont indisponibles. Privilégier ce mode pour les logos, diagrammes, cartes simples et animations de quelques secondes.

Exemple : `examples/fallback.svg`.

### Mode `python-frames`

Générer une suite d'images PNG avec Python. Utiliser la bibliothèque standard si aucune dépendance n'est disponible, puis Pillow si elle est déjà installée. Encoder ensuite avec FFmpeg si présent.

Exemple : `examples/render_frames.py`.

### Mode `browser-frames`

Si Playwright ou Selenium est déjà installé et qu'un navigateur est disponible, charger la page HTML, avancer la timeline image par image et capturer les frames. Encoder ensuite avec FFmpeg. Ne pas installer Selenium ou Playwright automatiquement.

### Mode `blender-render`

Si Blender est installé, utiliser `examples/blender_scene.py` pour produire une image fixe ou une suite de frames PNG. Prévoir le rendu CPU avec `--cpu` dans un environnement headless. Encoder les frames avec FFmpeg si disponible.

Si Blender est absent ou si son rendu échoue, basculer vers Three.js hors ligne, Canvas 2D, SVG ou Python. Ne pas installer Blender automatiquement.

Exemples et guide : `examples/blender_scene.py` et `references/blender.md`.

### Mode `manuel`

Dernier recours : fournir le HTML autonome et des instructions pour l'ouvrir dans Chrome, Edge, Firefox ou Safari, puis effectuer un enregistrement d'écran avec le son si le navigateur le permet. Ne pas présenter cette méthode comme un export MP4 déjà généré.

## 4. Chaîne de sorties

Appliquer cette chaîne sans faux succès :

1. **MP4** si FFmpeg avec un encodeur compatible est disponible.
2. **WebM** si FFmpeg ou `MediaRecorder` est disponible.
3. **GIF** si FFmpeg, Pillow ou imageio est disponible.
4. **APNG** si Pillow est disponible.
5. **Suite PNG/JPEG**, y compris les frames Blender, si la génération d'images est possible.
6. **HTML, SVG ou code source** si aucun encodeur vidéo n'est disponible.

Si le format demandé est impossible, livrer le meilleur format réel avec les commandes exactes pour obtenir le format cible plus tard. Ne pas rediriger vers un service payant et ne pas simuler un fichier vidéo.

Voir `references/export-matrix.md` pour les commandes.

## 5. Adaptation aux environnements libres ou limités

Choisir automatiquement une qualité raisonnable :

- petite taille : `360x640`, 24 i/s ;
- taille standard : `540x960`, 24 i/s ;
- haute définition : `1080x1920`, 30 i/s seulement si les ressources sont suffisantes.

Réduire la durée, le nombre de particules, la taille audio Base64 et le pixel ratio si l'environnement est limité. WebGL, WebGPU et Blender ne sont jamais obligatoires.

## 6. Audio et synchronisation

- Privilégier un fichier audio fourni par l'utilisateur.
- Dans HTML, utiliser Web Audio API après un tap ou un clic.
- Piloter la timeline avec `performance.now()` et démarrer l'audio séparément.
- Si l'audio est bloqué, conserver l'animation et fournir la vidéo silencieuse avec le fichier audio séparé.
- Si FFmpeg est disponible, muxer audio et vidéo dans le format final.
- Ne jamais affirmer que le son est synchronisé sans test.

## 7. Workflow obligatoire

1. Identifier le besoin et les assets.
2. Détecter les outils et APIs disponibles.
3. Choisir un mode principal et un mode de secours.
4. Piocher les blocs réutilisables dans `references/ai-toolbox.md`.
5. Générer le code source le plus portable possible.
6. Exécuter les vérifications syntaxiques disponibles.
7. Produire le meilleur export réellement disponible.
8. Vérifier que les fichiers sont non vides et lisibles avec les outils présents.
9. Livrer source, sortie réelle, sortie de secours, commandes et limites.

## 8. Vérification minimale

- Python : `python3 -m py_compile fichier.py`.
- JavaScript externe : `node --check fichier.js`.
- Images : vérifier leur signature PNG et leur taille non nulle.
- SVG : analyser le XML si un parseur est disponible.
- Blender : vérifier la syntaxe Python ; tester le rendu seulement si Blender est installé.
- Vidéo : `ffprobe` si disponible.
- HTML : tester dans un navigateur si un navigateur automatisé est déjà disponible.
- Si aucun test d'exécution n'est possible, indiquer explicitement que la validation visuelle reste à faire.

## 9. Format de livraison

Pour chaque résultat, fournir :

- le mode choisi ;
- les fichiers générés ;
- le format réellement produit ;
- le format de secours ;
- les commandes utilisées ;
- les tests effectués et ceux qui n'ont pas pu être effectués.
