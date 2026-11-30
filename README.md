# Pulse Worlds — Tráiler en Remotion

Tráiler oficial de **Pulse Worlds**, juego de Roblox, producido por código con Remotion: el video se escribe como componentes de React y se renderiza a MP4.

> Pieza de portafolio de **Lucas Matías Guanin Chusin** (Lucmat22 / Lucmatek). Demuestra producción de video programática: composición, animación por fotogramas, audio y render reproducible, en vez de edición manual en un editor.

## Problema que resuelve

Crear el material de lanzamiento de un juego (tráiler, miniaturas e iconos) de forma reproducible y versionable: cualquier cambio de texto, tiempos o arte se hace en código y se vuelve a renderizar, con el mismo resultado siempre.

## Stack

- Remotion 4 + React 19 + TypeScript 5.9
- Tailwind CSS 4, Zod
- ESLint / Prettier

## Cómo correrlo

```bash
npm install
npm run dev     # Remotion Studio (vista previa en el navegador)
npm run build   # remotion bundle
npx remotion render   # renderizar el MP4 final
npm run lint    # eslint src && tsc
```

## Assets necesarios (no incluidos en este repo)

La composición referencia con `staticFile()` archivos que viven en la carpeta de marketing del proyecto, fuera del repo por tamaño y licencias. Colócalos en `public/` antes de renderizar:

| Archivo | Tamaño aprox. | Uso |
|---|---|---|
| `keyart.png` | 2,3 MB | Arte principal del juego (fondos y zooms animados) |
| `pulse-bed.wav` | 1,1 MB | Pista de audio del tráiler |
| `bahnschrift.ttf` | 353 KB | Tipografía de los textos |
| `icon.png` | 1,6 MB | Icono del juego (material de marketing) |

El MP4 final del tráiler y el resto de piezas de marketing (miniaturas, contact sheet) también se conservan en la carpeta original del proyecto, no en este repositorio.

## Estructura

- `src/Composition.tsx` — composición del tráiler (escenas, animaciones, audio)
- `src/Root.tsx` / `src/index.ts` — registro de la composición
- `remotion.config.ts` — configuración de Remotion
- `public/` — assets del render (ver tabla anterior)

## Autor

Lucas Matías Guanin Chusin — Lucmat22 / Lucmatek · Quito, Ecuador

## Licencia

MIT para el código. El arte, la música y la marca de Pulse Worlds no están cubiertos por esta licencia.
