# Matrice des exports

## Disponibilité

| Outil | MP4 | WebM | GIF | Images | HTML/SVG |
| --- | --- | --- | --- | --- | --- |
| FFmpeg | Oui, selon encodeurs | Oui, selon encodeurs | Oui | Oui | Non applicable |
| MediaRecorder | Selon codec et muxer | Généralement oui | Non | Non | Source de l'application |
| WebCodecs | Selon codec | Selon codec | Non | Possible | Source de l'application |
| Pillow | Non directement | Non directement | Oui | Oui, dont APNG | Non applicable |
| Python standard | Non directement | Non directement | Non directement | PNG possible | Non applicable |
| Navigateur seul | Pas garanti | Souvent via MediaRecorder | Possible image par image avec code additionnel | Oui | Oui |

WebCodecs ne suffit pas toujours : il faut aussi un muxer compatible. Ne pas choisir MP4 sur la seule présence de `VideoEncoder`.

## MP4 avec FFmpeg

À partir d'une suite PNG :

```bash
ffmpeg -framerate 24 -i frames/frame_%04d.png -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -movflags +faststart output.mp4
```

Avec audio :

```bash
ffmpeg -framerate 24 -i frames/frame_%04d.png -i audio.mp3 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart output.mp4
```

Vérification :

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate output.mp4
```

## WebM avec FFmpeg

```bash
ffmpeg -framerate 24 -i frames/frame_%04d.png -c:v libvpx-vp9 -crf 32 -b:v 0 -pix_fmt yuv420p output.webm
```

Avec audio :

```bash
ffmpeg -framerate 24 -i frames/frame_%04d.png -i audio.mp3 -c:v libvpx-vp9 -crf 32 -b:v 0 -pix_fmt yuv420p -c:a libopus -shortest output.webm
```

## WebM dans le navigateur

Vérifier :

```javascript
const candidates = [
  "video/webm;codecs=vp9",
  "video/webm;codecs=vp8",
  "video/webm"
];
const mimeType = candidates.find(type => MediaRecorder.isTypeSupported(type));
```

Si `mimeType` est indéfini, ne pas démarrer l'enregistrement. Utiliser les frames PNG ou une autre sortie.

## GIF avec FFmpeg

À partir des frames :

```bash
ffmpeg -framerate 24 -i frames/frame_%04d.png -vf "fps=12,scale=540:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" output.gif
```

À partir d'un MP4 :

```bash
ffmpeg -i output.mp4 -vf "fps=12,scale=540:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" output.gif
```

## Conversion depuis WebM

Si FFmpeg est disponible plus tard :

```bash
ffmpeg -i output.webm -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -movflags +faststart output.mp4
```

Si l'audio est absent, ne pas ajouter de piste fictive. Converter la video silencieuse puis muxer l'audio fourni séparément.

## Sans FFmpeg

Livrer dans cet ordre :

1. WebM si `MediaRecorder` fonctionne.
2. APNG ou GIF si Pillow/imageio est déjà installé.
3. Suite PNG avec un script Python autonome.
4. HTML autonome pouvant être enregistré manuellement.
5. Code source et instructions pour encoder localement plus tard.

Ne jamais créer un fichier vide ou le renommer en `.mp4` pour simuler une conversion.
